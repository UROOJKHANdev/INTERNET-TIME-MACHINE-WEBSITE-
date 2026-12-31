import importlib.util
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("validate_archive", ROOT / "scripts" / "validate_archive.py")
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)
DATA = json.loads((ROOT / "data" / "archive-content.json").read_text(encoding="utf-8"))


class ArchiveInventoryTests(unittest.TestCase):
    def test_full_matrix_has_66_records(self):
        self.assertEqual(len(DATA["eras"]), 66)
        self.assertEqual(MODULE.validate(DATA), [])

    def test_future_years_are_never_factual(self):
        future = [row for row in DATA["eras"] if row["year"] >= 2030]
        self.assertEqual(len(future), 22)
        self.assertTrue(all(row["content_status"] == "explicitly-speculative" for row in future))

    def test_placeholder_categories_are_marked(self):
        placeholders = {"Daily Life", "Digital Culture", "Online Services"}
        rows = [row for row in DATA["eras"] if row["category"] in placeholders]
        self.assertEqual(len(rows), 18)
        self.assertTrue(all(row["content_origin"] == "generic-frontend-fallback" for row in rows))

    def test_duplicate_record_is_rejected(self):
        altered = dict(DATA)
        altered["eras"] = DATA["eras"] + [DATA["eras"][0]]
        self.assertTrue(any("expected 66" in error or "duplicate" in error for error in MODULE.validate(altered)))

    def test_historical_copy_is_not_mislabeled_as_verified_research(self):
        historical = [row for row in DATA["eras"] if row["year"] < 2030]
        self.assertTrue(all(row["content_status"] != "verified-historical-claim" for row in historical))


if __name__ == "__main__":
    unittest.main()
