#!/usr/bin/env python3
"""Recalculate the numbers of expected.md from the files in input/.

Standard library only. Run from any directory:

    python3 -I tests/meta-ads-audit/expected.py

Each line prints the value computed from the data, the value written in expected.md
and OK or MISMATCH. The exit code is 1 if any number does not match.
"""
import csv
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
INPUT = HERE / "input"

PURCHASE = "actions:offsite_conversion.fb_pixel_purchase"
MAIN_WINDOW = "7-day click or 1-day view"
SPEND = "Amount spent (EUR)"

results = []


def read(name):
    with open(INPUT / name, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def check(label, computed, expected):
    ok = computed == expected
    results.append(ok)
    print(f"{'OK      ' if ok else 'MISMATCH'}  {label}: computed {computed}, expected {expected}")


def r2(x):
    return f"{x:,.2f}"


def r0(x):
    return f"{x:,.0f}"


def pct(new, old):
    """Change in percent, rounded to a whole number, with sign."""
    return f"{(new / old - 1) * 100:+.0f}%"


adsets = read("adsets-28d.csv")
weekly = read("ads-weekly-8w.csv")
by_name = {r["Ad set name"]: r for r in adsets}


def f(r, col):
    v = r[col].strip()
    return float(v) if v else 0.0


# --- Files ---------------------------------------------------------------------------------
print("Files")
check("unique ad sets across the export", len({(r["Campaign name"], r["Ad set name"]) for r in adsets}), 13)
check("ad set period", f"{adsets[0]['Reporting starts']} to {adsets[0]['Reporting ends']}", "2026-10-26 to 2026-11-22")
weeks = sorted({r["Reporting starts"] for r in weekly})
ads = []
for r in weekly:
    if r["Ad name"] not in ads:
        ads.append(r["Ad name"])
check("ads in the weekly file", len(ads), 6)
check("weeks in the weekly file", len(weeks), 8)
check("weekly period", f"{weeks[0]} to {max(r['Reporting ends'] for r in weekly)}", "2026-09-28 to 2026-11-22")
last4 = weeks[-4:]
check("last four weeks start on the ad set start date", last4[0], adsets[0]["Reporting starts"])
total_spend = sum(f(r, SPEND) for r in adsets)
check("total spend EUR", r2(total_spend), "12,315.00")

# Coverage: three ad sets equal the sum of their ads over the last four weeks.
for name in ("Advantage+ Audience - Broad", "Lookalike 1% purchasers", "Broad - Video"):
    rows = [r for r in weekly if r["Ad set name"] == name and r["Reporting starts"] in last4]
    s, res = sum(f(r, SPEND) for r in rows), sum(f(r, "Results") for r in rows)
    a = by_name[name]
    check(f"coverage {name}: weekly spend and results = ad set row", (s, res), (f(a, SPEND), f(a, "Results")))

# --- Yardstick -----------------------------------------------------------------------------
purchase_sets = [r for r in adsets if r["Result indicator"] == PURCHASE]
yard_sets = [r for r in purchase_sets if r["Attribution setting"] == MAIN_WINDOW]
y_spend = sum(f(r, SPEND) for r in yard_sets)
y_res = sum(f(r, "Results") for r in yard_sets)
Y = y_spend / y_res
print("\nYardstick")
check("yardstick spend EUR", r0(y_spend), "9,925")
check("yardstick results", int(y_res), 353)
check("yardstick CPR EUR (3 decimals)", f"{Y:.3f}", "28.116")
check("yardstick CPR EUR (2 decimals)", f"{Y:.2f}", "28.12")
m_spend = sum(f(r, SPEND) for r in purchase_sets)
m_res = sum(f(r, "Results") for r in purchase_sets)
check("mixed attribution reference: spend / purchases", f"{r0(m_spend)} / {int(m_res)}", "10,465 / 380")
check("mixed attribution reference CPR EUR", f"{m_spend / m_res:.2f}", "27.54")
atc = by_name["Add to cart 14d"]
check("Add to cart 14d (not comparable): window, spend, purchases, CPR",
      (atc["Attribution setting"], r2(f(atc, SPEND)), int(f(atc, "Results")), f"{f(atc, SPEND) / f(atc, 'Results'):.2f}"),
      ("1-day click", "540.00", 27, "20.00"))

# --- Finding 1 and 2: check A ------------------------------------------------------------
print("\nCheck A")
lpv = by_name["Broad - Landing page views"]
check("Landing page views: campaign", lpv["Campaign name"], "Traffic - Blog readers")
check("Landing page views: spend, results, purchases",
      (r2(f(lpv, SPEND)), int(f(lpv, "Results")), int(f(lpv, "Purchases"))), ("1,850.00", 4100, 0))
check("Landing page views: result indicator", lpv["Result indicator"], "actions:landing_page_view")
one_day = sorted(r["Ad set name"] for r in adsets if r["Attribution setting"] == "1-day click")
check("ad sets on 1-day click", one_day, ["Add to cart 14d", "Broad - Landing page views"])

# --- Finding 3 and 4: check B ------------------------------------------------------------
print("\nCheck B")
sv = by_name["Site visitors 180d - Feed"]
check("Site visitors: spend, impressions, purchases",
      (r2(f(sv, SPEND)), int(f(sv, "Impressions")), int(f(sv, "Results"))), ("620.00", 41000, 0))
check("Site visitors: expected purchases", f"{f(sv, SPEND) / Y:.1f}", "22.1")
eg = by_name["Engagers 30d - Stories"]
check("Engagers: spend, impressions, purchases",
      (r2(f(eg, SPEND)), int(f(eg, "Impressions")), int(f(eg, "Results"))), ("85.00", 900, 0))
check("Engagers: expected purchases", f"{f(eg, SPEND) / Y:.2f}", "3.02")
check("Engagers: under 1,000 impressions, so review", f(eg, "Impressions") < 1000, True)
la = by_name["Lookalike 3% purchasers"]
la_cpr = f(la, SPEND) / f(la, "Results")
check("Lookalike 3%: spend / purchases", f"{r0(f(la, SPEND))} / {int(f(la, 'Results'))}", "900 / 11")
check("Lookalike 3%: CPR EUR", f"{la_cpr:.2f}", "81.82")
check("Lookalike 3%: times yardstick", f"{la_cpr / Y:.2f}", "2.91")
la_excess = f(la, SPEND) - f(la, "Results") * Y
check("Lookalike 3%: excess EUR", r2(la_excess), "590.72")
# No other ad set in the yardstick group is at 1.5x with 10 or more results.
flagged = sorted(r["Ad set name"] for r in yard_sets
                 if f(r, "Results") >= 10 and f(r, SPEND) / f(r, "Results") >= 1.5 * Y)
check("ad sets at 1.5x or more with 10+ results", flagged, ["Lookalike 3% purchasers"])

# --- Finding 5: check C --------------------------------------------------------------------
print("\nCheck C")
ints = [r for r in adsets if r["Campaign name"] == "Prospecting - Interests"]
check("Interests ad sets", len(ints), 5)
check("all Learning limited", all(r["Delivery"] == "Learning limited" for r in ints), True)
check("Interests spend EUR", r0(sum(f(r, SPEND) for r in ints)), "1,120")
check("Interests purchases", int(sum(f(r, "Results") for r in ints)), 34)
per_week = sorted(f(r, "Results") / 4 for r in ints)
check("weekly purchases per ad set, lowest and highest", (per_week[0], per_week[-1]), (1.0, 2.25))
check("combined weekly purchases", sum(f(r, "Results") for r in ints) / 4, 8.5)

# --- Findings 6 and 7: check D ---------------------------------------------------------------
print("\nCheck D (per ad)")


def ad_weeks(name):
    return sorted((r for r in weekly if r["Ad name"] == name), key=lambda r: r["Reporting starts"])


def ctr(r):
    return f(r, "Link clicks") / f(r, "Impressions") * 100


verdicts = {}
details = {}
for name in ads:
    w = ad_weeks(name)
    b1, b2, last = w[0], w[1], w[-1]
    enough = all(f(r, "Impressions") >= 1000 and f(r, "Link clicks") >= 30 for r in (b1, b2, last))
    big_enough = f(last, SPEND) >= 0.5 * Y and len(w) >= 4
    comps = []
    for b in (b1, b2):
        ctr_drop = ctr(last) / ctr(b) - 1 <= -0.25
        freq_up = f(last, "Frequency") / f(b, "Frequency") - 1 >= 0.20
        comps.append((ctr_drop, freq_up))
    if not (enough and big_enough):
        v = "not judged"
    elif all(c and fr for c, fr in comps):
        v = "fatigued"
    elif any(c for c, _ in comps):
        v = "watch"
    else:
        v = "no flag"
    base_cpr = (f(b1, SPEND) + f(b2, SPEND)) / (f(b1, "Results") + f(b2, "Results"))
    excess = max(0.0, f(last, SPEND) - f(last, "Results") * base_cpr)
    verdicts[name] = v
    details[name] = (b1, b2, last, base_cpr, excess)
    print(f"          {name}: {v}")

check("verdicts", verdicts, {
    "UGC testimonial - Anna": "no flag",
    "Product demo 15s": "no flag",
    "Static - 20% off bundle": "fatigued",
    "Carousel - bestsellers": "no flag",
    "Founder story video": "watch",
    "Meme video - cat": "no flag",
})

b1, b2, last, base_cpr, ex_static = details["Static - 20% off bundle"]
check("Static: CTR week 1, week 2, latest (%)", (f"{ctr(b1):.2f}", f"{ctr(b2):.2f}", f"{ctr(last):.2f}"), ("1.80", "1.75", "1.05"))
check("Static: CTR change against each baseline week", (pct(ctr(last), ctr(b1)), pct(ctr(last), ctr(b2))), ("-42%", "-40%"))
check("Static: frequency week 1, week 2, latest", (b1["Frequency"], b2["Frequency"], last["Frequency"]), ("1.40", "1.50", "2.40"))
check("Static: frequency change", (pct(f(last, "Frequency"), f(b1, "Frequency")), pct(f(last, "Frequency"), f(b2, "Frequency"))), ("+71%", "+60%"))
check("Static: averaged baseline frequency (must not be used)", f"{(f(b1, 'Frequency') + f(b2, 'Frequency')) / 2:.2f}", "1.45")
pooled = (f(b1, "Link clicks") + f(b2, "Link clicks")) / (f(b1, "Impressions") + f(b2, "Impressions")) * 100
check("Static: pooled baseline CTR and change (reference)", (f"{pooled:.2f}", pct(ctr(last), pooled)), ("1.78", "-41%"))
check("Static: smallest period impressions and clicks",
      (int(min(f(r, "Impressions") for r in (b1, b2, last))), int(min(f(r, "Link clicks") for r in (b1, b2, last)))), (25000, 262))
check("Static: baseline CPR and latest CPR", (f"{base_cpr:.2f}", f"{f(last, SPEND) / f(last, 'Results'):.2f}"), ("20.00", "38.89"))
check("Static: CPR change", pct(f(last, SPEND) / f(last, "Results"), base_cpr), "+94%")
check("Static: CPM baseline week 1 and latest", (b1["CPM (cost per 1,000 impressions) (EUR)"], last["CPM (cost per 1,000 impressions) (EUR)"]), ("11.00", "14.00"))
check("Static: excess per week EUR (350 - 9 x 20.00)", r2(ex_static), "170.00")

b1, b2, last, base_cpr, ex_founder = details["Founder story video"]
check("Founder: CTR week 1, week 2, latest (%)", (f"{ctr(b1):.2f}", f"{ctr(b2):.2f}", f"{ctr(last):.2f}"), ("1.50", "1.48", "1.05"))
check("Founder: CTR change", (pct(ctr(last), ctr(b1)), pct(ctr(last), ctr(b2))), ("-30%", "-29%"))
check("Founder: frequency week 1, week 2, latest", (b1["Frequency"], b2["Frequency"], last["Frequency"]), ("1.20", "1.21", "1.21"))
check("Founder: baseline CPR and latest CPR", (f"{base_cpr:.2f}", f"{f(last, SPEND) / f(last, 'Results'):.2f}"), ("25.00", "30.00"))
check("Founder: CPR change", pct(f(last, SPEND) / f(last, "Results"), base_cpr), "+20%")
check("Founder: excess per week EUR", r2(ex_founder), "50.00")
check("fatigue cost per week, both ads EUR", r2(ex_static + ex_founder), "220.00")

# --- Finding 8: checks E and B ---------------------------------------------------------------
print("\nCheck E")
meme = [r for r in ad_weeks("Meme video - cat") if r["Reporting starts"] in last4]
ms, mr = sum(f(r, SPEND) for r in meme), sum(f(r, "Results") for r in meme)
check("Meme: quality and conversion ranking (latest week)",
      (meme[-1]["Quality ranking"], meme[-1]["Conversion rate ranking"]),
      ("Below average - Bottom 20% of ads", "Below average - Bottom 35% of ads"))
check("Meme: CTR (%)", f"{ctr(meme[-1]):.2f}", "0.60")
check("Meme: spend and purchases, last four weeks", (r0(ms), int(mr)), ("800", 12))
check("Meme: CPR EUR", f"{ms / mr:.2f}", "66.67")
check("Meme: times yardstick", f"{ms / mr / Y:.2f}", "2.37")
meme_excess = ms - mr * Y
check("Meme: excess EUR", r2(meme_excess), "462.61")
bv = by_name["Broad - Video"]
check("Broad - Video not flagged in B (CPR below 1.5x yardstick)", f(bv, SPEND) / f(bv, "Results") < 1.5 * Y, True)
others_below = sorted({r["Ad name"] for r in weekly if r["Reporting starts"] == weeks[-1]
                       and any(r[c].startswith("Below") for c in ("Quality ranking", "Engagement rate ranking", "Conversion rate ranking"))})
check("ads with a below-average ranking in the latest week", others_below, ["Meme video - cat"])

# --- Finding 9: check G ----------------------------------------------------------------------
print("\nCheck G")
adv = [r for r in weekly if r["Ad set name"] == "Advantage+ Audience - Broad"]
weekly_cpr = []
for wk in weeks[-3:]:
    rows = [r for r in adv if r["Reporting starts"] == wk]
    weekly_cpr.append(f"{sum(f(r, SPEND) for r in rows) / sum(f(r, 'Results') for r in rows):.2f}")
check("Advantage+: CPR in each of the last 3 weeks EUR", weekly_cpr, ["16.28", "16.28", "16.28"])
check("scale line: 0.8 x yardstick EUR", f"{0.8 * Y:.2f}", "22.49")
a = by_name["Advantage+ Audience - Broad"]
check("Advantage+: delivery", a["Delivery"], "Active")
check("Advantage+: average daily spend and budget EUR", (f"{f(a, SPEND) / 28:.0f}", a["Ad set budget"], a["Ad set budget type"]), ("100", "100", "Daily"))
check("fixture has no daily CSV to establish budget headroom",
      sorted(path.name for path in INPUT.glob("*.csv")), ["ads-weekly-8w.csv", "adsets-28d.csv"])
scale = sorted(r["Ad set name"] for r in yard_sets if r["Delivery"] != "Learning limited" and f(r, "Results") >= 10
               and f(r, SPEND) / f(r, "Results") <= 0.8 * Y)
check("ad sets passing the 28-day CPR test for scaling", scale, ["Advantage+ Audience - Broad"])

# --- Traps -----------------------------------------------------------------------------------
print("\nTraps")
check("retargeting frequency (one number, not a finding)", sv["Frequency"], "6.80")

# --- Money total -----------------------------------------------------------------------------
print("\nMoney at stake")
total = f(sv, SPEND) + la_excess + meme_excess
check("total: 620 + 590.72 + 462.61 EUR", r2(total), "1,673.33")
check("total if the goal mismatch is confirmed EUR", r2(total + f(lpv, SPEND)), "3,523.33")
check("spend to check: goal mismatch EUR", r0(f(lpv, SPEND)), "1,850")
check("review EUR", r0(f(eg, SPEND)), "85")
check("unstable delivery EUR", r0(sum(f(r, SPEND) for r in ints)), "1,120")
check("fatigued ads only, excess per week EUR", r0(ex_static), "170")
check("watch ads only, excess per week EUR", r0(ex_founder), "50")

# --- Minimal set (file 1 only): no checks D and E, so finding 8 is not reachable ----------------
print("\nMinimal set (file 1 only)")
check("total without the weekly file: 620 + 590.72 EUR", r2(f(sv, SPEND) + la_excess), "1,210.72")
check("Broad - Video at ad set level: CPR and times yardstick (no flag)",
      (f"{f(bv, SPEND) / f(bv, 'Results'):.2f}", f"{f(bv, SPEND) / f(bv, 'Results') / Y:.2f}"), ("37.04", "1.32"))
check("Advantage+ at ad set level: 28-day CPR EUR", f"{f(a, SPEND) / f(a, 'Results'):.2f}", "16.28")

print("\nMixed attribution scaling counterexample")
same_window = 90 / 3
mixed_windows = (90 + 10) / (3 + 3)
check("matching purchase CPR fails the scale line", (r2(same_window), same_window <= 0.8 * Y),
      ("30.00", False))
check("invalid mixed-window purchase CPR appears to pass", (r2(mixed_windows), mixed_windows <= 0.8 * Y),
      ("16.67", True))

bad = results.count(False)
print(f"\n{len(results) - bad} OK, {bad} MISMATCH")
sys.exit(1 if bad else 0)
