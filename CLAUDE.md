# VFR-Routenplaner Schweiz

Oberfläche und Antworten auf Deutsch (Schweizer Schreibweise, ss). Homebase LSZK Speck-Fehraltorf. Flugzeuge: vier Cessna 172 JT-A (Diesel), HB-TDA, HB-TDB, HB-TDC, HB-TDD.

- Auftrag und Phasen: `MASTER-PROMPT.md` (nur lokal, nicht im Repository)
- Was gebaut, geprüft und offen ist: `docs/stand.md` (nach jeder Phase nachführen)
- Quellen, ungeklärte Regeln, Rechte: `docs/quellen.md`
- Anflugkarten: `docs/anflugkarten.md`

**Stand: online und benutzbar, aber von keinem Fluglehrer abgenommen.** Offenes steht in `docs/stand.md`.

## Starten und testen
- Starten: `npx serve` oder `python -m http.server 8000` im Projektordner.
- `python tests/browser_test.py` (braucht `pip install playwright` und `playwright install chromium`)
- `node tests/plan_test.js`

## Aufbau
Statisch, ohne Build-Schritt. Koordinaten in LV95 Meter. Karte `L.CRS.Simple`, 1 Pixel = 50 m, Ursprung E 2443000 / N 1308500.
- `index.html`: Gerüst. `app.css`: Stil (Rot nur für Bedienung, nie für Warnungen). `app.js`: Oberfläche, Rechnung, Prüfung, PDF. `plan.js`: Geometrie (`Geo`) und Wegsuche (`Planner`).
- Gestaltung (Samuel, 30.12.2026: Menü war unübersichtlich, alles fett): grauer Grund, weisse Gruppen, kleine graue Überschriften, Symbole im Menü «Mehr», Fett nur für Namen und Werte. `.mi` und `details` hintereinander bilden in app.css von selbst eine Gruppe.
- Handy (Vorgabe von Samuel, 30.12.2026): In jeder Ansicht bleibt mindestens die halbe Bildschirmhöhe freie Karte, auch mit offener Tastatur (`#side` in app.css, `kbd()`). Nur Text- und Formularseiten lassen sich am Griff hochziehen, nie von selbst. Startknöpfe sind Symbole mit `title` und `aria-label`.
- Vorgeschlagene Höhen sind grau (`input.vs`), eigene schwarz und fett.
- Karten: Seite `secZ` «Luftfahrtkarte ICAO» (`karten()`), Seite `secB` «Sichtanflugkarten VAC» (`vacs()`). Diese amtlichen Namen überall verwenden. `KST` ist der Stand der ICAO-Karte, online gegen data.geo.admin.ch verglichen. Die Area Chart ICAO 1:250'000 «Zurich Area» gehört skyguide und ist nicht frei: nie ins Repo.
- Routenpunkte: Liste, Karte, Profil und PDF zeigen alle Punkte mit gleicher Nummer und Ortschaft. Höhen stehen und ändern sich nur auf der Seite «Höhe» (Feld je Punkt, Schilder auf der Karte) und im PDF, nicht in der Liste «Route». Auf der Karte der anderen Seiten nur, wenn unter «Anzeige» gewählt. `via:1` = vom Piloten gesetzt, `via:2` = automatischer Punkt, den er verschoben oder in der Höhe geändert hat. Beide ändert die Planung nicht. Getippte Punkte werden nie verschoben, `place1()` nennt ab 1 km Abstand und Richtung zur Ortschaft.
- Bedienung: Die Karte füllt immer den Rest. Fünf Tabs (Route, Höhe, Plätze, Stempeluhr, Mehr) öffnen je eine kurze Seite (`section#sec…`, Liste `PG`, `view(seite, sub)`). `data-go` öffnet eine Unterseite mit Zurück. Handy bis 700 px: Seite von unten, Start nur mit Karte. Warnungen stehen als `#chips` immer auf der Karte, Erklärungen zugeklappt auf der Seite Prüfung. Eine Seite, eine Aufgabe, wenig Text.
- Logbuch (`logList`, `logEdit`, `readLog`): nur in localStorage, `vfrL` Einträge (gelöschte als `{id,u,del:1}`), `vfrLs` letzte Sicherung. Echt und Simulator nie zusammenzählen. Flugzeit (`min`) und Gesamtzeit (`z`) bleiben getrennt. Private Daten, nie ins Repository. Import aus dem Simulator: gleiche Datei wie die Sicherung, feste `id`, `keyOf` erkennt Doppelte. `sec` und `nsec` sind genaue Sekunden. Sortieren und Filtern: `SO2`, `FT2`, `logFilter`, Filter gelten auch für die Summen.
- Stempeluhr (Wunsch von Samuel, 31.12.2026): Tab K, Uhr und Eintrag auf einer Seite. Nur starten und stoppen, Zeiten währenddessen oder danach eintragen, Flug ist ein eigenes Feld mit «Zuordnen» (neu, geplante Route, Flug im Logbuch: `assign()`). `vfrT` = `{v:2,s,e,f}`, `f` ist der Entwurf des Formulars (`kSave`, `kLoad`). Es gibt nur ein Formular `#lf`, es wandert zwischen `#kf` (Stempeluhr, `km`) und `#secE` (Eintrag bearbeiten).
- Datenbank (Wunsch von Samuel, 31.12.2026): im Menü «Mehr» Titel «Datenbank» mit den Einträgen Logbuch (Seite G) und Geplante Routen (Seite N), darüber der Titel «Vorbereitungen» mit Prüfung, Vor dem Flug und Flugzeuge. Anpassen durch Antippen, Löschen über den Papierkorb (`TR`, `sure()` fragt immer nach).
- PDF-Bericht (Wunsch Samuel, 31.12.2026): Seite 1 ICAO-Karte, Seite 2 Landeskarte farbig mit identischer Route (`topView(…,1)`, `topoTiles()`), ab Seite 3 Höhenprofil und alle Angaben. Ohne Internet entfällt Seite 2 mit Hinweis.
- Anzeige auf der Karte (`AN`, `labels()`, `vfrAn`, Wunsch Samuel, 31.12.2026): Ortschaften, Höhen, Kurs in Grad (missweisender Steuerkurs) je einzeln wählbar, Standard nur Ortschaften. Seite «Höhe» zeigt die Höhen immer. Gleiche Lage mehrmals: ein Zeichen mit allen Nummern (`nrs()`).
- Platzrunde (`PRD`): 2 min je Start- oder Landeplatz in `calc().t` (`pr`).
- Lufträume: `check()` setzt `p.air` je Probe und `hit`, `hr` (Abschnitte), `ub`, `ov` je Luftraum. `bands()` liefert `[Punkte, Farbe, imLuftraum]`. Im Luftraum Blau (`BL`) abwechselnd mit Grün (`GR`), Orange oder Schwarz. `sides()` trennt unterflogen und überflogen (Seite L).
- Art der Route (`artOf`, `conv`, `setArt`): Strecke, Rundkurs (Plätze unterwegs `over`), Hin und zurück (Landung auswärts). Ergibt sich aus den Punkten, `art` (`r` oder `h`) steht nur ergänzend an der Route. Bei r und h ist der letzte Punkt immer der Startplatz.
- Sichtanflugkarten (`vacs()`, `vacRead()`, `readPage()`, `vcmp()`): Soll-Stand und Betreiberlinks in `data/vac.json` (Checkliste aus dem gratis GEN-Teil, 23 Plätze im Umkreis von 100 km). Nach jeder neuen Ausgabe des VFR Manual nachführen, ab `checklist.next` gilt sonst keine Karte mehr als aktuell. Grosse Datei liegt einmal im Speicher (`pack`), Einträge verweisen mit `file` und `page`. Von Hand Importiertes nie automatisch löschen. Karten nie ins Repository.
- AD INFO (`vacs(ADI)`, Seite `i`, `istat()`, `icmp()`, `leavesOf()`): Soll-Stand je Blatt in `data/vac.json`, Feld `info`. Beide Einlese-Knöpfe nehmen VAC und AD INFO. Eine VAC verweist im Text oft auf die AD INFO und umgekehrt, siehe `readPage()`. Nicht erkannte PDF laufen über `askPdf()` und `putScan()` (`scan:1`).
- Live-Verkehr: nur der Link `#fr` zu Flightradar24 (`fr24()`). Eine eigene Anzeige mit freien Daten (Open Glider Network) war am 01.01.2027 online und fiel bei Samuel durch: über 60 s Verzögerung, die meisten Flugzeuge fehlten. Nicht wieder einbauen.
- Kartenwahl oben rechts (`setK`, `Topo`, `SW`): ICAO ist bei jedem Start der Standard und wird nicht gemerkt. swisstopo-Kacheln kommen online von wmts.geo.admin.ch im LV95-Raster und werden nicht gespeichert. Diese Karten zeigen keine Lufträume: der Hinweis `#kchip` muss sichtbar bleiben. Route, Punkte und Höhen liegen über jeder Karte. PDF und offline immer ICAO.
- Interne Sicherung: `snapNow()` sichert Logbuch, Routen und Flugzeuge je Tag in IndexedDB `vfr-sicher` (14 Tage), `heal()` holt beim Start Fehlendes zurück, `olds()` zeigt frühere Stände. Datenverlust ist für Samuel das Schlimmste: gespeicherte Formate nie ohne Übernahme der alten ändern. Achtung: Alle Seiten unter samuelhochi.github.io teilen sich im selben Browser den Speicher.
- Start immer ohne Route (Wunsch des Nutzers): `routes` sind nur gespeicherte Routen, `W` ist die geöffnete Arbeitskopie (`R()`, kann null sein), `dirty()` vergleicht mit `base`. Vor dem Schliessen oder Wechseln immer `guard()`. `ns` = neue Route ohne Ziel. Entwurf in `vfrD`, zuletzt geöffnet in `vfrLast`. Elemente mit Klasse `wo` brauchen eine offene Route.
- Flugplatznamen in der Route sind Links (`sname`, `.af`, rot unterstrichen) zur Flugplatzinfo, `open(id,1)` bietet «Zurück zur Route» und stellt den Kartenausschnitt wieder her.
- Höhen: Landeplätze (`land()`) liegen auf `elev()`, jeder andere Punkt hat `h`, `hu` = vom Piloten eingegeben, nie automatisch ändern. `lev()` leitet daraus `a` ab, `setH()` übernimmt alte Routen, `follow()`, `sink()`, `tune()` passen nur automatische Punkte, `hold` und `drop` an. `suggest()` ist nur ein Vorschlag. Probe `ph`: 1 Steigen, 0 Flughöhe, -1 Sinken.
- Flugzeuge: Muster `MU` (`vfrM`, `{id:{n,u,del?,r:{Kennung:{u,del?}}}}`), Werte je Kennung `PF`. Seiten F (Liste), J (Muster), Y (Kennung). PDF im IndexedDB-Speicher `pdf` mit `ac` = `m:Muster` oder `r:Kennung`, nie im Repository und nicht im Abgleich.
- PDF-Ansicht zeichnet nur Seiten in der Nähe und liest grosse Dateien stückweise (`show()`, `pages()`). Nicht alle Seiten auf einmal zeichnen: der Speicher auf dem iPhone reicht dafür nicht.
- Checkpunkt Flughandbuch: `PF[Kennung].hb`, wird bei geänderten Werten gelöscht.
- Abgleich zwischen Geräten: ZIP mit `vfr-daten.json` (`allData`, `zip`, `unzip`, `readAll`, `plan2`, `loadFile`). Jede Route, jedes Flugzeug und jede Checkliste trägt `u` (Zeit der letzten Änderung), `save()` setzt es bei Routen selbst, gelöschte Routen stehen in `vfrRt`. Neue gespeicherte Daten immer auch dort aufnehmen. PDFs und die Luftraumdatei bleiben draussen.
- Wichtige Funktionen in `app.js`: `build()` plant, `tune()` gleicht mit dem Steigflug ab, `calc()` rechnet Kurs, Zeit und Höhe entlang der Route, `check()` Lufträume und Abstände, `tops()` höchste Stellen, `rules()` Regelprüfung, `prof()` Profil (auch PDF), `showProf()` Anzeige mit drei Stufen (`pz`), Verschieben und Antippen, `topView()` und `report()` PDF.
- Route: `{n,w:[{n,e,o,id?,via?,over?,hold?}],a:[ft je Teilstrecke],fail,info,ac,own?}`. `ac` Kennzeichen, `own` eigener Name. `id` Flugplatz, `via` Zwischenpunkt, `over` Überflug, `hold` zuerst beim Platz auf diese Höhe steigen. Speicher: localStorage `vfr1`, Luftraumdatei `vfrR`, Flugzeugprofile `vfrP`, Checklisten `vfrC`, PDFs in IndexedDB `vfr`.
- `data/grids.json`: Gelände und Hindernisse, Maximum je 250-m-Feld, 1650 × 1040, uint16 Meter, base64 je Zeile. 0 = keine Daten oder kein Hindernis.
- `data/info.json` (von Hand gepflegt): `k` a = kommt in Frage, e = eingeschränkt, n = nicht für auswärtige Motorflugzeuge, u = unklar. `ok` 1 = Webadresse geprüft.
- `data/rules.json`: Texte im Tab «VFR-Regeln» mit Quellen. Die Rechnung dazu steht in `rules()` in `app.js`: beides zusammen ändern.
- `data/airspaces.json`, `airfields.json`, `border.json`, `peaks.json`, `places.json`: aus `tools/`.
- `sw.js`: nach jeder Änderung `VERSION` erhöhen, neue Dateien in `FILES` eintragen. Neue Versionen lädt der Service Worker im Hintergrund, `#upd` bietet den Neustart an. Nie ohne Antippen neu laden.

## Regeln
- Es geht um echte Flüge. Keine Frequenz, Höhe oder Regel ohne Quelle und Stand. Unbekanntes als unbekannt zeigen, nie als frei oder erfüllt.
- Wetterabhängiges steht immer unter «Vom Piloten zu prüfen».
- Der Hinweis «Planungshilfe» bleibt sichtbar.
- Nie ins Repository: PDFs von skyguide, Luftraumdatei des SHV.
- Vor allem Öffentlichen (Repository, Webseite) den Besitzer fragen.
