"""Tạo ảnh chia sẻ (Open Graph, 1200×630) cho trang chủ và từng sách vào assets/og/.
GitHub Actions tự chạy script này mỗi lần đẩy thay đổi, nên số đầu sách và ảnh luôn khớp dữ liệu. Chạy tay: python3 scripts/make_og.py
Font: Literata (biến thiên) và Be Vietnam Pro, bản TTF từ Google Fonts."""
import json, sys, pathlib, textwrap
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import sys as _sys; _sys.stdout.reconfigure(encoding="utf-8", errors="replace")  # cửa sổ lệnh Windows
R = pathlib.Path(__file__).resolve().parents[1]; F = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else R / "scripts/fonts"
d = json.loads((R / "data/books.json").read_text(encoding="utf-8"))
SH = {"thiet-ke": "#c84e00", "lap-trinh": "#1614f4", "nghien-cuu": "#983a34", "kinh-dien": "#ca0013", "lien-nganh": "#57514a", "viet-nam": "#000072", "tieng-viet": "#a64200", "game": "#3d5a3a"}
BG, INK, MUTED, ACC = "#efe9dd", "#1a1a1a", "#57514a", "#c84e00"
def lit(sz, w=700):
    f = ImageFont.truetype(str(F / "Montserrat.ttf"), sz)
    try: f.set_variation_by_axes([w])
    except Exception: pass
    return f
bvp = lambda sz, m=True: ImageFont.truetype(str(F / ("BeVietnamPro-Medium.ttf" if m else "BeVietnamPro-Regular.ttf")), sz)
def wrap(draw, text, font, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=font) <= width: cur = t
        else: lines.append(cur); cur = w
    return lines + [cur]
def cover(b, h):
    c = b.get("cover")
    if c:
        im = Image.open(R / c["path"]).convert("RGB")
        w = int(im.width * h / im.height); return im.resize((w, h), Image.LANCZOS)
    w = int(h * 2 / 3); im = Image.new("RGB", (w, h), "#f8f5ef"); dr = ImageDraw.Draw(im); dr.rectangle((0, 0, w, 10), fill=SH[b["shelf"]])
    f = lit(int(h / 13)); y = int(h * .12)
    for ln in wrap(dr, b["title"].split(":")[0].upper(), f, w - 50):
        dr.text((25, y), ln, font=f, fill=INK); y += int(h / 10)
    return im
def shadow(base, im, x, y):
    s = Image.new("RGBA", (im.width + 40, im.height + 40), (0, 0, 0, 0)); ImageDraw.Draw(s).rectangle((20, 26, im.width + 20, im.height + 26), fill=(20, 30, 40, 90))
    base.paste(s.filter(ImageFilter.GaussianBlur(10)), (x - 20, y - 20), s.filter(ImageFilter.GaussianBlur(10))); base.paste(im, (x, y))
def brand(dr):
    logo = Image.open(R / "assets/brand/logo.png").convert("RGBA"); logo = logo.resize((200, int(logo.height * 200 / logo.width)))
    dr._image.paste(logo, (70, 548), logo)
    f = lit(22); dr.text((290, 572), "LAB", font=f, fill=INK, anchor="ls")
    dr.text((350, 572), "lab.ludo.school", font=bvp(20, False), fill=MUTED, anchor="ls")
    dr.rectangle((0, 622, 1200, 630), fill=ACC)
out = R / "assets/og"; out.mkdir(parents=True, exist_ok=True)
# trang chủ
img = Image.new("RGB", (1200, 630), BG); dr = ImageDraw.Draw(img)
y = 80
for ln in wrap(dr, "THƯ VIỆN MỞ CHO NGƯỜI CHƠI, LÀM VÀ NGHĨ VỀ GAME.", lit(50), 580):
    dr.text((70, y), ln, font=lit(50), fill=INK); y += 62
n_host = sum(bool(b["files"]) for b in d["books"]); n_cur = sum(b["level"] == "D" for b in d["books"])
y += 20
for ln in wrap(dr, f"Sách, bài viết, bài báo, video essay và bài nói về game, thiết kế, nghề thủ công và tư duy liên ngành. {n_host} cuốn đọc và tải miễn phí ngay trên trang.", bvp(24, False), 540):
    dr.text((70, y), ln, font=bvp(24, False), fill=MUTED); y += 36
by = {b["slug"]: b for b in d["books"]}
picks = [by[k] for k in ["the-art-of-game-design", "rules-of-play", "the-nature-of-code", "flatland"] if by[k].get("cover")]
x = 680
for i, b in enumerate(picks[:4]):
    c = cover(b, 340 - i * 12); shadow(img, c, x + i * 95, 90 + i * 22)
brand(dr); img.save(out / "site.jpg", quality=86)
# từng sách
for b in d["books"]:
    img = Image.new("RGB", (1200, 630), BG); dr = ImageDraw.Draw(img)
    c = cover(b, 470); shadow(img, c, 80, 60)
    tx = 80 + c.width + 70; tw = 1200 - tx - 70
    title = b.get("vi_title") or b["title"]
    sz = 46 if len(title) < 40 else 38 if len(title) < 70 else 30
    y = 80
    for ln in wrap(dr, title, bvp(sz), tw):
        dr.text((tx, y), ln, font=bvp(sz), fill=INK); y += int(sz * 1.4)
    if b.get("vi_title"):
        for ln in wrap(dr, "Tên gốc: " + b["title"], bvp(22, False), tw)[:2]:
            dr.text((tx, y + 10), ln, font=bvp(22, False), fill=MUTED); y += 32
    au = ", ".join(b["authors"]) + (f", {b['year']}" if b["year"] else "")
    for ln in wrap(dr, au, bvp(26, False), tw)[:2]:
        dr.text((tx, y + 14), ln, font=bvp(26, False), fill=MUTED); y += 38
    tag = {"A": "Đọc và tải miễn phí", "B1": "Sách mở, đọc miễn phí", "B2": "Sách mở, đọc miễn phí", "C": ("Xem miễn phí tại nguồn" if b.get("kind") in ("video", "bai-noi") else "Đọc miễn phí tại nguồn"), "D": ("Game tuyển chọn" if b.get("kind") == "game" else "Ludo giới thiệu"), "E": "Đọc miễn phí, tác giả cho phép đăng"}[b["level"]]
    if b["files"]: tag = "Đọc ngay và tải về miễn phí"
    f = bvp(22); tw2 = dr.textlength(tag, font=f)
    dr.rounded_rectangle((tx, y + 40, tx + tw2 + 36, y + 84), 8, fill="#ff751f"); dr.text((tx + 18, y + 49), tag, font=f, fill=INK)
    brand(dr); img.save(out / f"{b['slug']}.jpg", quality=84)
print("ok", len(d["books"]) + 1)
