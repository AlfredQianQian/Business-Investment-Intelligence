#!/usr/bin/env python3
"""CLI regression tests for the local chart generator."""

import importlib.util
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts" / "generate_charts.py"
SPEC = ROOT / "examples" / "sample_charts.json"


HAS_DEPS = all(importlib.util.find_spec(name) for name in ("matplotlib", "numpy"))


@unittest.skipUnless(HAS_DEPS, "matplotlib and numpy are required for generator CLI tests")
class GeneratorCliTests(unittest.TestCase):
    def run_script(self, *args, cwd=None):
        return subprocess.run(
            [sys.executable, str(SCRIPT), *args],
            cwd=cwd, capture_output=True, text=True,
        )

    def test_doctor_reports_runtime(self):
        result = self.run_script("--doctor")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("Python:", result.stdout)
        self.assertIn("Skill root:", result.stdout)
        self.assertIn("matplotlib:", result.stdout)
        self.assertIn("local PNG artifacts", result.stdout)

    def test_relative_spec_falls_back_to_skill_root(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "charts"
            # Run from an unrelated cwd with a relative spec path.
            result = self.run_script("examples/sample_charts.json", "-o", str(out), cwd=tmp)
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            self.assertEqual(len(list(out.glob("*.png"))), 5)

    def test_failed_chart_returns_nonzero(self):
        with tempfile.TemporaryDirectory() as tmp:
            bad = Path(tmp) / "bad.json"
            bad.write_text(
                json.dumps({"charts": [{"type": "unknown_type", "title": "Bad"}]}),
                encoding="utf-8",
            )
            result = self.run_script(str(bad), "-o", str(Path(tmp) / "out"))
            self.assertEqual(result.returncode, 1)
            self.assertIn("Failed 1", result.stdout)


if __name__ == "__main__":
    unittest.main()
