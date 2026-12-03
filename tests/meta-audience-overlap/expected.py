#!/usr/bin/env python3
"""Recomputes every observed number of expected.md from input/ (standard library only).

Run from anywhere: python3 -I tests/meta-audience-overlap/expected.py
Prints each number with OK or MISMATCH against the value written in expected.md, and exits 1 on any mismatch.
The data is synthetic (Lumen Yoga Wear, a fictional shop, EUR).
"""
import csv
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
INPUT = os.path.join(HERE, "input")
CPM_COL = "CPM (cost per 1,000 impressions) (EUR)"
CONTROL = "Broad - Advantage+ audience"

# Rule of thumb of the skill (SKILL.md, check B), not a Meta rule.
FLAT_SPEND_PCT = 10.0     # spend of each ad set changed by less than this between halves
CPM_GAP_PP = 10.0         # CPM rose at least this many percentage points more than the control's

problems = []


def check(label, got, want):
    ok = got == want
    if not ok:
        problems.append(label)
    print(f"{'OK      ' if ok else 'MISMATCH'} {label}: {got} (expected.md: {want})")


def read(name):
    with open(os.path.join(INPUT, name), newline="", encoding="utf-8") as fh:
        return list(csv.DictReader(fh))


weekly = read("adsets-weekly.csv")
targeting = {r["Ad set name"]: r for r in read("adsets-targeting.csv")}

weeks = sorted({r["Reporting starts"] for r in weekly})
check("weeks in the export", len(weeks), 4)
check("first week starts", weeks[0], "2026-10-26")
check("last week ends", max(r["Reporting ends"] for r in weekly), "2026-11-22")
half = len(weeks) // 2
h1, h2 = weeks[:half], weeks[half:]
check("first half", f"{h1[0]} to 2026-11-08", "2026-10-26 to 2026-11-08")
check("second half", f"{h2[0]} to 2026-11-22", "2026-11-09 to 2026-11-22")

# Sanity: the CPM and Frequency columns agree with spend, impressions and reach (rounded as Meta shows them).
bad = 0
for r in weekly:
    s, i, re_ = float(r["Amount spent (EUR)"]), int(r["Impressions"]), int(r["Reach"])
    if f"{s / i * 1000:.2f}" != r[CPM_COL] or f"{i / re_:.2f}" != r["Frequency"]:
        bad += 1
check("rows where CPM or Frequency disagree with the other columns", bad, 0)


def summary(name):
    rows = [r for r in weekly if r["Ad set name"] == name]
    out = {}
    for tag, ws in (("h1", h1), ("h2", h2)):
        rs = [r for r in rows if r["Reporting starts"] in ws]
        spend = sum(float(r["Amount spent (EUR)"]) for r in rs)
        imps = sum(int(r["Impressions"]) for r in rs)
        purch = sum(int(r["Results"]) for r in rs)
        out[tag] = {"spend": spend, "imps": imps, "cpm": spend / imps * 1000, "purch": purch,
                    "cpp": spend / purch}
    byweek = {r["Reporting starts"]: r for r in rows}
    out["freq"] = [byweek[w]["Frequency"] for w in weeks]
    out["cpm_chg"] = (out["h2"]["cpm"] / out["h1"]["cpm"] - 1) * 100
    out["spend_chg"] = (out["h2"]["spend"] / out["h1"]["spend"] - 1) * 100
    out["total"] = out["h1"]["spend"] + out["h2"]["spend"]
    return out


S = {n: summary(n) for n in targeting}

expected = {
    "LAL 1% purchasers": dict(spend=("1400.00", "1400.00"), imps=(127273, 103704), cpm=("11.00", "13.50"),
                              chg="+22.7", purch=(50, 41), cpp=("28.00", "34.15"),
                              freq=["1.40", "1.48", "1.62", "1.75"]),
    "LAL 3% purchasers": dict(spend=("1400.00", "1400.00"), imps=(121739, 101449), cpm=("11.50", "13.80"),
                              chg="+20.0", purch=(40, 33), cpp=("35.00", "42.42"),
                              freq=["1.35", "1.42", "1.55", "1.68"]),
    CONTROL: dict(spend=("1800.00", "1800.00"), imps=(200000, 197802), cpm=("9.00", "9.10"),
                  chg="+1.1", purch=(63, 62), cpp=("28.57", "29.03"),
                  freq=["1.30", "1.31", "1.31", "1.32"]),
    "Interests - Yoga": dict(spend=("600.00", "600.00"), imps=(57646, 57444), cpm=("10.41", "10.44"),
                             chg="+0.4", purch=(19, 19), cpp=("31.58", "31.58"),
                             freq=["1.50", "1.52", "1.51", "1.53"]),
    "Interests - Pilates": dict(spend=("500.00", "500.00"), imps=(47185, 47326), cpm=("10.60", "10.57"),
                                chg="-0.3", purch=(15, 14), cpp=("33.33", "35.71"),
                                freq=["1.55", "1.54", "1.56", "1.55"]),
    "Site visitors 30d": dict(spend=("450.00", "450.00"), imps=(24930, 24730), cpm=("18.05", "18.20"),
                              chg="+0.8", purch=(13, 12), cpp=("34.62", "37.50"),
                              freq=["2.60", "2.62", "2.65", "2.66"]),
}

