"""Hai bài viết của Alex Vu (Hùng Vũ) trên Game Developer: tách raw/gamedeveloper-en.md thành av-01 (Design for
Theorycrafting) và av-02 (A Different Approach to Difficulty), mỗi đoạn đánh số [n]; hình đổi sang bản lưu trong img/
(không đánh số); ảnh xem trước của video YouTube đổi thành một đoạn dẫn link video.
Dùng: python3 scripts/av_extract.py"""
import re, pathlib
ROOT = pathlib.Path(__file__).resolve().parents[1]
D = ROOT / "translations/alex-vu"
raw = (D / "raw/gamedeveloper-en.md").read_text(encoding="utf-8")
imgs = {}
for i, m in enumerate(re.finditer(r"!\[[^\]]*\]\(([^)]+)\)", raw), 1):
    imgs[m.group(0)] = i
local = {int(p.stem): p.name for p in (D / "img").iterdir()}
SRC = ["https://www.gamedeveloper.com/design/design-for-theorycrafting",
       "https://www.gamedeveloper.com/design/a-different-approach-to-difficulty"]
n = 0
for k, art in enumerate(raw.split("=== BÀI 2 ===")):
    paras = [p.strip() for p in re.split(r"\n\s*\n", art) if p.strip()]
    title = paras[0].lstrip("# ").strip()
    body = [p for p in paras[1:] if not p.startswith("Tác giả:")]
    out = [f"# {title} av-{k + 1:02d}", "", f"Nguồn: {SRC[k]} (Alex Vu, Game Developer; tác giả cho phép Ludo Lab dịch và đăng)", ""]
    for p in body:
        if p.startswith("!["):
            i = imgs[p]
            yt = re.search(r"i\.ytimg\.com/vi/([^/]+)/", p)
            if yt:
                n += 1; out += [f"[{n}] ▶ Video: https://www.youtube.com/watch?v={yt.group(1)}", ""]
            else:
                out += [f"![](img/{local[i]})", ""]
            continue
        n += 1; out += [f"[{n}] {' '.join(p.split())}", ""]
    for ext in ("en.md", "txt"):
        (D / f"av-{k + 1:02d}.{ext}").write_text("\n".join(out), encoding="utf-8")
    print(f"av-{k + 1:02d}", title, sum(len(p.split()) for p in body), "từ", len([l for l in out if l.startswith('[')]), "đoạn", sum(l.startswith('![') for l in out), "hình")
