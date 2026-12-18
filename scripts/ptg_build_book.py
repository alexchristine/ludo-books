"""Ghép 47 phần đã dịch của Paratextualizing Games: Investigations on the Paraphernalia and Peripheries of Play (Benjamin Beil,
Gundolf S. Freyermuth, Hanns Christian Schmidt chủ biên, transcript Verlag, 2021, CC BY-SA 4.0) thành sách tiếng Việt (EPUB và PDF),
ghép lại thư mục tham khảo tiếng Anh vào cuối từng chương, đưa hình của bản gốc vào (Hùng duyệt đưa hết, 18/12/2026), và dựng bìa.
Dùng: python3 scripts/ptg_build_book.py"""
import re, pathlib, subprocess
from PIL import Image, ImageDraw, ImageFont
R = pathlib.Path(__file__).resolve().parents[1]
T = R / "translations/paratextualizing-games"; OUT = R / "files/paratextualizing-games-vi"; OUT.mkdir(parents=True, exist_ok=True)
TITLE = "Cận văn bản hoá game"
parts = []
CAPN = [0]
def add_figs(body):
    # Chú thích hình/bảng "*Hình …*" theo thứ tự trong sách ứng với img/cap-NN.jpg (scripts/ptg_figs_extract.py); ảnh đặt ngay sau chú thích,
    # trước dòng "Nguồn:" như trong bản gốc. Bảng dạng chữ không có ảnh.
    out = []
    for blk in re.split(r"\n\s*\n", body):
        out.append(blk)
        if re.match(r"^\[\d+\] \*(Hình|Bảng)", blk.strip()):
            CAPN[0] += 1
            f = T / f"img/cap-{CAPN[0]:02d}.jpg"
            if f.exists(): out.append(f"![](img/{f.name})")
    return "\n\n".join(out)
for n in range(1, 48):
    body = "\n".join((T / f"ptg-{n:02d}.vi.md").read_text(encoding="utf-8").split("\n")[1:])
    body = add_figs(body)
    body = re.sub(r"^\[\d+\] ", "", body, flags=re.M)
    parts.append(body)
book = "\n\n".join(parts)
assert CAPN[0] == 36, CAPN[0]
# Thư mục cuối chương (giữ tiếng Anh): thay dấu chỗ <<BIBLIO k>> bằng các mục trong biblio.json, có tiêu đề nhóm (Literature, Gamography…).
import json
BIB = json.loads((T / "biblio.json").read_text(encoding="utf-8"))
def md_escape(t):
    return t.replace("*", r"\*").replace("_", r"\_").replace("[", r"\[").replace("]", r"\]")
SEC = {"LITERATURE": "Tài liệu", "GAMOGRAPHY": "Danh mục game", "GAMOGRPAHY": "Danh mục game", "FILMOGRAPHY": "Danh mục phim", "FICTION": "Tác phẩm hư cấu"}
def bib(m):
    out, cur = ["**Tài liệu tham khảo**", ""], None
    for sec, x in BIB[m.group(1)]:
        if sec != cur:
            cur = sec; out += [f"*{SEC.get(sec.upper(), sec.title())}*", ""]
        out.append(f"::: {{.biblio}}\n{md_escape(x)}\n:::\n")
    return "\n".join(out)
