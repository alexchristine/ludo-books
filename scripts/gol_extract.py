"""The Game of Logic (Lewis Carroll, 1886, phạm vi công cộng): tách EPUB Project Gutenberg #4763 thành các đoạn đánh số [n],
khối sơ đồ (thụt lề) bọc trong ```text, chia 5 phần gol-01..05.en.md để dịch. Dùng: python3 scripts/gol_extract.py"""
import re, subprocess, zipfile, pathlib, tempfile
ROOT = pathlib.Path(__file__).resolve().parents[1]
D = ROOT / "translations/the-game-of-logic"; D.mkdir(parents=True, exist_ok=True)
z = zipfile.ZipFile(ROOT / "files/the-game-of-logic/the-game-of-logic.epub")
md = ""
for name in sorted(n for n in z.namelist() if re.search(r"-h-[01]\.htm\.xhtml$", n)):
    with tempfile.NamedTemporaryFile(suffix=".xhtml") as f:
        f.write(z.read(name)); f.flush()
        md += subprocess.run(["pandoc", "-f", "html", "-t", "gfm-raw_html", "--wrap=none", f.name], capture_output=True, text=True).stdout + "\n\n"
md = md[md.index("# THE GAME OF LOGIC"):]
md = md[:md.find("END OF THE PROJECT GUTENBERG")]
md = md[:md.rfind("\n", 0, len(md) - 1)]
blocks, cur = [], []
for chunk in re.split(r"\n\s*\n", md):
    if not chunk.strip() or chunk.strip() in ("\\*\\*\\*",): continue
    lines = chunk.split("\n")
    if all(l.startswith("    ") or not l.strip() for l in lines):   # sơ đồ: gộp các khối sơ đồ liền nhau
        if blocks and blocks[-1].startswith("```text"):
            blocks[-1] = blocks[-1][:-4] + "\n" + chunk.rstrip() + "\n```"
        else:
            blocks.append("```text\n" + chunk.rstrip() + "\n```")
    else:
        blocks.append(chunk.strip())
blocks = [b for b in blocks if not b.upper().startswith("### CONTENTS")]
words = [len(b.split()) for b in blocks]; total = sum(words); parts, acc = [[]], 0
N = 5
for b, w in zip(blocks, words):
    if acc > total * len(parts) / N and len(parts) < N and not parts[-1][-1].startswith("#"):
        parts.append([])
    parts[-1].append(b); acc += w
n = 0
for i, part in enumerate(parts, 1):
    out = [f"# The Game of Logic gol-{i:02d}", "", "Nguồn: https://www.gutenberg.org/ebooks/4763 (Lewis Carroll, The Game of Logic, 1886, phạm vi công cộng)", ""]
    for b in part:
        n += 1; out += [f"[{n}] {b}", ""]
    for ext in ("en.md", "txt"):
        (D / f"gol-{i:02d}.{ext}").write_text("\n".join(out), encoding="utf-8")
    print(i, sum(len(b.split()) for b in part), "từ", len(part), "đoạn", sum(1 for b in part if b.startswith("```")), "sơ đồ")
