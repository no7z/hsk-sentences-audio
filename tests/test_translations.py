import json
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
# Drafting stand-ins that once shipped as translations: "placeholder", "placeholder-p3", "PH".
STAND_IN = re.compile(r"^\W*(ph|todo|tbd|tba|fixme|xxx)\W*$|^\W*placeholder([-_ ]?\w*\d+)?\W*$", re.IGNORECASE)
HANZI = re.compile(r"[\u3400-\u9fff]")
# 门上贴着“福”: the sentence is about the character itself.
HANZI_ALLOWED = {"hsk3-0620"}
YAML_EN = re.compile(r'^\s*- \{ chinese: .*?\ben: "((?:[^"\\]|\\.)*)"', re.MULTILINE)


class TranslationTest(unittest.TestCase):
    def test_stand_in_pattern(self):
        for text in ("placeholder", "placeholder-p1", "placeholder-q12", "Placeholder.", "PH", "TODO"):
            self.assertTrue(STAND_IN.match(text), text)
        for text in ("Help!", "The form shows a placeholder.", "Placeholder text is grey."):
            self.assertFalse(STAND_IN.match(text), text)

    def test_published_translations_are_real(self):
        records = json.loads((ROOT / "dist/sentences.json").read_text(encoding="utf-8"))
        problems = [(r["id"], r["translation"]["en"]) for r in records
                    if not r["translation"]["en"].strip() or STAND_IN.match(r["translation"]["en"])]
        self.assertEqual(problems, [])

    def test_published_translations_have_no_untranslated_hanzi(self):
        records = json.loads((ROOT / "dist/sentences.json").read_text(encoding="utf-8"))
        problems = [(r["id"], r["translation"]["en"]) for r in records
                    if r["id"] not in HANZI_ALLOWED and HANZI.search(r["translation"]["en"])]
        self.assertEqual(problems, [])

    def test_levels_1_to_6_sources_are_real(self):
        total, problems = 0, []
        for path in sorted((ROOT / "data/sentences").glob("hsk[1-6].yaml")):
            found = YAML_EN.findall(path.read_text(encoding="utf-8"))
            total += len(found)
            problems += [(path.name, en) for en in found if not en.strip() or STAND_IN.match(en)]
        self.assertEqual(total, 4354)
        self.assertEqual(problems, [])


if __name__ == "__main__":
    unittest.main()
