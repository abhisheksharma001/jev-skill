"""The skill's name is the same in the folder, SKILL.md, the plugin manifest and the evals file (S-32)."""
import json
import os
import re
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NAME = "decision-model"
SKILL = os.path.join(ROOT, "skills", NAME)


class TestLayout(unittest.TestCase):
    def test_one_skill_folder_with_the_new_name(self):
        self.assertEqual(sorted(d for d in os.listdir(os.path.join(ROOT, "skills")) if not d.startswith(".")
                                and not d.endswith("-workspace")), [NAME])

    def test_skill_md_name_matches_folder(self):
        with open(os.path.join(SKILL, "SKILL.md"), encoding="utf-8") as f:
            head = f.read().split("---")[1]
        self.assertEqual(re.search(r"^name:\s*(\S+)\s*$", head, re.M).group(1), NAME)

    def test_plugin_and_evals_use_the_same_name(self):
        with open(os.path.join(ROOT, ".claude-plugin", "plugin.json"), encoding="utf-8") as f:
            self.assertEqual(json.load(f)["name"], NAME)
        with open(os.path.join(SKILL, "evals", "evals.json"), encoding="utf-8") as f:
            self.assertEqual(json.load(f)["skill_name"], NAME)

    def test_pins_survive_the_rename(self):
        with open(os.path.join(SKILL, "SKILL.md"), encoding="utf-8") as f:
            text = f.read()
        self.assertIn('pinned_model: "jev-1.14.0"', text)
        self.assertIn("`jev-1.13.0` stays on `jev-1.13.0`", text)
        self.assertNotIn('pinned_model: "jev-latest"', text)


if __name__ == "__main__":
    unittest.main()
