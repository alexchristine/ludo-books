"""Tải ảnh YouTube về assets/thumbs/<slug>.jpg, cắt sạch viền đen rồi cắt về 16:9 (800x450).
Chạy lại an toàn: chỉ xử lý các mục có thumb.url trỏ tới i.ytimg.com."""
import json, pathlib, io, re, urllib.request
from PIL import Image
import sys as _sys; _sys.stdout.reconfigure(encoding="utf-8", errors="replace")  # cửa sổ lệnh Windows
R = pathlib.Path(__file__).resolve().parents[1]
P = R / "data/books.json"; OUT = R / "assets/thumbs"; OUT.mkdir(parents=True, exist_ok=True)

def get(u):
    try:
        im = Image.open(io.BytesIO(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "LudoLab"}), timeout=20).read())).convert("RGB")
        return im if im.width > 130 else None   # ảnh 120x90 = YouTube báo không có
    except Exception: return None

def trim(im, thr=28):
    """Bỏ các hàng/cột gần như đen (hoặc một màu) ở mép ảnh."""
    g = im.convert("L"); w, h = g.size; px = g.load()
    dark = lambda vals: sum(v > thr for v in vals) < len(vals) * 0.02
    t, b, l, r = 0, h, 0, w
    while t < h // 3 and dark([px[x, t] for x in range(w)]): t += 1
    while b > h * 2 // 3 and dark([px[x, b - 1] for x in range(w)]): b -= 1
    while l < w // 3 and dark([px[l, y] for y in range(t, b)]): l += 1
    while r > w * 2 // 3 and dark([px[r - 1, y] for y in range(t, b)]): r -= 1
    return im.crop((l, t, r, b))

def fit169(im):
    w, h = im.size
    if w / h > 16 / 9: nw = int(h * 16 / 9); im = im.crop(((w - nw) // 2, 0, (w - nw) // 2 + nw, h))
    else: nh = int(w * 9 / 16); im = im.crop((0, (h - nh) // 2, w, (h - nh) // 2 + nh))
    return im.resize((800, 450), Image.LANCZOS)

d = json.loads(P.read_text(encoding="utf-8"))
for b in d["books"]:
    t = b.get("thumb") or {}
    m = re.search(r"i\.ytimg\.com/vi/([\w-]+)/", t.get("url", ""))
    if not m: continue
    vid = m.group(1)
    im = get(f"https://i.ytimg.com/vi/{vid}/maxresdefault.jpg") or get(f"https://i.ytimg.com/vi/{vid}/hqdefault.jpg")
    if not im: print("lỗi", b["slug"]); continue
    fit169(trim(im)).save(OUT / f"{b['slug']}.jpg", quality=86)
    t.pop("url"); t["path"] = f"assets/thumbs/{b['slug']}.jpg"; b["thumb"] = t
    print("ok", b["slug"], im.size)
P.write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
