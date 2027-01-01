// Zwischenserver für den Live-Verkehr (Cloudflare Worker, ohne Schlüssel und ohne Speicher).
// Grund: adsb.fi und adsb.lol erlauben keinen direkten Abruf aus einer Webseite (gemessen am 01.01.2027).
// Aufruf: GET /?n=47.9&s=46.9&e=9.5&w=8.1  Antwort: {"ac":[…],"src":["adsb.fi","adsb.lol"]}
// Beide Dienste: höchstens 1 Abfrage pro Sekunde, nur privat und nicht kommerziell (adsb.fi), Quelle nennen. Darum 8 s zwischengespeichert.
// Einrichten: docs/live-verkehr.md
const ORIGINS = ['https://samuelhochi.github.io'];
const SOURCES = {
  'adsb.fi': (a, o, d) => `https://opendata.adsb.fi/api/v3/lat/${a}/lon/${o}/dist/${d}`,
  'adsb.lol': (a, o, d) => `https://api.adsb.lol/v2/point/${a}/${o}/${d}`,
};
const FIELDS = ['hex', 'flight', 'r', 't', 'alt_baro', 'alt_geom', 'gs', 'track', 'true_heading', 'baro_rate', 'geom_rate', 'category', 'lat', 'lon', 'seen', 'seen_pos'];

export function area(q) {
  const [n, s, e, w] = ['n', 's', 'e', 'w'].map(k => q.get(k) === null || q.get(k) === '' ? NaN : Number(q.get(k)));
  // Nur die Schweiz mit Rand, sonst wäre das ein offener Zugang für jedermann
  if (![n, s, e, w].every(Number.isFinite) || n <= s || e <= w || n > 48.5 || s < 45 || e > 11.5 || w < 5) return null;
  const la = (n + s) / 2, lo = (e + w) / 2, d = Math.hypot((n - s) * 30, (e - w) * 30 * Math.cos(la * Math.PI / 180));
  return { la: la.toFixed(2), lo: lo.toFixed(2), d: Math.min(150, Math.ceil(d) + 1) };
}

// Je Flugzeug (hex) die jüngste Position, fehlende Angaben aus der anderen Quelle
export function merge(lists) {
  const M = new Map(), age = a => a.seen_pos ?? a.seen ?? 999;
  for (const a of lists.flat()) {
    if (!a?.hex || !Number.isFinite(a.lat) || !Number.isFinite(a.lon)) continue;
    const x = Object.fromEntries(FIELDS.filter(k => a[k] !== undefined).map(k => [k, a[k]])), b = M.get(a.hex);
    M.set(a.hex, !b ? x : age(x) <= age(b) ? { ...b, ...x } : { ...x, ...b });
  }
  return [...M.values()];
}

export async function handle(req, get = fetch, cache = null, later = null) {
  const origin = req.headers.get('origin'), H = { 'content-type': 'application/json', vary: 'origin', 'cache-control': 'public, max-age=8' };
  if (ORIGINS.includes(origin)) H['access-control-allow-origin'] = origin;
  const out = (o, status = 200) => new Response(JSON.stringify(o), { status, headers: status === 200 ? H : { ...H, 'cache-control': 'no-store' } });
  if (req.method !== 'GET') return out({ error: 'nur GET' }, 405);
  if (!ORIGINS.includes(origin)) return out({ error: 'nicht erlaubt' }, 403);
  const q = area(new URL(req.url).searchParams);
  if (!q) return out({ error: 'Gebiet fehlt oder liegt ausserhalb' }, 400);
  const key = new Request(`https://live.invalid/${q.la}/${q.lo}/${q.d}`), hit = await cache?.match(key);
  if (hit) return out(await hit.json());
  const names = Object.keys(SOURCES);
  const R = await Promise.allSettled(names.map(async n => {
    const r = await get(SOURCES[n](q.la, q.lo, q.d), { headers: { accept: 'application/json', 'user-agent': 'live-relay' }, signal: AbortSignal.timeout(6000) });
    if (!r.ok) throw Error(n + ' ' + r.status);
    const j = await r.json();
    if (!Array.isArray(j.ac)) throw Error(n + ' Format');
    return j.ac;
  }));
  const ok = names.filter((n, i) => R[i].status === 'fulfilled');
  if (!ok.length) return out({ error: 'keine Quelle erreichbar' }, 502);
  const res = { ac: merge(R.filter(x => x.status === 'fulfilled').map(x => x.value)), src: ok };
  if (cache) { const p = cache.put(key, new Response(JSON.stringify(res), { headers: { 'cache-control': 'max-age=8' } })); later ? later(p) : await p; }
  return out(res);
}

export default { fetch: (req, env, ctx) => handle(req, fetch, caches.default, p => ctx.waitUntil(p)) };
