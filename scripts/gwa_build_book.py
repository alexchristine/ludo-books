"""Ghép 31 phần đã dịch của Game | World | Architectonics: Transdisciplinary Approaches on Structures and Mechanics, Levels and Spaces,
Aesthetics and Perception (Marc Bonner chủ biên, Heidelberg University Publishing, 2021, CC BY-SA 4.0) thành sách tiếng Việt (EPUB và PDF),
ghép lại thư mục tham khảo tiếng Anh vào cuối từng chương, đưa đủ 58 hình và bảng của bản gốc vào (Hùng duyệt, 18/12/2026), và dựng bìa.
Dùng: python3 scripts/gwa_build_book.py"""
import re, pathlib, subprocess
from PIL import Image, ImageDraw, ImageFont
R = pathlib.Path(__file__).resolve().parents[1]
T = R / "translations/game-world-architectonics"; OUT = R / "files/game-world-architectonics-vi"; OUT.mkdir(parents=True, exist_ok=True)
TITLE = "Game | Thế giới | Kiến trúc tính"
parts = []
CAPN = [0]
# Hai bảng vẽ bằng chữ trong bản gốc bị trích thành một đoạn liền; thay bằng bảng tiếng Việt, không dùng ảnh bảng (cap-03, cap-08).
TABLES = {
 (6, 11): """| Trang web | Tổng số | Cỡ mẫu | Có (số lượng) | Không (số lượng) | Có (%) | Không (%) |
|---|---:|---:|---:|---:|---:|---:|
| LS2015.com | 310 | 172 | 114 | 58 | 66,3% | 33,7% |
| ls-portal.eu | 655 | 243 | 170 | 73 | 70,0% | 30,0% |
| fs15.lt | 802 | 265 | 177 | 88 | 66,8% | 33,2% |
| FarmingMod.com | 2943 | 340 | 191 | 149 | 56,2% | 43,8% |
| FarmingMods.net | 3105 | 342 | 186 | 156 | 54,4% | 45,6% |""",
 (8, 14): """| Loại hành động | Mô tả | Hình thái hành động | Tính chất hành động | Ví dụ tiêu biểu |
|------------|--------------------------|----------|----------|------------|
| Hành động người điều khiển thuộc thế giới truyện | Nhân vật đại diện sở hữu thiết bị nhiếp ảnh có thể sử dụng tuỳ ý. | Chơi tự do | Tuỳ chọn | Loạt game Watch Dogs, Red Dead Redemption 2, Firewatch |
| Hành động máy thuộc thế giới truyện | Người điều khiển buộc phải thực hiện một hành động game nhiếp ảnh để tiến triển trong game. | Chơi định sẵn (Quy trình) | Bắt buộc | Life is Strange, 1979 Revolution: Black Friday, Pokémon Go |
| Hành động máy ngoài thế giới truyện | Chế độ chụp ảnh tích hợp sẵn, chỉ truy cập được bằng cách tạm ngưng thế giới truyện của game. | Mã nguồn | Do người điều khiển khởi phát, tích hợp trong game | Horizon: Zero Dawn, Forza Horizon 3, Control |
| Hành động người điều khiển ngoài thế giới truyện | Tạm ngưng mã game đang chạy để sửa đổi game nhằm tạo ra hình ảnh. | Hack | Do người điều khiển khởi phát, nằm ngoài game | Duncan Harris, Leonardo Sang, K Putt, Ansel của Nvidia |"""}
NOIMG = {3, 8}
def add_figs(body):
    # Chú thích hình/bảng "*Hình …*" theo thứ tự trong sách ứng với img/cap-NN.jpg (scripts/gwa_figs_extract.py); ảnh đặt ngay sau chú thích,
    # trước dòng "Nguồn:" như trong bản gốc. Bảng dạng chữ không có ảnh.
    out = []
    for blk in re.split(r"\n\s*\n", body):
        out.append(blk)
        if re.match(r"^\[\d+\] \*(Hình|Bảng)", blk.strip()):
            CAPN[0] += 1
            f = T / f"img/cap-{CAPN[0]:02d}.jpg"
            if f.exists() and CAPN[0] not in NOIMG: out.append(f"![](img/{f.name})")
    return "\n\n".join(out)
