# hsk-sentences-audio

**中文** | [English](README.md)

![数据集中的一句话：每个词上方是拼音、下方是英文词义，附整句翻译和常速、慢速录音的波形](docs/cover-zh.png)

[![npm](https://img.shields.io/npm/v/hsk-sentences-audio?color=c0392b)](https://www.npmjs.com/package/hsk-sentences-audio) [![PyPI](https://img.shields.io/pypi/v/hsk-sentences-audio?color=c0392b)](https://pypi.org/project/hsk-sentences-audio/) [![Data: CC BY-SA 4.0](https://img.shields.io/badge/data-CC%20BY--SA%204.0-6b6b6b)](ATTRIBUTION.md) [![Code: MIT](https://img.shields.io/badge/code-MIT-6b6b6b)](LICENSE)

9,931 个中文句子，按官方 HSK 3.0 标准（GF0025-2021）分级，每句带拼音、英文翻译、逐词词义、语法点标注和两段合成音频。数据是普通的 JSON 加 MP3，可用于闪卡、跟读、听力和 SRS 应用。

**[在线浏览句子](https://no7z.github.io/hsk-sentences-audio/)** · [开发者接入](https://no7z.github.io/hsk-sentences-audio/setup.html) · [npm](https://www.npmjs.com/package/hsk-sentences-audio) · [PyPI](https://pypi.org/project/hsk-sentences-audio/) · [Hugging Face](https://huggingface.co/datasets/no7z/hsk-sentences-audio)

## 快速开始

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

两个加载器都没有依赖，自带 20 MB 的 JSON；音频（约 610 MB）用到时才按 URL 获取，默认来自 GitHub，也可以换成你自己的地址。

## 在线浏览

[![筛选到 HSK 2 自然动物主题的句子浏览页](docs/browser-preview-zh.png)](https://no7z.github.io/hsk-sentences-audio/)

可按汉字、拼音或英文搜索，并按原编排等级、2025 考试词汇估算、主题、句型和语法点筛选。可以[在线使用](https://no7z.github.io/hsk-sentences-audio/)，也可以离线打开 `dist/index.html`。

[开发者接入页](https://no7z.github.io/hsk-sentences-audio/setup.html)（离线：`dist/setup.html`）可以导出 SQL（SQLite/PostgreSQL/MySQL）、CSV 和 Anki 文件，提供可复制的 Swift / TypeScript / Kotlin 数据模型，还能为 iOS SRS 应用、FastAPI 后端或 React 练习页生成带完整 schema 的 LLM 提示词。

## 数据规模

| 等级 | 句子数 | 词表覆盖 | 超纲词 |
|---|---|---|---|
| HSK 1 | 281 | 94%（478/506 词） | 0 |
| HSK 2 | 538 | 100%（750/750 词） | 0 |
| HSK 3 | 727 | 99%（950/953 词） | 0 |
| HSK 4 | 801 | 98%（956/972 词） | 0 |
| HSK 5 | 965 | 98%（1045/1059 词） | 0 |
| HSK 6 | 1042 | 99%（1112/1123 词） | 0 |
| HSK 7–9（合并档） | 5577 | 100%（5620/5620 种字形） | 不适用* |
| **合计** | **9931 句** | — | — |

\* 7–9 是最高档，没有更高等级可排除。存储值为 `hsk_level: 7`，表示合并档，不是单独的七级。

音频共 19,862 个 MP3，每句常速、慢速各一个。

分级依据《国际中文教育中文水平等级标准》（GF0025-2021，即「HSK 3.0」）。1–6 级的句子**只使用该级及以下的词汇**（零超纲），并系统覆盖该级词表，两项都可用仓库内的校验器复核。7–9 高等档用到的表外词列在 `docs/advanced-progress.json` 待审，不作零超纲声明。

### 已知限制

- **词义**多为词典释义，不是逐句翻译。1–6 级已逐词核对，有歧义的词按句子核对过，但一条释义仍可能列出句中没用到的义项。7–9 档按读音匹配词义，但不一定贴合句中的义项。
- **音频**是合成语音。高等音频用语音识别筛查过，标记出的句子已重新合成，但没有逐句人工听审。慢速由常速按 0.8 倍降速得到（约长 24%），发音和快慢随常速而定。1–6 级大多没有留下原始 PCM，慢速多由常速 MP3 转制。见[慢速音频说明](docs/SLOW-AUDIO-20261117.md)。
- **高等词汇**：不在任何官方词表里的词仍待审核；4 个句群类语法点无法用单句体现。见[语法覆盖审计](docs/advanced-grammar-coverage.md)和[高等档进度](docs/ADVANCED-2021.md)。

## 数据长什么样

`dist/sentences.json` 中的一条记录（有删节）：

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

字段说明：

- **pinyin / tokens.pinyin** — 处理过轻声（认识 = rèn **shi**）、上下文多音字（要 = yào）、儿化（哪儿 = nǎr）；整句拼音与逐词拼音保证一致
- **exam_vocab_level_2025** — 按 2025 年 HSK 考试大纲估算的词汇等级：取分词结果中的最高词汇等级，未收录词退回按认读字等级计算。值为 1–6，`7` 表示 **7–9 级合并档**；缺少词表、没有可分级汉字或回退时存在未收录汉字则为 `null`。这**不是官方认定的句子／考试等级**：不判断语法、语境或词义，同形词取最低收录等级。原 `hsk_level` 仍表示按 GF0025-2021 编排的等级。构建时另装 `pip install -r requirements-exam.txt`（已核对的第三方 [hsk30](https://pypi.org/project/hsk30/)，固定 0.3.0）；不安装也可运行原文本管线。
- **topic** — 23 个分类（问候礼貌 / 家庭 / 时间日期 / 饮食 / 出行交通 / 健康身体…）
- **sentence_type** — 陈述句 / 疑问句 / 祈使句
- **grammar_tags** — 官方语法点编号（如 `"1-09"` =【一09】程度副词），对照表见 `data/grammar_points.json`（含官方分类、等级、例句）
- **audio** — 常速 + 慢速 MP3，本地合成（CosyVoice2，Apache-2.0），已做去杂音后处理，可随数据集自由再分发
- 高等（7–9）慢速音频由原生常速 PCM 加 `atempo=0.8` 降速得到，经对照试听选定；1–6 级音频早于这一做法。见[慢速音色排查](docs/SLOW-AUDIO-20261117.md)。

## 其他获取方式

- 本仓库的 [`dist/sentences.json`](dist/sentences.json) 和 [`dist/audio/`](dist/audio)
- 加载器源码：[`packages/npm`](packages/npm)、[`packages/python`](packages/python)
- 最小 React 接入示例：[`examples/react`](examples/react)
- Hugging Face 数据集说明与导出脚本：[`huggingface`](huggingface)、`python scripts/export_huggingface.py`
- 维护者发布命令：[`RELEASING.md`](RELEASING.md)

## 从源码构建

```bash
# 1. 文本管线依赖
pip install -r requirements.txt

# 2. 下载 CC-CEDICT 词典与官方 HSK 词表/语法点原文
python scripts/download_cedict.py
python scripts/download_hsk.py

# 3. 只出文本数据（校对拼音/分词，无需 TTS）
python build.py --level 1 --no-audio

# 4. 分级校验：超纲词 + 词表覆盖率
python scripts/hsk_validate.py --level 1

# 5. 音频合成（需另装 CosyVoice，设 COSYVOICE_REPO 后）
python scripts/make_reference.py     # 生成参考音色（一次性）
python build.py --level 1            # 全量构建（断点续跑）
```

有 NVIDIA 显卡的机器可以只负责音频合成（约 4-8 倍于 CPU）：`scripts/synth_audio.py` 只读 `dist/sentences.json` 补齐缺失音频（断点续跑，自动 CUDA/CPU），与文本管线完全解耦。

## 质量机制

- **分级校验**（`scripts/hsk_validate.py`）：按官方词表逐词检查——containment（报出任何高于目标级的词，目标零超纲）与 coverage（目标级词表覆盖率），"符合 HSK X 级"是能跑出数字的属性
- **语法点注册表**（`data/grammar_points.json`）：官方一至六级全部 413 个语法点（编号/等级/分类/例句），其中 70 个带自动检测规则；规则由 `scripts/test_grammar_rules.py` 的回归测试保护（历史误报均固化为负例）
- **拼音**：pypinyin 提供句级上下文 + CC-CEDICT 批量播种轻声/儿化修正 + 人工 override 层（`data/overrides.json`，高等另有 `data/advanced_overrides.json`）；音频由 CosyVoice 自己的 G2P 读同一份中文文本，多音字读音靠识别筛查和试听核对，不由拼音字段决定
- **分词**：jieba（HMM 关闭）+ HSK 全级词表回拆（自动拆开"坐地铁/很漂亮"类粘连）+ 例外表
- **音频**：CosyVoice2-0.5B 本地合成，录音棚女声音色，开头瞬态裁除 + 淡入；合成语音（synthetic voice），下游使用建议照惯例标注
- **审核流**：构建时自动标红多音字/未收录词（`dist/review_flags.txt`）→ 人工确认 → 修正沉淀进 `data/overrides.json`，一次生效永久复用

## 新增句子

编辑 `data/sentences/hsk<level>.yaml`，每句只需三个字段：

```yaml
- { chinese: "你好，很高兴认识你。", en: "Hello, nice to meet you.", grammar: ["很 + adj"] }
```

拼音、繁体、分词、词义、主题、句型、语法点、音频全部由管线自动生成；跑一遍校验器确认零超纲即可。

## 两套分级独立使用

原 `hsk_level` 保持 GF0025-2021 编排口径；新增 `exam_vocab_level_2025`
仅估算 2025 考试大纲的词汇等级，不判断语法、语境、词义或词性。
`7` 表示 7–9 合并档；旧数据可能没有该字段，无法完整估算时为 `null`。
JavaScript 用 `filterSentences(records, { examVocabLevel: 3 })`，Python 用
`iter_sentences(exam_vocab_level=3)`；可与原等级条件组合使用。

维护者可只补齐新字段，无需重新制作句子或音频：

```bash
python -m pip install -r requirements-exam.txt
python scripts/enrich_exam_levels.py --write
python scripts/enrich_exam_levels.py
python scripts/build_web.py
```

每次重建句子后运行上述补齐和校验。校验会检查词表版本、全量结果及来源元数据；
`dist/exam_vocab_metadata.json` 保留词表校验值和原字段指纹。
CSV、SQL 与开发者模型包含新字段；浏览页提供“原编排 · 2021 标准”和“考试词汇估算 · 2025 大纲”两个独立筛选组，
可交叉筛选；句子卡片同时显示两套标注。

## 语法界面语言

英文版提供当前数据使用的全部语法分类、标签和解释，并支持英文、中文和编号搜索。
`data/grammar_points.json` 中的原始中文术语与稳定编号保持不变；辅助英译单独放在
`data/grammar_i18n_en.json`，不代表官方英文译名。悬浮解释保留原始中文及编号。
新增句子引用新的语法点时，需要同时补齐英文标签和解释，否则网页构建会提示缺项。

## 许可

- **代码**：MIT（见 `LICENSE`）
- **数据集 `dist/`**：CC-BY-SA 4.0（词义与逐词拼音含 CC-CEDICT 衍生内容；音频由 Apache-2.0 的 CosyVoice2 合成）
- 完整来源与署名见 [ATTRIBUTION.md](ATTRIBUTION.md)
