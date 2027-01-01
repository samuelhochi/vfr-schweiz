# Live-Verkehr

Stand 01.01.2027. Wunsch des Besitzers: freie Daten, mehrere Quellen, falls nötig. Flightradar24 ausdrücklich nicht.

## Quellen

Gemessen am 01.01.2027 mit `fetch()` in Edge von der Webseite aus:

| Quelle | Direkt aus der App | Bedingungen |
|---|---|---|
| Open Glider Network (live.glidernet.org) | ja | Daten ODbL, Kennzeichnungswünsche der Geräte beachten: https://www.glidernet.org/ogn-data-usage |
| adsb.fi | nein (kein CORS) | privat, nicht kommerziell, 1 Abfrage/s, Nennung mit Link: https://github.com/adsbfi/opendata |
| adsb.lol | nein (kein CORS) | Nutzungsgrenze gemeldet: 500 Abfragen je Tag und Adresse |
| OpenSky | nein (kein CORS) | nur Forschung und Lehre, nicht verwendet |
| Airplanes.live | nur mit bezahltem Schlüssel | nicht verwendet |

Die Adresse `lxml.php` ist die Schnittstelle der Karte live.glidernet.org, keine zugesicherte API. Felder laut LiveTraffic (TwinFan, `LTOpenGlider.h`): Breite, Länge, Kurzzeichen, Kennzeichen, Höhe m, Zeit, Alter s, Richtung, Tempo km/h, Steigen m/s, Art, Empfänger, Geräteadresse, OGN-Nummer. Gleiche Werte bei Kennzeichen und OGN-Nummer bedeuten: ohne Kennung.

## Zwischenserver (vorbereitet, nicht in Betrieb)

`server/live-relay.js` holt adsb.fi und adsb.lol zusammen ab. Er braucht ein Konto des Besitzers, zum Beispiel ein kostenloses bei Cloudflare (Workers):

1. Worker anlegen und den Inhalt von `server/live-relay.js` einfügen.
2. Adresse des Workers in `app.js` bei `RELAY` eintragen, `VERSION` in `sw.js` erhöhen, den Text der Seite «Live-Verkehr» in `index.html` um die Quellen ergänzen.
3. Prüfen: `node tests/relay_test.mjs --echt` und die Webseite.

Achtung: adsb.lol zählt je Adresse. Bei vielen Nutzern oder langem Betrieb ist das Tageslimit erreicht, dann bleibt adsb.fi.

## Regeln

- Nur zur Information, nie zum Ausweichen. `#lvchip` bleibt sichtbar, solange Verkehr angezeigt wird.
- In der Flugansicht ist der Verkehr aus.
- Flugzeuge ohne Kennung nicht aufschlüsseln.
