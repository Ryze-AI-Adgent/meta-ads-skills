"""Run the audit snapshot CLI against the sample and malformed exports."""
import csv
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

HERE = Path(__file__).resolve().parent
SCRIPT = HERE.parents[1] / "skills/meta-ads-audit/scripts/adset_snapshot.py"
FIXTURE = HERE / "input/adsets-28d.csv"
EVENT = "actions:offsite_conversion.fb_pixel_purchase"
PRIMARY = "7-day click or 1-day view"
SECONDARY = "1-day click"


class AdSetSnapshot(unittest.TestCase):
    def run_snapshot(self, csv_path=FIXTURE, currency="EUR"):
        return subprocess.run(
            [sys.executable, "-B", "-X", "utf8", str(SCRIPT), str(csv_path), "--event", EVENT,
             "--currency", currency, "--window", PRIMARY, "--window", SECONDARY],
            capture_output=True, encoding="utf-8", check=False,
        )

    def changed_fixture(self, change):
        with FIXTURE.open(encoding="utf-8", newline="") as source:
            rows = list(csv.reader(source))
        change(rows)
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        path = Path(directory.name) / "changed.csv"
        with path.open("w", encoding="utf-8", newline="") as target:
            csv.writer(target).writerows(rows)
        return path

    def test_sample(self):
        outcome = self.run_snapshot()
        self.assertEqual(outcome.returncode, 0, outcome.stderr)
        self.assertIn("Ad sets: 13", outcome.stdout)
        self.assertIn(f"Provisional yardstick: {PRIMARY} | 11 ad sets | 9925.00 EUR / 353 results | 28.12 EUR per result", outcome.stdout)
        self.assertIn(f"Separate window: {SECONDARY} | 1 ad set | 540.00 EUR / 27 results | 20.00 EUR per result", outcome.stdout)
        self.assertIn("Optimization goals: not assessed", outcome.stdout)

    def test_duplicate_input_row_is_counted_once(self):
        outcome = self.run_snapshot(self.changed_fixture(lambda rows: rows.append(rows[1])))
        self.assertEqual(outcome.returncode, 0, outcome.stderr)
        self.assertIn("Ad sets: 13", outcome.stdout)
        self.assertIn("9925.00 EUR / 353 results", outcome.stdout)

    def test_conflicting_duplicate_is_rejected(self):
        def change(rows):
            duplicate = rows[1].copy()
            duplicate[rows[0].index("Results")] = "999"
            rows.append(duplicate)

        outcome = self.run_snapshot(self.changed_fixture(change))
        self.assertEqual(outcome.returncode, 2)
        self.assertIn("conflicting rows", outcome.stderr)
        self.assertEqual(outcome.stdout, "")

    def test_unknown_window_is_counted_without_a_cpa(self):
        def change(rows):
            window = rows[0].index("Attribution setting")
            for row in rows[1:]:
                if row[window] == PRIMARY:
                    row[window] = "Unknown"

        outcome = self.run_snapshot(self.changed_fixture(change))
        self.assertEqual(outcome.returncode, 0, outcome.stderr)
        self.assertIn("Ad sets: 13", outcome.stdout)
        self.assertIn("Unclassified attribution: 11 ad sets for this event", outcome.stdout)
        self.assertIn("Provisional yardstick: unavailable", outcome.stdout)
        self.assertNotIn("9925.00", outcome.stdout)

    def test_invalid_result_is_not_coerced_to_zero(self):
        def change(rows):
            rows[1][rows[0].index("Results")] = "unknown"

        outcome = self.run_snapshot(self.changed_fixture(change))
        self.assertEqual(outcome.returncode, 2)
        self.assertIn("Results", outcome.stderr)

    def test_currency_mismatch_is_rejected(self):
        outcome = self.run_snapshot(currency="USD")
        self.assertEqual(outcome.returncode, 2)
        self.assertIn("Amount spent (USD)", outcome.stderr)


if __name__ == "__main__":
    unittest.main()
