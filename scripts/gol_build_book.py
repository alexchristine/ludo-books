"""Ghép 5 phần đã dịch của The Game of Logic (Lewis Carroll, 1886) thành sách tiếng Việt (EPUB và PDF), và dựng bìa.
Dùng: python3 scripts/lw_build_book.py  (cần pandoc; PDF dựng bằng Chromium qua Playwright)."""
import re, pathlib, subprocess
from PIL import Image, ImageDraw, ImageFont
R = pathlib.Path(__file__).resolve().parents[1]
T = R / "translations/the-game-of-logic"; OUT = R / "files/the-game-of-logic-vi"; OUT.mkdir(parents=True, exist_ok=True)
TITLE = "Trò chơi Logic"
CAP = {}
parts = []
for n in range(1, 6):
    body = "\n".join((T / f"gol-{n:02d}.vi.md").read_text(encoding="utf-8").split("\n")[1:])
    body = re.sub(r"^\[[12]\] .*$", "", body, flags=re.M) if n == 1 else body   # bỏ tên sách lặp của bản gốc
    body = re.sub(r"^\[\d+\] ", "", body, flags=re.M)
    body = re.sub(r"!\[[^\]]*\]\(img/([^)]+)\)", lambda m: f"![{CAP[m.group(1)]}](img/{m.group(1)})", body)
    parts.append(body)
book = "\n\n".join(parts).replace("&there4", "∴").replace("&there4;", "∴")
# Trang tên của bản gốc thay bằng phần "Về bản dịch"; chương La Mã: "### I" + "### TÊN" → "# I. Tên"
def sc(t):
    t = t.strip().lower(); t = t[:1].upper() + t[1:]
    for a, b in [("hook's farm", "Hook's Farm"), ("little wars", "Little Wars"), ("little war", "Little War"), ("kriegspiel", "Kriegspiel"), ("lewis carroll", "Lewis Carroll")]:
        t = re.sub(re.escape(a), b, t, flags=re.I)
    return t
book = re.sub(r"^### (PHỤ LỤC)\n\n### (.+)$", lambda m: f"# Phụ lục. {sc(m.group(2))}", book, flags=re.M)
book = re.sub(r"^### [^\n]*?([IVX]+)\.?\n\n### (.+)$", lambda m: f"# {m.group(1)}. {sc(m.group(2).rstrip('.'))}", book, flags=re.M)
book = re.sub(r"^### (.+)$", lambda m: "# " + sc(m.group(1)), book, flags=re.M)
book = re.sub(r"^#### (.+)$", lambda m: "## " + sc(m.group(1)), book, flags=re.M)
front = f"""---
title: "{TITLE}"
subtitle: "Bản dịch tiếng Việt của The Game of Logic"
author: ["Lewis Carroll"]
lang: vi
toc-title: "Mục lục"
rights: "Nguyên tác (1886) thuộc phạm vi công cộng. Bản dịch: Ludo School."
publisher: "Ludo School · Ludo Lab"
---

# Về bản dịch này {{.unnumbered}}

*The Game of Logic* (1886) là cuốn sách Lewis Carroll, tác giả *Alice ở xứ sở thần tiên* và cũng là giảng viên toán ở Oxford, viết để dạy trẻ em suy luận bằng một trò chơi: một tấm bàn kẻ ô và những quân đỏ, quân xám. Đặt quân lên bàn để biểu diễn các mệnh đề, rồi trượt quân để rút ra kết luận, người chơi học được tam đoạn luận mà không cần thuộc công thức.

Đọc hôm nay, đây là một ví dụ sớm và đẹp về việc biến một môn học khô khan thành trò chơi có luật, có bàn chơi và có phản hồi tức thì. Các sơ đồ trong sách giữ nguyên dạng vẽ bằng ký tự của bản Project Gutenberg; ô số 5 đến 16 ứng với tấm bàn ở đầu sách.

Bài thơ đề tặng ở đầu sách trong nguyên tác là một bài thơ chữ đầu (acrostic), các chữ cái đầu ghép thành tên một cô bé; bản dịch giữ ý thơ, không giữ được trò chơi chữ này.

Bản dịch tiếng Việt do Ludo School thực hiện, có đối chiếu với bản gốc. Nguyên tác thuộc phạm vi công cộng; bản dịch được chia sẻ tự do.

Nguyên tác: Project Gutenberg #4763, https://www.gutenberg.org/ebooks/4763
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
bx, by, bs = 90, 90, 420          # tấm bàn của Carroll: ô vuông lớn, ô vuông nhỏ bên trong, quân đỏ và quân xám
dr.rectangle((bx, by, bx + bs, by + bs), outline="#1a1a1a", width=6)
dr.rectangle((bx + 105, by + 105, bx + bs - 105, by + bs - 105), outline="#1a1a1a", width=6)
dr.line((bx + bs // 2, by, bx + bs // 2, by + bs), fill="#1a1a1a", width=6); dr.line((bx, by + bs // 2, bx + bs, by + bs // 2), fill="#1a1a1a", width=6)
for (cx, cy, col) in [(bx + 160, by + 160, "#c84e00"), (bx + 260, by + 260, "#8a8580"), (bx + 55, by + 360, "#c84e00"), (bx + 365, by + 55, "#8a8580")]:
    dr.ellipse((cx - 26, cy - 26, cx + 26, cy + 26), fill=col)
dr.rectangle((0, 640, W, 650), fill="#a64200")
y = 640 + 36
for ln in ["TRÒ CHƠI", "LOGIC"]: dr.text((40, y), ln, font=mont(42), fill="#1a1a1a"); y += 54
s_ = ImageFont.truetype(str(F / "BeVietnamPro-Regular.ttf"), 21)
dr.text((40, y + 6), "Bản dịch tiếng Việt của The Game of Logic", font=s_, fill="#57514a"); y += 40
dr.text((40, y), "Lewis Carroll", font=ImageFont.truetype(str(F / "BeVietnamPro-Medium.ttf"), 21), fill="#1a1a1a"); y += 36
dr.text((40, y), "LUDO SCHOOL", font=mont(16), fill="#a64200")
coverp = R / "assets/covers/the-game-of-logic-vi.jpg"; cover.save(coverp, quality=88)
css = R / "scripts/book.css"
epub = OUT / "tro-choi-logic.epub"
subprocess.run(["pandoc", str(md), "-o", str(epub), "--toc", "--toc-depth=1", "--split-level=1", f"--css={css}",
                f"--epub-cover-image={coverp}", f"--epub-embed-font={F / 'Literata.ttf'}", "--resource-path", str(T)], check=True)
pcss = T / "pdf.css"; pcss.write_text(css.read_text(encoding="utf-8").replace('url("../fonts/Literata.ttf")', 'url("' + (F / 'Literata.ttf').as_uri() + '")'))
html = T / "book.vi.html"
subprocess.run(["pandoc", str(md), "-s", "-o", str(html), "--toc", "--toc-depth=1", f"--css={pcss}",
                "--resource-path", str(T), "--metadata", f"pagetitle={TITLE}"], check=True)
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(); pg.goto(html.as_uri()); pg.wait_for_timeout(500)
    pg.pdf(path=str(OUT / "tro-choi-logic.pdf"), format="A5", margin={"top": "18mm", "bottom": "18mm", "left": "16mm", "right": "16mm"},
           display_header_footer=True, header_template="<span></span>",
           footer_template='<div style="font-size:8px;width:100%;text-align:center;color:#777"><span class="pageNumber"></span></div>')
    b.close()
html.unlink(); pcss.unlink()
print("ok", epub.stat().st_size // 1024, "KB epub")