print("\n# Ad sets, first half -> second half")
for name, e in expected.items():
    s = S[name]
    check(f"{name}: spend", (f"{s['h1']['spend']:.2f}", f"{s['h2']['spend']:.2f}"), e["spend"])
    check(f"{name}: impressions", (s["h1"]["imps"], s["h2"]["imps"]), e["imps"])
    check(f"{name}: CPM", (f"{s['h1']['cpm']:.2f}", f"{s['h2']['cpm']:.2f}"), e["cpm"])
    check(f"{name}: CPM change %", f"{s['cpm_chg']:+.1f}", e["chg"])
    check(f"{name}: purchases", (s["h1"]["purch"], s["h2"]["purch"]), e["purch"])
    check(f"{name}: cost per purchase", (f"{s['h1']['cpp']:.2f}", f"{s['h2']['cpp']:.2f}"), e["cpp"])
    check(f"{name}: weekly frequency, weeks 1-4", s["freq"], e["freq"])

print("\n# Check A: likely pairs from the audience definitions")
lal = {n: t["Lookalike source and size"] for n, t in targeting.items() if t["Lookalike source and size"] != "none"}
sources = {}
for n, v in lal.items():
    src, country, size = [x.strip() for x in v.split(";")]
    sources.setdefault((src, country), []).append((size, n))
same_source = [sorted(v) for v in sources.values() if len(v) > 1]
check("lookalike ad sets from the same source and country, different sizes",
      [[n for _, n in g] for g in same_source], [["LAL 1% purchasers", "LAL 3% purchasers"]])

excluded = set()
for t in targeting.values():
    if t["Excluded audiences"] != "none":
        excluded |= {x.strip() for x in t["Excluded audiences"].split(";")}
check("'Purchasers 30d' excluded in any ad set", "Purchasers 30d" in excluded, False)
rt = targeting["Site visitors 30d"]
check("'Site visitors 30d' ad set: excluded audiences", rt["Excluded audiences"], "none")

y, p = targeting["Interests - Yoga"], targeting["Interests - Pilates"]
same = all(y[k] == p[k] for k in ("Age", "Gender", "Locations", "Optimisation event"))
shared = sorted({x.strip() for x in y["Detailed targeting"].split(";")}
                & {x.strip() for x in p["Detailed targeting"].split(";")})
check("interest ad sets: same age, gender, location and event", same, True)
check("interest ad sets: shared interests", shared, ["Yoga"])
check("interest ad sets: age and location", f"{y['Age']}, {y['Gender']}, {y['Locations']}", "25-44, Women, Germany")

print("\n# Check B: delivery signs against the control ad set")
c = S[CONTROL]


def signs(a, b):
    out = []
    for n in (a, b):
        s = S[n]
        flat = abs(s["spend_chg"]) < FLAT_SPEND_PCT
        gap = s["cpm_chg"] - c["cpm_chg"]
        freq_up = float(s["freq"][-1]) > float(s["freq"][0])
        out.append(flat and gap >= CPM_GAP_PP and freq_up)
    return all(out)


for n in ("LAL 1% purchasers", "LAL 3% purchasers", "Interests - Yoga", "Interests - Pilates"):
    print(f"         {n}: CPM change minus control's = {S[n]['cpm_chg'] - c['cpm_chg']:+.1f} points")
check("LAL 1% CPM gap to control, points", f"{S['LAL 1% purchasers']['cpm_chg'] - c['cpm_chg']:+.1f}", "+21.6")
check("LAL 3% CPM gap to control, points", f"{S['LAL 3% purchasers']['cpm_chg'] - c['cpm_chg']:+.1f}", "+18.9")
check("delivery signs, lookalike pair", signs("LAL 1% purchasers", "LAL 3% purchasers"), True)
check("delivery signs, interest pair", signs("Interests - Yoga", "Interests - Pilates"), False)

print("\n# Check D: observed spend of each pair")
lal_h2 = S["LAL 1% purchasers"]["h2"]["spend"] + S["LAL 3% purchasers"]["h2"]["spend"]
lal_28 = S["LAL 1% purchasers"]["total"] + S["LAL 3% purchasers"]["total"]
int_h2 = S["Interests - Yoga"]["h2"]["spend"] + S["Interests - Pilates"]["h2"]["spend"]
check("lookalike pair, spend in the last 14 days", f"{lal_h2:.2f}", "2800.00")
check("lookalike pair, spend in 28 days", f"{lal_28:.2f}", "5600.00")
check("Site visitors 30d, spend in the last 14 days", f"{S['Site visitors 30d']['h2']['spend']:.2f}", "450.00")
check("Site visitors 30d, spend in 28 days", f"{S['Site visitors 30d']['total']:.2f}", "900.00")
check("interest pair, spend in the last 14 days", f"{int_h2:.2f}", "1100.00")
acct = sum(float(r["Amount spent (EUR)"]) for r in weekly)
check("account spend in 28 days", f"{acct:.2f}", "12300.00")

print()
if problems:
    print(f"MISMATCH in {len(problems)} number(s): " + "; ".join(problems))
    sys.exit(1)
print("All numbers match expected.md.")
