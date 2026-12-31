import importlib.util
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "package_skill.py"
SPEC = importlib.util.spec_from_file_location("package_skill", SCRIPT)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


class PackageSkillTests(unittest.TestCase):
    def test_frontmatter_is_valid(self):
        fields, errors = MODULE.read_frontmatter(MODULE.SKILL_DIR / "SKILL.md")
        self.assertEqual(errors, [])
        self.assertEqual(fields["name"], "internet-time-machine")

    def test_package_contains_skill_and_references(self):
        files, errors = MODULE.validate_package()
        self.assertEqual(errors, [])
        names = {path.relative_to(MODULE.SKILL_DIR).as_posix() for path in files}
        self.assertIn("SKILL.md", names)
        self.assertIn("references/global-milestones.md", names)
        self.assertIn("data/archive-content.json", names)
        self.assertIn("scripts/compare_eras.py", names)

    def test_tests_and_marketplace_copy_are_not_in_upload_zip(self):
        files, errors = MODULE.validate_package()
        self.assertEqual(errors, [])
        names = {path.relative_to(MODULE.SKILL_DIR).as_posix() for path in files}
        self.assertFalse(any(name.startswith("tests/") for name in names))
        self.assertFalse(any(name.startswith("marketplace/") for name in names))


if __name__ == "__main__":
    unittest.main()
