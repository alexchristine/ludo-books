"""Ghép 7 chương đã dịch của Hopes and Fears for Art (William Morris, 1882) thành sách tiếng Việt "Hy vọng và âu lo cho nghệ thuật" (EPUB và PDF), và dựng bìa.
Dùng: python3 scripts/bot_build_book.py  (cần pandoc; PDF dựng bằng Chromium qua Playwright)."""
import re, pathlib, subprocess
from PIL import Image, ImageDraw, ImageFont
R = pathlib.Path(__file__).resolve().parents[1]
T = R / "translations/hopes-and-fears-for-art"; OUT = R / "files/hopes-and-fears-for-art-vi"; OUT.mkdir(parents=True, exist_ok=True)
TITLE = "Hy vọng và âu lo cho nghệ thuật"
parts = []
for n in range(1, 17):
    body = "\n".join((T / f"hf-{n:02d}.vi.md").read_text(encoding="utf-8").split("\n")[1:])
    body = re.sub(r"^\[\d+\] ", "", body, flags=re.M)
    parts.append(body)
book = "\n\n".join(parts)
# "## CÁC NGHỆ THUẬT NHỎ^[…]" → "# Các nghệ thuật nhỏ^[…]" (mỗi bài diễn thuyết là một chương; chú thích ngày đọc giữ ở tiêu đề)
def head(m):
    t, note = m.group(1).strip(), m.group(2) or ""
    if t.isupper(): t = t[0] + t[1:].lower()
    return f"# {t}{note}"
book = re.sub(r"^#{1,3} ([^\^\n]+?)(\^\[[^\n]*\])?$", head, book, flags=re.M)
book = re.sub(r"\n{3,}", "\n\n", book).strip()
front = f"""---
title: "{TITLE}"
subtitle: "Bản dịch tiếng Việt của Hopes and Fears for Art"
author: ["William Morris"]
lang: vi
toc-title: "Mục lục"
rights: "Nguyên tác (1882) thuộc phạm vi công cộng. Bản dịch: Ludo School."
publisher: "Ludo School · Ludo Lab"
---

# Về bản dịch này {{.unnumbered}}

*Hopes and Fears for Art* (1882) gom năm bài diễn thuyết William Morris đọc ở London và Birmingham từ 1877 đến 1881. Morris là nhà thơ, nhà thiết kế vải, giấy dán tường, sách in, và là người khởi xướng phong trào Thủ công Mỹ nghệ (Arts and Crafts). Trong các bài nói này, ông bảo vệ "các nghệ thuật nhỏ", tức những thứ làm nên đồ dùng hằng ngày, và lập luận rằng nghệ thuật chỉ sống được khi người làm ra nó thấy niềm vui trong lao động.

Với người làm game, cuốn sách là một tiếng nói sớm về câu hỏi vẫn còn nóng: điều gì xảy ra với cái đẹp khi sản xuất chạy theo tốc độ và lợi nhuận, và người thợ có quyền được vui với công việc của mình không. Lời khuyên nổi tiếng của Morris, "đừng giữ trong nhà thứ gì bạn không biết là hữu ích hay tin là đẹp", nằm trong bài thứ ba.

Đây là những bài diễn thuyết thế kỷ 19 trước công chúng nước Anh, nên có những nhận định mang dấu ấn thời ấy. Bản dịch giữ nguyên để trung thành với văn bản gốc. Tên người, địa danh và tên tác phẩm giữ nguyên tiếng Anh. Chú thích là của chính tác giả.

Bản dịch tiếng Việt do Ludo School thực hiện, có đối chiếu với bản gốc. Nguyên tác thuộc phạm vi công cộng; bản dịch được chia sẻ tự do.

Nguyên tác: Project Gutenberg #3773, https://www.gutenberg.org/ebooks/3773
"""
md = T / "book.vi.md"; md.write_text(front + "\n\n" + book + "\n", encoding="utf-8")
# Bìa: tranh cổ điển thuộc phạm vi công cộng, theo kiểu bìa của scripts/make_art_covers.py (dải tên sách ở chân bìa).
# Tranh: William Morris, mẫu vải "Peacock and Dragon" (thiết kế 1878), Art Institute of Chicago, CC0: https://www.artic.edu/artworks/103918
F = R / "scripts/fonts"
def mont(sz):
    f = ImageFont.truetype(str(F / "Montserrat.ttf"), sz)
    try: f.set_variation_by_axes([700])
    except Exception: pass
    return f
W, H = 600, 900
cover = Image.new("RGB", (W, H), "#efe9dd"); dr = ImageDraw.Draw(cover)
tf = mont(34); band = 70 + int(tf.size * 1.25) * 2 + 40
art = Image.open(T / "img/cover-source.jpg").convert("RGB")
aw, ah = art.size; tw, th = W, H - band
x0, y0 = int(aw * 0.03), int(ah * 0.03); cw = aw - 2 * x0; ch = int(cw * th / tw)
if y0 + ch > ah: ch = ah - y0; cw = int(ch * tw / th); x0 = (aw - cw) // 2
art = art.crop((x0, y0, x0 + cw, y0 + ch)).resize((tw, th), Image.LANCZOS)
cover.paste(art, (0, 0))
dr.rectangle((0, H - band, W, H - band + 10), fill="#57514a")   # màu kệ lien-nganh
yy = H - band + 40
for ln in ("HY VỌNG VÀ ÂU LO", "CHO NGHỆ THUẬT"):
    dr.text((40, yy), ln, font=tf, fill="#1a1a1a"); yy += int(tf.size * 1.25)
dr.text((40, yy + 8), "William Morris", font=ImageFont.truetype(str(F / "BeVietnamPro-Regular.ttf"), 22), fill="#57514a")
coverp = R / "assets/covers/hopes-and-fears-for-art-vi.jpg"; cover.save(coverp, quality=86)
css = R / "scripts/book.css"
epub = OUT / "hy-vong-va-au-lo-cho-nghe-thuat.epub"
subprocess.run(["pandoc", str(md), "-o", str(epub), "--toc", "--toc-depth=1", "--split-level=1", f"--css={css}",
                f"--epub-cover-image={coverp}", f"--epub-embed-font={F / 'Literata.ttf'}", "--resource-path", str(T)], check=True)
pcss = T / "pdf.css"; pcss.write_text(css.read_text(encoding="utf-8").replace('url("../fonts/Literata.ttf")', 'url("' + (F / 'Literata.ttf').as_uri() + '")'))
html = T / "book.vi.html"
subprocess.run(["pandoc", str(md), "-s", "-o", str(html), "--toc", "--toc-depth=1", f"--css={pcss}",
                "--resource-path", str(T), "--metadata", f"pagetitle={TITLE}"], check=True)
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(); pg.goto(html.as_uri()); pg.wait_for_timeout(500)
    pg.pdf(path=str(OUT / "hy-vong-va-au-lo-cho-nghe-thuat.pdf"), format="A5", margin={"top": "18mm", "bottom": "18mm", "left": "16mm", "right": "16mm"},
           display_header_footer=True, header_template="<span></span>",
           footer_template='<div style="font-size:8px;width:100%;text-align:center;color:#777"><span class="pageNumber"></span></div>')
    b.close()
html.unlink(); pcss.unlink()
print("ok", epub.stat().st_size // 1024, "KB epub")
