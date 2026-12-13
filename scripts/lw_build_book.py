"""Ghép 4 phần đã dịch của Little Wars (H. G. Wells, 1913) thành sách tiếng Việt (EPUB và PDF), và dựng bìa.
Dùng: python3 scripts/lw_build_book.py  (cần pandoc; PDF dựng bằng Chromium qua Playwright)."""
import re, pathlib, subprocess
from PIL import Image, ImageDraw, ImageFont
R = pathlib.Path(__file__).resolve().parents[1]
T = R / "translations/little-wars"; OUT = R / "files/little-wars-vi"; OUT.mkdir(parents=True, exist_ok=True)
TITLE = "Những cuộc chiến tí hon"
CAP = {
    "img-010a.jpg": "Một vùng đất đã bày sẵn cho trò chơi chiến tranh", "img-010b.jpg": "Những vùng đất đã bày sẵn cho trò chơi chiến tranh",
    "img-018a.jpg": "Trò chơi chiến tranh ngoài trời", "img-018b.jpg": "Trò chơi chiến tranh ngoài trời", "img-030a.jpg": "Trò chơi chiến tranh ngoài trời",
    "img-030b.jpg": "Hình 1. Trận Hook's Farm. Toàn cảnh chiến trường và quân Đỏ",
    "img-040a.jpg": "Hình 2. Trận Hook's Farm. Quân Xanh nhìn gần",
    "img-040b.jpg": "Hình 3. Trận Hook's Farm. Vị trí hai đạo quân sau lượt đi đầu tiên",
    "img-052a.jpg": "Hình 4. Trận Hook's Farm. Trận đánh diễn biến nhanh",
    "img-052b.jpg": "Hình 5a. Trận Hook's Farm. Kỵ binh Đỏ xung phong vào pháo Xanh",
    "img-062a.jpg": "Hình 5b. Trận Hook's Farm. Sau cuộc cận chiến hỗn loạn của kỵ binh",
    "img-062b.jpg": "Hình 6a. Trận Hook's Farm. Tù binh bị giải về phía sau",
    "img-072a.jpg": "Hình 6b. Trận Hook's Farm. Vị trí hai đạo quân khi quân Xanh kết thúc lượt đi thứ ba",
    "img-072b.jpg": "Hình 7. Trận Hook's Farm. Cánh trái quân Đỏ cố nhập vào đại quân",
    "img-084a.jpg": "Hình 8. Trận Hook's Farm. Quân Đỏ chịu tổn thất nặng nề",
    "img-084b.jpg": "Hình 9. Trận Hook's Farm. Quân Xanh toàn thắng",
}
parts = []
for n in range(1, 5):
    body = "\n".join((T / f"lw-{n:02d}.vi.md").read_text(encoding="utf-8").split("\n")[1:])
    body = re.sub(r"^\[\d+\] ", "", body, flags=re.M)
    body = re.sub(r"!\[[^\]]*\]\(img/([^)]+)\)", lambda m: f"![{CAP[m.group(1)]}](img/{m.group(1)})", body)
    parts.append(body)
book = "\n\n".join(parts)
# Trang tên của bản gốc thay bằng phần "Về bản dịch"; chương La Mã: "### I" + "### TÊN" → "# I. Tên"
book = book[book.index("### I\n"):]
def sc(t):
    t = t.strip().lower(); t = t[:1].upper() + t[1:]
    for a, b in [("hook's farm", "Hook's Farm"), ("little wars", "Little Wars"), ("little war", "Little War"), ("kriegspiel", "Kriegspiel"), ("firely", "Firely")]:
        t = re.sub(re.escape(a), b, t, flags=re.I)
    return t
