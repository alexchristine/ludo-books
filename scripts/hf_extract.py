"""Hopes and Fears for Art (William Morris, 1882, phạm vi công cộng): tách EPUB Project Gutenberg #3773 thành các đoạn
đánh số [n], chú thích chuyển thành chú thích nội dòng ^[…] đặt ngay chỗ trích dẫn, chia hf-01..NN.en.md
(mỗi bài diễn thuyết chia đều thành các phần không quá khoảng 4.400 từ, cắt ở ranh giới đoạn).
Dùng: python3 scripts/hf_extract.py"""
import re, subprocess, zipfile, pathlib, tempfile
ROOT = pathlib.Path(__file__).resolve().parents[1]
D = ROOT / "translations/hopes-and-fears-for-art"; D.mkdir(parents=True, exist_ok=True)
z = zipfile.ZipFile(ROOT / "files/hopes-and-fears-for-art/hopes-and-fears-for-art.epub")
md = ""
for name in sorted(n for n in z.namelist() if re.search(r"-h-\d+\.htm\.xhtml$", n)):
    with tempfile.NamedTemporaryFile(suffix=".xhtml") as f:
        f.write(z.read(name)); f.flush()
        md += subprocess.run(["pandoc", "-f", "html", "-t", "gfm-raw_html", "--wrap=none", f.name], capture_output=True, text=True).stdout + "\n\n"
body = md[md.index("## THE LESSER ARTS"): md.index("## FOOTNOTES")]
notes_md = md[md.index("## FOOTNOTES"): md.find("END OF THE PROJECT GUTENBERG")]
notes = {}
for m in re.finditer(r"\[\\\[(\d+)\\\]\]\([^)]*\)\s+(.+?)(?=\n\s*\n|\Z)", notes_md, re.S):
    notes[m.group(1)] = " ".join(m.group(2).split())
body = re.sub(r"\s*\[\\\[(\d+)\\\]\]\([^)]*\)", lambda m: "^[" + notes[m.group(1)] + "]", body)
paras = []
for p in re.split(r"\n\s*\n", body):
    p = p.strip()
    if not p or p in ("\\*\\*\\*",) or set(p) <= set("* \\"): continue
    p = re.sub(r"^(#+)\s+", r"\1 ", p)
    p = re.sub(r"\[([^\]]*)\]\([^)]*page\d+[^)]*\)", r"\1", p)    # bỏ liên kết số trang
    paras.append(" ".join(p.split()) if not p.startswith("|") else p)
TARGET = 4400   # mỗi bài diễn thuyết chia thành k phần gần bằng nhau, mỗi phần không quá khoảng 4.400 từ
import math
lectures, cur = [], []
for p in paras:
    if p.startswith("## ") and cur: lectures.append(cur); cur = []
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
    out = [f"# Hopes and Fears for Art hf-{i:02d}", "", "Nguồn: https://www.gutenberg.org/ebooks/3773 (William Morris, Hopes and Fears for Art, 1882, phạm vi công cộng)", ""]
    for p in part:
        k += 1; out += [f"[{k}] {p}", ""]
    for ext in ("en.md", "txt"):
        (D / f"hf-{i:02d}.{ext}").write_text("\n".join(out), encoding="utf-8")
    print(i, sum(len(p.split()) for p in part), "từ", len(part), "đoạn", part[0][:40])
print("chú thích:", len(notes), "đã chèn:", sum(p.count("^[") for p in paras))
