#!/usr/bin/env python3
"""Smoke tests: each script must catch the problems planted in fixture-book.

usage: python3 scripts/tests/run_tests.py
"""
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SCRIPTS = os.path.dirname(HERE)
BOOK = os.path.join(HERE, "fixture-book")

EXPECT = {
    "scene_lint.py": ["S-02: value does not shift", "F-009 not in research/facts.csv", "more than one POV", "E-1 opens in S-01 and never closes"],
    "facts_check.py": ["F-002: established fact needs a tier 1-2 source", "X-002 has no entry", "domain 'vibes'", "status 'maybe'"],
    "beat_check.py": ["Midpoint: decided by Villain", "Midpoint at"],
    "tension_curve.py": ["S-02 (ch 1): 9/30, below 15", "opening chapter 1 averages"],
}
NOT_EXPECT = {"beat_check.py": ["Catalyst at"]}

failed = 0
for script, needles in EXPECT.items():
    out = subprocess.run([sys.executable, os.path.join(SCRIPTS, script), BOOK], capture_output=True, text=True).stdout
    for n in needles:
        if n not in out:
            print(f"FAIL {script}: expected '{n}'")
            failed += 1
    for n in NOT_EXPECT.get(script, []):
        if n in out:
            print(f"FAIL {script}: did not expect '{n}'")
            failed += 1
out = subprocess.run([sys.executable, os.path.join(SCRIPTS, "authenticity_extract.py"), BOOK, "1"], capture_output=True, text=True).stdout
ws = open(os.path.join(BOOK, "review", "authenticity", "ch-01.worksheet.csv"), encoding="utf-8").read()
for n in ["SIGINT", "Colonel Hart", "3 km", "Pier Nine", "F-001"]:
    if n not in ws:
        print(f"FAIL authenticity_extract.py: expected '{n}' in worksheet")
        failed += 1
if "Reyes" in ws.split("\n", 1)[1].replace("Ana Reyes ran", ""):
    print("FAIL authenticity_extract.py: cast name 'Reyes' should be skipped")
    failed += 1
print("all tests passed" if not failed else f"{failed} failure(s)")
sys.exit(1 if failed else 0)