for n in range(1, 32):
    body = "\n".join((T / f"gwa-{n:02d}.vi.md").read_text(encoding="utf-8").split("\n")[1:]).replace("\x07", "")
    if n == 8:   # hàng cuối của bảng dính vào phần cuối câu bị ngắt trang trước bảng: tách ra, nối phần câu về đoạn [12]
        m15 = re.search(r"^\[15\] .*?Ansel (.*)$", body, flags=re.M)
        body = re.sub(r"^(\[12\] .*)$", lambda m: m.group(1) + " " + m15.group(1), body, count=1, flags=re.M)
        body = body.replace(m15.group(0) + "\n", "", 1)
    for (pn, k), tb in TABLES.items():
        if pn == n: body = re.sub(rf"^\[{k}\] .*$", lambda m: f"[{k}] " + tb, body, count=1, flags=re.M)
    body = add_figs(body)
    body = re.sub(r"^\[\d+\] ", "", body, flags=re.M)
    parts.append(body)
book = "\n\n".join(parts)
assert CAPN[0] == 58, CAPN[0]
# Thư mục cuối chương (giữ tiếng Anh): thay dấu chỗ <<BIBLIO k>> bằng các mục trong biblio.json, có tiêu đề nhóm (Literature, Gamography…).
import json
BIB = json.loads((T / "biblio.json").read_text(encoding="utf-8"))
def md_escape(t):
    return t.replace("*", r"\*").replace("_", r"\_").replace("[", r"\[").replace("]", r"\]")
SEC = {"BIBLIOGRAPHY": "Tài liệu", "REFERENCES": "Tài liệu", "LUDOGRAPHY": "Danh mục game", "FILMOGRAPHY": "Danh mục phim", "DISCOGRAPHY": "Danh mục âm nhạc",
       "FIGURES": "Nguồn hình", "FIGURE": "Nguồn hình", "ARTISTIC WORKS": "Tác phẩm nghệ thuật"}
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
subtitle: "Những hướng tiếp cận liên ngành về cấu trúc và cơ chế, level và không gian, mỹ học và tri giác. Bản dịch tiếng Việt của Game | World | Architectonics"
author: ["Marc Bonner (chủ biên)"]
lang: vi
toc-title: "Mục lục"
rights: "Nguyên tác © 2021 các tác giả, Heidelberg University Publishing, giấy phép CC BY-SA 4.0. Bản dịch: Ludo School, chia sẻ theo CC BY-SA 4.0."
publisher: "Ludo School · Ludo Lab"
---

# Về bản dịch này {{.unnumbered}}

Game | World | Architectonics (Heidelberg University Publishing, 2021) là tuyển tập liên ngành về thế giới game như một công trình kiến trúc: chúng được dựng nên thế nào, vận hành ra sao, được cảm nhận và trải nghiệm thế nào. Các tác giả đến từ nghiên cứu game, lịch sử nghệ thuật, kiến trúc, truyền thông, triết học và thực hành thiết kế.

Sau bài dẫn nhập của Marc Bonner, sách chia bốn phần. Phần một bàn về tính chân thực, tính lịch sử và thực hành văn hoá: trải nghiệm trong và về thế giới game, từ bản đồ mod nông trại tới nhiếp ảnh trong game. Phần hai bàn về thế giới mở, skybox, frustum culling, cảnh quan và điều nhịp bằng tầm nhìn. Phần ba bàn về level, mê cung, hành lang và những không gian tự phản chiếu. Phần bốn bàn về tri giác, xúc giác, thực tế ảo và những vùng nằm ngoài ranh giới của bản đồ.

