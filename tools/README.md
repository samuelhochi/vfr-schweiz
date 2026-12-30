# Daten neu erzeugen

Vom Projektordner aus, Python 3 mit `pip install numpy pyproj rasterio pillow shapely`. Ordner `work/` anlegen (steht in `.gitignore`) und hineinlegen:

| Datei | Quelle |
|---|---|
| `work/icao.tif` | https://data.geo.admin.ch/ch.bazl.luftfahrtkarten-icao/luftfahrtkarten-icao/luftfahrtkarten-icao_total_50_2056.tif |
| `work/*.kml` (genau eine) | aus https://data.geo.admin.ch/ch.bazl.luftfahrthindernis/luftfahrthindernis/luftfahrthindernis_4326.kmz (täglich neu) |
| `work/swissNAMES3D_PKT.csv` | aus https://data.geo.admin.ch/ch.swisstopo.swissnames3d/swissnames3d_2021/swissnames3d_2021_2056.csv.zip |
| `work/AMTOVZ_CSV_LV95.csv` | Amtliches Ortschaftenverzeichnis von swisstopo, CSV in LV95 |
| `work/land.json` | https://api3.geo.admin.ch/rest/services/api/MapServer/ch.swisstopo.swissboundaries3d-land-flaeche.fill/CH?sr=2056&geometryFormat=geojson |

1. `python tools/fetch.py` holt Lufträume und Flugplätze.
2. `python tools/build.py` schreibt Kacheln, `airspaces.json`, `airfields.json`.
3. `python tools/gelaende.py` liest swissALTIRegio direkt aus dem Netz und schreibt `grids.json`, `border.json`, `peaks.json`. Zwischenstand in `work/t250/`, für neues Gelände dort leeren.
4. `python tools/orte.py` schreibt `places.json`.

Danach Unterschiede zur alten Fassung ansehen, `VERSION` in `sw.js` erhöhen und Kartendatum in `index.html` und `app.js` anpassen. `data/info.json` und `data/rules.json` werden von Hand gepflegt.
