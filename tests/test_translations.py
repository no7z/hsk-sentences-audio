import json
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
# Drafting stand-ins that once shipped as translations: "placeholder", "placeholder-p3", "PH".
# "PH" is matched by case so that a sentence about pH is not flagged.
STAND_IN = re.compile(
    r"^\W*(PH\W*$|(?i:placeholder)([-_ ]?\w*\d+)?\W*$|(?i:todo|tbd|tba|fixme|xxx)\b)")
# Unified ideographs, extension A, compatibility ideographs, and the supplementary planes 2 and 3.
HANZI = re.compile("[〇㐀-䶿一-鿿豈-﫿\U00020000-\U0003ffff]")
# 门上贴着“福”: the sentence is about the character itself, so it may appear exactly as listed.
HANZI_ALLOWED = {"hsk3-0620": ["福"]}


def is_bad(sentence_id, text):
    return (not isinstance(text, str) or not text.strip() or bool(STAND_IN.match(text))
            or HANZI.findall(text) != HANZI_ALLOWED.get(sentence_id, []))


class TranslationTest(unittest.TestCase):
    def test_checker(self):
        for text in (None, "", "\t\n", "placeholder", "placeholder-p1", "placeholder-q12", "Placeholder.",
                     "PH", "PH.", "TODO", "TODO: translate this", "The exam is近.", "A 𠮷 sign.", "Compat 豈."):
            self.assertTrue(is_bad("hsk1-0001", text), text)
        for text in ("Help!", "pH.", "The form shows a placeholder.", "Placeholder text is grey."):
            self.assertFalse(is_bad("hsk1-0001", text), text)
        self.assertFalse(is_bad("hsk3-0620", "There's a 福 on the door."))
        for text in ("There's a 福 on the 门.", "福 福", "There's a character on the door."):
            self.assertTrue(is_bad("hsk3-0620", text), text)

    def test_published_translations_are_real(self):
        records = json.loads((ROOT / "dist/sentences.json").read_text(encoding="utf-8"))
        problems = [(r["id"], r["translation"]["en"]) for r in records if is_bad(r["id"], r["translation"]["en"])]
        self.assertEqual(problems, [])

    def test_source_translations_are_real_and_match_published(self):
        try:
            import yaml
        except ImportError:
            self.skipTest("Text pipeline dependencies are optional in loader-only CI")
        loader = getattr(yaml, "CSafeLoader", yaml.SafeLoader)
        records = json.loads((ROOT / "dist/sentences.json").read_text(encoding="utf-8"))
        published = {r["id"]: (r["chinese"], r["translation"]["en"]) for r in records}
        source = {}
        for path in sorted((ROOT / "data/sentences").glob("hsk[1-7].yaml")):
            sentences = yaml.load(path.read_text(encoding="utf-8"), Loader=loader)["sentences"]
            for n, s in enumerate(sentences, 1):
                source[f"{path.stem}-{n:04d}"] = (s["chinese"], s.get("en"))
        problems = [(i, en) for i, (_, en) in source.items() if is_bad(i, en)]
        self.assertEqual(problems, [])
        self.assertEqual(source.keys(), published.keys())
        self.assertEqual([i for i in source if source[i] != published[i]], [])


if __name__ == "__main__":
    unittest.main()
