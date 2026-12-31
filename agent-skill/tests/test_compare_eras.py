"""Unit tests for the Internet Time Machine comparison helper."""
import subprocess
import sys
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "compare_eras.py"


class CompareErasTests(unittest.TestCase):
    def run_script(self, *args):
        return subprocess.run(
            [sys.executable, str(SCRIPT), *args],
            capture_output=True,
            text=True,
            check=False,
        )

    def test_valid_historical_comparison(self):
        result = self.run_script("1990", "2020", "--topic", "Internet", "--region", "Pakistan")
        self.assertEqual(result.returncode, 0)
        self.assertIn("Earlier era: 1990", result.stdout)
        self.assertIn("Later era: 2020", result.stdout)
        self.assertIn("Geography: Pakistan", result.stdout)

    def test_future_years_are_labeled_as_scenarios(self):
        result = self.run_script("2020", "2050")
        self.assertEqual(result.returncode, 0)
        self.assertIn("Future years are scenarios", result.stdout)

    def test_same_year_is_rejected(self):
        result = self.run_script("2020", "2020")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("Choose two different years", result.stderr)

    def test_unsupported_year_is_rejected(self):
        result = self.run_script("1995", "2020")
        self.assertNotEqual(result.returncode, 0)


if __name__ == "__main__":
    unittest.main()
