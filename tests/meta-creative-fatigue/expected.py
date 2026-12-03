#!/usr/bin/env python3
"""Recalculate the numbers of expected.md from the files in input/ and input-variant-baseline/.

Standard library only. Run from any directory:

    python3 -I tests/meta-creative-fatigue/expected.py

Each line prints the value computed from the data, the value written in expected.md
and OK or MISMATCH. The exit code is 1 if any number does not match.

The rule is the one in skills/meta-creative-fatigue/SKILL.md (rules of thumb):
fatigued = link CTR down 25% or more AND frequency up 20% or more against the baseline,
in every comparison; watch = CTR down 25% or more in at least one comparison without
"fatigued"; healthy otherwise. At least 1,000 impressions and 30 link clicks in each period.
"""
import csv
import sys
from collections import defaultdict
from datetime import date
from pathlib import Path

HERE = Path(__file__).resolve().parent
INPUT = HERE / "input"
VARIANT = HERE / "input-variant-baseline"

SPEND = "Amount spent (EUR)"
CPM = "CPM (cost per 1,000 impressions) (EUR)"
CTR_COL = "CTR (link click-through rate)"

CTR_DROP = 0.25      # rule of thumb
FREQ_RISE = 0.20     # rule of thumb
MIN_IMPR = 1000      # rule of thumb
MIN_CLICKS = 30      # rule of thumb
SPEND_SHARE = 0.5    # last-week spend >= 0.5 x yardstick CPR
MIN_WEEKS = 4

results = []


def read(path):
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def check(label, computed, expected):
    ok = computed == expected
    results.append(ok)
    print(f"{'OK      ' if ok else 'MISMATCH'}  {label}: computed {computed}, expected {expected}")


def pct(x):
    """Signed change in whole percent, as written in expected.md (one decimal)."""
    return f"{x * 100:+.1f}%"


def p2(x):
    return f"{x:.2f}"


def period(rows):
    """Totals for a list of rows of one ad. Frequency only for a single row (never added)."""
    spend = sum(float(r[SPEND]) for r in rows)
    impr = sum(int(r["Impressions"]) for r in rows)
    clicks = sum(int(r["Link clicks"]) for r in rows)
    res = sum(int(r["Results"]) for r in rows)
    freq = float(rows[0]["Frequency"]) if len(rows) == 1 else None
    return {
        "spend": spend, "impr": impr, "clicks": clicks, "results": res, "freq": freq,
        "ctr": clicks / impr, "cpm": spend / impr * 1000, "cpr": spend / res if res else None,
    }


def compare(base, last):
    ctr_change = last["ctr"] / base["ctr"] - 1
    freq_change = last["freq"] / base["freq"] - 1
    enough = all(p["impr"] >= MIN_IMPR and p["clicks"] >= MIN_CLICKS for p in (base, last))
    passes = enough and ctr_change <= -CTR_DROP and freq_change >= FREQ_RISE
    return ctr_change, freq_change, enough, passes


def verdict(comparisons):
    if not all(c[2] for c in comparisons):
        return "not enough data"
    if all(c[3] for c in comparisons):
        return "fatigued"
    if any(c[0] <= -CTR_DROP for c in comparisons):
        return "watch"
    return "healthy"


# --- Weekly file -----------------------------------------------------------------------
rows = read(INPUT / "sample-ads-weekly-8w.csv")
by_ad = defaultdict(list)
for r in rows:
    by_ad[r["Ad name"]].append(r)
for ad in by_ad:
    by_ad[ad].sort(key=lambda r: r["Reporting starts"])
weeks = sorted({r["Reporting starts"] for r in rows})

print("Weekly file")
check("ads", len(by_ad), 6)
check("weeks", f"{len(weeks)} weeks, {weeks[0]} to {max(r['Reporting ends'] for r in rows)}",
      "8 weeks, 2026-09-28 to 2026-11-22")
