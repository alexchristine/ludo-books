"""Cắt hình của Paratextualizing Games từ PDF gốc: mỗi chú thích Figure/Table (theo thứ tự trong sách) ứng với
các ảnh trên cùng trang; ảnh được cắt theo khung bao của các ảnh đó. Ra img/cap-NN.jpg (NN = thứ tự chú thích, từ 1),
dùng bởi ptg_build_book.py. Chú thích không có ảnh (bảng dạng chữ) thì bỏ qua. Dùng: python3 scripts/ptg_figs_extract.py ptg.pdf"""
import sys, re, json, pymupdf as fitz
from pathlib import Path
from PIL import Image
OUT = Path(__file__).resolve().parents[1] / "translations/paratextualizing-games/img"
d = fitz.open(sys.argv[1]); n = 0; made = {}
for i in range(9, 404):
    p = d[i]
    caps = []
    for b in p.get_text("dict")["blocks"]:
        for l in b.get("lines", []):
            t = "".join(s["text"] for s in l["spans"]).strip()
            if re.match(r"^(Figure|Table)\s*\d+", t) and any("Italic" in s["font"] for s in l["spans"]):
                caps.append(l["bbox"][1])
    ims = [x for x in p.get_image_info(xrefs=True) if (x["bbox"][2] - x["bbox"][0]) > 50 and (x["bbox"][3] - x["bbox"][1]) > 50]
    for k, cy in enumerate(sorted(caps)):
        n += 1
        nxt = sorted(caps)[k + 1] if k + 1 < len(caps) else 1e9
        mine = [x for x in ims if cy < x["bbox"][1] < nxt]
        if not mine: continue
        r = fitz.Rect(mine[0]["bbox"])
        for x in mine[1:]: r |= fitz.Rect(x["bbox"])
        pix = p.get_pixmap(clip=r, dpi=200)
        im = Image.frombytes("RGB", (pix.width, pix.height), pix.samples); im.thumbnail((1400, 1400))
        im.save(OUT / f"cap-{n:02d}.jpg", quality=84); made[n] = i + 1
print(n, "chú thích;", len(made), "có ảnh:", made)
