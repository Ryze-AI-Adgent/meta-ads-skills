#!/usr/bin/env python3
"""Recomputes every observed number of expected.md from input/ (standard library only).

Run from anywhere: python3 -I tests/meta-performance-drop/expected.py
Prints each number with OK or MISMATCH against the value written in expected.md, and exits 1 on any mismatch.
The data is synthetic (Lumen Yoga Wear, a fictional shop, EUR).
"""
import csv
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
INPUT = os.path.join(HERE, "input")
PREV = ("2026-10-26", "2026-11-02")   # previous period: the first two full weeks
RECENT = ("2026-11-09", "2026-11-16")  # recent period: the last two full weeks
Z_REAL = 2.0          # rule of thumb of the skill (SKILL.md, check A)
MIN_RESULTS = 10      # fewer results across both periods: "too few results to tell"

problems = []


def check(label, got, want):
    ok = got == want
    if not ok:
        problems.append(label)
    print(f"{'OK      ' if ok else 'MISMATCH'} {label}: {got} (expected.md: {want})")


def r2(x):
    return f"{x:.2f}"


with open(os.path.join(INPUT, "adsets-weekly-4w.csv"), newline="", encoding="utf-8") as fh:
    rows = list(csv.DictReader(fh))

weeks = sorted({r["Reporting starts"] for r in rows})
check("full weeks in the export", len(weeks), 4)
check("one attribution setting", len({r["Attribution setting"] for r in rows}), 1)
check("one result indicator", len({r["Result indicator"] for r in rows}), 1)

adsets = []
for r in rows:
    if r["Ad set name"] not in adsets:
        adsets.append(r["Ad set name"])


def totals(name, period):
    t = {"spend": 0.0, "imp": 0, "clk": 0, "res": 0}
    for r in rows:
        if (name is None or r["Ad set name"] == name) and r["Reporting starts"] in period:
            t["spend"] += float(r["Amount spent (EUR)"])
            t["imp"] += int(r["Impressions"])
            t["clk"] += int(r["Link clicks"])
            t["res"] += int(r["Results"])
    return t


def ztest(s1, s2, r1, r2_):
    p = s2 / (s1 + s2)
    n = r1 + r2_
    e = n * p
    sd = math.sqrt(n * p * (1 - p))
    return (r2_ - e) / sd


# Account
a1, a2 = totals(None, PREV), totals(None, RECENT)
cpr1, cpr2 = a1["spend"] / a1["res"], a2["spend"] / a2["res"]
check("account spend previous", r2(a1["spend"]), "6800.00")
check("account spend recent", r2(a2["spend"]), "7800.00")
check("account results previous", a1["res"], 336)
check("account results recent", a2["res"], 264)
check("account CPR previous", r2(cpr1), "20.24")
check("account CPR recent", r2(cpr2), "29.55")
check("account CPR change %", f"{(cpr2 / cpr1 - 1) * 100:.1f}", "46.0")
check("account z", r2(ztest(a1["spend"], a2["spend"], a1["res"], a2["res"])), "-4.63")

WANT = {
    # name: CPR prev, CPR recent, z, CPM ratio, CTR ratio, CVR ratio, driver, results lost, extra cost
    "Broad - Advantage+": ("20.00", "27.03", "-2.79", "1.35", "1.00", "1.00", "CPM", 52, 1040),
    "Lookalike 1% purchasers": ("20.00", "31.91", "-2.54", "1.00", "0.62", "1.00", "CTR", 28, 560),
    "Retargeting - site visitors 30d": ("15.00", "30.00", "-2.58", "1.00", "1.00", "0.50", "CVR", 20, 300),
    "Broad - Video": ("33.33", "33.33", "0.00", "1.00", "1.00", "1.00", "none", 0, 0),
    "Interests - Pilates": ("33.33", "42.86", "-0.50", "1.00", "0.96", "0.81", "swing", 2, 67),
}

expected_at_old = 0.0
real_extra = 0.0
for name in adsets:
    t1, t2 = totals(name, PREV), totals(name, RECENT)
    c1, c2 = t1["spend"] / t1["res"], t2["spend"] / t2["res"]
    z = ztest(t1["spend"], t2["spend"], t1["res"], t2["res"])
    cpm = (t2["spend"] / t2["imp"]) / (t1["spend"] / t1["imp"])
    ctr = (t2["clk"] / t2["imp"]) / (t1["clk"] / t1["imp"])
    cvr = (t2["res"] / t2["clk"]) / (t1["res"] / t1["clk"])
    # largest absolute log effect on CPR (CPM raises CPR; CTR and CVR lower it)
    effects = {"CPM": math.log(cpm), "CTR": -math.log(ctr), "CVR": -math.log(cvr)}
    real = abs(z) >= Z_REAL and t1["res"] + t2["res"] >= MIN_RESULTS
    if not real:
        driver = "none" if abs(c2 / c1 - 1) < 0.005 else "swing"
    else:
        driver = max(effects, key=lambda k: abs(effects[k]))
    lost = t2["spend"] / c1 - t2["res"]
    extra = max(0.0, t2["spend"] - t2["res"] * c1)
    expected_at_old += t2["spend"] / c1
    if real:
        real_extra += extra
    w = WANT[name]
    check(f"{name}: CPR previous", r2(c1), w[0])
    check(f"{name}: CPR recent", r2(c2), w[1])
    check(f"{name}: z", r2(z), w[2])
    check(f"{name}: CPM ratio", r2(cpm), w[3])
    check(f"{name}: CTR ratio", r2(ctr), w[4])
    check(f"{name}: conversion rate ratio", r2(cvr), w[5])
    check(f"{name}: main driver", driver, w[6])
    check(f"{name}: results lost at old rate", round(lost), w[7])
    check(f"{name}: extra cost at old rate", round(extra), w[8])

# Weekly frequency of the lookalike (supports the creative reading; never summed)
freq = [r["Frequency"] for r in rows if r["Ad set name"] == "Lookalike 1% purchasers"]
check("Lookalike weekly frequency", ", ".join(freq), "1.40, 1.55, 1.95, 2.30")

# Mix and rate
cpr_old = a2["spend"] / expected_at_old
check("results expected at old rates", round(expected_at_old), 366)
check("account CPR at old rates", r2(cpr_old), "21.31")
check("mix effect", r2(cpr_old - cpr1), "1.07")
check("rate effect", r2(cpr2 - cpr_old), "8.23")
check("mix share of change %", f"{(cpr_old - cpr1) / (cpr2 - cpr1) * 100:.0f}", "12")
check("extra cost of ad sets with a real change", round(real_extra), 1900)

# Broad - Video spend share
v1, v2 = totals("Broad - Video", PREV)["spend"], totals("Broad - Video", RECENT)["spend"]
check("Broad - Video spend previous to recent", f"{v1:.0f} to {v2:.0f}", "400 to 1400")

if problems:
    print(f"\n{len(problems)} mismatch(es)")
    sys.exit(1)
print("\nAll numbers match expected.md")
