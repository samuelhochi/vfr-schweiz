# Quellen, Stand und Einschränkungen

Abgerufen am 30.12.2026. Vor Version 1.0 jede Quelle neu prüfen.

## Regeln für den Sichtflug

| Thema | Quelle | Was gelesen wurde |
|---|---|---|
| Sicht, Wolken, Luftraumklassen, Transponder | [Legende Luftfahrtkarte ICAO 2026, swisstopo](https://www.swisstopo.admin.ch/dam/en/sd-web/oAbJkfKRzznX/LegendeICAO_A4_2026.pdf) | Tabelle automatisch ausgelesen, Zuordnung der Zellen war bruchstückhaft |
| Schweizer Verkehrsregeln VRV-L, SR 748.121.11, Art. 23, 27, 28, 29 | [Fassung vom 11.03.2021](https://res.cloudinary.com/adminch/image/private/s--pWhybnbJ--/v1719842596/Bundespublikationen/748-121-11d.pdf) | Inhalt sinngemäss. Eine neuere Fassung wurde nicht gefunden, Fedlex war nicht abrufbar |
| SERA.3210, 4001, 5001, 5005, 5010 | [Kopie der britischen CAA](https://regulatorylibrary.caa.co.uk/923-2012/Content/Regs/01280_SERA5005_Visual_flight_rules.htm) | **Britische Fassung**, kann vom EU-Recht abweichen. EASA-Ausgabe von August 2025 war nicht lesbar |
| Endreserve, Sauerstoff (NCO.OP.125, NCO.OP.190) | [Kopie der britischen CAA](https://regulatorylibrary.caa.co.uk/965-2012/Content/Document%20Structure/07%20NCO/3%20AMC/AMC1%20NCO%20OP%20125%20b%20Fuel%20energy.htm) | Wie oben |
| Halbkreisregel, Transponder, TMZ | [BAZL, 4. Juni 2026](https://www.bazl.admin.ch/de/refresher-sicht-und-instrumentenfluege-in-der-tmz-de) | Regel «im Cruise grundsätzlich» befolgen, ohne Zahlen |
| Zoll bei Auslandflügen | [BAZG](https://www.bazg.admin.ch/de/grenzueberschreitende-fluege-und-zollbestimmungen) | Zusammenfassung |
| Landschaftsruhezonen | [BAZL](https://www.bazl.admin.ch/de/landschaftsruhezonen) | Empfehlung, keine Zahl |

### Noch am amtlichen Text zu klären

1. Gibt es eine neuere Fassung der VRV-L als den Stand 11.03.2021?
2. Halbkreisregel: Eine [Schulung von 2018](https://ffac.ch/wp-content/uploads/2020/07/Luftrechtsrefresher-2018-Pr%C3%A4sentation.pdf) sagt, sie gelte in der Schweiz nicht. Das BAZL empfiehlt sie 2026. Was steht im VFR Manual (RAC)? Dort auch die Kurse und Höhen bestätigen, die Zahlen in der App (ungerade und gerade Tausender plus 500 ft) sind Fachwissen ohne gelesene Schweizer Quelle.
3. Wolkenabstand im Luftraum G zwischen 1000 und 2000 ft über Grund mit Transponder: Wortlaut von Art. 23 und 29 nachlesen.
4. Britische SERA- und NCO-Texte durch die geltende EU-Fassung ersetzen.
5. Tag- und Nachtgrenzen, Funk- und Flugplanregeln, Höhenmessereinstellung aus Luftfahrthandbuch und VFR Manual ergänzen.
6. Sauerstoff: Zahlenwerte stehen nicht in der gelesenen Quelle. Die 10000 ft in der App sind nur ein Hinweis.

## Daten

| Daten | Quelle | Stand |
|---|---|---|
| Luftfahrtkarte ICAO 1:500'000 | [BAZL/swisstopo](https://data.geo.admin.ch/ch.bazl.luftfahrtkarten-icao/luftfahrtkarten-icao/luftfahrtkarten-icao_total_50_2056.tif) | 19.03.2026 |
| Platzhöhen | von Hand aus der Luftfahrtkarte ICAO abgelesen, `tools/platzhoehen.json` (58 Plätze, Feld `c`). Weicht das BAZL-Feld `elevation` um mehr als 3 ft ab, steht es im Feld `b`. Übrige Plätze: BAZL, auf Meter gerundet | 19.03.2026 |
| Lufträume CTR, TMA, FIZ, Flugplätze | BAZL über api3.geo.admin.ch (`tools/fetch.py`) | 30.12.2026 |
| Hindernisse | [BAZL](https://data.geo.admin.ch/ch.bazl.luftfahrthindernis/luftfahrthindernis/luftfahrthindernis_4326.kmz) | 30.12.2026 |
| Gelände | [swissALTIRegio, 10 m](https://data.geo.admin.ch/ch.swisstopo.swissaltiregio/swissaltiregio/swissaltiregio_2056_5728.tif) | 28.05.2026 |
| Gipfel, Hügel, Pässe | [swissNAMES3D](https://data.geo.admin.ch/ch.swisstopo.swissnames3d/swissnames3d_2021/swissnames3d_2021_2056.csv.zip) | 2021 |
| Ortschaften, Landesgrenze | swisstopo | 30.12.2026 |
| Höhenprofil zum Nachrechnen (mit Netz) | `https://api3.geo.admin.ch/rest/services/profile.json?geom=<GeoJSON-Linie>&sr=2056&nb_points=<n>` | Zugriff aus dem Browser ist erlaubt, noch nicht eingebaut |
| Webadressen, Pisten, Zulassung | Betreiberseiten, Swiss Aerodrome Guide 2022, airfield.directory, je Platz in `data/info.json` | gemischt, teils alt |

Daten von BAZL und swisstopo sind mit Quellenangabe frei nutzbar.

## Rechte: was nicht ins Projekt darf

- **Sperr- und Gefahrengebiete des SHV** (`https://airspace.shv-fsvl.ch/api/v2/geojson/airspaces`): alle Rechte vorbehalten, Vervielfältigung nur mit schriftlicher Zustimmung. Nicht mitliefern, nicht ins Repository. Der Nutzer lädt die Datei selbst.
- **VAC und AD INFO von skyguide:** nie ins Repository, in den Build oder auf einen Server. Siehe `anflugkarten.md`.
- **swissfields.ch:** nur verlinken, nicht systematisch auslesen.
- Betreiberkarten von LSZK, LSPV, LSZN und Locarno sind veraltet oder vermutlich veraltet. Nur mit Warnung verlinken.

## Flugzeit im Logbuch (gelesen am 30.12.2026)

- Flugzeit nach FCL.010: vom ersten Bewegen des Flugzeugs zum Start bis zum endgültigen Stillstand nach dem Flug. Quelle: EASA Easy Access Rules Aircrew, Verordnung (EU) Nr. 1178/2011. Gelesen über eine automatische Zusammenfassung, nicht im Wortlaut geprüft.
- FCL.050 verlangt eine zuverlässige Aufzeichnung aller Flüge in der von der Behörde festgelegten Form. Ob dieses Logbuch dafür genügt, ist nicht geprüft.
