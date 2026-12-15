"""Game-Based and Adaptive Learning Strategies (Carrie Lewis Miller và cộng sự, 2021, CC BY-NC 4.0):
tách bản nguồn translations/game-based-learning/source.md (lấy từ Pressbooks API của sách, ngày 15/12/2026)
thành các đoạn đánh số [n], chia gbl-01..NN theo chương, mỗi phần không quá khoảng 4.400 từ.
Phụ lục II không công khai trên Pressbooks nên không có trong nguồn.
Dùng: python3 scripts/gbl_extract.py"""
import re, math, pathlib
D = pathlib.Path(__file__).resolve().parents[1] / "translations/game-based-learning"
src = (D / "source.md").read_text(encoding="utf-8").replace("\u200b", "").replace("\u00a0", " ")
src = re.sub(r"\*\*\*\*|\*\*\s*\*\*", "", src)
blocks = [b.strip() for b in re.split(r"\n\s*\n", src) if b.strip()]
paras = []
for b in blocks:
    if b.startswith("|"):
        rows = [r for r in b.split("\n") if r.strip("| ").strip()]
        if not rows: continue
        if paras and paras[-1].startswith("|"): paras[-1] += "\n" + "\n".join(rows)
        else: paras.append("\n".join(rows))
        continue
    b = " ".join(b.split())
    b = re.sub(r"\*\*\*(.+?),\*\*\*", r"***\1***,", b)
    paras.append(b)
# nhóm theo chương: phần mở đầu, chương 1..7 (phụ lục đi cùng chương 7)
groups, cur = [], []
for p in paras:
    if p.startswith("# ") and cur: groups.append(cur); cur = []
    cur.append(p)
groups.append(cur)
parts = []
for g in groups:
    total = sum(len(p.split()) for p in g); k = max(1, math.ceil(total / 4400)); goal = total / k
    chunk, w = [], 0
    for p in g:
        if chunk and w >= goal and len(parts) < 99 and k > 1: parts.append(chunk); chunk, w = [], 0
        chunk.append(p); w += len(p.split())
    parts.append(chunk)
for f in D.glob("gbl-*.txt"): f.unlink()
for f in D.glob("gbl-*.en.md"): f.unlink()
n = 0
for i, ch in enumerate(parts, 1):
    key = f"gbl-{i:02d}"
    out = [f"# Game-Based and Adaptive Learning Strategies {key}", "",
           "Nguồn: https://mlpp.pressbooks.pub/gamebasedlearning/ (Carrie Lewis Miller, Odbayar Batsaikhan, Yilin (Leon) Chen, Elizabeth Pluskwik, Jeffrey R. Pribyl, 2021, CC BY-NC 4.0)", ""]
    for p in ch:
        n += 1; out += [f"[{n}] {p}", ""]
    txt = "\n".join(out).rstrip() + "\n"
    (D / f"{key}.en.md").write_text(txt, encoding="utf-8"); (D / f"{key}.txt").write_text(txt, encoding="utf-8")
    print(key, len(ch), "đoạn", sum(len(p.split()) for p in ch), "từ")
print("tổng", n, "đoạn,", len(parts), "phần")