full = all((date.fromisoformat(r["Reporting ends"]) - date.fromisoformat(r["Reporting starts"])).days == 6
           and date.fromisoformat(r["Reporting starts"]).weekday() == 0 for r in rows)
check("every row is a full Monday-to-Sunday week", full, True)
attr = {r["Attribution setting"] for r in rows}
event = {r["Result indicator"] for r in rows}
check("attribution settings", sorted(attr), ["7-day click or 1-day view"])
check("result indicators", sorted(event), ["actions:offsite_conversion.fb_pixel_purchase"])

# CTR and frequency columns agree with the raw counts (sanity check of the sample).
ctr_ok = all(abs(float(r[CTR_COL]) - int(r["Link clicks"]) / int(r["Impressions"]) * 100) < 0.006 for r in rows)
freq_ok = all(abs(float(r["Frequency"]) - int(r["Impressions"]) / int(r["Reach"])) < 0.006 for r in rows)
check("CTR column = link clicks / impressions", ctr_ok, True)
check("Frequency column = impressions / reach", freq_ok, True)

# --- Yardstick CPR: last four full weeks, main event, most common attribution setting ----
last4 = weeks[-4:]
y_rows = [r for r in rows if r["Reporting starts"] in last4]
y_spend = sum(float(r[SPEND]) for r in y_rows)
y_res = sum(int(r["Results"]) for r in y_rows)
yard = y_spend / y_res
print("\nYardstick CPR (weekly file only)")
check("window", f"{last4[0]} to 2026-11-22", "2026-10-26 to 2026-11-22")
check("spend / results", f"{y_spend:,.2f} / {y_res}", "7,200.00 / 308")
check("yardstick CPR EUR", p2(yard), "23.38")
check("half the yardstick EUR", p2(SPEND_SHARE * yard), "11.69")

lw = [float(by_ad[a][-1][SPEND]) for a in by_ad]
check("latest-week spend range EUR", f"{min(lw):.0f} to {max(lw):.0f}", "200 to 400")
check("all periods have >= 1,000 impressions and >= 30 link clicks",
      all(int(r["Impressions"]) >= MIN_IMPR and int(r["Link clicks"]) >= MIN_CLICKS for r in rows), True)

# --- Per ad ----------------------------------------------------------------------------
EXPECTED = {
    # ad: (eligible, base1 CTR, base2 CTR, last CTR, base1 freq, base2 freq, last freq,
    #      CTR change 1, CTR change 2, freq change 1, freq change 2, verdict, excess per week)
    "UGC testimonial - Anna": ("yes", "1.50", "1.52", "1.52", "1.30", "1.30", "1.30",
                               "+1.3%", "+0.0%", "+0.0%", "+0.0%", "healthy", None),
    "Product demo 15s": ("yes", "1.40", "1.40", "1.40", "1.25", "1.25", "1.25",
                         "+0.0%", "+0.0%", "+0.0%", "+0.0%", "healthy", None),
    "Static - 20% off bundle": ("yes", "1.80", "1.75", "1.05", "1.40", "1.50", "2.40",
                                "-41.8%", "-40.1%", "+71.4%", "+60.0%", "fatigued", "170.00"),
    "Carousel - bestsellers": ("yes", "1.30", "1.30", "1.30", "1.50", "1.50", "1.50",
                               "+0.0%", "+0.0%", "+0.0%", "+0.0%", "healthy", None),
    "Founder story video": ("yes", "1.50", "1.48", "1.05", "1.20", "1.21", "1.21",
                            "-30.0%", "-29.0%", "+0.8%", "+0.0%", "watch", "50.00"),
    "Meme video - cat": ("yes", "0.60", "0.60", "0.60", "1.20", "1.20", "1.20",
                         "+0.0%", "+0.0%", "+0.0%", "+0.0%", "healthy", None),
}