book = re.sub(r"^### (PHỤ LỤC)\n\n### (.+)$", lambda m: f"# Phụ lục. {sc(m.group(2))}", book, flags=re.M)
book = re.sub(r"^### ([IVX]+)\n\n### (.+)$", lambda m: f"# {m.group(1)}. {sc(m.group(2))}", book, flags=re.M)
book = re.sub(r"^### (.+)$", lambda m: "# " + sc(m.group(1)), book, flags=re.M)
book = re.sub(r"^#### (.+)$", lambda m: "## " + sc(m.group(1)), book, flags=re.M)
front = f"""---
title: "{TITLE}"
subtitle: "Bản dịch tiếng Việt của Little Wars"
author: ["H. G. Wells"]
lang: vi
toc-title: "Mục lục"
rights: "Nguyên tác (1913) thuộc phạm vi công cộng. Bản dịch: Ludo School."
publisher: "Ludo School · Ludo Lab"
---

# Về bản dịch này {{.unnumbered}}

*Little Wars* (1913) của H. G. Wells, tác giả *Chiến tranh giữa các thế giới*, là bộ luật chơi wargame với lính đồ chơi đầu tiên viết cho người chơi phổ thông, có tên đầy đủ là "trò chơi dành cho các cậu bé từ mười hai đến một trăm năm mươi tuổi và cho những cô bé thông minh hơn hẳn, vốn ưa thích trò chơi và sách vở của con trai". Sách kể lại cách Wells và bạn bè làm ra trò chơi qua từng lần chơi thử, trình bày bộ luật hoàn chỉnh, tường thuật một trận đánh mẫu, và kết thúc bằng phụ lục về Kriegspiel, trò chơi mô phỏng chiến tranh của giới quân sự.

Đọc hôm nay, đây là một văn bản thiết kế game hiếm có: tác giả ghi lại vì sao từng luật được thêm vào hay bỏ đi, giống một bản nhật ký playtest. Giọng văn châm biếm và tinh thần phản chiến ở cuối sách là của chính Wells, viết một năm trước Thế chiến thứ nhất.

Bản dịch tiếng Việt do Ludo School thực hiện, có đối chiếu với bản gốc. Các số đo (inch, foot, yard) giữ nguyên như nguyên tác. Hình minh hoạ lấy từ ấn bản gốc. Nguyên tác thuộc phạm vi công cộng; bản dịch được chia sẻ tự do.

Nguyên tác: Project Gutenberg #3691, https://www.gutenberg.org/ebooks/3691
"""
md = T / "book.vi.md"; md.write_text(front + "\n\n" + book, encoding="utf-8")
# Bìa: dùng hình 1 của chính cuốn sách (phạm vi công cộng)
F = R / "scripts/fonts"
def mont(sz):
    f = ImageFont.truetype(str(F / "Montserrat.ttf"), sz)
    try: f.set_variation_by_axes([700])
    except Exception: pass
    return f
W, H = 600, 900
art = Image.open(T / "img/img-030b.jpg").convert("L").convert("RGB"); art = art.crop((0, 0, art.width, int(art.height * 0.9)))  # bỏ dòng chú thích tiếng Anh in dưới ảnh
k = max(W / art.width, 640 / art.height); art = art.resize((int(art.width * k), int(art.height * k)), Image.LANCZOS)
cover = Image.new("RGB", (W, H), "#efe9dd"); cover.paste(art.crop(((art.width - W) // 2, 0, (art.width - W) // 2 + W, 640)), (0, 0))
dr = ImageDraw.Draw(cover); band = H - 640
dr.rectangle((0, 640, W, 650), fill="#a64200")
y = 640 + 36
for ln in ["NHỮNG CUỘC CHIẾN", "TÍ HON"]: dr.text((40, y), ln, font=mont(42), fill="#1a1a1a"); y += 54
s = ImageFont.truetype(str(F / "BeVietnamPro-Regular.ttf"), 21)
dr.text((40, y + 6), "Bản dịch tiếng Việt của Little Wars", font=s, fill="#57514a"); y += 40
dr.text((40, y), "H. G. Wells", font=ImageFont.truetype(str(F / "BeVietnamPro-Medium.ttf"), 21), fill="#1a1a1a"); y += 36
dr.text((40, y), "LUDO SCHOOL", font=mont(16), fill="#a64200")
coverp = R / "assets/covers/little-wars-vi.jpg"; cover.save(coverp, quality=88)
css = R / "scripts/book.css"
epub = OUT / "nhung-cuoc-chien-ti-hon.epub"
subprocess.run(["pandoc", str(md), "-o", str(epub), "--toc", "--toc-depth=1", "--split-level=1", f"--css={css}",
                f"--epub-cover-image={coverp}", f"--epub-embed-font={F / 'Literata.ttf'}", "--resource-path", str(T)], check=True)
pcss = T / "pdf.css"; pcss.write_text(css.read_text(encoding="utf-8").replace('url("../fonts/Literata.ttf")', 'url("' + (F / 'Literata.ttf').as_uri() + '")'))
html = T / "book.vi.html"
subprocess.run(["pandoc", str(md), "-s", "-o", str(html), "--toc", "--toc-depth=1", f"--css={pcss}",
                "--resource-path", str(T), "--metadata", f"pagetitle={TITLE}"], check=True)
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(); pg.goto(html.as_uri()); pg.wait_for_timeout(500)
    pg.pdf(path=str(OUT / "nhung-cuoc-chien-ti-hon.pdf"), format="A5", margin={"top": "18mm", "bottom": "18mm", "left": "16mm", "right": "16mm"},
           display_header_footer=True, header_template="<span></span>",
           footer_template='<div style="font-size:8px;width:100%;text-align:center;color:#777"><span class="pageNumber"></span></div>')
    b.close()
html.unlink(); pcss.unlink()
print("ok", epub.stat().st_size // 1024, "KB epub")
