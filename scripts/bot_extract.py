"""The Book of Tea (Okakura Kakuzō, 1906, phạm vi công cộng): tách EPUB Project Gutenberg #769 thành các đoạn đánh số [n],
thơ (khối thụt lề) đổi thành line block "| …", chia bot-01..07.en.md (mỗi chương một phần) để dịch.
Dùng: python3 scripts/bot_extract.py"""
import re, subprocess, zipfile, pathlib, tempfile
ROOT = pathlib.Path(__file__).resolve().parents[1]
D = ROOT / "translations/the-book-of-tea"; D.mkdir(parents=True, exist_ok=True)
z = zipfile.ZipFile(ROOT / "files/the-book-of-tea/the-book-of-tea.epub")
md = ""
for name in sorted(n for n in z.namelist() if re.search(r"-h-\d\.htm\.xhtml$", n)):
    with tempfile.NamedTemporaryFile(suffix=".xhtml") as f:
        f.write(z.read(name)); f.flush()
        md += subprocess.run(["pandoc", "-f", "html", "-t", "gfm-raw_html", "--wrap=none", f.name], capture_output=True, text=True).stdout + "\n\n"
md = md[md.index("# THE BOOK OF TEA"): md.find("END OF THE PROJECT GUTENBERG")]
blocks = []
for chunk in re.split(r"\n\s*\n", md):
    c = chunk.strip()
    if not c or c in ("[TABLE]", "\\*\\*\\*") or set(c) <= set("-") or c.startswith("## Contents"): continue
    lines = [l for l in chunk.split("\n") if l.strip()]
    if all(l.startswith("    ") for l in lines):   # thơ: giữ từng dòng
        blocks.append("\n".join("| " + l.strip() for l in lines))
    else:
        blocks.append(c)
# mỗi chương một phần; trang tên đi cùng chương I
chap = [0]
for b in blocks[1:]:
    chap.append(chap[-1] + (1 if re.match(r"## [IVX]+\.", b) else 0))
GROUP = {c: max(c, 1) for c in range(8)}
parts = {}
for b, c in zip(blocks, chap):
    parts.setdefault(GROUP[c], []).append(b)
n = 0
for i, part in sorted(parts.items()):
    out = [f"# The Book of Tea bot-{i:02d}", "", "Nguồn: https://www.gutenberg.org/ebooks/769 (Okakura Kakuzō, The Book of Tea, 1906, phạm vi công cộng)", ""]
    for b in part:
        n += 1; out += [f"[{n}] {b}", ""]
    for ext in ("en.md", "txt"):
        (D / f"bot-{i:02d}.{ext}").write_text("\n".join(out), encoding="utf-8")
    print(i, sum(len(b.split()) for b in part), "từ", len(part), "đoạn", sum(1 for b in part if b.startswith("| ")), "khối thơ")
