# Stand am 01.01.2027 (Version 2027-01-01-1)

Planungshilfe, von keinem Fluglehrer beurteilt. Online: https://samuelhochi.github.io/vfr-schweiz/ (Push auf main, GitHub Actions, GitHub Pages).

«Geprüft» heisst: automatisch in Chrome auf einem Linux-Rechner, in Desktop- und Handy-Grösse. Jede Version wurde nach dem Hochladen auch unter Windows in Edge angeschaut. Auf dem iPhone hat der Besitzer eine frühere Version vom 30.12.2026 ausprobiert, auch im Flugmodus. Seither geänderte Teile sind dort nicht geprüft: Aufteilung mit halbem Bildschirm Karte, Tastatur, neues Menü, Hinweis auf neue Version, Kartenwahl, Stempeluhr, Datenbank.

## Gebaut und geprüft

| Funktion | Wie geprüft |
|---|---|
| Bedienung mit Karte im Zentrum, sechs Tabs, Unterseiten, Warnungen auf der Karte, Karte antippen | Browsertest und Sichtkontrolle, Desktop und 402 px |
| Luftfahrtkarte ICAO, Zoom, Verschieben, Route und Flughöhe auf der Karte | Browsertest und Sichtkontrolle |
| Ein oder mehrere Ziele, Zwischenpunkte (Ortssuche, Tippen), Rückgängig | Browsertest |
| Automatische Planung um Gelände und Lufträume | 10 Ziele ab LSZK oder LSPV gerechnet. 8 mit höchstens 9500 ft gefunden, Samedan und Locarno erst höher |
| Regelprüfung der automatischen Routen | 12 Ziele (LSPV, LSZN, LSZM, LSZF, LSZB, LSPF, LSZR, LSZS, LSZL, LSGS, LSZA, LSGG): kein Punkt «Nicht erfüllt», mehrere «Klären» |
| Geländeschnitt mit höchsten Stellen und 1 km seitlich | Browsertest. Geländedaten gegen 12266 Gipfel und Hügel verglichen, siehe unten |
| Tab «VFR-Regeln» mit 20 Regeln | Anzeige geprüft, Inhalt siehe `quellen.md` |
| PDF-Auswertung, Anzeige, Speichern, auch offline | Browsertest und Sichtkontrolle |
| PDF importieren, ablehnen falscher Dateien, öffnen | Browsertest mit einer Test-PDF, keine echte VAC |
| Luftraumdatei des SHV laden (Sperr- und Gefahrengebiete) | Test mit der Datei vom 30.12.2026: 65 Gebiete gelesen, falsche Datei abgelehnt |
| Flugzeugprofile (leer, Werte trägt der Besitzer ein), Mindest-Treibstoff mit 30 min Reserve | Browsertest |
| Start mit leerer Karte, Route neu erstellen, öffnen, speichern, schliessen mit Nachfrage | Browsertest und Sichtkontrolle |
| Flugzeug-Datenbank mit Mustern, Kennungen und PDF (Handbuch, Checklisten, Wägebericht), Muster im Abgleich | Browsertest. Von Hand mit einer PDF von 123 MB und 400 Seiten, auch offline, nur in Chrome |
| Eigene Höhen an Zwischenpunkten, feste Platzhöhen, Vorschlag bei zu wenig Abstand, zu steiler Steigflug, Routen aus älteren Versionen | Browsertest |
| Routen benennen, kopieren, als Datei sichern und laden | Browsertest, auch mit beschädigter Datei |
| Checkliste je Route, beginnt nach Änderungen neu. Übersicht der Daten auf dem Gerät | Browsertest |
| Flugansicht ohne eigene Position | Browsertest und Sichtkontrolle |
| Logbuch: echt und Simulator getrennt, Rundflug, Route übernehmen, Sicherung, Zusammenführen ohne Doppelte, Suche, Sortieren, Filter, Nachtzeit, CSV | Browsertest |
| Stempeluhr mit Aufteilung der Gesamtzeit, übersteht Neustart, vergessenes Beenden | Browsertest mit zurückdatierten Zeitpunkten |
| Alle Routenpunkte mit Koordinaten und Höhe, mindestens halber Bildschirm Karte auf dem Handy | Browsertest in Handygrösse 402 x 874, Tastatur nur nachgestellt, nicht auf dem iPhone |
| Abgleich Handy und PC: ZIP oder JSON, Vorschau, Zusammenführen, Rückgängig | Browsertest mit zwei getrennten Profilen. Teilen-Menü auf dem iPhone nie ausgeführt |
| Menü in Gruppen mit Symbolen, Seiten «Luftfahrtkarte ICAO» (Kartenstand, Online-Vergleich) und «Sichtanflugkarten VAC» | Browsertest und Sichtkontrolle aller Seiten |
| Hinweis «Neue Version geladen» mit Neustart, Versionsanzeige unter «Über die App» | Browsertest, dazu einmal mit echtem Versionswechsel |
| Kartenwahl oben rechts: ICAO oder swisstopo (Landeskarte farbig, grau, Luftbild, Relief), Route auf allen Karten | Browsertest mit nachgestellten Kacheln, Sichtkontrolle mit echten |
| Stempeluhr und Eintrag auf einer Seite, Zuordnen zu Route oder Flug | Browsertest |
| Menü «Vorbereitungen» und «Datenbank» mit Logbuch und geplanten Routen, anpassen und löschen | Browsertest |
| Interne Sicherung je Tag, Fehlendes wird beim Start zurückgeholt | Browsertest |
| Daten bleiben bei Aktualisierung erhalten | Einmaliger Test in Chrome: von allen 17 früheren Versionen auf 30-19, nicht auf iPhone |
| Höhenprofil grösser, drei Stufen, verschieben, antippen | Browsertest und Sichtkontrolle |
| Höhenschilder nur auf der Seite Höhe. PDF-Karte mit dicker Linie, Abständen in Farbe, Ortschaft und Höhe je Punkt, Seite 1 ICAO, Seite 2 Landeskarte farbig (mit Internet), ab Seite 3 Höhenprofil und Angaben. Höhen nur bei «Höhe» einstellbar | Browsertest und Sichtkontrolle |
| Anzeige auf der Karte: Ortschaften, Höhen und Kurs wählbar | Browsertest |
| Platzrunde: 2 min je Flugplatz mit Start oder Landung in der Flugzeit | Browsertest |
| Lufträume: durchflogen, unterflogen, überflogen. Route im Luftraum blau mit Grün, Orange oder Schwarz | Browsertest und Sichtkontrolle |
| Art der Route: Strecke, Rundkurs, Hin und zurück | Browsertest |
| Sichtanflugkarten einlesen: PDF oder ZIP, Platz und Ausgabe automatisch erkannt, Vergleich mit der Checkliste 13/26 für 23 Plätze im Umkreis von 100 km | Browsertest mit selbst erzeugten PDF. Nicht mit einer echten VAC aus dem eVFR Manual |
- Flugplatzinfo AD INFO (amtlicher Name laut VFR Manual, Checkliste): eigener Bereich und Fach je Flugplatz. PDF oder ZIP einlesen, Stand je Blatt (1/2, 3/4) mit der Checkliste 13/26 verglichen, fehlende Blätter werden genannt. Mit 15 echten AD INFO und 15 echten VAC geprüft. Die PDF gehören skyguide und kommen nie ins Repository.
- Ein Knopf «PDF hinzufügen» (beim Flugplatz und auf beiden Seiten): erkennt VAC oder AD INFO, Flugplatz und Ausgabe selbst. Nur bei PDF, die sie nicht erkennt, fragt die App nach Flugplatz und Art. Das frühere Formular «PDF von Hand importieren» ist weg, damit importierte PDF bleiben.
- Live-Verkehr auf der Karte, Knopf unten rechts: Open Glider Network direkt, unvollständig und verzögert, nur zur Information. adsb.fi und adsb.lol sind vorbereitet, brauchen aber einen Zwischenserver (`docs/live-verkehr.md`).
| Offline-Start | Browsertest ohne Server |
| Datenwerkzeuge `build.py`, `gelaende.py`, `orte.py` | Neu erzeugt, Ergebnis identisch |

