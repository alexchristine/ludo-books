"""Chia translations/paratextualizing-games/source.md thành các phần ptg-NN.txt / .en.md (mỗi phần ≤ ~3.000 từ, không cắt ngang chương
trừ khi chương quá dài), đánh số đoạn [n] để tr_finalize.py đối chiếu. Dùng: python3 scripts/ptg_split.py"""
import re, math, pathlib
D = pathlib.Path(__file__).resolve().parents[1] / "translations/paratextualizing-games"
SRC = "Paratextualizing Games: Investigations on the Paraphernalia and Peripheries of Play (Benjamin Beil, Gundolf S. Freyermuth, Hanns Christian Schmidt chủ biên, transcript Verlag, 2021, CC BY-SA 4.0)"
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
for f in D.glob("ptg-*.txt"): f.unlink()
for f in D.glob("ptg-*.en.md"): f.unlink()
for i, p in enumerate(parts, 1):
    body = "\n\n".join(f"[{j}] {b}" for j, b in enumerate(p, 1))
    txt = f"# Paratextualizing Games ptg-{i:02d}\n\nNguồn: {SRC}\n\n{body}\n"
    (D / f"ptg-{i:02d}.txt").write_text(txt, encoding="utf-8"); (D / f"ptg-{i:02d}.en.md").write_text(txt, encoding="utf-8")
print(len(parts), "phần;", [sum(len(b.split()) for b in p) for p in parts])
