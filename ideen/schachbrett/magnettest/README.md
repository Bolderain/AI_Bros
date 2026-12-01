# Magnettest (Stufe 1)

Stand: 01.12.2026. Gehört zu [`../nachbau-einsteiger.md`](../nachbau-einsteiger.md).

Der Test klärt für rund 95 € Teile (Schätzung), ob das Prinzip trägt, **bevor** Portal, Steuerung
und 32 Figuren gekauft werden. Fast alle Testteile werden später im Brett weiterverwendet.

Die Schritte mit Zeichnungen, Einkaufsliste und Auswertung stehen in der interaktiven
Anleitung: [`../anleitung/index.html`](../anleitung/index.html), Ansicht "Schritt für Schritt bauen".

## Was geklärt wird

| Frage | Warum sie den Einkauf entscheidet |
|---|---|
| Zieht der Elektromagnet eine Figur durch 4 mm Platte und 2,5 mm Luft? | Sonst braucht es einen anderen Magneten oder einen kleineren Spalt |
| Bleibt eine Nachbarfigur in 25 mm Abstand stehen? | Die Linienregel funktioniert nur, wenn nichts mitgerissen wird |
| Lässt sich eine Figur mit Magnet im Fuß per Gegenpuls lösen? | Nur dann sind Hall-Sensoren für die Zugerkennung möglich (Widerspruch 1 in `nachbau-einsteiger.md`) |
| Erkennt ein Hall-Sensor die Figur durch die Platte? | Entscheidet, ob die Sensorik-Wege A und B überhaupt in Frage kommen |

## Dateien

| Datei | Inhalt |
|---|---|
| `stl/*.stl` | Druckteile für den A1 Mini. `_4x` im Namen heißt: viermal drucken |
| `build_stl.py` | Erzeugt die STL-Dateien. Maße oben im Skript, nach dem Nachmessen der Kaufteile anpassen. Braucht `pip install manifold3d numpy` |
| `magnettest.py` | Testprogramm für den Raspberry Pi 5: Magnet an, aus, Gegenpuls, Hall-Sensor lesen |
| `vorlage_raster_a4.svg` | Druckvorlage 50-mm-Raster mit Fahrlinie und Nachbarplätzen, mit 100 % drucken |

## Maße im Testaufbau (Vorschläge, nicht gemessen)

| Größe | Wert |
|---|---|
| Polfläche über Tisch | 23,0 mm (Schlittenboden 3 + Magnet 20) |
| Höhe der Glasstützen | 25,5 mm |
| Polfläche bis Plattenunterseite | 2,5 mm (Sensorlage 1,0 + Luft 1,5, wie `aufbau.md`) |
| Polfläche bis Stahl im Fuß | ≈ 6,6 mm, mit Distanzen 0,6 + 1,0 mm ≈ 8,2 mm |
| Gegenpuls | Startwert 50 ms (P) |

## Ergebnis

Die Auswertung in der Anleitung erzeugt eine Markdown-Tabelle. Sie gehört hierher, unter diese Zeile.