## Teilweise oder ungeprüft

- Status der Sichtanflugkarten: «Aktuell bestätigt» wird von Hand gesetzt. Kein Vergleich mit der Checkliste.
- PDF teilen auf dem iPhone ist eingebaut, aber nie ausgeführt.
- `tools/fetch.py` wurde in dieser Fassung nicht erneut ausgeführt.
- Die Karten- und Luftraumdaten der Vorversion sind unverändert übernommen.
- Handgeplante Strecken LSZK nach LSPV und LSZN (`HAND` in `app.js`): ohne aktuelle VAC geplant.
- `EXTRA` in `app.js`: Frequenzen und Hinweise für LSZK, LSPV, LSZN aus Luftfahrtkarte ICAO und Betreiberseiten, vor Gebrauch mit dem VFR Manual abgleichen.

## Offen

- Echte Werte für HB-TDA bis HB-TDD, zugelassene Treibstoffe, Masse und Schwerpunkt, Start- und Landestrecke.
- Eigene Position, GPX-Export, Wiederherstellen nach Rückgängig.
- Höhe, Piste, Frequenz und PPR vollständig und einheitlich für alle Plätze.
- Webadresse nicht bestätigt: LSTB, LSTO, LSZE. Zulassung für auswärtige Motorflugzeuge unklar: LSPO und LSPR (`"k":"u"` in `data/info.json`).
- Dicht besiedelte Gebiete, Tageslicht, NOTAM, DABS, Wetter, Aktivierung der Lufträume.
- Karte Raum Zürich 1:250'000 (skyguide): nicht frei, vom Besitzer am 30.12.2026 zurückgestellt.
- Bei neuer ICAO-Karte (ab 18.03.2027): Kacheln, `KST`, Lufträume, Platzhöhen und Hindernisse erneuern. Die App weist ab dann auf der Karte darauf hin.
- Code in Module aufteilen und lesbar machen, Planung in einen Web Worker.

