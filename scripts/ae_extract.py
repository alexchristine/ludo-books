"""Aesthetical and Philosophical Essays (Friedrich Schiller, bản tiếng Anh thế kỷ 19, phạm vi công cộng): tách EPUB Project
Gutenberg #6798 thành các đoạn đánh số [n], thơ (khối thụt lề) đổi thành line block "| …", chia ae-01..NN.en.md
(mỗi bài diễn thuyết chia đều thành các phần không quá khoảng 4.400 từ, cắt ở ranh giới đoạn).
Dùng: python3 scripts/ae_extract.py"""
import re, subprocess, zipfile, pathlib, tempfile
ROOT = pathlib.Path(__file__).resolve().parents[1]
D = ROOT / "translations/aesthetical-essays"; D.mkdir(parents=True, exist_ok=True)
z = zipfile.ZipFile(ROOT / "files/aesthetical-essays/aesthetical-essays.epub")
md = ""
for name in sorted(n for n in z.namelist() if re.search(r"-h-\d+\.htm\.xhtml$", n)):
    with tempfile.NamedTemporaryFile(suffix=".xhtml") as f:
        f.write(z.read(name)); f.flush()
        md += subprocess.run(["pandoc", "-f", "html", "-t", "gfm-raw_html", "--wrap=none", f.name], capture_output=True, text=True).stdout + "\n\n"
body = md[md.index("## INTRODUCTION."): md.index("## THE FULL PROJECT GUTENBERG")]
paras = []
for chunk in re.split(r"\n\s*\n", body):
    p = chunk.strip()
    if not p or set(p) <= set("* \\"): continue
    lines = [l for l in chunk.split("\n") if l.strip()]
    if all(l.startswith("    ") for l in lines):          # thơ: giữ từng dòng
        paras.append("\n".join("| " + l.strip() for l in lines)); continue
    p = re.sub(r"^(#+)\s+", r"\1 ", p)
    if p.startswith("#") and not re.sub(r"[^A-Za-z]", "", p).isupper():   # tiêu đề giả (một câu văn bị đặt làm tiêu đề)
        p = p.lstrip("# ")
    paras.append(" ".join(p.split()))
TARGET = 4400   # mỗi bài diễn thuyết chia thành k phần gần bằng nhau, mỗi phần không quá khoảng 4.400 từ
import math
lectures, cur = [], []
for p in paras:
    if p.startswith("## ") and cur and not p.startswith("## LETTER"): lectures.append(cur); cur = []
    cur.append(p)
lectures.append(cur)
parts = []
for lec in lectures:
    total = sum(len(p.split()) for p in lec); k_ = math.ceil(total / TARGET); goal = total / k_
    chunk, w = [], 0
    for p in lec:
        n = len(p.split())
        if chunk and w >= goal and k_ > 1:
            parts.append(chunk); chunk, w = [], 0; k_ -= 1
        chunk.append(p); w += n
    parts.append(chunk)
k = 0
for i, part in enumerate(parts, 1):
    out = [f"# Aesthetical Essays ae-{i:02d}", "", "Nguồn: https://www.gutenberg.org/ebooks/6798 (Friedrich Schiller, Aesthetical and Philosophical Essays, bản tiếng Anh thế kỷ 19, phạm vi công cộng)", ""]
    for p in part:
        k += 1; out += [f"[{k}] {p}", ""]
    for ext in ("en.md", "txt"):
        (D / f"ae-{i:02d}.{ext}").write_text("\n".join(out), encoding="utf-8")
    print(i, sum(len(p.split()) for p in part), "từ", len(part), "đoạn", part[0][:40])
print("tổng", len(parts), "phần", k, "đoạn; khối thơ:", sum(p.startswith("| ") for p in paras))
