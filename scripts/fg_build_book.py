"""Ghép 2 phần đã dịch của Floor Games (H. G. Wells, 1911) thành sách tiếng Việt (EPUB và PDF), và dựng bìa.
Dùng: python3 scripts/lw_build_book.py  (cần pandoc; PDF dựng bằng Chromium qua Playwright)."""
import re, pathlib, subprocess
from PIL import Image, ImageDraw, ImageFont
R = pathlib.Path(__file__).resolve().parents[1]
T = R / "translations/floor-games"; OUT = R / "files/floor-games-vi"; OUT.mkdir(parents=True, exist_ok=True)
TITLE = "Trò chơi trên sàn nhà"
CAP = {
    "fg-09.jpg": "Vài gợi ý cho những người làm đồ chơi",
    "fg-01.jpg": "Toàn cảnh Quần đảo Kỳ diệu, tàu của thuyền trưởng F. R. W. đang thả neo",
    "fg-03.jpg": "Ngôi đền nhìn gần, cổng được canh giữ bởi những con quái vật bằng đất nặn",
    "fg-04.jpg": "Cuộc đột kích vào những người định cư trên đảo Pear Tree",
    "fg-02.jpg": "Đảo Ngôi đền, và cuộc đổ bộ của thuyền trưởng G. P. W. vào vùng đất của người da đỏ",
    "fg-06.jpg": "Nhà ga ở Blue End",
    "fg-05.jpg": "Toàn cảnh thành phố Chamois, với quán trọ Cherry Tree và khu phố mua sắm",
    "fg-07.jpg": "Ngọn đồi bậc thang nơi có toà thị chính; phía sau là vườn thú",
    "fg-08.jpg": "Trường bắn. Trên sân thượng, đội cận vệ thành phố duyệt binh chào hai ông thị trưởng",
}
# Vị trí hình trong bản in 1912 (Small, Maynard & Co.), đặt sau đoạn văn nói về cảnh đó: (phần, số đoạn) -> ảnh
PLACE = {(1, 13): "fg-09.jpg", (1, 17): "fg-01.jpg", (1, 18): "fg-03.jpg", (1, 20): "fg-04.jpg", (1, 22): "fg-02.jpg",
         (2, 32): "fg-06.jpg", (2, 35): "fg-05.jpg", (2, 36): "fg-07.jpg", (2, 39): "fg-08.jpg"}
parts = []
for n in range(1, 3):
    body = "\n".join((T / f"fg-{n:02d}.vi.md").read_text(encoding="utf-8").split("\n")[1:])
    body = re.sub(r"^\[[123]\] .*$", "", body, flags=re.M) if n == 1 else body   # bỏ trang tên của bản gốc
    body = re.sub(r"^\[(\d+)\] (.*)$", lambda m: m.group(0) + (f"\n\n![{CAP[PLACE[(n, int(m.group(1)))]]}](img/{PLACE[(n, int(m.group(1)))]})" if (n, int(m.group(1))) in PLACE else ""), body, flags=re.M)
    body = re.sub(r"^\[\d+\] ", "", body, flags=re.M)
    body = re.sub(r"!\[[^\]]*\]\(img/([^)]+)\)", lambda m: f"![{CAP[m.group(1)]}](img/{m.group(1)})", body)
    parts.append(body)
book = "\n\n".join(parts)
# Trang tên của bản gốc thay bằng phần "Về bản dịch"; chương La Mã: "### I" + "### TÊN" → "# I. Tên"
def sc(t):
    t = t.strip().lower(); t = t[:1].upper() + t[1:]
    for a, b in [("hook's farm", "Hook's Farm"), ("little wars", "Little Wars"), ("little war", "Little War"), ("kriegspiel", "Kriegspiel"), ("floor games", "Floor Games")]:
        t = re.sub(re.escape(a), b, t, flags=re.I)
    return t
