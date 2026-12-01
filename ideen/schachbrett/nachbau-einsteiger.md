# Schachbrett: Nachbau für Löt-Einsteiger

Stand: 01.12.2026. **Vorschlag, nichts entschieden.** Ergänzt [`aufbau.md`](aufbau.md), ersetzt es nicht.

Rahmen für diesen Vorschlag:

- wenig Löterfahrung, Elektronik-Grundlagen vorhanden
- 3D-Drucker Bambu A1 Mini (Bauraum 180 × 180 × 180 mm)
- vorhanden: Akkuschrauber mit Bohrern, Raspberry Pi 5
- Budget: 300 € für das Projekt, Werkzeug wird extra gerechnet
- Zugerkennung mit Sensoren, aber so wenig Löten wie möglich

Preise sind **Schätzungen** aus einer Amazon-Suche vom 01.12.2026 und ändern sich.
Werte mit **(P)** sind Vorschläge. Versand ist nicht eingerechnet.

## 1. Vorher klären: drei Widersprüche im Bestand

| # | Widerspruch | Folge |
|---|---|---|
| 1 | Die Figuren haben eine **Stahlscheibe** im Fuß (B04). Die Zugerkennung soll aber per **Hall-Sensor** laufen. Ein Hall-Sensor oder Reed-Kontakt reagiert auf ein Magnetfeld. Eine unmagnetisierte Stahlscheibe erzeugt keins. | So wie beschrieben erkennen die Sensoren keine Figur. Für Hall oder Reed braucht die Figur einen **Magneten** im Fuß. |
| 2 | Glas B01 ist **440 × 440 mm**, die Parkspuren liegen laut Simulation bei **±205 bis 245 mm**, also außerhalb von ±220 mm. Das 3D-Modell rechnet mit **540 × 460 mm**. | Mit 440 mm Glas stehen die geschlagenen Figuren neben dem Glas. Glas mindestens so breit wie die Parkspuren bestellen, Vorschlag 540 × 460 mm wie im 3D-Modell (P). |
| 3 | X-Achse ist **eine** 8-mm-Welle, die den Schlitten trägt (M02). | Auf einer einzelnen Rundwelle kann sich der Schlitten um die Welle drehen. Ob der Riemen das allein verhindert, ist nicht gerechnet (Annahme, Risiko). |

Widerspruch 1 zieht einen zweiten Punkt nach sich: Ein Elektromagnet hat einen Eisenkern.
Der zieht einen Magneten in der Figur **auch stromlos** an. Die Figur könnte also beim
Wegfahren des Schlittens mitgehen. Abhilfe: zum Loslassen kurz umpolen (Gegenpuls).
Dafür braucht es eine **H-Brücke** statt eines einfachen MOSFETs. Das ist der wichtigste
Test, bevor 32 Figuren gedruckt werden (Abschnitt 3, Stufe 1).

## 2. Was sich gegenüber `aufbau.md` ändert

| Bereich | `aufbau.md` | Einsteiger-Vorschlag | Warum |
|---|---|---|---|
| Steuerung | ESP32 + 2 lose TMC2209 + Verdrahtung | **3D-Drucker-Mainboard BTT SKR Mini E3 V3** mit 4 fest verbauten TMC2209, per USB am Pi 5, Firmware **Klipper** | Keine Treiber stecken, keine Lochrasterplatine. Motoren, Endschalter und Netzteil werden nur eingesteckt oder angeschraubt. |
| Magnettreiber | MOSFET + Freilaufdiode, selbst gelötet | **Fertiges H-Brücken-Modul DRV8871** | Schutzschaltungen eingebaut, kann umpolen (Gegenpuls zum Loslassen, siehe oben). |
| Führungen | 8-mm-Wellen, LM8UU, gedruckte Wellenhalter | **2020-V-Slot-Aluprofile mit POM-Rollen** (Prinzip wie beim Ender 3) | Profil ist Rahmen und Führung zugleich. Spiel wird mit Exzentermuttern eingestellt, kein Ausrichten von Wellenhaltern. Schlitten kann sich nicht verdrehen. |
| Umlenkung | F623-Lager stapeln | **Fertige GT2-Umlenkrollen** | Ein Teil statt Lagerstapel mit Scheiben. |
| Verkabelung | nicht beschrieben | **Vorgecrimpte XH-Kabel, WAGO-221-Klemmen, Schraubklemmen** | Fast alle Verbindungen ohne Lötkolben. |
| Netzteil | 12 V / 3 A | **Steckernetzteil 12 V / 5 A** mit Schraubklemmen-Adapter | Kein offenes 230-V-Netzteil verdrahten. Reserve für Motoren und Spule. |
| Gleiter | PTFE-Gleiter Ø 12 mm | **PTFE-Folienband 0,13 mm**, rund ausgeschnitten | Ø 12 mm war bei Amazon nicht zu finden. Die gängigen 22-mm-Gleiter sind 1,5 mm dick und fressen Magnetspalt. |
| Figur | Stahlscheibe | **Stahlscheibe und Neodym-Magnet testen**, dann entscheiden | Widerspruch 1. |
| Zugerkennung | 64 SMD-Hall auf 8 selbst gebauten Streifen | Stufe 4, zwei Wege (Abschnitt 5) | SMD von Hand ist für Einsteiger der schwierigste Teil des ganzen Projekts. |

