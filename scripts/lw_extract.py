"""Little Wars (H. G. Wells, 1913, phạm vi công cộng): tách EPUB Project Gutenberg #3691 thành các đoạn đánh số [n],
chia thành lw-01..04.en.md để dịch. Dùng: python3 scripts/lw_extract.py"""
import re, subprocess, zipfile, pathlib, tempfile
ROOT = pathlib.Path(__file__).resolve().parents[1]
D = ROOT / "translations/little-wars"; (D / "img").mkdir(parents=True, exist_ok=True)
z = zipfile.ZipFile(ROOT / "files/little-wars/little-wars.epub")
main = next(n for n in z.namelist() if n.endswith("-h-0.htm.xhtml"))
for n in z.namelist():
    if n.endswith(".jpg") and "img-" in n:
        (D / "img" / re.sub(r'^\d+_', '', pathlib.Path(n).name)).write_bytes(z.read(n))
with tempfile.NamedTemporaryFile(suffix=".xhtml") as f:
    f.write(z.read(main)); f.flush()
    md = subprocess.run(["pandoc", "-f", "html", "-t", "gfm-raw_html", "--wrap=none", f.name], capture_output=True, text=True).stdout
md = md[md.index("# Little Wars"): md.find("END OF THE PROJECT GUTENBERG")]
paras = [p.strip() for p in re.split(r"\n\s*\n", md) if p.strip()]
paras = [re.sub(r'\]\(\d+_(img-[^)]+)\)', r'](img/\1)', p) for p in paras if p not in ("[TABLE]", "\\*\\*\\*") and not p.startswith("## CONTENTS")]
# chia 4 phần theo số từ, cắt ở ranh giới đoạn, không tách tiêu đề khỏi đoạn sau nó
words = [len(p.split()) for p in paras]; total = sum(words); parts, cur, acc = [[]], 0, 0
for p, w in zip(paras, words):
    if acc > total * (len(parts)) / 4 and not p.startswith("![") and len(parts) < 4 and not parts[-1][-1].startswith("#"):
        parts.append([])
    parts[-1].append(p); acc += w
n = 0
for i, part in enumerate(parts, 1):
    out = [f"# Little Wars lw-{i:02d}", "", "Nguồn: https://www.gutenberg.org/ebooks/3691 (H. G. Wells, Little Wars, 1913, phạm vi công cộng)", ""]
    for p in part:
        if p.startswith("!["):
            out += [p, ""]; continue
        n += 1; out += [f"[{n}] {p}", ""]
    (D / f"lw-{i:02d}.en.md").write_text("\n".join(out), encoding="utf-8")
    (D / f"lw-{i:02d}.txt").write_text("\n".join(out), encoding="utf-8")
    print(i, sum(len(p.split()) for p in part), "từ", len([p for p in part if not p.startswith('![')]), "đoạn")
