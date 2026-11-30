import json
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
CROSS_REFERENCE = re.compile(r"^(used (in|for) |see |erhua form|abbr\. for |(old |archaic )?variant of )")
# 李主任 and 王先生: the word really is a surname in the sentence.
SURNAMES = {("hsk3-0005", "李"), ("hsk4-0418", "王")}


class LegacyGlossTest(unittest.TestCase):
    def test_levels_1_to_6_have_real_glosses(self):
        records = json.loads((ROOT / "dist/sentences.json").read_text(encoding="utf-8"))
        problems = []
        for r in records:
            if r["hsk_level"] > 6:
                continue
            for t in r["tokens"]:
                gloss = t["gloss_en"]
                surname = gloss.lower().startswith("surname ") and not gloss.startswith("surname and given name")
                if not gloss or CROSS_REFERENCE.match(gloss) or (
                        surname and (r["id"], t["word"]) not in SURNAMES):
                    problems.append((r["id"], t["word"], gloss))
        self.assertEqual(problems, [])


class GlossPrecedenceTest(unittest.TestCase):
    def test_sentence_then_reading_then_word_then_dictionary(self):
        try:
            from build import token_gloss
        except ImportError:
            self.skipTest("Text pipeline dependencies are optional in loader-only CI")

        class Dictionary:
            def gloss_for(self, word, pinyin):
                return "dictionary"

        overrides = {"看|kān": "to look after", "看": "to look"}
        args = (overrides, Dictionary())
        self.assertEqual(token_gloss("家", "jiā", 2, {"家#2": "classifier"}, *args), "classifier")
        self.assertEqual(token_gloss("家", "jiā", 1, {"家#2": "classifier"}, *args), "dictionary")
        self.assertEqual(token_gloss("看", "kān", 1, {"看": "here"}, *args), "here")
        self.assertEqual(token_gloss("看", "kān", 1, {}, *args), "to look after")
        self.assertEqual(token_gloss("看", "kàn", 1, {}, *args), "to look")


if __name__ == "__main__":
    unittest.main()