Lötstellen in den Stufen 1 bis 3: **null bis etwa sechs** (falls am DRV8871-Modul die
Schraubklemmen nicht vormontiert sind). Gelötet wird erst bei der Sensorik, und auch dort
nur, wenn Weg B gewählt wird.

Bewusst **nicht** geändert: H-Bot, geschalteter Elektromagnet, Feldgröße 50 mm (P),
Figurenbreite ≤ 24 mm, Fahren auf den Linien zwischen den Feldern.

Alternative zu V-Slot-Rollen: **MGN12H-Linearschienen** auf 2020-Profil. Präziser und noch
einfacher zu montieren, aber rund 28 € pro 500-mm-Schiene, also etwa 85 € für drei Achsen.
Für 80 mm/s und Schachfelder von 50 mm reichen Rollen nach meiner Einschätzung (nicht gemessen).

## 3. Bauablauf in Stufen

Interaktive Anleitung mit Zeichnungen zu jedem Schritt und einer Ablauf-Simulation eines Zugs:
[`anleitung/index.html`](anleitung/index.html). Druckteile, Testprogramm und Raster-Vorlage für
Stufe 1 liegen in [`magnettest/`](magnettest/). Stufe 1 kostet rund 95 € Teile (Schätzung),
der Rest wird erst nach bestandenem Test gekauft.

| Stufe | Was | Ergebnis, bevor es weitergeht |
|---|---|---|
| 0 | Löten üben am Übungsbausatz (W08) | Saubere Lötstellen an Durchsteckbauteilen |
| 1 | **Magnettest auf dem Tisch:** Netzteil, DRV8871, Elektromagnet, 4-mm-Acrylplatte, je zwei Testfiguren mit Stahlscheibe und mit Neodym, optional ein Hall-Sensor | Figur folgt durch das Glas. Figur bleibt beim Loslassen stehen. Nachbarfigur in 25 mm Abstand wird nicht mitgezogen. Erst dann Figurenfuß festlegen. |
| 2 | Rahmen, Portal, Riemen, Motoren, SKR, Klipper auf dem Pi 5 | Referenzfahrt klappt, Schlitten fährt jede Feldmitte an |
| 3 | Glas, Motiv, 32 Figuren, Python-Skript schickt Züge an Klipper | Engine-Zug wird auf dem Brett ausgeführt, Mensch gibt seinen Zug vorerst per Tastatur/Handy ein |
| 4 | Sensorlage für die Zugerkennung | Brett erkennt den Zug des Menschen |

Hinweise zur Software (Annahmen, nicht getestet):

- Klipper rechnet H-Bot mit der Kinematik `corexy`, die Gleichungen sind dieselben. Drehrichtungen beim ersten Test prüfen.
- Der Elektromagnet hängt über den DRV8871 an zwei freien Signal-Pins des SKR. Welche Pins frei sind, steht im offiziellen Pinout von BIGTREETECH. Hier werden bewusst keine Pins genannt.
- Endschalter sind optional: Klipper kann über die TMC2209 auch ohne Schalter referenzieren (sensorless homing). Mit Schaltern ist es für den Anfang robuster.

**Was noch fehlt, bevor gebaut werden kann:** die Konstruktion der Druckteile
(Schlitten, Rollenplatten, Motor- und Umlenkhalter, Glashalter, Rahmensegmente, Figuren).
Alles ist so geplant, dass jedes Teil unter 180 mm bleibt und auf den A1 Mini passt.
Gezeichnet ist davon noch nichts.

