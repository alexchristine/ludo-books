"""Bìa cho sách không có ảnh bìa: tranh cổ điển thuộc phạm vi công cộng (Wikimedia Commons), cắt 2:3, thêm dải tên sách.
Dùng: python3 scripts/make_art_covers.py <thư mục ảnh tải về> (cần meta.json do bước tải ghi lại)."""
import json, sys, pathlib
from PIL import Image, ImageDraw, ImageFont
R = pathlib.Path(__file__).resolve().parents[1]; SRC = pathlib.Path(sys.argv[1]); F = R / "scripts/fonts"
NAMES = {  # tên tranh tiếng Việt, hoạ sĩ, năm
 "game-design-concepts": ("Trò chơi của trẻ em", "Pieter Bruegel Cha", "1560"),
 "game-design-snacks": ("Lâu đài bài", "Jean Siméon Chardin", "khoảng 1737"),
 "game-based-and-adaptive-learning-strategies": ("Bài học âm nhạc", "Gerard ter Borch Con", "khoảng 1670"),
 "game-research-methods": ("Nhà thiên văn", "Johannes Vermeer", "1668"),
 "game-design-research": ("Nhà địa lý", "Johannes Vermeer", "1668–1669"),
 "playing-at-a-distance": ("Kẻ lữ hành trên biển sương", "Caspar David Friedrich", "khoảng 1817"),
 "cultural-game-studies": ("Cuộc chiến giữa Lễ hội và Mùa chay", "Pieter Bruegel Cha", "1559"),
 "open-design-now": ("Kẻ trộm dâu (mẫu vải)", "William Morris", "1883"),
 "viet-nam-phong-tuc": ("Hũ gốm có nắp", "gốm Việt Nam", "thế kỷ 15"),
 "the-well-read-game": ("Cô gái đọc sách", "Jean Honoré Fragonard", "khoảng 1769"),
 "characteristics-of-games": ("Những người chơi bài", "Paul Cézanne", "khoảng 1890"),
 "iee-vol-1-shape-language": ("Một chiều Chủ nhật trên đảo La Grande Jatte", "Georges Seurat", "1884–1886"),
 "iee-vol-2-method-walkthrough": ("Những vũ công áo vàng (Trong cánh gà)", "Edgar Degas", "1874–1876"),
}
SH = {"thiet-ke": "#c84e00", "lap-trinh": "#1614f4", "nghien-cuu": "#983a34", "kinh-dien": "#ca0013", "lien-nganh": "#57514a", "viet-nam": "#000072", "tieng-viet": "#a64200"}
meta = json.loads((SRC / "meta.json").read_text(encoding="utf-8"))
p = R / "data/books.json"; d = json.loads(p.read_text(encoding="utf-8"))
def lit(sz, w=700):
    f = ImageFont.truetype(str(F / "Montserrat.ttf"), sz)
    try: f.set_variation_by_axes([w])
    except Exception: pass
    return f
def wrap(dr, text, font, width):
    out, cur = [], ""
    for w in text.split(" "):
        t = (cur + " " + w).strip()
        if dr.textlength(t, font=font) <= width: cur = t
        else: out.append(cur); cur = w
    return out + [cur]
n = 0
for b in d["books"]:
    s = b["slug"]
    if s not in meta or not (SRC / f"{s}.jpg").exists() or (b.get("cover") and b["cover"].get("source_name") != "Wikimedia Commons"):
        continue
    W, H = 600, 900
    im = Image.open(SRC / f"{s}.jpg").convert("RGB")
    sc = max(W / im.width, H / im.height); im = im.resize((int(im.width * sc) + 1, int(im.height * sc) + 1), Image.LANCZOS)
    x = (im.width - W) // 2; y = (im.height - H) // 3; im = im.crop((x, y, x + W, y + H))
    dr = ImageDraw.Draw(im); title = (b.get("vi_title") or b["title"].split(":")[0]).upper().replace("VOL. ", "VOL.\u00a0")   # giữ "VOL. 2" trên một dòng
    f = lit(40 if len(title) < 28 else 32); lines = wrap(dr, title, f, W - 80)
    band = 70 + len(lines) * int(f.size * 1.3) + 40
    dr.rectangle((0, H - band, W, H), fill="#efe9dd"); dr.rectangle((0, H - band, W, H - band + 10), fill=SH[b["shelf"]])
    yy = H - band + 40
    for ln in lines: dr.text((40, yy), ln, font=f, fill="#1a1a1a"); yy += int(f.size * 1.3)
    a = ImageFont.truetype(str(F / "BeVietnamPro-Regular.ttf"), 22)
    dr.text((40, yy + 8), ", ".join(b["authors"])[:48], font=a, fill="#57514a")
    out = R / "assets/covers" / f"{s}.jpg"; im.save(out, quality=86)
    nm, ar, yr = NAMES[s]; m = meta[s]
    b["cover"] = {"path": f"assets/covers/{s}.jpg", "source_name": ("Art Institute of Chicago" if "artic.edu" in m["page"] else "Wikimedia Commons"), "source_url": m["page"],
                  "art": f"{nm}, {ar}" + (f" ({yr})" if yr else ""), "license": m["license"]}
    n += 1
p.write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(n, "bìa tranh")
