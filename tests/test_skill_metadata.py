import json
import re
import unittest
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILL_NAME = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")
# The generator emits a portable two-field YAML mapping and JSON-quotes the string.
FRONT_MATTER = re.compile(r'^---\nname: ([^\n]+)\ndescription: ("[^\n]*")\n---\n')
EXPECTED_KINDS = {
    "meme-request": True,
    "plain-request": True,
    "meme-mention": False,
    "near-miss": False,
}


class SkillMetadataTests(unittest.TestCase):
    def test_all_skill_front_matter_matches_source(self):
        packs = json.loads((ROOT / "skills-data.json").read_text(encoding="utf-8"))
        paths = set()
        for pack in packs:
            for slug, _title, _desc, _prompt, _body, _example, description in pack["items"]:
                path = ROOT / "plugins" / pack["id"] / "skills" / slug / "SKILL.md"
                with self.subTest(skill=slug):
                    self.assertNotIn(path, paths)
                    paths.add(path)
                    match = FRONT_MATTER.match(path.read_text(encoding="utf-8"))
                    self.assertIsNotNone(match)
                    name, quoted_desc = match.groups()
                    self.assertEqual(name, path.parent.name)
                    self.assertIsNotNone(SKILL_NAME.fullmatch(name))
                    self.assertLessEqual(len(name), 64)
                    actual = json.loads(quoted_desc)
                    self.assertTrue(0 < len(actual.strip()) <= 1024)
                    self.assertEqual(actual, description)
        self.assertEqual(paths, set((ROOT / "plugins").glob("*/skills/*/SKILL.md")))

    def test_trigger_matrix_covers_each_skill(self):
        packs = json.loads((ROOT / "skills-data.json").read_text(encoding="utf-8"))
        names = {item[0] for pack in packs for item in pack["items"]}
        cases = json.loads((ROOT / "tests/trigger_cases.json").read_text(encoding="utf-8"))
        for case in cases:
            with self.subTest(prompt=case["prompt"]):
                self.assertIn(case["skill"], names)
                self.assertTrue(case["prompt"].strip())
                self.assertIs(case["should_trigger"], EXPECTED_KINDS[case["kind"]])
        self.assertEqual(
            Counter((case["skill"], case["kind"]) for case in cases),
            Counter((name, kind) for name in names for kind in EXPECTED_KINDS),
        )
        self.assertEqual(len({case["prompt"] for case in cases}), len(cases))


if __name__ == "__main__":
    unittest.main()
