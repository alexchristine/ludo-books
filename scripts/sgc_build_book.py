"""Ghép 5 phần đã dịch (Gemini) của Serious Games Cookbook: A beginner's guide to using and designing serious games
(Whitby, Mao, Stawarz, Marrero, Walton; University of Warwick Press, 2024; CC BY-NC 4.0) thành sách tiếng Việt (EPUB và PDF).
Có tranh minh hoạ của Miranda Bennett Margrave (thuộc sách). 14 hình chụp game của bên thứ ba (Hình 1–14) được đưa vào kèm nguồn (Hùng duyệt, 18/12/2026; img/fig-NN.jpg trích từ PDF gốc).
Dùng: python3 scripts/sgc_build_book.py"""
import re, json, pathlib, subprocess
from PIL import Image, ImageDraw, ImageFont
R = pathlib.Path(__file__).resolve().parents[1]
T = R / "translations/serious-games-cookbook"; OUT = R / "files/serious-games-cookbook-vi"; OUT.mkdir(parents=True, exist_ok=True)
TITLE = "Sổ tay serious game"
SHOW_FIGS = True
raw = []
for n in range(1, 6):
    t = (T / f"raw/sgc-{n:02d}.md").read_text(encoding="utf-8")
    raw.append(re.sub(r"^=== FILE .*?===\s*\n", "", t.strip()).strip())
book = raw[0] + "\n\n" + raw[1] + "\n\n" + raw[2] + " " + raw[3] + "\n\n" + raw[4]   # phần 3 dừng giữa câu, phần 4 nối tiếp
# Bảng 16: Gemini đảo cột, đưa "Nhiệm vụ" lên trước như bản gốc
book = re.sub(r"\| Đã xong \| Nhiệm vụ \|\n\| --- \| --- \|\n((?:\| \| .*\|\n?)+)",
              lambda m: "| Nhiệm vụ | Đã xong |\n| --- | --- |\n" + "".join(f"| {l[4:-2].strip()} | |\n" for l in m.group(1).strip().split("\n")),
              book)
# Bảng "Danh mục | Mô tả": cột đầu hẹp (30/70) thay vì chia đôi
book = book.replace("| Danh mục | Mô tả |\n| --- | --- |", "| Danh mục | Mô tả |\n|------|--------------|")
# Tranh minh hoạ của sách, đặt gần chỗ chúng xuất hiện trong bản gốc
ILL = [  # (dòng neo, ảnh, đặt sau/ trước)
    ("| *Các chiến lược thay đổi thái độ* |", "ill-vac.png", "after_table"),
    ("# Sử dụng Serious Game", "ill-soc.png", "before"),
    ("# Sử dụng Serious Game", "ill-su-dung.png", "after_para"),
    ("# Thiết kế Serious Game", "ill-thiet-ke.png", "after_para"),
    ("- **Trục bối cảnh thế giới.**", "ill-rua.png", "after_para"),
    ("*Bảng 13. ", "ill-ong.png", "after_table"),
    ("*Bảng 16. ", "ill-khi.png", "after_table"),
]
def put(book, anchor, img, mode):
    i = book.index(anchor); tag = f"![](img/{img}){{.vix}}"
    if mode == "before": return book[:i] + tag + "\n\n" + book[i:]
    if mode == "after_para":
        j = book.find("\n\n", book.find("\n\n", i) + 2) if anchor.startswith("#") else book.find("\n\n", i)
        return book[:j] + "\n\n" + tag + book[j:]
    k = book.rfind("\n", 0, i) if book[i] == "|" else book.find("\n|", i)   # neo nằm trong bảng: bắt đầu từ dòng đó
    while True:
        nl = book.find("\n", k + 1)
        if nl == -1 or not book[nl + 1:].startswith("|"): break
        k = nl
    end = book.find("\n", k + 1); end = len(book) if end == -1 else end
    return book[:end] + "\n\n" + tag + book[end:]
for a, im, md in ILL:
    book = put(book, a, im, md)
FIGN = [0]
def fig(m):
    FIGN[0] += 1; n = int(m.group(1))
    return (f"![](img/fig-{n:02d}.jpg)\n\n" if SHOW_FIGS else "") + m.group(0)
