"""Ghép 71 phần đã dịch của Historiographies of Game Studies: What It Has Been, What It Could Be (Alisha Karabinus, Carly A. Kocurek,
Cody Mejeur, Emma Vossen chủ biên, punctum books, 2025, CC BY-NC-SA 4.0) thành sách tiếng Việt (EPUB và PDF), ghép lại thư mục
tham khảo tiếng Anh vào cuối từng chương, và dựng bìa. Ảnh minh hoạ trong sách gốc không đưa vào.
Dùng: python3 scripts/hgs_build_book.py"""
import re, pathlib, subprocess
from PIL import Image, ImageDraw, ImageFont
R = pathlib.Path(__file__).resolve().parents[1]
T = R / "translations/historiographies-of-game-studies"; OUT = R / "files/historiographies-of-game-studies-vi"; OUT.mkdir(parents=True, exist_ok=True)
TITLE = "Những cách kể lịch sử nghiên cứu game"
import sys; sys.path.insert(0, str(R / "scripts")); from hgs_figs import add_figs
parts = []
for n in range(1, 72):
    body = "\n".join((T / f"hgs-{n:02d}.vi.md").read_text(encoding="utf-8").split("\n")[1:])
    body = add_figs(body)   # hình và bảng từ bản gốc, xem scripts/hgs_figs.py
    body = re.sub(r"^\[\d+\] ", "", body, flags=re.M)
    parts.append(body)
book = "\n\n".join(parts)
# Ghép lại thư mục tham khảo (giữ nguyên tiếng Anh) vào cuối từng chương; chương đếm theo thứ tự đề mục "## ".
import json, html as _h
BIB = json.loads((T / "biblio.json").read_text(encoding="utf-8"))
def md_escape(t):
    return t.replace("*", r"\*").replace("_", r"\_").replace("[", r"\[").replace("]", r"\]")
out, ch, done = [], -1, set()
def flush_bib():
    if ch >= 0 and str(ch) in BIB and ch not in done:
        done.add(ch)
        out.append("**Tài liệu tham khảo**\n")
        out.extend(f"::: {{.biblio}}\n{md_escape(x)}\n:::\n" for x in BIB[str(ch)])
for ln in book.split("\n"):
    if re.match(r"^#{1,2} ", ln):
        flush_bib()
        if ln.startswith("## "): ch += 1
    if re.match(r"^\*\*(Chú thích|Notes)\*\*$", ln.strip()): ln = "**Chú thích**"
    out.append(ln)
flush_bib()
book = "\n".join(out)
book = re.sub(r"^(#{3,4}) ", lambda m: m.group(1) + " ", book, flags=re.M)
book = re.sub(r"\n{3,}", "\n\n", book).strip()
front = f"""---
title: "{TITLE}"
subtitle: "Ngành này đã là gì và có thể là gì. Bản dịch tiếng Việt của Historiographies of Game Studies"
author: ["Alisha Karabinus", "Carly A. Kocurek", "Cody Mejeur", "Emma Vossen (chủ biên)"]
lang: vi
toc-title: "Mục lục"
rights: "Nguyên tác © 2025 các tác giả, punctum books, giấy phép CC BY-NC-SA 4.0. Bản dịch: Ludo School, chia sẻ theo CC BY-NC-SA 4.0."
publisher: "Ludo School · Ludo Lab"
---

# Về bản dịch này {{.unnumbered}}

Historiographies of Game Studies (punctum books, 2025) là tuyển tập hơn ba mươi chương nhìn lại lịch sử của ngành nghiên cứu game: ngành này đã hình thành ra sao, những câu chuyện nào thường được kể về nó, và những tiếng nói, phương pháp, khu vực nào đã bị bỏ ra ngoài. Sách gồm tiểu luận, nghiên cứu và phỏng vấn với những người đặt nền móng cho ngành như Janet Murray, Espen Aarseth, Henry Jenkins và Kishonna Gray.

Sách chia bốn phần: thiết chế và hạ tầng của ngành; những câu chuyện khởi nguồn khác ngoài câu chuyện quen thuộc; phương pháp và những chia rẽ (analog và kỹ thuật số, tự dân tộc chí, bảo tồn game); và những quỹ đạo của ngành ở nhiều quốc gia, ngôn ngữ.

Với người làm game, sách cho thấy những khái niệm quen thuộc (ludology, tự sự, vòng tròn ma thuật, game hoá) đến từ đâu và đã bị tranh cãi thế nào. Với người nghiên cứu và giảng dạy ở Việt Nam, sách là tấm bản đồ của một ngành học còn rất trẻ, kèm lời nhắc rằng lịch sử của nó vẫn đang được viết, kể cả bằng những ngôn ngữ ngoài tiếng Anh.

Bản dịch giữ nguyên tên người, tên game, tên sách và tạp chí. Thư mục tài liệu tham khảo ở cuối mỗi chương được giữ nguyên tiếng Anh để bạn đọc tra cứu. Hình, biểu đồ và bảng được lấy từ bản gốc, chữ trong biểu đồ và bảng vẫn bằng tiếng Anh. Một vài ảnh của bên thứ ba chưa được đưa vào; ở những chỗ đó, chú thích hình được giữ trong lời văn.

Bản dịch tiếng Việt do Ludo School thực hiện, có đối chiếu với bản gốc, và được chia sẻ theo cùng giấy phép CC BY-NC-SA 4.0: bạn được sao chép, chia sẻ và phỏng theo cho mục đích phi thương mại, miễn là ghi công tác giả và Ludo School, và chia sẻ bản phỏng theo với cùng giấy phép.

Nguyên tác: https://punctumbooks.com/titles/historiographies-of-game-studies/
"""
md = T / "book.vi.md"; md.write_text(front + "\n\n" + book + "\n", encoding="utf-8")
# Bìa: tranh cổ điển thuộc phạm vi công cộng, theo kiểu bìa của scripts/make_art_covers.py (dải tên sách ở chân bìa).
# Tranh: Torii Kiyohiro, "Những người chơi sugoroku" (khoảng 1750), Art Institute of Chicago, CC0: https://www.artic.edu/artworks/19696
F = R / "scripts/fonts"
def mont(sz):
    f = ImageFont.truetype(str(F / "Montserrat.ttf"), sz)
    try: f.set_variation_by_axes([700])
    except Exception: pass
    return f