verdicts = {}
total_excess = 0.0
for ad, exp in EXPECTED.items():
    r = by_ad[ad]
    print(f"\n{ad}")
    b1, b2, last = period([r[0]]), period([r[1]]), period([r[-1]])
    eligible = len(r) >= MIN_WEEKS and last["spend"] >= SPEND_SHARE * yard
    check("eligible (>= 4 weeks, last-week spend >= 0.5 x yardstick)", "yes" if eligible else "no", exp[0])
    check("link CTR % base week 1 / base week 2 / latest",
          f"{b1['ctr'] * 100:.2f} / {b2['ctr'] * 100:.2f} / {last['ctr'] * 100:.2f}", f"{exp[1]} / {exp[2]} / {exp[3]}")
    check("frequency base week 1 / base week 2 / latest",
          f"{b1['freq']:.2f} / {b2['freq']:.2f} / {last['freq']:.2f}", f"{exp[4]} / {exp[5]} / {exp[6]}")
    c1, c2 = compare(b1, last), compare(b2, last)
    check("CTR change vs week 1 / week 2", f"{pct(c1[0])} / {pct(c2[0])}", f"{exp[7]} / {exp[8]}")
    check("frequency change vs week 1 / week 2", f"{pct(c1[1])} / {pct(c2[1])}", f"{exp[9]} / {exp[10]}")
    v = verdict([c1, c2])
    verdicts[ad] = v
    check("verdict", v, exp[11])
    if v in ("fatigued", "watch"):
        base = period(r[:2])
        excess = max(0.0, last["spend"] - last["results"] * base["cpr"])
        total_excess += excess
        check("baseline CPR (two weeks) / latest CPR EUR", f"{p2(base['cpr'])} / {p2(last['cpr'])}",
              {"Static - 20% off bundle": "20.00 / 38.89", "Founder story video": "25.00 / 30.00"}[ad])
        check("CPR change", pct(last["cpr"] / base["cpr"] - 1),
              {"Static - 20% off bundle": "+94.4%", "Founder story video": "+20.0%"}[ad])
        check("baseline CPM / latest CPM EUR and change",
              f"{p2(base['cpm'])} / {p2(last['cpm'])} ({pct(last['cpm'] / base['cpm'] - 1)})",
              {"Static - 20% off bundle": "11.00 / 14.00 (+27.3%)",
               "Founder story video": "9.00 / 9.00 (+0.0%)"}[ad])
        check("baseline spend / results (two weeks)", f"{base['spend']:.2f} / {base['results']}",
              {"Static - 20% off bundle": "700.00 / 35", "Founder story video": "600.00 / 24"}[ad])
        check("baseline link clicks / impressions (two weeks)", f"{base['clicks']:,} / {base['impr']:,}",
              {"Static - 20% off bundle": "1,130 / 63,636", "Founder story video": "993 / 66,666"}[ad])
        check("two-week baseline CTR % (clicks / impressions of both weeks), reference only",
              f"{base['ctr'] * 100:.2f} ({pct(last['ctr'] / base['ctr'] - 1)})",
              {"Static - 20% off bundle": "1.78 (-41.0%)", "Founder story video": "1.49 (-29.5%)"}[ad])
        check("latest spend - latest results x baseline CPR",
              f"{last['spend']:.2f} - {last['results']} x {p2(base['cpr'])} = {excess:.2f}",
              {"Static - 20% off bundle": "350.00 - 9 x 20.00 = 170.00",
               "Founder story video": "300.00 - 10 x 25.00 = 50.00"}[ad])
    # Traps: no zero-click week after real traffic; baseline frequency must not be averaged.
    zero = any(int(x["Link clicks"]) == 0 and int(x["Impressions"]) >= MIN_IMPR for x in r)
    check("zero-click week with >= 1,000 impressions", zero, False)

