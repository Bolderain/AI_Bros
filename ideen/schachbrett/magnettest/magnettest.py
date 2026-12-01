#!/usr/bin/env python3
"""Magnettest (Stufe 1): Elektromagnet über DRV8871 vom Raspberry Pi 5 schalten.

Start auf dem Pi:   python3 magnettest.py
gpiozero ist auf Raspberry Pi OS vorinstalliert und läuft auf dem Pi 5.

Verdrahtung (Annahme, an deinem Modul die Beschriftung prüfen):
    Pi GPIO17 (Pin 11)  ->  DRV8871 IN1
    Pi GPIO27 (Pin 13)  ->  DRV8871 IN2
    Pi GND    (Pin 14)  ->  DRV8871 GND (Logikseite)
    A3144 Ausgang       ->  Pi GPIO22 (Pin 15), interner Pull-up aktiv
Wahrheitstabelle DRV8871 laut TI-Datenblatt:
    IN1=1 IN2=0 vorwärts | IN1=0 IN2=1 rückwärts | beide 0 frei | beide 1 Bremse

Alle Zahlen mit (P) sind Startwerte zum Ausprobieren, nicht gemessen.
"""
import threading
import time

from gpiozero import DigitalInputDevice, PWMOutputDevice

PIN_IN1 = 17
PIN_IN2 = 27
PIN_HALL = 22

PULS_MS = 50          # Gegenpuls beim Loslassen (P)
MAX_EIN_S = 30        # Sicherheitsabschaltung, falls du vergisst auszuschalten (P)
PWM_HZ = 1000         # PWM-Frequenz für "halb an" (P)

in1 = PWMOutputDevice(PIN_IN1, frequency=PWM_HZ, initial_value=0)
in2 = PWMOutputDevice(PIN_IN2, frequency=PWM_HZ, initial_value=0)
try:
    hall = DigitalInputDevice(PIN_HALL, pull_up=True)   # A3144 zieht bei Magnet auf GND
except Exception:                                       # Sensor ist optional
    hall = None

_timer = None
_ein_seit = None


def _wachhund():
    print("\n!! Sicherheitsabschaltung nach", MAX_EIN_S, "s")
    aus()


def _starte_wachhund():
    global _timer, _ein_seit
    if _timer:
        _timer.cancel()
    _ein_seit = time.monotonic()
    _timer = threading.Timer(MAX_EIN_S, _wachhund)
    _timer.daemon = True
    _timer.start()


def an(staerke=1.0):
    """Vorwärts: zieht die Figur an."""
    in2.value = 0
    in1.value = staerke
    _starte_wachhund()


def rueck(staerke=1.0):
    """Rückwärts: Gegenfeld, stößt einen Magneten in der Figur ab."""
    in1.value = 0
    in2.value = staerke
    _starte_wachhund()


def aus():
    global _ein_seit
    in1.value = 0
    in2.value = 0
    if _timer:
        _timer.cancel()
    if _ein_seit is not None:
        print(f"   war {time.monotonic() - _ein_seit:.1f} s an")
    _ein_seit = None


def loslassen(ms):
    """Ausschalten mit kurzem Gegenpuls."""
    in2.value = 0
    in1.value = 0
    in2.value = 1.0
    time.sleep(ms / 1000)
    aus()


HILFE = f"""
Befehle (Enter nach jedem Befehl):
  a        an, volle Kraft
  a 60     an mit 60 % (PWM)
  o        aus, ohne Gegenpuls
  l        loslassen mit Gegenpuls ({PULS_MS} ms)
  l 120    loslassen mit 120 ms Gegenpuls
  r 30     rückwärts mit 30 % halten (Abstoßen beim Wegschieben)
  h        Hall-Sensor einmal lesen
  w        Hall-Sensor beobachten (Strg+C beendet)
  q        Ende
"""


def main():
    print(HILFE)
    while True:
        try:
            teile = input("> ").strip().lower().split()
        except (EOFError, KeyboardInterrupt):
            break
        if not teile:
            continue
        cmd, arg = teile[0], (float(teile[1]) if len(teile) > 1 else None)
        if cmd == "a":
            an((arg or 100) / 100)
            print("   AN", f"{arg or 100:.0f} %")
        elif cmd == "o":
            aus()
            print("   AUS")
        elif cmd == "l":
            ms = arg if arg is not None else PULS_MS
            loslassen(ms)
            print(f"   LOS mit {ms:.0f} ms Gegenpuls")
        elif cmd == "r":
            rueck((arg or 100) / 100)
            print("   RÜCKWÄRTS", f"{arg or 100:.0f} %")
        elif cmd in ("h", "w"):
            if hall is None:
                print("   kein Hall-Sensor eingerichtet")
                continue
            if cmd == "h":
                print("   Magnet erkannt" if hall.is_active else "   nichts erkannt")
                continue
            print("   beobachte, Strg+C beendet")
            letzter = None
            try:
                while True:
                    jetzt = hall.is_active
                    if jetzt != letzter:
                        print("   ", time.strftime("%H:%M:%S"),
                              "Magnet erkannt" if jetzt else "frei")
                        letzter = jetzt
                    time.sleep(0.02)
            except KeyboardInterrupt:
                print()
        elif cmd == "q":
            break
        else:
            print(HILFE)
    aus()
    print("Ende, Magnet aus.")


if __name__ == "__main__":
    try:
        main()
    finally:
        in1.value = 0
        in2.value = 0
