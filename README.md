# MeteoFragen

Trainer für die Prüfungsfragen **Wetterkunde** zum Sportseeschifferschein (SSS).
Style und Funktionen stammen aus [KVR II](https://github.com/tst1992/KVR-II).

**App:** https://tst1992.github.io/MeteoFragen/

## Inhalt

- 76 Fragen aus den Skripten 9.1 und 9.3 bis 9.9 (Luftdruck, Wind, Messgeräte,
  Wolken/Nebel/Gewitter, Fronten/Trog, Windsysteme/Seegang, Seewetterberichte,
  Aufgaben mit Wetterkarten). Aufgaben aus 9.9 werden immer mit allen Teilfragen gestellt.
- 28 Antworten sind fachlich korrigiert und mit «korrigiert gegenüber Skript» markiert.
- 19 Fragen haben eine gekürzte Musterlösung; der Knopf «Ausführlich» zeigt die ganze Antwort
  (Kurzfassungen: `KURZ` in `quelle/fragen.py`).
- Zeichenaufgaben: Karten ohne Lösung (Rot digital entfernt), Knopf «Lösung» zeigt die
  Karte bzw. Skizze mit Lösung. Sie zählen nicht zum Score.

## Bedienung

- Übungsarten: ein Thema (bei mehr als 6 Fragen 7, 15 oder alle), Querschnitt
  (⅛, ¼, ⅓, ½ oder alle, aufgerundet und anteilig nach Themengrösse), Schwächen üben.
- Musterlösung ansehen, dann selbst bewerten: gewusst, teilweise, nicht gewusst.
- Lernstand im Browser (localStorage), Statistik je Thema, Lernstand als Datei
  speichern und laden.
- PWA: installierbar und offline nutzbar. Kein Server, keine Anmeldung, keine Übertragung.

## Aufbau

| Datei | Inhalt |
| --- | --- |
| `index.html` | Stylesheet, Programm und Fragedaten in einer Datei |
| `sw.js` | Service Worker (Offlinebetrieb) |
| `manifest.webmanifest`, `icons/` | PWA |
| `bilder/` | Karten und Skizzen |
| `quelle/` | Quelldateien: Fragedaten (`fragen.py`), Vorlage und Build-Skript |

Neu bauen: `python3 quelle/build.py .`
