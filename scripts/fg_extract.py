"""Floor Games (H. G. Wells, 1911, phạm vi công cộng): tách EPUB Project Gutenberg #3690 thành các đoạn đánh số [n],
chia thành fg-01..02.en.md để dịch. Dùng: python3 scripts/lw_extract.py"""
import re, subprocess, zipfile, pathlib, tempfile
ROOT = pathlib.Path(__file__).resolve().parents[1]
D = ROOT / "translations/floor-games"; (D / "img").mkdir(parents=True, exist_ok=True)
z = zipfile.ZipFile(ROOT / "files/floor-games/floor-games.epub")
main = next(n for n in z.namelist() if n.endswith("-h-0.htm.xhtml"))
for n in z.namelist():
    if n.endswith(".jpg") and "img-" in n:
        (D / "img" / re.sub(r'^\d+_', '', pathlib.Path(n).name)).write_bytes(z.read(n))
with tempfile.NamedTemporaryFile(suffix=".xhtml") as f:
    f.write(z.read(main)); f.flush()
    md = subprocess.run(["pandoc", "-f", "html", "-t", "gfm-raw_html", "--wrap=none", f.name], capture_output=True, text=True).stdout
md = md[md.index("# FLOOR GAMES"): md.find("END OF THE PROJECT GUTENBERG")]
paras = [p.strip() for p in re.split(r"\n\s*\n", md) if p.strip()]
paras = [re.sub(r'\]\(\d+_(img-[^)]+)\)', r'](img/\1)', p) for p in paras if p not in ("[TABLE]", "\\*\\*\\*") and not p.upper().startswith("## CONTENTS") and not p.startswith("|")]
# chia 2 phần theo số từ, cắt ở ranh giới đoạn, không tách tiêu đề khỏi đoạn sau nó
words = [len(p.split()) for p in paras]; total = sum(words); parts, cur, acc = [[]], 0, 0
for p, w in zip(paras, words):
    if acc > total * (len(parts)) / 2 and not p.startswith("![") and len(parts) < 2 and not parts[-1][-1].startswith("#"):
        parts.append([])
    parts[-1].append(p); acc += w
n = 0
for i, part in enumerate(parts, 1):
    out = [f"# Floor Games fg-{i:02d}", "", "Nguồn: https://www.gutenberg.org/ebooks/3690 (H. G. Wells, Floor Games, 1911, phạm vi công cộng)", ""]
    for p in part:
        if p.startswith("!["):
            out += [p, ""]; continue
        n += 1; out += [f"[{n}] {p}", ""]
    (D / f"fg-{i:02d}.en.md").write_text("\n".join(out), encoding="utf-8")
    (D / f"fg-{i:02d}.txt").write_text("\n".join(out), encoding="utf-8")
    print(i, sum(len(p.split()) for p in part), "từ", len([p for p in part if not p.startswith('![')]), "đoạn")
