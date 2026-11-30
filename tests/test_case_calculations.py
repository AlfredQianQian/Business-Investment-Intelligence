#!/usr/bin/env python3
"""Check case calculator output against the Reproduction checks blocks in case.md."""

import csv
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CASE_DIR = ROOT / "case-studies" / "01-public-company-qoe"
SCRIPT = CASE_DIR / "calculations.py"


def run_case(company, data, *extra):
    cmd = [
        sys.executable,
        str(SCRIPT),
        "--company", company,
        "--data", str(data),
        "--period", "FY2025",
        *extra,
    ]
    return subprocess.run(cmd, capture_output=True, text=True, check=True).stdout


def expected_lines_from_case(company):
    text = (CASE_DIR / company / "case.md").read_text(encoding="utf-8")
    match = re.search(
        r"^## Reproduction checks\s*$.*?```text\s*$(.*?)```",
        text, re.M | re.S,
    )
    if not match:
        raise AssertionError(f"No Reproduction checks block in {company}/case.md")
    lines = [line.strip() for line in match.group(1).splitlines() if line.strip()]
    if not lines:
        raise AssertionError(f"Empty Reproduction checks block in {company}/case.md")
    return lines


class CaseCalculationTests(unittest.TestCase):
    def test_sap_outputs_match_case(self):
        out = run_case("SAP SE", CASE_DIR / "sap" / "financial-data.csv",
                       "--receivables-metric", "trade_receivables")
        for expected in expected_lines_from_case("sap"):
            self.assertIn(expected, out)
        for forbidden in ["Conditional EBITDA effect", "EBITDA is overstated", "Illustrative Impairment Sensitivity"]:
            self.assertNotIn(forbidden, out)
        # SAP has a negative receivables deviation, so no calculated loss amount may appear.
        self.assertNotIn("Illustrative Receivables Loss Sensitivity =", out)

    def test_lemonade_outputs_match_case(self):
        out = run_case("Lemonade, Inc.", CASE_DIR / "lemonade" / "financial-data.csv",
                       "--receivables-metric", "premiums_receivable")
        for expected in expected_lines_from_case("lemonade"):
            self.assertIn(expected, out)

    def test_vipshop_outputs_match_case(self):
        out = run_case("Vipshop Holdings Limited", CASE_DIR / "vipshop" / "financial-data.csv",
                       "--receivables-metric", "trade_receivables")
        for expected in expected_lines_from_case("vipshop"):
            self.assertIn(expected, out)

    def test_positive_deviation_produces_sensitivity_only_with_rate(self):
        header = ["metric", "period", "value", "currency", "unit",
                  "consolidation_scope", "source_id", "value_type",
                  "statement_class", "evidence_gap", "notes"]
        rows = [
            ["revenue", "FY2024", "100", "USD", "million", "consolidated", "S001", "Disclosed", "Verified Fact", "Closed", "test"],
            ["revenue", "FY2025", "110", "USD", "million", "consolidated", "S001", "Disclosed", "Verified Fact", "Closed", "test"],
            ["trade_receivables", "FY2024", "50", "USD", "million", "consolidated", "S001", "Disclosed", "Verified Fact", "Closed", "test"],
            ["trade_receivables", "FY2025", "60", "USD", "million", "consolidated", "S001", "Disclosed", "Verified Fact", "Closed", "test"],
        ]
        with tempfile.TemporaryDirectory() as tmp:
            data = Path(tmp) / "positive.csv"
            with data.open("w", newline="", encoding="utf-8") as fh:
                writer = csv.writer(fh)
                writer.writerow(header)
                writer.writerows(rows)

            without_rate = run_case("Positive Test", data)
            self.assertIn("Positive receivables deviation: 5.00 USD million", without_rate)
            self.assertIn("Illustrative Receivables Loss Sensitivity: NOT CALCULATED. An explicit assumption is required.", without_rate)
            self.assertNotIn("Illustrative Receivables Loss Sensitivity =", without_rate)

            with_rate = run_case("Positive Test", data, "--uncollectible-rate", "0.2")
            self.assertIn("Illustrative Receivables Loss Sensitivity = 5.00 x 20.0% = 1.00 USD million", with_rate)
            self.assertIn("This mechanical sensitivity does not establish actual uncollectibility, an allowance shortfall, EBITDA overstatement, or a QoE adjustment.", with_rate)
            self.assertNotIn("NOT an EBITDA adjustment", with_rate)

    def test_csv_uses_three_evidence_axes(self):
        allowed_types = {"", "Disclosed", "Derived", "Assumption"}
        allowed_classes = {"", "Verified Fact", "Company Claim", "Analytical Hypothesis"}
        allowed_gaps = {"", "Open", "Closed", "Not obtainable"}
        for company in ["sap", "lemonade", "vipshop"]:
            data = CASE_DIR / company / "financial-data.csv"
            with data.open(newline="", encoding="utf-8-sig") as fh:
                rows = list(csv.DictReader(fh))
            self.assertTrue(rows)
            for row in rows:
                self.assertIn(row["value_type"], allowed_types)
                self.assertIn(row["statement_class"], allowed_classes)
                self.assertIn(row["evidence_gap"], allowed_gaps)
                has_value = bool(row["value"].strip())
                if has_value:
                    self.assertEqual(row["value_type"], "Disclosed")
                    self.assertEqual(row["statement_class"], "Verified Fact")
                    self.assertEqual(row["evidence_gap"], "Closed")
                else:
                    self.assertEqual(row["value_type"], "")
                    self.assertEqual(row["statement_class"], "")
                    self.assertIn(row["evidence_gap"], {"Open", "Not obtainable"})

    def test_invalid_rate_is_rejected(self):
        cmd = [sys.executable, str(SCRIPT), "--company", "Invalid",
               "--data", str(CASE_DIR / "sap" / "financial-data.csv"),
               "--uncollectible-rate", "1.5"]
        result = subprocess.run(cmd, capture_output=True, text=True)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("must be between 0 and 1", result.stderr)


if __name__ == "__main__":
    unittest.main()
