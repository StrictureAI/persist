#!/usr/bin/env python3
"""Persist serial checker. Apache-2.0 (see ../licenses/Apache-2.0.txt).

Serial shape: TCC-<SET>-<SERIAL>-<CHECK>. The check character is a
typo-catcher, not a security device: it lets a mistyped or invented serial
fail locally, offline, without trusting us.

Usage:
  serial_check.py TCC-CORE1-001-X   # verify one serial
  serial_check.py --registry ../registry/cards.json   # verify a registry
"""
import json, re, sys

ALPHABET = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"
PATTERN = re.compile(r"^TCC-([A-Z0-9]+)-([0-9]+)-([0-9A-Z])$")

def check_char(set_code, serial_number):
    s = f"TCC-{set_code}-{serial_number}"
    return ALPHABET[sum((i + 1) * ord(c) for i, c in enumerate(s)) % 36]

def verify(serial):
    m = PATTERN.match(serial.strip().upper())
    if not m:
        return False
    set_code, serial_number, given = m.groups()
    return check_char(set_code, serial_number) == given

def main(argv):
    if len(argv) == 3 and argv[1] == "--registry":
        with open(argv[2], encoding="utf-8") as f:
            registry = json.load(f)
        bad = [c["serial"] for c in registry["cards"] if not verify(c["serial"])]
        seen = [c["serial"] for c in registry["cards"]]
        dupes = sorted({s for s in seen if seen.count(s) > 1})
        if bad or dupes:
            print(f"FAIL: bad check characters: {bad}; duplicate serials: {dupes}")
            return 1
        print(f"OK: {len(seen)} serials verified, no duplicates.")
        return 0
    if len(argv) == 2:
        ok = verify(argv[1])
        print(("OK: " if ok else "FAIL: ") + argv[1])
        return 0 if ok else 1
    print(__doc__)
    return 2

if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
