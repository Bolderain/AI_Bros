"""Erzeugt die Druckteile für den Magnettest (Stufe 1) als STL.

Aufruf:  pip install manifold3d numpy  &&  python build_stl.py
Ausgabe: stl/*.stl, druckbar auf dem Bambu A1 Mini (alles unter 180 mm).

Alle Maße in mm. Werte mit (P) sind Vorschläge, nichts ist gemessen.
Maße der Kaufteile stammen aus den Amazon-Angeboten in nachbau-einsteiger.md
und müssen nach Lieferung mit dem Messschieber geprüft werden.
"""
import os
import struct

import numpy as np
from manifold3d import Manifold

SEG = 96          # Kreisauflösung
SPIEL = 0.4       # Luft für Passungen (P), bei zu strammem Sitz erhöhen

# Kaufteile laut Angebot (vor dem Druck nachmessen!)
MAG_D, MAG_H = 25.0, 20.0        # Elektromagnet P25/20
SCHEIBE_D, SCHEIBE_S = 12.5, 1.6  # Unterlegscheibe DIN 125 M6, Stahl verzinkt
NEO_D, NEO_H = 10.0, 3.0          # Neodym-Scheibe 10 x 3

# Aufbau
BODEN = 3.0              # Boden des Schlittens
UEBERSTAND = 3.0         # so weit ragt die Polfläche über den Turm
LUFT_UNTER_GLAS = 2.5    # Polfläche bis Glasunterseite: Sensorlage 1,0 + Luft 1,5 (P)
POL_OBEN = BODEN + MAG_H                 # Höhe der Polfläche über Tisch
STUETZE_H = POL_OBEN + LUFT_UNTER_GLAS   # Höhe der Glasstützen

FIG_D = 24.0             # Figurenbreite = Obergrenze aus der Linienregel


def zyl(h, d, d2=None, z=0.0):
    r2 = (d2 if d2 is not None else d) / 2
    return Manifold.cylinder(h, d / 2, r2, SEG).translate((0, 0, z))


def quader(x, y, z, pos=(0, 0, 0)):
    return Manifold.cube((x, y, z)).translate(pos)


def schlitten():
    """Hält den Elektromagneten, wird von Hand unter der Platte geschoben."""
    pd = MAG_D + SPIEL
    turm_h = BODEN + MAG_H - UEBERSTAND
    teil = quader(60, 60, BODEN, (-30, -30, 0)) + zyl(turm_h, pd + 6)
    teil -= zyl(turm_h, pd, z=BODEN)                     # Tasche für den Magneten
    teil -= zyl(BODEN + 1, 8, z=-0.5)                    # Kabeldurchführung
    teil -= quader(31, 6, BODEN + 0.01, (0, -3, -0.005))  # Kabelkanal zur Seite
    return teil


def stuetze():
    return quader(20, 20, STUETZE_H)


def distanz(t):
    return quader(20, 20, t)


def fuehrung():
    """Leiste, an der der Schlitten geradeaus entlanggeschoben wird."""
    return quader(170, 12, 10)


def figur(tasche_d, tasche_h, hoehe):
    """Testfigur mit 24 mm Fuß und Tasche unten für Scheibe oder Magnet."""
    teil = zyl(4, FIG_D)                                   # Fuß
    teil += zyl(hoehe - 10, 20, 11, z=4)                   # Körper, verjüngt
    teil += zyl(6, 15, z=hoehe - 6)                        # Kopf
    teil -= zyl(tasche_h + 0.01, tasche_d + SPIEL, z=-0.01)
    return teil


def speichere(m, name):
    mesh = m.to_mesh()
    v = np.asarray(mesh.vert_properties)[:, :3]
    t = np.asarray(mesh.tri_verts)
    os.makedirs("stl", exist_ok=True)
    with open(os.path.join("stl", name), "wb") as f:
        f.write(b"Schachbrett Magnettest".ljust(80, b" "))
        f.write(struct.pack("<I", len(t)))
        for a, b, c in t:
            p0, p1, p2 = v[a], v[b], v[c]
            n = np.cross(p1 - p0, p2 - p0)
            ln = np.linalg.norm(n)
            n = n / ln if ln else n
            f.write(struct.pack("<12fH", *n, *p0, *p1, *p2, 0))
    lo, hi = m.bounding_box()[:3], m.bounding_box()[3:]
    groesse = " x ".join(f"{hi[i] - lo[i]:.1f}" for i in range(3))
    print(f"{name:28s} {groesse} mm, {len(t)} Dreiecke")


if __name__ == "__main__":
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    speichere(schlitten(), "schlitten_magnet.stl")
    speichere(stuetze(), "glasstuetze_4x.stl")
    for t in (0.6, 1.0, 2.0):
        speichere(distanz(t), f"distanz_{str(t).replace('.', '_')}mm_4x.stl")
    speichere(fuehrung(), "fuehrungsleiste.stl")
    speichere(figur(SCHEIBE_D, SCHEIBE_S, 30), "testfigur_stahl_2x.stl")
    speichere(figur(NEO_D, NEO_H, 36), "testfigur_magnet_2x.stl")
    print(f"Polfläche {POL_OBEN} mm über Tisch, Stützen {STUETZE_H} mm hoch")