## Bekannte Schwächen der Rechnung

- **Gelände:** höchster Wert je 250-m-Feld aus swissALTIRegio (10 m), dazu Gipfelhöhen aus swissNAMES3D. Vor dem Einrechnen der Gipfel lagen 217 von 12266 Punkten unter der Namensliste, 33 um mehr als 3 m, höchstens 34 m. Bäume und Gebäude fehlen.
- **Hindernisse:** nur Schweiz, nur was das BAZL erfasst. Seile sind als gerade Linien auf der Höhe des höheren Endes gerechnet.
- **Ausland:** Lufträume und Hindernisse fehlen. Solche Strecken gelten als nicht geprüft. Die Planung meidet das Ausland, verbietet es aber nicht.
- **Start und Landung:** Die ersten 2 NM und letzten 1.5 NM sind vom Abstandswert ausgenommen. Kollisionen mit dem Gelände werden ab 0.5 NM gemeldet.
- **Steigflug:** höchstens 10 % über Grund bei 70 kt und Windstille = 709 ft/min (Angabe des Piloten, kein Handbuchwert), Reiseflug 90 kt und Sinkrate 500 ft/min sind Annahmen. Unabhängig von Höhe, Wärme und Beladung. Die Prüfung meldet, wenn der Abstand mit 30 % weniger Steigleistung nicht reicht. Reicht das nicht, verlangt die App, zuerst beim Platz zu steigen. Ob dort Platzrunde und Luftraum das zulassen, prüft sie nicht. Gesunken wird möglichst spät vor dem nächsten Punkt. Reicht die Strecke zum Ziel nicht, zeigt die App, wie hoch du über dem Platz ankommst.
- **Luftraum:** FL gilt als Hundert Fuss, ohne QNH. Der Luftraum C ab FL 100 (Mittelland, Jura) und FL 130 oder 150 (Alpen, Stand 2022, Quelle DHV) fehlt in den Daten, die Prüfung weist ab 10000 ft darauf hin. Die amtlichen Daten enthalten Grenzen, aber keine Klasse und keine Zeiten. Freigabepflichtig gelten vereinfacht alle CTR, TMA, CTA und AWY.
- **Reiseflughöhe:** Die Planung achtet noch nicht auf die Halbkreisregel, die Prüfung meldet Abweichungen.
- **Missweisung:** lineare Näherung für Januar 2027.