W, H = 600, 900
SHELF = "#983a34"   # màu kệ nghien-cuu
cover = Image.new("RGB", (W, H), "#efe9dd"); dr = ImageDraw.Draw(cover)
tf = mont(30); band = 70 + int(tf.size * 1.25) * 2 + 40
art = Image.open(T / "img/cover-source.jpg").convert("RGB")
aw, ah = art.size; tw, th = W, H - band
x0, y0 = int(aw * 0.03), int(ah * 0.03); cw = aw - 2 * x0; ch = int(cw * th / tw)
if y0 + ch > ah: ch = ah - y0; cw = int(ch * tw / th); x0 = (aw - cw) // 2
art = art.crop((x0, y0, x0 + cw, y0 + ch)).resize((tw, th), Image.LANCZOS)
cover.paste(art, (0, 0))
dr.rectangle((0, H - band, W, H - band + 10), fill=SHELF)
yy = H - band + 40
for ln in ("NHỮNG CÁCH KỂ LỊCH SỬ", "NGHIÊN CỨU GAME"):
    dr.text((40, yy), ln, font=tf, fill="#1a1a1a"); yy += int(tf.size * 1.25)
dr.text((40, yy + 8), "Karabinus, Kocurek, Mejeur, Vossen (chủ biên)", font=ImageFont.truetype(str(F / "BeVietnamPro-Regular.ttf"), 22), fill="#57514a")
coverp = R / "assets/covers/historiographies-of-game-studies-vi.jpg"; cover.save(coverp, quality=86)
css = R / "scripts/book.css"
epub = OUT / "nhung-cach-ke-lich-su-nghien-cuu-game.epub"
subprocess.run(["pandoc", str(md), "-o", str(epub), "--toc", "--toc-depth=2", "--split-level=1", f"--css={css}",
                f"--epub-cover-image={coverp}", f"--epub-embed-font={F / 'Literata.ttf'}", "--resource-path", str(T)], check=True)
pcss = T / "pdf.css"; pcss.write_text(css.read_text(encoding="utf-8").replace('url("../fonts/Literata.ttf")', 'url("' + (F / 'Literata.ttf').as_uri() + '")'))
html = T / "book.vi.html"
subprocess.run(["pandoc", str(md), "-s", "-o", str(html), "--toc", "--toc-depth=1", f"--css={pcss}",
                "--resource-path", str(T), "--metadata", f"pagetitle={TITLE}"], check=True)
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(); pg.goto(html.as_uri()); pg.wait_for_timeout(500)
    pg.pdf(path=str(OUT / "nhung-cach-ke-lich-su-nghien-cuu-game.pdf"), format="A5", margin={"top": "18mm", "bottom": "18mm", "left": "16mm", "right": "16mm"},
           display_header_footer=True, header_template="<span></span>",
           footer_template='<div style="font-size:8px;width:100%;text-align:center;color:#777"><span class="pageNumber"></span></div>')
    b.close()
html.unlink(); pcss.unlink()
print("ok", epub.stat().st_size // 1024, "KB epub")
