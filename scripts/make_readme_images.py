#!/usr/bin/env python3
"""Regenerate the README cover and browser screenshots from the published data.

Needs ffmpeg and Chrome/Edge (set CHROME to override the path). The
sentence, pinyin, translation, counts and waveforms are read from dist/; only
the one-word cover glosses are written here.
"""
from array import array
from html import escape
import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[1]
DIST = ROOT / "dist"
COVER_ID = "hsk7-0735"
CHROME = next((c for c in (
    os.environ.get("CHROME"), shutil.which("google-chrome"), shutil.which("chromium"),
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome") if c and Path(c).exists()), None)
# Short labels for the cover; the full dictionary glosses stay in the dataset.
COVER_GLOSS = {"雨": "rain", "后": "after", "的": "(particle)", "竹林": "bamboo grove",
               "显得": "to appear", "格外": "especially", "翠绿": "emerald green"}


def shoot(html, out, width, height, wait=4000):
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
        page = Path(tmp) / "page.html"
        page.write_text(html, encoding="utf-8")
        subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--allow-file-access-from-files",
                        f"--user-data-dir={tmp}/profile", "--force-device-scale-factor=2", f"--window-size={width},{height}",
                        f"--virtual-time-budget={wait}", f"--screenshot={out}", page.as_uri()],
                       check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    print(out.relative_to(ROOT), out.stat().st_size // 1024, "KB")


def samples(name):
    raw = subprocess.check_output(["ffmpeg", "-v", "error", "-i", str(DIST / name), "-ac", "1", "-ar", "8000",
                                   "-f", "s16le", "-"])
    return array("h", raw)


def wave(name, color, scale, label):
    data, step = samples(name), 8000 // 32       # 32 bars per second of audio
    peaks = [max(map(abs, data[i:i + step])) for i in range(0, len(data), step)]
    top = max(peaks)
    bars = "".join(f'<rect x="{i * scale / 32:.1f}" y="{32 - h:.1f}" width="{scale / 32 * .55:.1f}" height="{2 * h:.1f}" rx="2"/>'
                   for i, p in enumerate(peaks) for h in [max(1.5, p / top * 30)])
    return (f'<div class="wave"><span>{label}<b>{len(data) / 8000:.1f} s</b></span>'
            f'<svg width="{len(peaks) * scale / 32:.0f}" height="64" fill="{color}">{bars}</svg></div>')


def cover(records, lang):
    r = next(x for x in records if x["id"] == COVER_ID)
    words = "".join(f'<div class="w"><i>{escape(t["pinyin"])}</i><b>{t["word"]}</b><u>{COVER_GLOSS[t["word"]]}</u></div>'
                    if t["pinyin"] else f'<div class="w p"><i>&nbsp;</i><b>{t["word"]}</b><u>&nbsp;</u></div>' for t in r["tokens"])
    clips = sum(len(x["audio"]) for x in records)
    zh = lang == "zh"
    n = f"{len(records):,}"
    facts = ([(n, "分级句子"), (f"{clips:,}", "段音频"), ("HSK 1–9", "GF0025-2021")] if zh else
             [(n, "graded sentences"), (f"{clips:,}", "audio clips"), ("HSK 1–9", "GF0025-2021")])
    tag = "中文分级句子数据集" if zh else "Graded Chinese sentences, ready for your app"
    labels = ("常速", "慢速") if zh else ("Normal", "Slow")
    return f"""<!doctype html><meta charset="utf-8"><style>
*{{box-sizing:border-box;margin:0}} html,body{{width:1280px;height:640px;overflow:hidden}}
body{{background:#faf9f7;color:#1a1a1a;font-family:"Segoe UI","Source Han Sans CN","Noto Sans SC","Microsoft YaHei",sans-serif;padding:52px 64px;display:flex;flex-direction:column;justify-content:space-between}}
header{{display:flex;justify-content:space-between;align-items:baseline}}
h1{{font-size:34px;font-weight:600;letter-spacing:-.5px}} header p{{font-size:22px;color:#6b6b6b}}
.line{{display:flex;justify-content:space-between}} .w{{text-align:center}}
.w i{{display:block;font-style:normal;font-size:23px;color:#c0392b}}
.w b{{display:block;font:400 100px/1.25 "KaiTi","STKaiti","Kaiti SC",serif}}
.w u{{display:block;text-decoration:none;font-size:18px;color:#6b6b6b;border-top:2px solid #e3dfd9;padding-top:9px;margin:4px 5px 0;white-space:nowrap}}
.p{{width:44px}} .p b{{margin-left:-6px}} .p u{{border-color:transparent}}
.en{{font-size:24px;margin-top:22px}}
footer{{display:flex;justify-content:space-between;align-items:flex-end}}
.wave{{display:flex;align-items:center;gap:20px;height:68px}} .wave span{{width:112px;font-size:18px;color:#6b6b6b}} .wave b{{font-weight:400;margin-left:8px;color:#1a1a1a}}
.facts{{display:flex;gap:38px;padding-bottom:8px}} .facts b{{display:block;font-size:30px;font-weight:600;white-space:nowrap}} .facts span{{font-size:18px;color:#6b6b6b;white-space:nowrap}}
</style><header><h1>hsk-sentences-audio</h1><p>{tag}</p></header>
<main><div class="line">{words}</div><div class="en">{escape(r["translation"]["en"])}</div></main>
<footer><div>{wave(r["audio"]["normal"], "#c0392b", 200, labels[0])}{wave(r["audio"]["slow"], "#9b948c", 200, labels[1])}</div>
<div class="facts">{"".join(f"<div><b>{a}</b><span>{b}</span></div>" for a, b in facts)}</div></footer>"""


def browser(lang):
    html = (DIST / "index.html").read_text(encoding="utf-8")
    head = f'<head><base href="{DIST.as_uri()}/"><script>localStorage.setItem("hsa_lang","{lang}")</script>'
    pick = """<script>addEventListener("load",()=>setTimeout(()=>{
      for (const [k,v] of [["lvl","2"],["topic","nature"]]) document.querySelector(`.fitem[data-k="${k}"][data-v="${v}"]`).click();
      scrollTo(0,0);},300))</script></body>"""
    return html.replace("<head>", head, 1).replace("</body>", pick, 1)


def main():
    if not CHROME:
        raise SystemExit("Chrome or Edge not found; set CHROME")
    records = json.loads((DIST / "sentences.json").read_text(encoding="utf-8"))
    for lang in ("en", "zh"):
        shoot(cover(records, lang), ROOT / f"docs/cover-{lang}.png", 1280, 640)
        shoot(browser(lang), ROOT / f"docs/browser-preview-{lang}.png", 1440, 900)


if __name__ == "__main__":
    main()
