"""Cắt hình của Game | World | Architectonics từ PDF gốc. Mỗi chú thích "Fig. N"/"Table N" (theo thứ tự trong sách, khớp với
các dòng *Fig…*/*Table…* trong source.md) ứng với các ảnh trên cùng trang: một chú thích thì gộp mọi ảnh trên trang, nhiều chú thích
thì ghép theo thứ tự đọc (trên xuống, trái sang). Bảng vẽ bằng chữ (Table 1 ở chương Price và Rizov) được cắt theo vùng bảng.
Ra translations/game-world-architectonics/img/cap-NN.jpg (NN = thứ tự chú thích, từ 1). Dùng: python3 scripts/gwa_figs_extract.py gwa.pdf"""
import sys, re, pymupdf as fitz
from pathlib import Path
from PIL import Image
OUT = Path(__file__).resolve().parents[1] / "translations/game-world-architectonics/img"; OUT.mkdir(parents=True, exist_ok=True)
STACK = {88, 185}            # các ảnh rời trên một trang, xếp chồng thay vì cắt theo khung bao (khung bao lẫn cả chữ)
d = fitz.open(sys.argv[1]); n = 0; made = {}

def render(p, r):
    pix = p.get_pixmap(clip=r, dpi=200)
    return Image.frombytes("RGB", (pix.width, pix.height), pix.samples)

def table_rect(p, cy):
    # vùng bảng: các dòng chữ Futura cỡ ≤ 9 ngay dưới chú thích, liền nhau
    ys = []
    for b in p.get_text("dict")["blocks"]:
        for l in b.get("lines", []):
            sp = [s for s in l["spans"] if s["text"].strip()]
            if sp and sp[0]["font"].startswith("Futura") and sp[0]["size"] < 9.2 and l["bbox"][1] > cy: ys.append(l["bbox"])
    ys.sort(key=lambda r: r[1]); keep = []
    for r in ys:
        if keep and r[1] - keep[-1][3] > 25: break
        keep.append(r)
    return fitz.Rect(min(r[0] for r in keep) - 6, cy + 14, max(r[2] for r in keep) + 6, max(r[3] for r in keep) + 6)

for i in range(10, 262):
    p = d[i]; caps = []
    for b in p.get_text("dict")["blocks"]:
        for l in b.get("lines", []):
            sp = [s for s in l["spans"] if s["text"].strip()]
            t = "".join(s["text"] for s in l["spans"]).strip()
            if sp and sp[0]["font"].startswith("Futura-Med") and 8.9 <= sp[0]["size"] < 9.7 and re.match(r"^(Fig\.|Table)\s*\d+(\s+and\s+\d+)?\u2002", t):
                caps.append((l["bbox"][1], t))
    if not caps: continue
    caps.sort()
    ims = [fitz.Rect(x["bbox"]) for x in p.get_image_info() if (x["bbox"][2] - x["bbox"][0]) > 40 and (x["bbox"][3] - x["bbox"][1]) > 40]
    ims.sort(key=lambda r: (round(r.y0 / 30), r.x0))
    tables = [c for c in caps if c[1].startswith("Table")]
    figs = [c for c in caps if not c[1].startswith("Table")]
    assign = {}
    if len(figs) == 1: assign[figs[0][0]] = ims
    elif len(figs) == len(ims): assign.update({c[0]: [r] for c, r in zip(figs, ims)})
    else: raise SystemExit(f"trang {i + 1}: {len(figs)} chú thích, {len(ims)} ảnh")
    for cy, t in caps:
        n += 1
        if t.startswith("Table"): im = render(p, table_rect(p, cy))
        else:
            rs = assign.get(cy) or []
            if not rs: continue
            if i in STACK:
                parts = [render(p, r) for r in rs]; w = max(x.width for x in parts)
                im = Image.new("RGB", (w, sum(x.height for x in parts) + 30 * (len(parts) - 1)), "white"); y = 0
                for x in parts: im.paste(x, ((w - x.width) // 2, y)); y += x.height + 30
            else:
                r = rs[0]
                for x in rs[1:]: r |= x
                im = render(p, r)
        im.thumbnail((1400, 1400)); im.save(OUT / f"cap-{n:02d}.jpg", quality=84); made[n] = i + 1
print(n, "chú thích;", len(made), "có ảnh")