book = re.sub(r"^<<BIBLIO (\d+)>>\s*$", bib, book, flags=re.M)
assert "<<BIBLIO" not in book
book = re.sub(r"^\*\*(Chú thích|Notes)\*\*$", "**Chú thích**", book, flags=re.M)
book = book.replace("$", r"\$")   # tránh pandoc hiểu $…$ là công thức
book = re.sub(r"\n{3,}", "\n\n", book).strip()
front = f"""---
title: "{TITLE}"
subtitle: "Khảo sát những vật phẩm và vùng ngoại vi của sự chơi. Bản dịch tiếng Việt của Paratextualizing Games"
author: ["Benjamin Beil", "Gundolf S. Freyermuth", "Hanns Christian Schmidt (chủ biên)"]
lang: vi
toc-title: "Mục lục"
rights: "Nguyên tác © 2021 các tác giả, transcript Verlag, giấy phép CC BY-SA 4.0. Bản dịch: Ludo School, chia sẻ theo CC BY-SA 4.0."
publisher: "Ludo School · Ludo Lab"
---

# Về bản dịch này {{.unnumbered}}

Paratextualizing Games (transcript Verlag, 2021) là tuyển tập nghiên cứu về những gì nằm quanh game: hộp và bao bì, bản đồ, tư liệu đi kèm, video Let's Play, livestream, video essay, cosplay, cho tới những đồ vật thuộc thế giới truyện. Mượn khái niệm "cận văn bản" (paratext) của Gérard Genette, các tác giả hỏi những thứ bên lề ấy định hình cách ta hiểu, chơi và nhớ về game ra sao.

Sau bài mở đầu của Gundolf S. Freyermuth, sách chia ba phần. Phần Lịch sử bàn về Discovery Tour của Assassin's Creed, bản đồ game và chủ nghĩa thực dân, hộp game Age of Empires và cách Nintendo dựng thương hiệu Mario. Phần Trình diễn bàn về chơi cùng khán giả, cosplay trên Twitch, Let's Play và video essay. Phần Vùng ngoại vi bàn về sự biến mất của hộp game, tính chơi của cận văn bản, isekai và những hiện vật của The Division.

Bản dịch giữ nguyên tên người, tên game, tên sách và tạp chí. Thư mục tài liệu tham khảo ở cuối mỗi chương được giữ nguyên tiếng Anh để bạn đọc tra cứu. Hình được lấy từ bản gốc, kèm nguồn như bản gốc; phần lớn là ảnh chụp game và tư liệu của bên thứ ba, thuộc quyền của các chủ sở hữu tương ứng.

Bản dịch tiếng Việt do Ludo School thực hiện, có đối chiếu với bản gốc, và được chia sẻ theo cùng giấy phép CC BY-SA 4.0: bạn được sao chép, chia sẻ và phỏng theo, kể cả cho mục đích thương mại, miễn là ghi công tác giả và Ludo School, và chia sẻ bản phỏng theo với cùng giấy phép. Giấy phép này không áp dụng cho các hình của bên thứ ba.

Nguyên tác: https://www.transcript-verlag.de/978-3-8376-5183-6/paratextualizing-games/
"""
md = T / "book.vi.md"; md.write_text(front + "\n\n" + book + "\n", encoding="utf-8")
# Bìa: tranh cổ điển thuộc phạm vi công cộng, theo kiểu bìa của scripts/make_art_covers.py (dải tên sách ở chân bìa).
# Tranh: Paul Cézanne, "Nghiên cứu cho Những người chơi bài" (khoảng 1890–92), Art Institute of Chicago, CC0: https://www.artic.edu/artworks/133136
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
y0 = int(ah * 0.02); ch = ah - 2 * y0; cw = int(ch * tw / th); x0 = max(0, int(aw * 0.40) - cw // 2)
art = art.crop((x0, y0, x0 + cw, y0 + ch)).resize((tw, th), Image.LANCZOS)
cover.paste(art, (0, 0))
dr.rectangle((0, H - band, W, H - band + 10), fill=SHELF)
yy = H - band + 40
for ln in ("CẬN VĂN BẢN", "HOÁ GAME"):
    dr.text((40, yy), ln, font=tf, fill="#1a1a1a"); yy += int(tf.size * 1.25)
dr.text((40, yy + 8), "Beil, Freyermuth, Schmidt (chủ biên)", font=ImageFont.truetype(str(F / "BeVietnamPro-Regular.ttf"), 22), fill="#57514a")
coverp = R / "assets/covers/paratextualizing-games-vi.jpg"; cover.save(coverp, quality=86)
css = R / "scripts/book.css"
epub = OUT / "can-van-ban-hoa-game.epub"
subprocess.run(["pandoc", str(md), "-o", str(epub), "--toc", "--toc-depth=2", "--split-level=1", f"--css={css}",
                f"--epub-cover-image={coverp}", f"--epub-embed-font={F / 'Literata.ttf'}", "--resource-path", str(T)], check=True)
pcss = T / "pdf.css"; pcss.write_text(css.read_text(encoding="utf-8").replace('url("../fonts/Literata.ttf")', 'url("' + (F / 'Literata.ttf').as_uri() + '")'))
html = T / "book.vi.html"
subprocess.run(["pandoc", str(md), "-s", "-o", str(html), "--toc", "--toc-depth=1", f"--css={pcss}",
                "--resource-path", str(T), "--metadata", f"pagetitle={TITLE}"], check=True)
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(); pg.goto(html.as_uri()); pg.wait_for_timeout(500)
    pg.pdf(path=str(OUT / "can-van-ban-hoa-game.pdf"), format="A5", margin={"top": "18mm", "bottom": "18mm", "left": "16mm", "right": "16mm"},
           display_header_footer=True, header_template="<span></span>",
           footer_template='<div style="font-size:8px;width:100%;text-align:center;color:#777"><span class="pageNumber"></span></div>')
    b.close()
html.unlink(); pcss.unlink()
print("ok", epub.stat().st_size // 1024, "KB epub")