Bản dịch giữ nguyên tên người, tên game, tên sách và tạp chí. Thư mục tài liệu tham khảo, danh mục game và nguồn hình ở cuối mỗi chương được giữ nguyên tiếng Anh để bạn đọc tra cứu. Sách có đủ hình và bảng của bản gốc, kèm nguồn như bản gốc; phần lớn là ảnh chụp game và tư liệu của bên thứ ba, thuộc quyền của các chủ sở hữu tương ứng.

Bản dịch tiếng Việt do Ludo School thực hiện, có đối chiếu với bản gốc, và được chia sẻ theo cùng giấy phép CC BY-SA 4.0: bạn được sao chép, chia sẻ và phỏng theo, kể cả cho mục đích thương mại, miễn là ghi công tác giả và Ludo School, và chia sẻ bản phỏng theo với cùng giấy phép. Giấy phép này không áp dụng cho các hình của bên thứ ba và cho bìa của ấn bản gốc.

Nguyên tác: https://heiup.uni-heidelberg.de/catalog/book/752
"""
md = T / "book.vi.md"; md.write_text(front + "\n\n" + book + "\n", encoding="utf-8")
# Bìa: tranh cổ điển thuộc phạm vi công cộng, theo kiểu bìa của scripts/make_art_covers.py (dải tên sách ở chân bìa).
# Tranh: Giovanni Battista Piranesi, "Vòm Gothic", bản 14 trong loạt Nhà ngục tưởng tượng (1761), Art Institute of Chicago, CC0: https://www.artic.edu/artworks/7377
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
art = Image.open(T / "img/cover-source.jpg").convert("RGB").crop((126, 84, 706, 528))   # bỏ lề giấy quanh bản khắc
aw, ah = art.size; tw, th = W, H - band
y0 = int(ah * 0.02); ch = ah - 2 * y0; cw = int(ch * tw / th); x0 = max(0, int(aw * 0.45) - cw // 2)
art = art.crop((x0, y0, x0 + cw, y0 + ch)).resize((tw, th), Image.LANCZOS)
cover.paste(art, (0, 0))
dr.rectangle((0, H - band, W, H - band + 10), fill=SHELF)
yy = H - band + 40
for ln in ("GAME | THẾ GIỚI |", "KIẾN TRÚC TÍNH"):
    dr.text((40, yy), ln, font=tf, fill="#1a1a1a"); yy += int(tf.size * 1.25)
dr.text((40, yy + 8), "Marc Bonner (chủ biên)", font=ImageFont.truetype(str(F / "BeVietnamPro-Regular.ttf"), 22), fill="#57514a")
coverp = R / "assets/covers/game-world-architectonics-vi.jpg"; cover.save(coverp, quality=86)
css = R / "scripts/book.css"
epub = OUT / "game-the-gioi-kien-truc-tinh.epub"
subprocess.run(["pandoc", str(md), "-o", str(epub), "--toc", "--toc-depth=2", "--split-level=1", f"--css={css}",
                f"--epub-cover-image={coverp}", f"--epub-embed-font={F / 'Literata.ttf'}", "--resource-path", str(T)], check=True)
pcss = T / "pdf.css"; pcss.write_text(css.read_text(encoding="utf-8").replace('url("../fonts/Literata.ttf")', 'url("' + (F / 'Literata.ttf').as_uri() + '")'))
html = T / "book.vi.html"
subprocess.run(["pandoc", str(md), "-s", "-o", str(html), "--toc", "--toc-depth=1", f"--css={pcss}",
                "--resource-path", str(T), "--metadata", f"pagetitle={TITLE}"], check=True)
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(); pg.goto(html.as_uri()); pg.wait_for_timeout(500)
    pg.pdf(path=str(OUT / "game-the-gioi-kien-truc-tinh.pdf"), format="A5", margin={"top": "18mm", "bottom": "18mm", "left": "16mm", "right": "16mm"},
           display_header_footer=True, header_template="<span></span>",
           footer_template='<div style="font-size:8px;width:100%;text-align:center;color:#777"><span class="pageNumber"></span></div>')
    b.close()
html.unlink(); pcss.unlink()
print("ok", epub.stat().st_size // 1024, "KB epub")
