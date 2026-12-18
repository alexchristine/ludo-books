"""Chia translations/game-world-architectonics/source.md thành các phần gwa-NN.txt / .en.md (mỗi phần ≤ ~3.000 từ, không cắt ngang chương
trừ khi chương quá dài), đánh số đoạn [n] để tr_finalize.py đối chiếu. Dùng: python3 scripts/gwa_split.py"""
import re, math, pathlib
D = pathlib.Path(__file__).resolve().parents[1] / "translations/game-world-architectonics"
SRC = "Game | World | Architectonics: Transdisciplinary Approaches on Structures and Mechanics, Levels and Spaces, Aesthetics and Perception (Marc Bonner chủ biên, Heidelberg University Publishing, 2021, CC BY-SA 4.0)"
blocks = [b.strip() for b in re.split(r"\n\s*\n", (D / "source.md").read_text(encoding="utf-8")) if b.strip()]
blocks = [re.sub(r"^<<SRC (.*)>>$", r"\1", b) for b in blocks]
groups, cur = [], []
for b in blocks:
    if b.startswith(("# ", "## ")) and cur and not (cur[-1].startswith("# ") and b.startswith("## ")): groups.append(cur); cur = []
    cur.append(b)
groups.append(cur)
LIM = 3000; parts = []
for g in groups:
    w = sum(len(b.split()) for b in g); k = max(1, math.ceil(w / LIM)); goal = w / k; acc, chunk = 0, []
    for b in g:
        chunk.append(b); acc += len(b.split())
        if acc >= goal and len(parts) < 10**6 and k > 1 and b is not g[-1]:
            parts.append(chunk); chunk, acc = [], 0; k -= 1; goal = sum(len(x.split()) for x in g[g.index(b) + 1:]) / k
    if chunk: parts.append(chunk)
for f in D.glob("gwa-*.txt"): f.unlink()
for f in D.glob("gwa-*.en.md"): f.unlink()
for i, p in enumerate(parts, 1):
    body = "\n\n".join(f"[{j}] {b}" for j, b in enumerate(p, 1))
    txt = f"# Game World Architectonics gwa-{i:02d}\n\nNguồn: {SRC}\n\n{body}\n"
    (D / f"gwa-{i:02d}.txt").write_text(txt, encoding="utf-8"); (D / f"gwa-{i:02d}.en.md").write_text(txt, encoding="utf-8")
print(len(parts), "phần;", [sum(len(b.split()) for b in p) for p in parts])
