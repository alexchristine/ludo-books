"""Ghép 7 chương đã dịch của The Book of Tea (Okakura Kakuzō, 1906) thành sách tiếng Việt "Trà thư" (EPUB và PDF), và dựng bìa.
Dùng: python3 scripts/bot_build_book.py  (cần pandoc; PDF dựng bằng Chromium qua Playwright)."""
import re, pathlib, subprocess
from PIL import Image, ImageDraw, ImageFont
R = pathlib.Path(__file__).resolve().parents[1]
T = R / "translations/the-book-of-tea"; OUT = R / "files/the-book-of-tea-vi"; OUT.mkdir(parents=True, exist_ok=True)
TITLE = "Trà thư"
parts = []
for n in range(1, 8):
    body = "\n".join((T / f"bot-{n:02d}.vi.md").read_text(encoding="utf-8").split("\n")[1:])
    if n == 1: body = re.sub(r"^\[[12]\] .*$", "", body, flags=re.M)   # bỏ trang tên của bản gốc
    body = re.sub(r"^\[\d+\] ", "", body, flags=re.M)
    parts.append(body)
book = "\n\n".join(parts)
# "## I. Chén trà nhân sinh" → "# I. Chén trà nhân sinh" (bỏ dấu chấm cuối tiêu đề nếu có)
book = re.sub(r"^## ([IVX]+)\. (.+?)\.?$", r"# \1. \2", book, flags=re.M)
book = re.sub(r"\n{3,}", "\n\n", book).strip()
front = f"""---
title: "{TITLE}"
subtitle: "Bản dịch tiếng Việt của The Book of Tea"
author: ["Okakura Kakuzō"]
lang: vi
toc-title: "Mục lục"
rights: "Nguyên tác (1906) thuộc phạm vi công cộng. Bản dịch: Ludo School."
publisher: "Ludo School · Ludo Lab"
---

# Về bản dịch này {{.unnumbered}}

*The Book of Tea* (1906) là cuốn sách mỏng Okakura Kakuzō viết bằng tiếng Anh cho độc giả phương Tây, khi ông đang làm việc tại Bảo tàng Mỹ thuật Boston. Từ chén trà, ông dẫn người đọc qua Đạo giáo và Thiền tông, kiến trúc trà thất, cách thưởng thức nghệ thuật, nghệ thuật cắm hoa và cuộc đời các trà sư, để nói về một điều lớn hơn: sống như một nghệ thuật, và trân trọng cái Không toàn vẹn.

Với người làm game, đây là một bài học sớm về trải nghiệm được thiết kế. Trà thất là một không gian có chủ đích, từ lối đi qua vườn, cánh cửa thấp buộc khách cúi mình, đến khoảng trống để người thưởng thức tự lấp đầy. Okakura gọi đó là nghệ thuật gợi mở chứ không phô bày.

Sách viết năm 1906, giữa lúc Nhật Bản vừa thắng Nga, nên có những đoạn so sánh Đông và Tây theo cách nhìn của thời ấy. Bản dịch giữ nguyên để trung thành với văn bản gốc.

Tên người, triều đại Trung Hoa được ghi theo âm Hán Việt (Lão Tử, Trang Tử, Lục Vũ, nhà Tống); tên Nhật Bản ghi theo phiên âm Latinh hiện đại (Sen no Rikyū, Kobori Enshū); một số từ chuyên biệt của trà đạo giữ nguyên tiếng Nhật (*tokonoma*, *roji*, *machiai*).

Bản dịch tiếng Việt do Ludo School thực hiện, có đối chiếu với bản gốc. Nguyên tác thuộc phạm vi công cộng; bản dịch được chia sẻ tự do.

Nguyên tác: Project Gutenberg #769, https://www.gutenberg.org/ebooks/769
"""
md = T / "book.vi.md"; md.write_text(front + "\n\n" + book + "\n", encoding="utf-8")
# Bìa: tranh cổ điển thuộc phạm vi công cộng, theo kiểu bìa của scripts/make_art_covers.py (dải tên sách ở chân bìa).
# Tranh: Katsushika Hokusai, "Nhà sư bán chổi đánh trà" (khoảng 1802), Art Institute of Chicago, CC0: https://www.artic.edu/artworks/23983
# Tranh đặt phía trên dải tên để không che nhà sư ở cuối cuộn tranh.
F = R / "scripts/fonts"
def mont(sz):
    f = ImageFont.truetype(str(F / "Montserrat.ttf"), sz)
    try: f.set_variation_by_axes([700])
    except Exception: pass
    return f
W, H = 600, 900
cover = Image.new("RGB", (W, H), "#efe9dd"); dr = ImageDraw.Draw(cover)
tf = mont(40); band = 70 + int(tf.size * 1.3) + 40
art = Image.open(T / "img/cover-source.jpg").convert("RGB")
aw, ah = art.size; tw, th = W, H - band
cw = int(aw * 0.894); ch = int(cw * th / tw); x0 = (aw - cw) // 2; y0 = int(ah * 0.08)
art = art.crop((x0, y0, x0 + cw, y0 + ch)).resize((tw, th), Image.LANCZOS)
cover.paste(art, (0, 0))
dr.rectangle((0, H - band, W, H - band + 10), fill="#57514a")   # màu kệ lien-nganh
yy = H - band + 40
dr.text((40, yy), "TRÀ THƯ", font=tf, fill="#1a1a1a"); yy += int(tf.size * 1.3)
dr.text((40, yy + 8), "Okakura Kakuzō", font=ImageFont.truetype(str(F / "BeVietnamPro-Regular.ttf"), 22), fill="#57514a")
coverp = R / "assets/covers/the-book-of-tea-vi.jpg"; cover.save(coverp, quality=86)
css = R / "scripts/book.css"
epub = OUT / "tra-thu.epub"
subprocess.run(["pandoc", str(md), "-o", str(epub), "--toc", "--toc-depth=1", "--split-level=1", f"--css={css}",
                f"--epub-cover-image={coverp}", f"--epub-embed-font={F / 'Literata.ttf'}", "--resource-path", str(T)], check=True)
pcss = T / "pdf.css"; pcss.write_text(css.read_text(encoding="utf-8").replace('url("../fonts/Literata.ttf")', 'url("' + (F / 'Literata.ttf').as_uri() + '")'))
html = T / "book.vi.html"
subprocess.run(["pandoc", str(md), "-s", "-o", str(html), "--toc", "--toc-depth=1", f"--css={pcss}",
                "--resource-path", str(T), "--metadata", f"pagetitle={TITLE}"], check=True)
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(); pg.goto(html.as_uri()); pg.wait_for_timeout(500)
    pg.pdf(path=str(OUT / "tra-thu.pdf"), format="A5", margin={"top": "18mm", "bottom": "18mm", "left": "16mm", "right": "16mm"},
           display_header_footer=True, header_template="<span></span>",
           footer_template='<div style="font-size:8px;width:100%;text-align:center;color:#777"><span class="pageNumber"></span></div>')
    b.close()
html.unlink(); pcss.unlink()
print("ok", epub.stat().st_size // 1024, "KB epub")