book = re.sub(r"^### (PHỤ LỤC)\n\n### (.+)$", lambda m: f"# Phụ lục. {sc(m.group(2))}", book, flags=re.M)
book = re.sub(r"^### [^\n]*?([IVX]+)\n\n### (.+)$", lambda m: f"# {m.group(1)}. {sc(m.group(2))}", book, flags=re.M)
book = re.sub(r"^### (.+)$", lambda m: "# " + sc(m.group(1)), book, flags=re.M)
book = re.sub(r"^#### (.+)$", lambda m: "## " + sc(m.group(1)), book, flags=re.M)
front = f"""---
title: "{TITLE}"
subtitle: "Bản dịch tiếng Việt của Floor Games"
author: ["H. G. Wells"]
lang: vi
toc-title: "Mục lục"
rights: "Nguyên tác (1911) thuộc phạm vi công cộng. Bản dịch: Ludo School."
publisher: "Ludo School · Ludo Lab"
---

# Về bản dịch này {{.unnumbered}}

*Floor Games* (1911) là cuốn sách nhỏ H. G. Wells viết về những trò chơi ông cùng hai con trai bày ra trên sàn nhà: dựng đảo, xây thành phố, làm đường ray, với lính đồ chơi, gạch gỗ và những tấm ván. Hai năm sau, Wells viết tiếp *Little Wars*, bộ luật chơi lính đồ chơi mà Ludo Lab cũng đã dịch với tên *Những cuộc chiến tí hon*.

Đọc hôm nay, đây là tiền thân của sandbox game và city builder: người chơi tự đặt ra thế giới, tự kể chuyện về nó, và tự đổi luật khi chơi. Wells cũng tin rằng những trò chơi như thế nuôi dưỡng trí tưởng tượng cho những công việc lớn hơn của người lớn.

Sách viết năm 1911 nên có vài cách gọi về chủng tộc và thuộc địa mang định kiến của thời ấy. Bản dịch giữ nguyên để trung thành với văn bản gốc; Ludo School không tán thành những quan niệm này.

Bản dịch tiếng Việt do Ludo School thực hiện, có đối chiếu với bản gốc. Các số đo (inch, foot) giữ nguyên như nguyên tác. Ảnh chụp và hình vẽ lấy từ bản in năm 1912 của Small, Maynard & Co. (Thư viện Quốc hội Mỹ số hoá, lưu trên Internet Archive), cũng thuộc phạm vi công cộng. Nguyên tác thuộc phạm vi công cộng; bản dịch được chia sẻ tự do.

Nguyên tác: Project Gutenberg #3690, https://www.gutenberg.org/ebooks/3690
"""
md = T / "book.vi.md"; md.write_text(front + "\n\n" + book, encoding="utf-8")
# Bìa: chữ trên nền giấy, theo nhận diện Ludo School
F = R / "scripts/fonts"
def mont(sz):
    f = ImageFont.truetype(str(F / "Montserrat.ttf"), sz)
    try: f.set_variation_by_axes([700])
    except Exception: pass
    return f
W, H = 600, 900
cover = Image.new("RGB", (W, H), "#efe9dd"); dr = ImageDraw.Draw(cover)
for i in range(6):   # những khối gạch gỗ
    for j in range(4):
        if (i + j) % 3 == 0: dr.rectangle((60 + i * 80, 120 + j * 80, 60 + i * 80 + 66, 120 + j * 80 + 66), fill=["#c84e00", "#ff751f", "#57514a"][(i * j) % 3])
dr.rectangle((0, 640, W, 650), fill="#a64200")
y = 640 + 36
for ln in ["TRÒ CHƠI", "TRÊN SÀN NHÀ"]: dr.text((40, y), ln, font=mont(42), fill="#1a1a1a"); y += 54
s_ = ImageFont.truetype(str(F / "BeVietnamPro-Regular.ttf"), 21)
dr.text((40, y + 6), "Bản dịch tiếng Việt của Floor Games", font=s_, fill="#57514a"); y += 40
dr.text((40, y), "H. G. Wells", font=ImageFont.truetype(str(F / "BeVietnamPro-Medium.ttf"), 21), fill="#1a1a1a"); y += 36
dr.text((40, y), "LUDO SCHOOL", font=mont(16), fill="#a64200")
coverp = R / "assets/covers/floor-games-vi.jpg"; cover.save(coverp, quality=88)
css = R / "scripts/book.css"
epub = OUT / "tro-choi-tren-san-nha.epub"
subprocess.run(["pandoc", str(md), "-o", str(epub), "--toc", "--toc-depth=1", "--split-level=1", f"--css={css}",
                f"--epub-cover-image={coverp}", f"--epub-embed-font={F / 'Literata.ttf'}", "--resource-path", str(T)], check=True)
pcss = T / "pdf.css"; pcss.write_text(css.read_text(encoding="utf-8").replace('url("../fonts/Literata.ttf")', 'url("' + (F / 'Literata.ttf').as_uri() + '")'))
html = T / "book.vi.html"
subprocess.run(["pandoc", str(md), "-s", "-o", str(html), "--toc", "--toc-depth=1", f"--css={pcss}",
                "--resource-path", str(T), "--metadata", f"pagetitle={TITLE}"], check=True)
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(); pg.goto(html.as_uri()); pg.wait_for_timeout(500)
    pg.pdf(path=str(OUT / "tro-choi-tren-san-nha.pdf"), format="A5", margin={"top": "18mm", "bottom": "18mm", "left": "16mm", "right": "16mm"},
           display_header_footer=True, header_template="<span></span>",
           footer_template='<div style="font-size:8px;width:100%;text-align:center;color:#777"><span class="pageNumber"></span></div>')
    b.close()
html.unlink(); pcss.unlink()
print("ok", epub.stat().st_size // 1024, "KB epub")
