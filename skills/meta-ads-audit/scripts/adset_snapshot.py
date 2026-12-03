#!/usr/bin/env python3
"""Summarize one Meta Ads Manager ad-set export without a breakdown."""
import argparse
import csv
from collections import defaultdict
from datetime import date
from decimal import Decimal
from pathlib import Path
import re

UNKNOWN = {"", "-", "\u2014", "unknown", "n/a", "not available", "not set", "none"}


def read_adsets(path, currency):
    spend_column = f"Amount spent ({currency})"
    fields = {"Reporting starts", "Reporting ends", "Attribution setting",
              "Result indicator", "Results", spend_column}
    adsets = {}
    report_period = None
    with path.open(encoding="utf-8-sig", newline="") as source:
        reader = csv.DictReader(source, strict=True)
        headers = reader.fieldnames or []
        if len(set(headers)) != len(headers):
            raise ValueError("CSV has duplicate column names")
        identity = ("Ad set ID",) if "Ad set ID" in headers else ("Campaign name", "Ad set name")
        missing = (fields | set(identity)) - set(headers)
        if missing:
            raise ValueError("missing columns: " + ", ".join(sorted(missing)))
        currency_columns = [name for name in headers if re.fullmatch(r"Amount spent \([A-Za-z]{3}\)", name)]
        if currency_columns != [spend_column]:
            raise ValueError(f"expected only the {spend_column} currency column")

        for raw in reader:
            if None in raw or None in raw.values():
                raise ValueError(f"line {reader.line_num}: wrong number of CSV fields")
            row = {name: value.strip() for name, value in raw.items()}
            key = tuple(row[name] for name in identity)
            if not all(key):
                raise ValueError(f"line {reader.line_num}: missing ad-set identity")
            try:
                period = (date.fromisoformat(row["Reporting starts"]), date.fromisoformat(row["Reporting ends"]))
            except ValueError as exc:
                raise ValueError(f"line {reader.line_num}: invalid reporting dates") from exc
            if period[0] > period[1] or (report_period is not None and report_period != period):
                raise ValueError(f"line {reader.line_num}: expected one common reporting period without a breakdown")
            report_period = period
            if not re.fullmatch(r"[0-9]+(?:\.[0-9]+)?", row[spend_column]):
                raise ValueError(f"line {reader.line_num}: invalid {spend_column}")
            if not re.fullmatch(r"[0-9]+", row["Results"]):
                raise ValueError(f"line {reader.line_num}: invalid Results count")
            if key in adsets and adsets[key] != row:
                raise ValueError(f"line {reader.line_num}: conflicting rows for ad set {key}")
            adsets[key] = row
    if not adsets:
        raise ValueError("the export has no ad-set rows")
    return adsets.values(), report_period, spend_column


def summarize(rows, period, spend_column, event, windows, currency):
    groups = defaultdict(list)
    unclassified = 0
    matching = 0
    for row in rows:
        if row["Result indicator"] != event:
            continue
        matching += 1
        window = row["Attribution setting"]
        if window in windows:
            groups[window].append(row)
        else:
            unclassified += 1
    if matching == 0:
        raise ValueError(f"no rows report the requested event: {event}")

    totals = {
        window: (len(group), sum(Decimal(row[spend_column]) for row in group),
                 sum(int(row["Results"]) for row in group))
        for window, group in groups.items()
    }
    eligible = {window: count for window, (count, _, results) in totals.items() if count >= 2 and results > 0}
    largest = max(eligible.values(), default=0)
    prevailing = [window for window, count in eligible.items() if count == largest]
    yardstick = prevailing[0] if len(prevailing) == 1 else None
    print(f"Ad sets: {len(rows)}")
    print(f"Reporting period: {period[0]} to {period[1]}")
    print(f"Reported event: {event}")
    if yardstick is None:
        print("Provisional yardstick: unavailable")
    for window in sorted(totals, key=lambda value: (value != yardstick, value)):
        count, spend, results = totals[window]
        label = "Provisional yardstick" if window == yardstick else "Separate window"
        sets = "ad set" if count == 1 else "ad sets"
        cost = f"{spend / results:.2f} {currency} per result" if results > 0 else "cost per result unavailable"
        print(f"{label}: {window} | {count} {sets} | {spend:.2f} {currency} / {results} results | {cost}")
    if unclassified:
        print(f"Unclassified attribution: {unclassified} ad sets for this event (excluded from CPA)")
    print("Optimization goals: not assessed. Result indicator identifies the reported event only.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv", type=Path, help="Ad sets export for one period")
    parser.add_argument("--event", required=True, help="exact reported Result indicator value")
    parser.add_argument("--currency", required=True, help="three-letter currency in the spend column")
    parser.add_argument("--window", required=True, action="append", help="known attribution label; repeat to compare groups")
    args = parser.parse_args()
    windows = {window.strip() for window in args.window}
    event = args.event.strip()
    if any(window.lower() in UNKNOWN for window in windows) or event.lower() in UNKNOWN:
        parser.error("specify a known event and attribution window")
    currency = args.currency.upper()
    if not re.fullmatch(r"[A-Z]{3}", currency):
        parser.error("currency must be a three-letter code")
    try:
        rows, period, spend_column = read_adsets(args.csv, currency)
        summarize(rows, period, spend_column, event, windows, currency)
    except (OSError, ValueError, csv.Error) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
