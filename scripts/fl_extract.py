"""Flatland (Edwin A. Abbott, 1884, phạm vi công cộng): tách EPUB Project Gutenberg #201 thành các đoạn đánh số [n],
hình minh hoạ giữ nguyên (img/ill_*.png, không đánh số), chia fl-01..09.en.md để dịch, cắt ở đầu mục (Section).
Dùng: python3 scripts/fl_extract.py"""
import re, subprocess, zipfile, pathlib, tempfile
ROOT = pathlib.Path(__file__).resolve().parents[1]
D = ROOT / "translations/flatland"; (D / "img").mkdir(parents=True, exist_ok=True)
z = zipfile.ZipFile(ROOT / "files/flatland/flatland.epub")
for n in z.namelist():
    if n.endswith(".png") and "_ill_" in n:
        (D / "img" / n.split("_", 1)[1]).write_bytes(z.read(n))
md = ""
for name in sorted(n for n in z.namelist() if re.search(r"-h-\d\.htm\.xhtml$", n)):
    with tempfile.NamedTemporaryFile(suffix=".xhtml") as f:
        f.write(z.read(name)); f.flush()
        md += subprocess.run(["pandoc", "-f", "html", "-t", "gfm-raw_html", "--wrap=none", f.name], capture_output=True, text=True).stdout + "\n\n"
md = md[md.index("# Flatland: A Romance"): md.find("END OF THE PROJECT GUTENBERG")]
md = md[:md.index("## CONTENTS:")] + md[md.index("###  PART I: THIS WORLD"):]           # bỏ mục lục
md = md[:md.rfind("\n", 0, len(md) - 1)]
paras = []
for p in re.split(r"\n\s*\n", md):
    p = p.strip()
    if not p or p in ("\\*\\*\\*",) or p.startswith("|"): continue
    p = re.sub(r"^(#+)\s+", r"\1 ", p)
    p = re.sub(r"\]\(\d+_(ill_[^)]+)\)", r"](img/\1)", p)
    paras.append(p)
# chia 9 phần theo số từ, chỉ cắt ngay trước một tiêu đề "### Section" hoặc "## PART"
N = 9
words = [len(p.split()) for p in paras]; total = sum(words); parts, acc = [[]], 0
for p, w in zip(paras, words):
    if len(parts) < N and acc > total * len(parts) / N and re.match(r"#+ (Section|PART)", p):
        parts.append([])
    parts[-1].append(p); acc += w
n = 0
for i, part in enumerate(parts, 1):
    out = [f"# Flatland fl-{i:02d}", "", "Nguồn: https://www.gutenberg.org/ebooks/201 (Edwin A. Abbott, Flatland: A Romance of Many Dimensions, 1884, phạm vi công cộng)", ""]
    for p in part:
        if p.startswith("!["):
            out += [p, ""]; continue
        n += 1; out += [f"[{n}] {p}", ""]
    for ext in ("en.md", "txt"):
        (D / f"fl-{i:02d}.{ext}").write_text("\n".join(out), encoding="utf-8")
    print(i, sum(len(p.split()) for p in part), "từ", len([p for p in part if not p.startswith("![")]), "đoạn", part[0][:50])
