# An- und Abflugkarten (VAC) als PDF je Flugplatz

Nachtrag 30.12.2026: der Besitzer ist mit dem eigenen Import der PDFs einverstanden. Der Import ist im Prototyp gebaut (Test nur mit einer Beispiel-PDF).

Stand der Recherche: 30.12.2026. Annahme: Mit "WAC-Karten" sind die Sichtanflugkarten (VAC, Visual Approach Chart) gemeint.
Keine Rechtsberatung. Die Webseiten und PDFs wurden als ausgelesener Text geprüft, nicht als Kartenbild.

## Empfehlung

1. der Besitzer kauft den Zugang zum eVFR Manual selbst (CHF 53.30 für 12 Monate) und lädt die PDFs dort herunter.
2. Die App hat pro Flugplatz ein Fach "Karten". Er importiert seine PDFs dort, und sie bleiben nur lokal auf dem Gerät.
3. Keine Karten-PDFs ins GitHub-Repository, in den App-Build oder auf einen öffentlichen Server.
4. Die App zeigt zu jeder Karte die Ausgabe und warnt, wenn sie nicht als aktuell bestätigt ist.
5. Karten fest in der App mitzuliefern geht erst mit schriftlicher Zustimmung von skyguide.

## Offizielle Quelle und Preis

| Produkt | Preis inkl. MwSt. | Quelle |
|---|---|---|
| eVFR Manual online, inkl. ICAO-Karte und Area Charts Zürich/Genf | CHF 53.30 / 12 Monate | https://www.skybriefing.com/prices/evfr-manual |
| Gedrucktes VFR Manual, Erstanschaffung mit 1 Jahr Nachlieferung | CHF 300.00 plus Versand | https://www.aimshop-skyguide.ch/deutsch/vfr-manual/ |
| Allgemeiner Teil "eVFR Manual (GEN)", ohne Flugplatzkarten | gratis | https://www.skybriefing.com/evfr-manual-gen |

Laut FAQ lässt sich das VFR Manual auch als Gesamt-Download laden: https://www.skybriefing.com/faq
Nicht geprüft (nur mit Kauf sichtbar): Dateiaufbau des Gesamt-Downloads, also ein PDF je Karte oder ein grosses PDF.

## Aktueller Stand der drei Flugplätze

Soll-Stand aus der Checkliste im gratis GEN-Teil, Ausgabe 13/26 vom 24.12.2026. Nächste dort angekündigte Ausgabe: 21.01.2027.
Der Stempel "11/26 OCT 29" ist als Nachtrag 11/2026, gültig ab 29. Oktober, gelesen. Das Dokument erklärt ihn nicht, die Lesart ist abgeleitet.

| Flugplatz | Blatt | Aktuell laut Checkliste | Kopie auf der Flugplatz-Website | Ergebnis |
|---|---|---|---|---|
| LSZK Speck-Fehraltorf | VAC | VAC 31, 11/26 OCT 29 | VAC 29, 04/26 APR 16 | **veraltet** |
| LSZK | AD INFO 1/2 | 03/26 MAR 19 | 03/26 MAR 19 | stimmt überein |
| LSZK | AD INFO 3/4 | 05/25 MAY 15 | 05/25 MAY 15 | stimmt überein |
| LSPV Wangen-Lachen | VAC | VAC 21, 08/26 AUG 06 | VAC 13, 01/21 JAN 28 | **veraltet** |
| LSPV | AD INFO 1/2 | 03/26 MAR 19 | 03/21 MAR 25 | **veraltet** |
| LSPV | AD INFO 3/4 | 03/25 MAR 20 | nicht im PDF | fehlt |
| LSZN Hausen am Albis | VAC | VAC 20, 11/26 OCT 29 | "VAC 2025", Stempel nicht lesbar | vermutlich veraltet, unbestätigt |
| LSZN | AD INFO 1/2 | 10/26 OCT 01 | 01/24 JAN 25 | **veraltet** |
| LSZN | AD INFO 3/4 | 10/26 OCT 01 | nicht im PDF | fehlt |

Nicht mit diesen alten Kopien fliegen. Was sich inhaltlich geändert hat, wurde nicht geprüft.