book = re.sub(r"^\*Hình (\d+)\..*$", fig, book, flags=re.M)
# Chú thích bảng đứng ngay trên bảng: không để tách khỏi bảng khi sang trang
book = re.sub(r"^(\*Bảng \d+\..*\*)$", r"::: {.tabcap}\n\1\n:::", book, flags=re.M)
assert FIGN[0] == 14, FIGN[0]
# Tài liệu tham khảo giữ tiếng Anh
BIB = json.loads((T / "biblio.json").read_text(encoding="utf-8"))
def esc(t): return t.replace("*", r"\*").replace("_", r"\_").replace("[", r"\[").replace("]", r"\]")
book = book.replace("<<BIBLIO>>", "\n".join(f"::: {{.biblio}}\n{esc(x)}\n:::\n" for x in BIB))
assert "<<BIBLIO" not in book
book = book.replace("$", r"\$").replace("<br>", "<br />")   # EPUB là XHTML: thẻ <br> phải tự đóng
book = re.sub(r"\n{3,}", "\n\n", book).strip()
front = f"""---
title: "{TITLE}"
subtitle: "Hướng dẫn nhập môn sử dụng và thiết kế serious game. Bản dịch tiếng Việt của Serious Games Cookbook"
author: ["Matthew Whitby", "Feng Mao", "Katarzyna Stawarz", "Shasta Marrero", "Jo Lindsay Walton"]
lang: vi
toc-title: "Mục lục"
rights: "Nguyên tác © 2024 các tác giả, University of Warwick Press, giấy phép CC BY-NC 4.0. Bản dịch: Ludo School, chia sẻ theo CC BY-NC 4.0."
publisher: "Ludo School · Ludo Lab"
---

# Về bản dịch này {{.unnumbered}}

Serious Games Cookbook là sổ tay thực hành của GamEngage, mạng lưới các nhà nghiên cứu, nhà phát triển và người thực hành dùng serious game cho thích ứng với biến đổi khí hậu và xây dựng khả năng chống chịu. Sách đi qua hai vai trò: người sử dụng serious game (chọn mục tiêu, chọn game, điều phối buổi chơi) và nhà thiết kế serious game (nội dung và chủ đề, cơ chế chính là thông điệp, luôn nghĩ đến người chơi, chiến lược thay đổi thái độ). Mỗi phần có tình huống ví dụ, nhiệm vụ, câu hỏi cần cân nhắc và game ví dụ.

Tác giả: Matthew Whitby, Feng Mao, Katarzyna Stawarz, Shasta Marrero và Jo Lindsay Walton. Minh hoạ: Miranda Bennett Margrave.

Bản dịch giữ nguyên tên game, tên người và tên tổ chức; danh mục tài liệu tham khảo ở cuối sách giữ nguyên tiếng Anh. Sách có tranh minh hoạ của bản gốc. Sách có đủ 14 hình chụp game của bản gốc, kèm nguồn như bản gốc; các hình này thuộc quyền của chủ sở hữu tương ứng và không thuộc giấy phép của bản dịch.

Bản dịch tiếng Việt do Ludo School thực hiện và chia sẻ theo cùng giấy phép CC BY-NC 4.0: bạn được sao chép, chia sẻ và phỏng theo cho mục đích phi thương mại, miễn là ghi công tác giả và Ludo School, dẫn link giấy phép và nêu rõ những thay đổi.

Trích dẫn nguyên tác: Whitby, M., Mao, F., Stawarz, K., Marrero, S. & Walton, J.L. (2024) Serious Games Cookbook: A beginner's guide to using and designing serious games. University of Warwick Press. https://doi.org/10.31273/978-1-911675-13-6
"""
md = T / "book.vi.md"; md.write_text(front + "\n\n" + book + "\n", encoding="utf-8")
# Bìa: tranh mở chương "Sử dụng Serious Game" của Miranda Bennett Margrave (thuộc sách, CC BY-NC 4.0), theo kiểu bìa thư viện.
F = R / "scripts/fonts"
def mont(sz):
    f = ImageFont.truetype(str(F / "Montserrat.ttf"), sz)
    try: f.set_variation_by_axes([700])
    except Exception: pass
    return f
W, H = 600, 900
SHELF = "#2f6f5e"
cover = Image.new("RGB", (W, H), "#f6f2e8"); dr = ImageDraw.Draw(cover)
tf = mont(34); band = 70 + int(tf.size * 1.25) * 2 + 40
art = Image.open(T / "img/cover-art.png").convert("RGBA"); bg = Image.new("RGBA", art.size, "#f6f2e8"); art = Image.alpha_composite(bg, art).convert("RGB")
aw, ah = art.size; tw, th = W, H - band
cw = int(ah * tw / th)
if cw <= aw:
    x0 = int(aw * 0.55) - cw // 2; x0 = max(0, min(aw - cw, x0)); art = art.crop((x0, 0, x0 + cw, ah))
art = art.resize((tw, th), Image.LANCZOS)
cover.paste(art, (0, 0))
dr.rectangle((0, H - band, W, H - band + 10), fill=SHELF)
yy = H - band + 40
for ln in ("SỔ TAY", "SERIOUS GAME"):
    dr.text((40, yy), ln, font=tf, fill="#1a1a1a"); yy += int(tf.size * 1.25)
dr.text((40, yy + 8), "Whitby, Mao, Stawarz, Marrero, Walton", font=ImageFont.truetype(str(F / "BeVietnamPro-Regular.ttf"), 22), fill="#57514a")
coverp = R / "assets/covers/serious-games-cookbook-vi.jpg"; cover.save(coverp, quality=86)
css = R / "scripts/book.css"
epub = OUT / "so-tay-serious-game.epub"
subprocess.run(["pandoc", str(md), "-o", str(epub), "--toc", "--toc-depth=2", "--split-level=1", f"--css={css}",
                f"--epub-cover-image={coverp}", f"--epub-embed-font={F / 'Literata.ttf'}", "--resource-path", str(T)], check=True)
pcss = T / "pdf.css"; pcss.write_text(css.read_text(encoding="utf-8").replace('url("../fonts/Literata.ttf")', 'url("' + (F / 'Literata.ttf').as_uri() + '")')
                                      + "\nimg{max-width:100%}\n")
html = T / "book.vi.html"
subprocess.run(["pandoc", str(md), "-s", "-o", str(html), "--toc", "--toc-depth=2", f"--css={pcss}",
                "--resource-path", str(T), "--metadata", f"pagetitle={TITLE}"], check=True)
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(); pg.goto(html.as_uri()); pg.wait_for_timeout(500)
    pg.pdf(path=str(OUT / "so-tay-serious-game.pdf"), format="A5", margin={"top": "18mm", "bottom": "18mm", "left": "16mm", "right": "16mm"},
           display_header_footer=True, header_template="<span></span>",
           footer_template='<div style="font-size:8px;width:100%;text-align:center;color:#777"><span class="pageNumber"></span></div>')
    b.close()
html.unlink(); pcss.unlink()
print("ok", epub.stat().st_size // 1024, "KB epub")
