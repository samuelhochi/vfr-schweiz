// node tests/relay_test.mjs   Mit --echt werden adsb.fi und adsb.lol wirklich abgefragt.
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
const { handle, merge, area } = await import('data:text/javascript;base64,' + readFileSync(new URL('../server/live-relay.js', import.meta.url)).toString('base64'));
const O = 'https://samuelhochi.github.io', U = 'https://r.example/?n=47.9&s=46.9&e=9.5&w=8.1', rq = (u = U, o = O, m = 'GET') => new Request(u, { method: m, headers: o ? { origin: o } : {} });
const J = a => async () => Response.json({ ac: a }), A = { hex: '4b1ba5', r: 'HB-TST', lat: 47.3, lon: 8.7, alt_baro: 5000, seen_pos: 4, mlat: [] }, B = { hex: '4b1ba5', lat: 47.31, lon: 8.71, alt_baro: 5100, seen_pos: 1 };
if (process.argv.includes('--echt')) { const r = await handle(rq()), j = await r.json(); console.log(r.status, j.src, j.ac?.length, r.headers.get('access-control-allow-origin'), j.ac?.slice(0, 2)); process.exit(r.status === 200 ? 0 : 1); }
assert.equal((await handle(rq(U, 'https://fremd.example'), J([]))).status, 403);
assert.equal((await handle(rq(U, null), J([]))).status, 403);
assert.equal((await handle(rq(U, O, 'POST'), J([]))).status, 405);
for (const q of ['', '?n=60&s=40&e=20&w=0', '?n=a&s=46&e=9&w=8', '?n=46&s=47&e=9&w=8']) assert.equal((await handle(rq('https://r.example/' + q), J([]))).status, 400);
let m = merge([[A], [B]]); assert.equal(m.length, 1); assert.equal(m[0].lat, 47.31); assert.equal(m[0].r, 'HB-TST'); assert.ok(!('mlat' in m[0])); assert.deepEqual(merge([[B], [A]])[0].lat, 47.31);
let n = 0; const half = async u => { n++; if (u.includes('adsb.fi')) throw Error('weg'); return Response.json({ ac: [A] }); };
let r = await handle(rq(), half), j = await r.json(); assert.equal(r.status, 200); assert.equal(r.headers.get('access-control-allow-origin'), O); assert.deepEqual(j.src, ['adsb.lol']); assert.equal(n, 2);
assert.equal((await handle(rq(), async () => { throw Error('weg'); })).status, 502); assert.equal((await handle(rq(), async () => new Response('x', { status: 429 }))).status, 502);
const S = new Map(), C = { match: async k => S.get(k.url)?.clone(), put: async (k, v) => void S.set(k.url, v) }; n = 0; await handle(rq(), half, C); await handle(rq(), half, C); assert.equal(n, 2);
assert.ok(area(new URLSearchParams('n=48&s=45.6&e=10.8&w=5.7')).d <= 150);
console.log('Zwischenserver: alle Prüfungen bestanden');
