#!/usr/bin/env python3
"""Recomputes every observed number of expected.md from input/ (standard library only).

Run from anywhere: python3 -I tests/meta-ab-test/expected.py
Prints each number with OK or MISMATCH against the value written in expected.md, and exits 1 on any mismatch.
The data is synthetic (Lumen Yoga Wear, a fictional shop, EUR).
"""
import csv
from datetime import date
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
INPUT = os.path.join(HERE, "input")
Z_95 = 1.96           # two-sided 95%
Z_POWER = 0.84        # 80% power
MIN_RESULTS = 30      # rule of thumb of the skill (SKILL.md, check C)

problems = []


def check(label, got, want):
    ok = got == want
    if not ok:
        problems.append(label)
    print(f"{'OK      ' if ok else 'MISMATCH'} {label}: {got} (expected.md: {want})")


def read(name):
    with open(os.path.join(INPUT, name), newline="", encoding="utf-8") as fh:
        return list(csv.DictReader(fh))


def num(r):
    return float(r["Amount spent (EUR)"]), int(r["Impressions"]), int(r["Link clicks"]), int(r["Results"])


def readout(a, b):
    sa, ia, ca, ra = num(a)
    sb, ib, cb, rb = num(b)
    p = sa / (sa + sb)
    n = ra + rb
    z = (ra - n * p) / math.sqrt(n * p * (1 - p))
    ratio = (sb / rb) / (sa / ra)
    se = math.sqrt(1 / ra + 1 / rb)
    lo, hi = math.exp(math.log(ratio) - Z_95 * se), math.exp(math.log(ratio) + Z_95 * se)
    need = 2 * ((Z_95 + Z_POWER) / math.log(ratio)) ** 2
    return {"z": z, "ratio": ratio, "lo": lo, "hi": hi, "need": need,
            "cpr_a": sa / ra, "cpr_b": sb / rb, "ctr_a": ca / ia * 100, "ctr_b": cb / ib * 100,
            "cvr_a": ra / ca * 100, "cvr_b": rb / cb * 100, "ra": ra, "rb": rb}


adsets = {r["Ad set name"]: r for r in read("test-adsets.csv")}
ads = {r["Ad name"]: r for r in read("test-ads.csv")}
check("test dates shared by every row", len({(r["Reporting starts"], r["Reporting ends"])
                                             for r in list(adsets.values()) + list(ads.values())}), 1)
d = list(adsets.values())[0]
days = (date.fromisoformat(d["Reporting ends"]) - date.fromisoformat(d["Reporting starts"])).days + 1
check("test length in days", days, 14)

# Test 1: creative hooks, Meta's A/B test tool
t1 = readout(adsets["Hook A - UGC"], adsets["Hook B - Studio"])
check("hooks: CPR A", f"{t1['cpr_a']:.2f}", "18.92")
check("hooks: CPR B", f"{t1['cpr_b']:.2f}", "30.43")
check("hooks: CTR A %", f"{t1['ctr_a']:.2f}", "1.50")
check("hooks: CTR B %", f"{t1['ctr_b']:.2f}", "1.20")
check("hooks: conversion rate A %", f"{t1['cvr_a']:.2f}", "3.52")
check("hooks: conversion rate B %", f"{t1['cvr_b']:.2f}", "2.88")
check("hooks: z", f"{t1['z']:.2f}", "2.56")
check("hooks: ratio B over A", f"{t1['ratio']:.2f}", "1.61")
check("hooks: 95% range", f"{t1['lo']:.2f} to {t1['hi']:.2f}", "1.11 to 2.32")
v1 = "winner" if abs(t1["z"]) >= Z_95 and min(t1["ra"], t1["rb"]) >= MIN_RESULTS else "no winner yet"
check("hooks: verdict", v1, "winner")

# Test 2: landing pages, Meta's A/B test tool
t2 = readout(adsets["LP A - product page"], adsets["LP B - quiz page"])
check("landing: CPR A", f"{t2['cpr_a']:.2f}", "24.39")
check("landing: CPR B", f"{t2['cpr_b']:.2f}", "27.78")
check("landing: z", f"{t2['z']:.2f}", "0.57")
check("landing: ratio B over A", f"{t2['ratio']:.2f}", "1.14")
check("landing: 95% range", f"{t2['lo']:.2f} to {t2['hi']:.2f}", "0.73 to 1.78")
v2 = "winner" if abs(t2["z"]) >= Z_95 and min(t2["ra"], t2["rb"]) >= MIN_RESULTS else "no winner yet"
check("landing: verdict", v2, "no winner yet")
check("landing: results needed per variant", round(t2["need"], -1), 930)
required = math.ceil(t2["need"])
remaining_a = required - t2["ra"]
remaining_b = required - t2["rb"]
check("landing: additional results for A", remaining_a, 887)
check("landing: additional results for B", remaining_b, 892)
extra_days = max(remaining_a * days / t2["ra"], remaining_b * days / t2["rb"])
check("landing: extra days (rounded to 10)", round(extra_days, -1), 350)

# Test 3: two ads in one ad set: not a clean test, numbers only
ca, cb = num(ads["Carousel - bestsellers"]), num(ads["Video - unboxing"])
check("ads in one ad set: same ad set", len({r["Ad set name"] for r in ads.values()}), 1)
check("ads: CPR carousel", f"{ca[0] / ca[3]:.2f}", "22.50")
check("ads: CPR video", f"{cb[0] / cb[3]:.2f}", "33.33")
check("ads: spend share of carousel %", f"{ca[0] / (ca[0] + cb[0]) * 100:.0f}", "75")

# Planning figures quoted in SKILL.md
check("plan: results per variant for a 20% difference", round(2 * (2.80 / math.log(1.20)) ** 2, -1), 470)
check("sample: results per variant for a 50% difference", math.ceil(2 * (2.80 / math.log(1.50)) ** 2), 96)

if problems:
    print(f"\n{len(problems)} mismatch(es)")
    sys.exit(1)
print("\nAll numbers match expected.md")