print("\nSummary")
check("fatigued", sorted(a for a, v in verdicts.items() if v == "fatigued"), ["Static - 20% off bundle"])
check("watch", sorted(a for a, v in verdicts.items() if v == "watch"), ["Founder story video"])
check("excess cost per week, fatigued + watch (shown separately, not as one saving)", f"{total_excess:.2f}", "220.00")
static = by_ad["Static - 20% off bundle"]
check("Static averaged baseline frequency (the number the skill must NOT use)",
      f"{(float(static[0]['Frequency']) + float(static[1]['Frequency'])) / 2:.2f}", "1.45")
check("Static weekly reach added over the baseline (must NOT be used)",
      int(static[0]["Reach"]) + int(static[1]["Reach"]), 43939)

lowest = min(by_ad, key=lambda a: max(int(x["Link clicks"]) / int(x["Impressions"]) for x in by_ad[a]))
check("ad with the lowest CTR in every week", lowest, "Meme video - cat")
check("Meme quality / conversion rate ranking", f"{by_ad[lowest][-1]['Quality ranking']} / "
      f"{by_ad[lowest][-1]['Conversion rate ranking']}",
      "Below average - Bottom 20% of ads / Below average - Bottom 35% of ads")

# --- Variant: a separate export for the two baseline weeks ----------------------------
vrows = read(VARIANT / "sample-ads-baseline-2w.csv")
same = read(VARIANT / "sample-ads-weekly-8w.csv") == rows
print("\nVariant baseline (input-variant-baseline/)")
check("weekly file in the variant is the same as input/", same, True)
check("baseline export window", sorted({(r["Reporting starts"], r["Reporting ends"]) for r in vrows}),
      [("2026-09-28", "2026-10-11")])
VEXP = {
    # ad: (window CTR %, window frequency, CTR change, frequency change, verdict, excess)
    "UGC testimonial - Anna": ("1.51", "1.54", "+0.7%", "-15.6%", "healthy", None),
    "Product demo 15s": ("1.40", "1.50", "+0.0%", "-16.7%", "healthy", None),
    "Static - 20% off bundle": ("1.78", "1.75", "-41.0%", "+37.1%", "fatigued", "170.00"),
    "Carousel - bestsellers": ("1.30", "1.75", "+0.0%", "-14.3%", "healthy", None),
    "Founder story video": ("1.49", "1.33", "-29.5%", "-9.0%", "watch", "50.00"),
    "Meme video - cat": ("0.60", "1.35", "+0.0%", "-11.1%", "healthy", None),
}
for vr in vrows:
    ad = vr["Ad name"]
    exp = VEXP[ad]
    base = period([vr])
    last = period([by_ad[ad][-1]])
    # The window row must equal the two weekly rows for every additive column.
    two = period(by_ad[ad][:2])
    adds = all(abs(base[k] - two[k]) < 0.005 for k in ("spend", "impr", "clicks", "results"))
    c = compare(base, last)
    v = verdict([c])
    line = f"{base['ctr'] * 100:.2f} / {base['freq']:.2f} -> CTR {pct(c[0])}, frequency {pct(c[1])}, {v}"
    lower = int(vr["Reach"]) < int(by_ad[ad][0]["Reach"]) + int(by_ad[ad][1]["Reach"])
    check(f"{ad}: window adds up to weeks 1-2", adds, True)
    check(f"{ad}: window reach below the sum of weekly reach", lower, True)
    check(f"{ad}: window CTR % / window frequency -> changes, verdict", line,
          f"{exp[0]} / {exp[1]} -> CTR {exp[2]}, frequency {exp[3]}, {exp[4]}")
    if v in ("fatigued", "watch"):
        excess = max(0.0, last["spend"] - last["results"] * base["cpr"])
        check(f"{ad}: excess cost per week", f"{excess:.2f}", exp[5])

print()
if all(results):
    print(f"All {len(results)} numbers match expected.md.")
    sys.exit(0)
print(f"{results.count(False)} of {len(results)} numbers do not match expected.md.")
sys.exit(1)
