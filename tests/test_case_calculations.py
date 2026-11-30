#!/usr/bin/env python3
"""Check that the three case CSVs still reproduce the figures in case.md."""

import csv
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


class CaseCalculationTests(unittest.TestCase):
    def test_sap_outputs_match_case(self):
        out = run_case("SAP SE", CASE_DIR / "sap" / "financial-data.csv",
                       "--receivables-metric", "trade_receivables")
        for expected in [
            "Revenue growth       = (36800.0/34176.0) - 1 = 7.7%",
            "Receivables growth   = (5790.0/6231.0) - 1 = -7.1%",
            "Gap                  = -14.8 pp",
            "No positive receivables excess under this revenue-growth proxy. Illustrative Receivables Loss Sensitivity: N/A.",
            "OCF / net profit = 9156.0/7326.0 = 1.25",
            "Selected Working-Capital Days Proxy (Two Annual Observations) = -21.2d to -9.8d (average-balance proxy; Receivables + Payables Proxy)",
            "Partial historical net liquidity = 1697.00 EUR million",
        ]:
            self.assertIn(expected, out)
        for forbidden in ["Conditional EBITDA effect", "EBITDA is overstated", "Illustrative Impairment Sensitivity"]:
            self.assertNotIn(forbidden, out)

    def test_lemonade_outputs_match_case(self):
        out = run_case("Lemonade, Inc.", CASE_DIR / "lemonade" / "financial-data.csv",
                       "--receivables-metric", "premiums_receivable")
        for expected in [
            "Revenue growth       = (737.9/526.5) - 1 = 40.2%",
            "Receivables growth   = (402.3/301.2) - 1 = 33.6%",
            "Gap                  = -6.6 pp",
            "Illustrative Receivables Loss Sensitivity: N/A.",
            "OCF / net profit = -16.5/-165.5 = 0.10",
            "Selected Working-Capital Days Proxy (Two Annual Observations): Not Quantifiable",
            "Partial historical net liquidity = 200.60 USD million",
        ]:
            self.assertIn(expected, out)

    def test_vipshop_outputs_match_case(self):
        out = run_case("Vipshop Holdings Limited", CASE_DIR / "vipshop" / "financial-data.csv",
                       "--receivables-metric", "trade_receivables")
        for expected in [
            "Revenue growth       = (105919.546/108420.832) - 1 = -2.3%",
            "Receivables growth   = (889.22/915.158) - 1 = -2.8%",
            "Gap                  = -0.5 pp",
            "Illustrative Receivables Loss Sensitivity: N/A.",
            "OCF / net profit = 7454.245/7242.49 = 1.03",
            "Selected Working-Capital Days Proxy (Two Annual Observations) = -45.1d to -36.2d (average-balance proxy; Inventory-inclusive Proxy)",
            "Partial historical net liquidity = 22318.63 CNY million",
        ]:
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
