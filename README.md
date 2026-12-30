# VFR-Routenplaner Schweiz

Web-App für iPhone und Windows: VFR-Routen auf der Luftfahrtkarte ICAO 1:500'000 planen, mit Flughöhe in Fuss, Geländeschnitt, Regelprüfung, Flugplätzen, Flugzeugen, Checkliste, Logbuch und PDF-Bericht.

Online: https://samuelhochi.github.io/vfr-schweiz/

**Planungshilfe. Kein Ersatz für die amtliche Flugvorbereitung.** Stand und bekannte Schwächen: [docs/stand.md](docs/stand.md). Quellen und Rechte: [docs/quellen.md](docs/quellen.md).

## Installieren
- iPhone: Adresse in Safari öffnen, Teilen, «Zum Home-Bildschirm».
- Windows: Adresse in Edge oder Chrome öffnen, Installationssymbol in der Adresszeile.

Routen, Logbuch, Flugzeugwerte und PDFs bleiben auf dem Gerät. Zwischen Handy und PC wandern sie als ZIP-Datei («Mehr», «Handy und PC abgleichen»), ohne die PDFs.

## Entwickeln
`python -m http.server 8000` im Projektordner, dann `http://localhost:8000` öffnen. Aufbau und Tests: [CLAUDE.md](CLAUDE.md).

## Veröffentlichen
Bei jedem Push auf `main` prüft und veröffentlicht GitHub Actions die App. Einmalig nötig: unter «Settings, Pages» als Quelle «GitHub Actions» wählen.

## Quellen
Karte, Lufträume, Flugplätze, Hindernisse: BAZL, swisstopo. Gelände, Ortschaften, Gipfel, Grenze: swisstopo. Bausteine: Leaflet, jsPDF, PDF.js (Lizenzen in `vendor/`).