## 4. Einkaufsliste Projekt

Links zeigen auf ein konkretes Angebot. Vor dem Kauf Variante, Länge und Stückzahl auf der Seite prüfen.

### Steuerung und Elektrik

| Pos | Teil | Menge | ca. € | Link | Hinweis |
|---|---|---|---|---|---|
| E01 | BTT SKR Mini E3 V3.0 (4 × TMC2209, Klipper-fähig, 12 bis 28 V) | 1 | 53 | [Amazon](https://www.amazon.de/BIGTREETECH-SKR-Mini-V3-0-Integrierte/dp/B09LH727MT) | Nur das Board, nicht das Bundle mit TFT35-Display |
| E02 | H-Brücke DRV8871 (6,5 bis 45 V, 3,6 A Spitze) | 1 | 7 | [Amazon](https://www.amazon.de/-/en/Fafeicy-DRV8871-H-Bridge-Protection-Function/dp/B08CN84DZP) | Ein Käufer berichtet von fehlenden Schraubklemmen, dann 2 Klemmen anlöten (6 Lötstellen) |
| E03 | Steckernetzteil 12 V / 5 A / 60 W | 1 | 15 | [Amazon](https://www.amazon.de/Netzadapter-Steckernetzteil-Transformator-Festplattengeh%C3%A4use-Mediaplayer-12V-5A-60W/dp/B07JMRXCXC) | Hohlstecker-Maß mit E04 abgleichen (5,5 × 2,1 oder 5,5 × 2,5) |
| E04 | Hohlbuchse auf Schraubklemme 5,5 × 2,1 mm | 1 | 3 | [Amazon](https://www.amazon.de/conecto-CC20053-DC-Hohlstecker-Buchse-zweipoliger-Terminal-Block/dp/B07D61PZ91) | Polung mit Multimeter prüfen |
| E05 | Elektromagnet P25/20, 12 V, Ø 25 × 20 mm | 1 | 10 | [Amazon](https://www.amazon.de/P25-Elektromagnet-Heben-von-Gleichstrom/dp/B0CR768H3H) | Strom und Leistung stehen nicht im Angebot, beim Test messen |
| E06 | Schrittmotor NEMA 17, 42 × 42 × 20 mm, 1 A, 16 Ncm (17HS08-1004S) | 2 | 28 | [Amazon](https://www.amazon.de/STEPPERONLINE-Schrittmotor-Bipolar-42x42x20mm-4-Dr%C3%A4hte/dp/B06XVM38YW) | Flach. Ob das Kabel direkt ans SKR passt, vor Kauf prüfen |
| E07 | Endschalter mit 1 m Kabel, 3-Pin XH2.54, 6 Stück | 1 Pack | 9 | [Amazon](https://www.amazon.de/DAOKAI-Endanschlag-Modul-Mikro-Endschalter-Anschlusskabel-Drucker-Tastschalter/dp/B0F6Y2JC7G) | 2 werden gebraucht, Rest Reserve |
| E08 | Schleppkette 10 × 10 mm, 1 m | 1 | 9 | [Amazon](https://www.amazon.de/Schleppkette-Energiekette-kabelkette-Werkzeugmaschinen-Elektronischen/dp/B099PCDPGC) | **Liegend** verlegen, stehend passt sie nicht unter das Glas |
| E09 | Silikonlitze 22 AWG, 6 Farben | 1 | 12 | [Amazon](https://www.amazon.de/Silikon-Anschlusskabel-Durchmesser-Silikonisolierung-Anschlusskabel-Set-Plusivo/dp/B07T4SYVYG) | Für Spule und Verlängerungen |
| E10 | XH2.54-Steckerset mit vorgecrimpten Kabeln | 1 | 12 (P) | [Amazon](https://www.amazon.de/XH-Steckverbinder-Kit-kompatibel-vorgecrimpte-Silikonkabel/dp/B0CM315RFP) | Ersetzt Crimpen |
| E11 | WAGO 221 Starter-Set, 20 Klemmen | 1 | 12 (P) | [Amazon](https://www.amazon.de/Starter-Set-Verbindungsklemmen-Hebel-Klemmverbinder-ultimative-Verbindungsl%C3%B6sung/dp/B0F22TG2G2) | Verbindungen ohne Löten |
| | USB-Kabel SKR zu Pi 5 | 1 | 0 | vermutlich vorhanden | Buchsentyp am Board prüfen |
| | **Zwischensumme** | | **ca. 170** | | |

### Mechanik

| Pos | Teil | Menge | ca. € | Link | Hinweis |
|---|---|---|---|---|---|
| M01 | 2020-V-Slot-Profil, 4er-Set, Länge wählbar | 1 Set à 500 mm | 25 (P) | [Amazon](https://www.amazon.de/V-SLOT-Aluminiumprofil-200-1000mm-Lasergravurmaschine-Linearschiene/dp/B09GK6VRQZ) | Rahmen. Alle Längen 500 mm (P), dann muss nichts gesägt werden |
| M02 | 2020-V-Slot-Profil 500 mm, einzeln | 1 | 9 (P) | [Amazon](https://www.amazon.de/Sonsan-Aluminiumprofile-V-Slot-Aluminiumprofil-Extrusionsrahmen-CNC-Modelle/dp/B07H3TCDB5) | X-Brücke, trägt den Schlitten |
| M03 | POM-V-Slot-Rollen mit Exzentermutter, 13 Stück, für 2020 | 1 | 15 (P) | [Amazon](https://www.amazon.de/Norhogo-3D-Druckerzubeh%C3%B6r-Riemenscheibe-exzentrischer-Aluminiums%C3%A4ule/dp/B0BYZD145D) | 3 Schlitten × 4 Rollen + 1 Reserve |
| M04 | Winkel 20 Stück mit Schrauben und Nutensteinen | 1 | 15 (P) | [Amazon](https://www.amazon.de/Befestigungswinkel-Schrauben-Nutensteine-Aluprofil-Abdeckkappen/dp/B0B1QGR831) | Rahmenecken |
| M05 | Nutensteine M3/M4/M5, 160 Stück | 1 | 12 (P) | [Amazon](https://www.amazon.de/T-Nutenstein-St%C3%BCck-T-Nutensteine-Befestigungsmaterial-Aluminiumprofile/dp/B083V4K8ZM) | Für Druckteile am Profil |
| M06 | Zylinderschrauben-Sortiment M2,5 bis M8, 135 Stück | 1 | 15 (P) | [Amazon](https://www.amazon.de/Zylinderschrauben-Innensechskant-Edelstahl-Schrauben-Aufbewahrungskoffer/dp/B07N1DFBXJ) | M5 nur bis 20 mm enthalten. Für die Rollen eventuell M5 × 30 nachkaufen, hängt an der Konstruktion |
| M07 | Einschmelzmuttern M3, 100 Stück | 1 | 8 (P) | [Amazon](https://www.amazon.de/Einschmelzgewinde-Einsatzmuttern-Weibliche-Eins%C3%A4tze-einbetten/dp/B0CSS4GD4Z) | Gewinde in Druckteilen |
| M08 | GT2-Riemen 6 mm, 5 m | 1 | 8 (P) | [Amazon](https://www.amazon.de/OZUAR-Zahnriemen-3D-Drucker-Breite-Abstand/dp/B07D4GCYXW) | Gebraucht rund 2,5 m |
| M09 | GT2-Riemenrad 20 Z, Bohrung 5 mm, 5 Stück | 1 | 25 | [Amazon](https://www.amazon.de/Zahnriemenscheibe-Bohrung-Zahnriemen-Schraubenschl%C3%BCssel-enthalten/dp/B0791DGG2C) | 2 werden gebraucht. Teuer für den Zweck, günstigeres 2er-Angebot lohnt die Suche |
| M10 | GT2-Umlenkrolle, Bohrung 5 mm, 10 Stück | 1 | 12 (P) | [Amazon](https://www.amazon.de/Ruimou-2GT-Aluminium-Zahnriemen-Spannrolle-verwendet-3D-Drucker-Zahnriemen/dp/B09Y8GQGZF) | 6 werden gebraucht (P) |
| | **Zwischensumme** | | **ca. 145** | | |

### Brett und Figuren

| Pos | Teil | Menge | ca. € | Wo | Hinweis |
|---|---|---|---|---|---|
| B01 | Floatglas 4 mm, 540 × 460 mm (P), Kanten geschliffen | 1 | 30 bis 50 | Glaserei in Karlsruhe, Zuschnitt | Acrylglas ist billiger, biegt sich bei 4 mm und dieser Spannweite aber deutlich mehr durch |
| B02 | Schachbrettmotiv, Druck auf Papier oder Folie | 1 | 5 bis 15 | Copyshop | Liegt unter dem Glas, Oberseite bleibt blankes Glas |
| B03 | PTFE-Folienband 0,13 mm × 25 mm, 10 m | 1 | 11 (P) | [Amazon](https://www.amazon.de/ALANIZ-Teflonband-PTFE-Klebeband-Vakuumiermaschinen-Elektroindustrie/dp/B0F8NSP45V) | Kreise für die Figurenfüße ausschneiden |
| B04 | Unterlegscheiben DIN 125, **Stahl verzinkt**, 6,4 × 12,5 mm, 100 Stück | 1 | 5 (P) | [Amazon](https://www.amazon.de/Toolcraft-100ER-BEILAGSCHEIBE-DIN-125/dp/B003A6FR2C) | Für Test und Stahl-Variante. **Keine Edelstahlscheiben**, A2 ist kaum magnetisch |
| B05 | Neodym-Scheibenmagnete 10 × 3 mm, 50 Stück | 1 | 11 | [Amazon](https://www.amazon.de/-/en/FINDMAG-50-Neodymium-Magnetic-Whiteboard/dp/B087X2Z32M) | Für Test und Magnet-Variante. Alle Figuren gleich gepolt einsetzen |
| B06 | Filament für 32 Figuren und Druckteile | 1 Rolle | 20 (P) | eventuell vorhanden | |
| | **Zwischensumme** | | **ca. 100** | | |

### Summe Projekt

| | ca. € |
|---|---|
| Steuerung und Elektrik | 170 |
| Mechanik | 145 |
| Brett und Figuren | 100 |
| **Stufen 1 bis 3** | **ca. 415** |
| Sensorik Stufe 4 (Abschnitt 5) | plus 40 bis 90 |

**Das liegt über den 300 €.** Zum Vergleich: Die 248 € aus `aufbau.md` enthalten keine
Schrauben, Nutensteine, Winkel, Kabel, Stecker, Netzteiladapter und keinen Motivdruck.
Mit diesen Kleinteilen läge auch der ursprüngliche Plan geschätzt bei rund 320 €.
Die Mehrkosten des Einsteiger-Vorschlags stecken vor allem in Mainboard (+33 €) und Profilen.

Wo man sparen kann:

| Hebel | Ersparnis ca. € | Preis dafür |
|---|---|---|
| Filament ist vorhanden | 20 | keiner |
| Endschalter weglassen, sensorless homing | 9 | etwas mehr Einstellarbeit in Klipper |
| Kleinteile (Profile, Rollen, Riemenräder, Nutensteine) bei einem China-Versender statt Amazon | 30 bis 50 (Schätzung) | Lieferzeit mehrere Wochen |
| Schleppkette weglassen, nur flexible Silikonlitze | 9 | Kabel muss sauber geführt werden, sonst scheuert es |
| ESP32-Weg aus `aufbau.md` statt SKR | 30 | Treiber stecken, mehr Verdrahtung, aber kaum Löten, wenn ein fertiges Trägerboard genommen wird |

## 5. Zugerkennung lötarm: zwei Wege

Beide Wege setzen voraus, dass die Figuren einen Magneten im Fuß haben (Widerspruch 1).
Die Sensoren müssen in die rund 1 mm dicke Lage zwischen Glas und Elektromagnet.
Fertige Sensormodule mit Stiftleisten und LED sind dafür zu dick.

| | Weg A: bestückte Platine bestellen | Weg B: Durchsteck-Hall + fertige Module |
|---|---|---|
| Wie | 8 dünne Sensorstreifen mit SMD-Hall und Schieberegistern, vom Platinenhersteller bestückt geliefert | 64 Hall-Schalter A3144 (Durchsteckbauteil, liegend eingebaut) in einer gedruckten Rasterplatte, verdrahtet auf 4 Port-Expander-Module MCP23017 am Pi 5 |
| Löten | keine oder nur Stecker | rund 190 Lötstellen, alle Durchsteck, gut machbar nach Stufe 0 |
| Dicke | ca. 1 mm wie geplant | A3144 liegend ca. 1,5 mm plus Draht, Magnetspalt wächst um geschätzt 1 bis 2 mm |
| Kosten | 40 bis 80 € (Schätzung), nicht bei Amazon | ca. 85 € |
| Haken | **Der Platinenentwurf fehlt noch** (KiCad). Ohne ihn kann nichts bestellt werden | Viel Fleißarbeit, 64 Leitungen |

Teile für Weg B:

| Pos | Teil | Menge | ca. € | Link | Hinweis |
|---|---|---|---|---|---|
| S01 | Hall-Schalter A3144, 20 Stück | 4 Packs | 32 (P) | [Amazon](https://www.amazon.de/EPLZON-Linearer-Hall-Effekt-Sensor-3-poliger-Magnetdetektor/dp/B0B56QVHKN) | Angebot nennt ihn "linear", der A3144 ist aber ein Schalter. Angebotsangaben widersprechen sich, Datenblatt prüfen |
| S02 | MCP23017-Modul mit DIP-Schalter für die Adresse, 3,3 V und 5 V | 4 | 51 | [Amazon](https://www.amazon.de/-/en/SEENGREAT-MCP23017-Expansion-Interface-Raspberry-IO-E017/dp/B0BTP8JY8G) | DIP-Schalter statt Lötbrücken für die Adresse. Günstigere Module brauchen meist Lötbrücken |

Der A3144 schaltet nur bei einem Pol (unipolar). Die Magnete in den Figuren müssen alle mit
demselben Pol nach unten zeigen. Das passt zur festen Polung für den Elektromagneten.

**Offen, nicht von mir zu entscheiden:** Weg A oder B, Stahl oder Magnet im Fuß, und ob die
Kamera-Variante aus `aufbau.md` doch die einfachere Lösung ist.

## 6. Werkzeug

### Pflicht

| Pos | Werkzeug | ca. € | Link | Wozu |
|---|---|---|---|---|
| W01 | Lötkolben Pinecil V2 (USB-C PD, 200 bis 450 °C) | 90 | [Amazon](https://www.amazon.de/Pinecil-L%C3%B6tkolben-USB-C-12-24V-DC5525/dp/B09B3XGWJG) | Löten und Einschmelzmuttern setzen. Braucht ein USB-C-PD-Ladegerät mit mindestens 65 W (Laptop-Netzteil). Bei Amazon deutlich teurer als beim Hersteller |
| W02 | Einschmelzspitzen M2 bis M8, für TS100/Pinecil | 10 | [Amazon](https://www.amazon.de/Einschmelzgewinde-Verschiedene-Gewindeeinsatz-Austauschbar-Universalspitzen/dp/B0GKV2BHM2) | Einschmelzmuttern gerade setzen |
| W03 | Lötzinn bleifrei Sn99,3Cu0,7, 0,6 mm, 100 g | 10 (P) | [Amazon](https://www.amazon.de/TOWOT-Bleifreier-Kolophoniumkern-Elektronik-Silberdraht/dp/B09H2KFZ71) | |
| W04 | Flussmittelstift No-Clean EO-FA-110 | 7 | [Amazon](https://www.amazon.de/Flussmittelstift-Elektronik-Flussmittel-Fine-Pitch-SMD-L%C3%B6tungen-hervorragend/dp/B01MSXQBMZ) | Macht bleifreies Löten für Einsteiger deutlich leichter |
| W05 | Entlötlitze Stannol | 5 (P) | [Amazon](https://www.amazon.de/Stannol-Solder-Breite-getr%C3%A4nkt-Flussmittel/dp/B00881PJZE) | Fehler korrigieren |
| W06 | Dritte Hand mit Lupe, Metallfuß, 4 Arme | 23 | [Amazon](https://www.amazon.de/YIDOUJIN-L%C3%B6tstation-L%C3%B6t-Leiterplattenhalter-Grundplatte-Werkstatt/dp/B0CM9C9S4F) | Hält Platine und Kabel |
| W07 | Multimeter UNI-T UT139C | 55 | [Amazon](https://www.amazon.de/UNI-T-Digitalmultimeter-DC-Spannungsstromtester-Widerstandskapazit%C3%A4t-Temperaturmessung/dp/B08FCD7R9P) | Polung, Durchgang, Spulenstrom |
| W08 | Abisolierzange automatisch Jokari Secura 2K | 20 (P) | [Amazon](https://www.amazon.de/Jokari-automatische-Abisolierzange-Secura-2K/dp/B003U3RUP2) | 0,2 bis 6 mm², passt für 22 AWG |
| W09 | Seitenschneider Knipex 78 03 125 | 23 | [Amazon](https://www.amazon.de/-/en/KNIPEX-Electronic-125-78-03/dp/B0018NJO2I) | Beinchen und Litze kürzen |
| W10 | Schrumpfschlauch-Sortiment 2:1 | 7 | [Amazon](https://www.amazon.de/Schrumpfschlauch-Sortiment-Rusee-Schrumpfschl%C3%A4uche-Verh%C3%A4ltnis/dp/B077F3Q5LV) | Mit Feuerzeug oder Lötkolbenschaft schrumpfen |
| W11 | Digitaler Messschieber 150 mm | 15 | [Amazon](https://www.amazon.de/Preciva-Digitaler-Messschieber-150mm-Hintergrundbeleuchtung/dp/B0F84DMW8P) | Druckteile, Magnetspalt, Riemenspannung |
| W12 | Sechskant-Kugelkopf-Schlüssel Wiha, 7-teilig | 20 (P) | [Amazon](https://www.amazon.de/Sechskant-Kugelkopf-Stiftschlsselsatz-Halter-SB-369-HALTER/dp/B001JGBS3M) | M3, M4, M5 Innensechskant |
| W13 | Feinschraubendreher Wera 2035/6 B | 25 (P) | [Amazon](https://www.amazon.de/Wera-Elektroniker-Schraubendrehersatz-2035-6-teilig-05118152001/dp/B0001P18PK) | Schraubklemmen am SKR und DRV8871 |
| | **Summe Pflicht** | **ca. 310** | | |

### Optional

| Pos | Werkzeug | ca. € | Link | Wozu |
|---|---|---|---|---|
| W14 | Löt-Übungsbausatz Elektronischer Würfel | 12 | [Amazon](https://www.amazon.de/-/en/dp/B0855NYB25) | Stufe 0, vor dem ersten echten Teil |
| W15 | Lötrauchabsaugung mit Aktivkohlefilter | 28 | [Amazon](https://amazon.de/SUDEG-L%C3%B6trauchabsaugung-L%C3%B6tdampfabsauger-Rauchabsauger-Aktivkohle-schwamm/dp/B0DG1X82C3) | Bei Weg B mit 190 Lötstellen sinnvoll, sonst reicht ein offenes Fenster |
| W16 | Crimpzange IWISS SN-2549 (XH, Dupont, JST) | 26 | [Amazon](https://www.amazon.de/-/en/Crimping-Terminal-Crimper-Ratcheting-Connector/dp/B01N1RFZZ4) | Nur nötig, wenn die vorgecrimpten Kabel (E10) nicht reichen |

Akkuschrauber und Bohrer sind vorhanden. Gebohrt wird bei diesem Aufbau kaum, weil die
Profile mit Nutensteinen verschraubt werden. Zum Rechtwinkligstellen des Rahmens reicht ein
großes Geodreieck.

Lötkolben im Vergleich:

| | Pinecil V2 (W01) | Weller WE 1010 |
|---|---|---|
| Preis Amazon | ca. 90 € | Education Kit ca. 225 €, Basisversion nicht ausgewertet |
| Einschmelzspitzen | günstig erhältlich (W02) | nur über Weller-Spitzen oder mit der normalen Spitze |
| Netzteil | USB-C-PD-Ladegerät nötig | Netzgerät im Lieferumfang |
| Für dieses Projekt | reicht völlig | robuster für Dauernutzung |

## 7. Was ich nicht weiß

- Ob der Neodym-Magnet in der Figur sich per Gegenpuls zuverlässig vom Eisenkern lösen lässt. Nicht auswertbar ohne Test (Stufe 1).
- Ob 16 Ncm Haltemoment der flachen Motoren für den H-Bot mit Rollen reichen. Bei 80 mm/s und leichtem Schlitten wahrscheinlich (Schätzung, nicht gerechnet).
- Ob die Motorkabel der STEPPERONLINE-Motoren direkt ans SKR passen.
- Leistungsaufnahme des Elektromagneten E05, steht nicht im Angebot.
- Wie stark die Rollen-Variante beim Fahren klappert oder brummt. Ein lautes Brett wäre laut `aufbau.md` ein K.o.-Kriterium.
