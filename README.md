# hsk-sentences-audio

[中文](README.zh-CN.md) | **English**

![A sentence from the dataset with pinyin above each word, an English gloss below, its translation, and waveforms of its normal and slow recordings](docs/cover-en.png)

[![npm](https://img.shields.io/npm/v/hsk-sentences-audio?color=c0392b)](https://www.npmjs.com/package/hsk-sentences-audio) [![PyPI](https://img.shields.io/pypi/v/hsk-sentences-audio?color=c0392b)](https://pypi.org/project/hsk-sentences-audio/) [![Data: CC BY-SA 4.0](https://img.shields.io/badge/data-CC%20BY--SA%204.0-6b6b6b)](ATTRIBUTION.md) [![Code: MIT](https://img.shields.io/badge/code-MIT-6b6b6b)](LICENSE)

9,931 Chinese sentences graded against the official HSK 3.0 standard (GF0025-2021), each with pinyin, an English translation, per-word glosses, grammar tags and two synthetic recordings. Plain JSON and MP3, for flashcards, shadowing, listening practice or SRS apps.

**[Browse the sentences](https://no7z.github.io/hsk-sentences-audio/)** · [Developer setup](https://no7z.github.io/hsk-sentences-audio/setup.html) · [npm](https://www.npmjs.com/package/hsk-sentences-audio) · [PyPI](https://pypi.org/project/hsk-sentences-audio/) · [Hugging Face](https://huggingface.co/datasets/no7z/hsk-sentences-audio)

## Quick start

```bash
npm install hsk-sentences-audio   # JavaScript / TypeScript
pip install hsk-sentences-audio   # Python
```

```js
import { loadSentences, filterSentences, audioUrl } from "hsk-sentences-audio";

const all = await loadSentences();
const cards = filterSentences(all, { level: 2, topic: "food", limit: 20 });
console.log(cards[0].chinese, audioUrl(cards[0], { speed: "slow" }));
```

```python
from hsk_sentences_audio import audio_url, iter_sentences

card = next(iter_sentences(level=2, topic="food"))
print(card["chinese"], audio_url(card, speed="slow"))
```

The loaders have no dependencies. They bundle the 21 MB JSON; audio (about 610 MB) is fetched by URL when you need it, from GitHub by default or from your own host.

## Browse it

[![The sentence browser, filtered to HSK 2 sentences about nature](docs/browser-preview-en.png)](https://no7z.github.io/hsk-sentences-audio/)

Search by hanzi, pinyin or English, and filter by authored level, 2025 exam vocabulary estimate, topic, sentence type and grammar point. Use it [online](https://no7z.github.io/hsk-sentences-audio/) or open `dist/index.html` offline.

The [developer setup page](https://no7z.github.io/hsk-sentences-audio/setup.html) (offline: `dist/setup.html`) exports SQL (SQLite/PostgreSQL/MySQL), CSV and Anki files, has Swift / TypeScript / Kotlin models to copy, and writes an LLM prompt with the full schema for an iOS SRS app, a FastAPI backend or a React practice page.

## What's inside

| Level | Sentences | Wordlist coverage | Out-of-level words |
|---|---|---|---|
| HSK 1 | 281 | 94% (478/506 words) | 0 |
| HSK 2 | 538 | 100% (750/750 words) | 0 |
| HSK 3 | 727 | 99% (950/953 words) | 0 |
| HSK 4 | 801 | 98% (956/972 words) | 0 |
| HSK 5 | 965 | 98% (1045/1059 words) | 0 |
| HSK 6 | 1042 | 99% (1112/1123 words) | 0 |
| HSK 7–9 (one combined band) | 5577 | 100% (5620/5620 spellings) | n/a* |
| **Total** | **9931** | — | — |

\* 7–9 is the top band, so there are no higher-level words to exclude. It is stored as `hsk_level: 7`, one combined band rather than a seventh level.

There are 19,862 MP3s, one normal and one slow per sentence.

Grading follows the official *Chinese Proficiency Grading Standards for International Chinese Language Education* (GF0025-2021, a.k.a. "HSK 3.0"): sentences at levels 1–6 **use only vocabulary from that level and below** (zero out-of-level words) while systematically covering that level's wordlist — both properties are machine-checkable with the validator in this repo, not just a claim. The advanced 7–9 band is the top of the standard, so there is no higher level to exclude; instead, words it uses that appear in no official list are reported in `docs/advanced-progress.json` for review, and no zero-OOV claim is made for it.

### Known limits

- **Glosses** are mostly dictionary glosses, not translations in context. At levels 1–6 they were read through word by word and the ambiguous words checked in their sentences; a gloss may still list more senses than the sentence uses. The 7–9 band matches glosses to the reading, but not always to the sense.
- **Audio** is synthetic. The advanced audio was screened with speech recognition and flagged sentences were re-synthesized; it has not been listened to sentence by sentence. The slow take is the normal take at 0.8× speed (about 24% longer), so it inherits that take's pronunciation and pace. At levels 1–6 the original PCM was mostly not kept, so most slow MP3s are made from the normal MP3. See the [slow-audio notes](docs/SLOW-AUDIO-20261117.md).
- **Advanced vocabulary**: words that appear in no official list still need review, and four grammar points (sentence groups) cannot be shown by single sentences. See the [grammar coverage audit](docs/advanced-grammar-coverage.md) and [advanced progress](docs/ADVANCED-2021.md).

## What a record looks like

One record from `dist/sentences.json`, abridged:

```json
{
  "id": "hsk1-0002",
  "hsk_level": 1,
  "topic": "greetings",
  "sentence_type": "statement",
  "chinese": "你好，很高兴认识你。",
  "traditional": "你好，很高興認識你。",
  "pinyin": "nǐ hǎo hěn gāo xìng rèn shi nǐ",
  "pinyin_numbered": "ni3 hao3 hen3 gao1 xing4 ren4 shi5 ni3",
  "translation": { "en": "Hello, nice to meet you." },
  "tokens": [
    { "word": "很",   "pinyin": "hěn",     "gloss_en": "very; quite" },
    { "word": "高兴", "pinyin": "gāo xìng", "gloss_en": "happy; glad" },
    { "word": "认识", "pinyin": "rèn shi",  "gloss_en": "to know; to recognize" }
  ],
  "grammar_tags": ["1-09"],
  "audio": { "normal": "audio/hsk1-0002.mp3", "slow": "audio/hsk1-0002_slow.mp3" },
  "audio_meta": { "engine": "cosyvoice2-0.5B", "voice": "zh-female-studio",
                  "license": "Apache-2.0", "sample_rate": 24000,
                  "slow_method": "ffmpeg-atempo", "slow_speed": 0.8, "synthesis_speed": 1.0 }
}
```

Field notes:

- **pinyin / tokens.pinyin** — neutral tones handled (认识 = rèn **shi**), context-sensitive polyphones (要 = yào), erhua (哪儿 = nǎr); sentence-level pinyin is guaranteed consistent with per-token pinyin
- **exam_vocab_level_2025** — optional vocabulary estimate using the 2025 HSK examination syllabus: the highest token level, with recognition-character fallback for unlisted words. Values 1–6, `7` for the **combined 7–9 band**, or `null` if the tables are unavailable, no Han text can be graded, or any fallback Han character is unlisted. This is **not an official sentence/exam grade**: grammar, context and word senses are not assessed; homographs use their lowest listed word level. The original `hsk_level` remains the GF0025-2021 authored level. Build with `pip install -r requirements-exam.txt` (reviewed third-party [hsk30](https://pypi.org/project/hsk30/), pinned to 0.3.0); its absence does not prevent the text pipeline from running.
- **topic** — 23 categories (greetings / family / time / food / transport / health…)
- **sentence_type** — statement / question / imperative
- **grammar_tags** — official grammar-point IDs (e.g. `"1-09"` = 【一09】 degree adverbs); the full registry with official categories, levels and example sentences lives in `data/grammar_points.json`
- **audio** — normal + slow MP3s, synthesized locally (CosyVoice2, Apache-2.0) with onset-denoise post-processing; freely redistributable with the dataset
- Advanced (7–9) slow audio uses native-speed PCM followed by `atempo=0.8`, selected through a matched listening comparison. Level 1–6 audio predates that method. See [slow-audio investigation](docs/SLOW-AUDIO-20261117.md).

## More ways to get the data

- [`dist/sentences.json`](dist/sentences.json) and [`dist/audio/`](dist/audio) in this repository
- Loader sources: [`packages/npm`](packages/npm), [`packages/python`](packages/python)
- Minimal React integration: [`examples/react`](examples/react)
- Hugging Face dataset card and exporter: [`huggingface`](huggingface) and `python scripts/export_huggingface.py`
- Release commands for maintainers: [`RELEASING.md`](RELEASING.md)

## Build from source

```bash
# 1. Text-pipeline dependencies
pip install -r requirements.txt

# 2. Download CC-CEDICT and the official HSK wordlists / grammar texts
python scripts/download_cedict.py
python scripts/download_hsk.py

# 3. Text-only build (proofread pinyin/segmentation, no TTS needed)
python build.py --level 1 --no-audio

# 4. Grading validation: out-of-level words + wordlist coverage
python scripts/hsk_validate.py --level 1

# 5. Audio synthesis (install CosyVoice separately, set COSYVOICE_REPO)
python scripts/make_reference.py     # generate the reference voice (once)
python build.py --level 1            # full build (resume-safe)
```

A machine with an NVIDIA GPU can handle audio synthesis alone (4–8× faster than CPU): `scripts/synth_audio.py` reads `dist/sentences.json` and fills in missing audio (resume-safe, auto CUDA/CPU), fully decoupled from the text pipeline.

## Quality machinery

- **Grading validation** (`scripts/hsk_validate.py`): word-by-word checks against the official wordlists — containment (flags any word above the target level; goal is zero) and coverage (share of the target level's wordlist used). "Conforms to HSK level X" is a number you can reproduce, not a slogan
- **Grammar-point registry** (`data/grammar_points.json`): all 413 official grammar points across levels 1–6 (ID / level / category / examples), 70 of them with automatic detection rules; the rules are protected by the regression suite in `scripts/test_grammar_rules.py` (every historical false positive is a permanent negative case)
- **Pinyin**: pypinyin for sentence-level context + CC-CEDICT-seeded bulk corrections for neutral tones/erhua + a manual override layer (`data/overrides.json`, plus `data/advanced_overrides.json` for the 7–9 band); audio is synthesized from the same Chinese text by CosyVoice's own G2P, so polyphone readings in audio are checked by ASR screening and listening, not by the pinyin field
- **Segmentation**: jieba (HMM off) + re-splitting against the full HSK wordlist (automatically breaks up spurious merges like 坐地铁/很漂亮) + an exception table
- **Audio**: CosyVoice2-0.5B synthesized locally with a studio female reference voice; onset transients trimmed + fade-in. Synthetic voice — downstream apps should disclose it as such, per common practice
- **Review flow**: builds auto-flag polyphones/out-of-dictionary tokens (`dist/review_flags.txt`) → human confirms → fixes settle into `data/overrides.json`, applied forever after

## Adding sentences

Edit `data/sentences/hsk<level>.yaml`; each sentence needs only three fields:

```yaml
- { chinese: "你好，很高兴认识你。", en: "Hello, nice to meet you.", grammar: ["很 + adj"] }
```

Pinyin, traditional characters, segmentation, glosses, topic, sentence type, grammar tags and audio are all generated by the pipeline; run the validator once to confirm zero out-of-level words.

## Independent exam vocabulary estimates

The existing `hsk_level` keeps its GF0025-2021 meaning. The additive
`exam_vocab_level_2025` is a vocabulary-only estimate against the 2025 exam
syllabus; `7` means the combined 7–9 band, not an individual seventh level.
It does not assess grammar or disambiguate senses/POS. Older records may omit
it; unavailable or incomplete estimates are `null`.

JavaScript: `filterSentences(records, { examVocabLevel: 3 })`.
Python: `iter_sentences(exam_vocab_level=3)`.
Both filters may be combined with the existing authored-level filter.

Maintainers can backfill canonical data without changing existing fields or
regenerating audio:

```bash
python -m pip install -r requirements-exam.txt
python scripts/enrich_exam_levels.py --write
python scripts/enrich_exam_levels.py
python scripts/build_web.py
```

The validation command fails on stale data/metadata or an unreviewed table
package version. Run it after rebuilding sentences. See
`dist/exam_vocab_metadata.json` and `ATTRIBUTION.md` in the source repository.

## Grammar interface languages

The browser provides English category names, teaching labels and explanations
for every grammar point used by the current dataset. The official Chinese
terms and stable grammar IDs remain in `data/grammar_points.json`; English
teaching translations live separately in `data/grammar_i18n_en.json` and are
not official English terminology. Tooltips retain the Chinese source and ID.
Grammar search accepts English, Chinese and IDs in either interface language.
When adding a new tagged grammar point, add its English label and explanation;
the web build rejects missing translations for points actually used in data.

## License

- **Code**: MIT (see `LICENSE`)
- **Dataset (`dist/`)**: CC-BY-SA 4.0 (glosses and per-word pinyin contain CC-CEDICT-derived content; audio synthesized with Apache-2.0 CosyVoice2)
- Full sources and attribution in [ATTRIBUTION.md](ATTRIBUTION.md)
