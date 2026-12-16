"""Ghép 42 phần đã dịch của Aesthetical and Philosophical Essays (Friedrich Schiller) thành sách tiếng Việt "Tiểu luận mỹ học và triết học" (EPUB và PDF), và dựng bìa.
Dùng: python3 scripts/ae_build_book.py  (cần pandoc; PDF dựng bằng Chromium qua Playwright)."""
import re, pathlib, subprocess
from PIL import Image, ImageDraw, ImageFont
R = pathlib.Path(__file__).resolve().parents[1]
T = R / "translations/aesthetical-essays"; OUT = R / "files/aesthetical-essays-vi"; OUT.mkdir(parents=True, exist_ok=True)
TITLE = "Tiểu luận mỹ học và triết học"
parts = []
for n in range(1, 43):
    body = "\n".join((T / f"ae-{n:02d}.vi.md").read_text(encoding="utf-8").split("\n")[1:])
    body = re.sub(r"^\[\d+\] ", "", body, flags=re.M)
    parts.append(body)
book = "\n\n".join(parts)
# Tiêu đề viết hoa toàn bộ → chữ thường kiểu câu, bỏ dấu chấm cuối. Các thư và các mục con là cấp 2, tiểu luận là cấp 1.
SUB = ("THƯ ", "VỀ PHẨM GIÁ", "THƠ CẢM THƯƠNG", "THƠ TRÀO PHÚNG", "THƠ BI CA", "THƠ ĐIỀN VIÊN")
def head(m):
    t = m.group(1).strip().rstrip(".")
    lvl = "##" if t.startswith(SUB) else "#"
    if t.startswith("THƯ "): return f"{lvl} Thư {t[4:]}"
    if t.isupper(): t = t[0] + t[1:].lower()
    return f"{lvl} {t}"
book = re.sub(r"^#{1,3} ([^\n]+)$", head, book, flags=re.M)
book = re.sub(r"\n{3,}", "\n\n", book).strip()
front = f"""---
title: "{TITLE}"
subtitle: "Bản dịch tiếng Việt của Aesthetical and Philosophical Essays"
author: ["Friedrich Schiller"]
lang: vi
toc-title: "Mục lục"
rights: "Nguyên tác và bản tiếng Anh thế kỷ 19 thuộc phạm vi công cộng. Bản dịch: Ludo School."
publisher: "Ludo School · Ludo Lab"
---

# Về bản dịch này {{.unnumbered}}

Friedrich Schiller (1759–1805) là nhà thơ, nhà viết kịch và triết gia Đức. Cuốn sách này gom các thư và tiểu luận mỹ học của ông, theo bản tiếng Anh thế kỷ 19, mà trung tâm là *Những bức thư về giáo dục thẩm mỹ cho con người* (1795). Trong Thư XV có câu được giới nghiên cứu game trích dẫn nhiều nhất: con người chỉ chơi khi là người theo nghĩa trọn vẹn nhất, và chỉ hoàn toàn là người khi chơi. Từ "xung năng chơi" của Schiller, các lý thuyết về chơi của Huizinga, Caillois và nhiều người làm game sau này đều có một gốc chung.

Ngoài các bức thư, sách còn có những tiểu luận về cái cao cả, cái bi cảm, vẻ duyên dáng và phẩm giá, thơ chất phác và thơ cảm thương, sân khấu và nghệ thuật bi kịch: những câu hỏi về cảm xúc, sự đồng cảm và hình thức mà người kể chuyện bằng game vẫn gặp mỗi ngày.

Đây là văn bản triết học cuối thế kỷ 18, nên câu văn dài và dày khái niệm. Bản dịch giữ thuật ngữ nhất quán: play instinct là "xung năng chơi", the sublime là "cái cao cả", semblance (Schein) là "vẻ bề ngoài". Câu trích tiếng Latinh và các thứ tiếng khác giữ nguyên văn, kèm nghĩa tiếng Việt trong ngoặc.

Bản dịch tiếng Việt do Ludo School thực hiện, có đối chiếu với bản gốc. Nguyên tác thuộc phạm vi công cộng; bản dịch được chia sẻ tự do.

Nguyên tác: Project Gutenberg #6798, https://www.gutenberg.org/ebooks/6798
"""
md = T / "book.vi.md"; md.write_text(front + "\n\n" + book + "\n", encoding="utf-8")
# Bìa: tranh cổ điển thuộc phạm vi công cộng, theo kiểu bìa của scripts/make_art_covers.py (dải tên sách ở chân bìa).
# Tranh: Hubert Robert, "The Old Temple" (1787/88), Art Institute of Chicago, CC0: https://www.artic.edu/artworks/57048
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
for ln in ("TIỂU LUẬN MỸ HỌC", "VÀ TRIẾT HỌC"):
    dr.text((40, yy), ln, font=tf, fill="#1a1a1a"); yy += int(tf.size * 1.25)
dr.text((40, yy + 8), "Friedrich Schiller", font=ImageFont.truetype(str(F / "BeVietnamPro-Regular.ttf"), 22), fill="#57514a")
coverp = R / "assets/covers/aesthetical-essays-vi.jpg"; cover.save(coverp, quality=86)
css = R / "scripts/book.css"
epub = OUT / "tieu-luan-my-hoc-va-triet-hoc.epub"
subprocess.run(["pandoc", str(md), "-o", str(epub), "--toc", "--toc-depth=1", "--split-level=1", f"--css={css}",
                f"--epub-cover-image={coverp}", f"--epub-embed-font={F / 'Literata.ttf'}", "--resource-path", str(T)], check=True)
pcss = T / "pdf.css"; pcss.write_text(css.read_text(encoding="utf-8").replace('url("../fonts/Literata.ttf")', 'url("' + (F / 'Literata.ttf').as_uri() + '")'))
html = T / "book.vi.html"
subprocess.run(["pandoc", str(md), "-s", "-o", str(html), "--toc", "--toc-depth=1", f"--css={pcss}",
                "--resource-path", str(T), "--metadata", f"pagetitle={TITLE}"], check=True)
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(); pg.goto(html.as_uri()); pg.wait_for_timeout(500)
    pg.pdf(path=str(OUT / "tieu-luan-my-hoc-va-triet-hoc.pdf"), format="A5", margin={"top": "18mm", "bottom": "18mm", "left": "16mm", "right": "16mm"},
           display_header_footer=True, header_template="<span></span>",
           footer_template='<div style="font-size:8px;width:100%;text-align:center;color:#777"><span class="pageNumber"></span></div>')
    b.close()
html.unlink(); pcss.unlink()
print("ok", epub.stat().st_size // 1024, "KB epub")
