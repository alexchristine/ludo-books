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
# Bìa: chữ trên nền giấy, theo nhận diện Ludo School, vẽ một chén trà
F = R / "scripts/fonts"
def mont(sz):
    f = ImageFont.truetype(str(F / "Montserrat.ttf"), sz)
    try: f.set_variation_by_axes([700])
    except Exception: pass
    return f
W, H, S = 600, 900, 3   # vẽ to gấp 3 rồi thu nhỏ cho mịn
big = Image.new("RGB", (W * S, H * S), "#efe9dd"); d = ImageDraw.Draw(big)
cx, cy = 300 * S, 400 * S
d.ellipse((cx - 190 * S, cy - 250 * S, cx + 190 * S, cy + 130 * S), fill="#e4dccb")                 # vầng sáng
d.pieslice((cx - 170 * S, cy - 150 * S, cx + 170 * S, cy + 150 * S), 0, 180, fill="#57514a")      # thân chén
d.ellipse((cx - 170 * S, cy - 30 * S, cx + 170 * S, cy + 30 * S), fill="#a64200")                  # miệng chén
d.ellipse((cx - 150 * S, cy - 20 * S, cx + 150 * S, cy + 20 * S), fill="#c84e00")                  # nước trà
d.rectangle((cx - 60 * S, cy + 148 * S, cx + 60 * S, cy + 162 * S), fill="#57514a")                # chân chén
import math
for i, dx in enumerate((-55, 0, 55)):                                                              # làn hơi: ba đường cong
    pts = [(cx + dx * S + 16 * S * math.sin(t / 18 + i * 2), cy - 55 * S - t * S) for t in range(0, 160 - 30 * (i % 2), 2)]
    d.line(pts, fill="#ff751f", width=7 * S, joint="curve")
cover = big.resize((W, H), Image.LANCZOS); dr = ImageDraw.Draw(cover)
dr.rectangle((0, 640, W, 650), fill="#a64200")
y = 640 + 36
dr.text((40, y), "TRÀ THƯ", font=mont(52), fill="#1a1a1a"); y += 66
s_ = ImageFont.truetype(str(F / "BeVietnamPro-Regular.ttf"), 21)
dr.text((40, y + 6), "Bản dịch tiếng Việt của The Book of Tea", font=s_, fill="#57514a"); y += 40
dr.text((40, y), "Okakura Kakuzō", font=ImageFont.truetype(str(F / "BeVietnamPro-Medium.ttf"), 21), fill="#1a1a1a"); y += 36
dr.text((40, y), "LUDO SCHOOL", font=mont(16), fill="#a64200")
coverp = R / "assets/covers/the-book-of-tea-vi.jpg"; cover.save(coverp, quality=88)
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