Seiten der Flugplätze für Piloten (Betrieb, PPR, eigene Grafiken):
- LSZK: https://www.fgzo.ch/informationen-fuer-piloten.php
  - Platzrunden der FGZO, Version 1.2, März 2025, (c) FGZO: https://www.fgzo.ch/pdf/LSZK_Platzrunden_03_2025.pdf
- LSPV: https://www.flugplatzwangen.ch/flugplatz/aerodrome-info/
- LSZN: https://pilots.fgho.ch/de/fuer-piloten
  - Hausen verlangt eine schriftliche Bewilligung, mindestens drei Tage vorher: https://pilots.fgho.ch/de/fuer-piloten/ppr

## Was rechtlich erlaubt ist

- skyguide-Verkaufsbedingungen (V1.1, 2021), Ziffer 7: Alle Schutzrechte bleiben bei skyguide. Ohne ausdrückliche Vereinbarung gibt es keine Nutzungs-, Vermarktungs- oder Lizenzrechte.
  https://api.skyguide.ch/wp-content/uploads/2023/02/2021-09-17-General-TCs-for-sale-V.1.1-e-new-logo.pdf
- skybriefing-Disclaimer: Einzelne Seiten speichern oder drucken nur mit vollständiger Quellenangabe. Vervielfältigen, Verändern, Verlinken oder andere Nutzung der Website nur mit schriftlicher Zustimmung.
  https://www.skybriefing.com/skybriefing/disclaimer
- Der Kartenhintergrund nennt zusätzlich swisstopo als Rechteinhaberin.
- Folgerung: In einer öffentlich erreichbaren App nicht ohne Zustimmung veröffentlichen. Der lokale Import für den eigenen Gebrauch ist die vorsichtigste Variante, aber skyguide hat das nicht bestätigt.
- Offen: Die speziellen skybriefing-AGB (https://www.skybriefing.com/agb) liessen sich nicht auslesen. Vor dem Kauf im Browser lesen.
- Auch ein Link auf skybriefing fällt dem Wortlaut nach unter die Zustimmungspflicht. In der Anfrage an skyguide mitklären.

## Anforderungen für die App

- Pro Flugplatz (ICAO-Code) mehrere PDFs, Typ: VAC, AD INFO, Platzrunde, Sonstiges.
- Import über den Dateidialog. Auf iPhone und Windows je einmal, weil lokale Daten nicht automatisch abgeglichen werden.
- Speicherung in IndexedDB, Anzeige offline. Der Browser kann lokale Daten löschen: `navigator.storage.persist()` anfragen und vor dem Flug prüfen, ob die Karte vorhanden ist.
- Pflichtfelder: Blattnummer, Nachtrag/Jahr, Gültig-ab-Datum, Quelle, zuletzt geprüft am.
- Status:
  - "Aktuell bestätigt": Blatt und Stempel stimmen mit der von der Besitzer zuletzt geprüften Checkliste überein, und deren nächste Ausgabe ist noch nicht gültig.
  - "Veraltet": Stempel weicht ab.
  - "Nicht geprüft": alles andere, auch sobald eine neue Ausgabe gültig ist. Das ist der Standard.
- Checkliste in Version 1 von Hand abgleichen. Kein automatisches Abrufen von skybriefing ohne Zustimmung.
- Karte unverändert anzeigen, Quelle "skyguide, VFR Manual" und Ausgabe immer sichtbar.
- Hinweis: Karte ersetzt weder NOTAM, DABS noch PPR.
- `*.pdf` in `.gitignore`, damit keine Karte versehentlich veröffentlicht wird.

## Anfrage an skyguide (Entwurf, nicht gesendet)

> Guten Tag
>
> Ich bin Hobbypilot und entwickle eine Web-App für meine eigene VFR-Flugvorbereitung. Ich möchte darin die Sichtanflugkarten und AD-INFO-Seiten aus dem VFR Manual je Flugplatz anzeigen.
>
> 1. Darf ich die PDFs aus meinem bezahlten eVFR-Zugang für den eigenen Gebrauch lokal in der App speichern?
> 2. Darf die App auf skybriefing verlinken und die Checkliste im GEN-Teil automatisch abfragen?
> 3. Unter welchen Bedingungen und zu welchem Preis dürfte die App die Karten auch anderen Nutzern anzeigen?
>
> Freundliche Grüsse

Kontakt: https://www.skybriefing.com/contact
