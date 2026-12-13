"""Ghép 6 phần đã dịch của Creating Games thành sách tiếng Việt (EPUB và PDF).
Dùng: python3 scripts/cg_build_book.py  (cần pandoc; PDF dựng bằng Chromium qua Playwright)."""
import re, pathlib, subprocess, urllib.request, hashlib
R = pathlib.Path(__file__).resolve().parents[1]
T = R / "translations/creating-games"; OUT = R / "files/creating-games-vi"; IMG = T / "img"
IMG.mkdir(exist_ok=True); OUT.mkdir(parents=True, exist_ok=True)
TITLE = "Tạo ra game"
parts = []
PARTS = {1: "Phần I. Tư duy sáng tạo", 2: "Phần II. Game là gì?", 3: "Phần III. Phân tích game cho người thiết kế game", 4: "Phần IV. Thiết kế game", 6: "Phần V. Sinh viên nói gì"}
for n in range(1, 7):
    t = (T / f"cg-{n:02d}.vi.md").read_text()
    body = "\n".join(t.split("\n")[1:])
    body = re.sub(r"^(- |#+ )?\[\d+\] ", lambda m: m.group(1) or "", body, flags=re.M)   # bỏ số đoạn, giữ tiêu đề
    body = re.sub(r"^## ", "### ", body, flags=re.M)
    def img(m):
        alt, url = m.group(1), m.group(2)
        name = url.rsplit("/", 1)[1]; f = IMG / name
        if not f.exists(): f.write_bytes(urllib.request.urlopen(url).read())
        return f"![{alt}](img/{name})"
    body = re.sub(r"!\[([^\]]*)\]\((https://gamedesignconcepts[^)]+)\)", img, body)
    part = PARTS.get(n)
    if part:   # chèn trang tên Phần trước chương đầu của phần (cg-01: trước chương "Tư duy sáng tạo")
        idx = [m.start() for m in re.finditer(r"^# ", body, flags=re.M)]
        at = idx[2] if n == 1 else idx[0]
        body = body[:at] + f"# {part} {{.unnumbered .part}}\n\n" + body[at:]
    parts.append(body)
front = f"""---
title: "{TITLE}"
subtitle: "Bản dịch tiếng Việt của Creating Games"
author: ["Cathie LeBlanc", "Ian Schreiber"]
lang: vi
toc-title: "Mục lục"
rights: "CC BY 4.0. Nguyên tác © Cathie LeBlanc, có phần chuyển thể từ Game Design Concepts © 2009 Ian Schreiber (CC BY 3.0). Bản dịch: Ludo School."
publisher: "Ludo School · Ludo Lab"
---

# Về bản dịch này {{.unnumbered}}

*Creating Games* là giáo trình mở của Cathie LeBlanc (Đại học Plymouth State, Hoa Kỳ), phát hành theo giấy phép Creative Commons Ghi công 4.0 (CC BY 4.0). Phần lớn nội dung được phối lại và chuyển thể từ khoá học *Game Design Concepts* (2009) của Ian Schreiber, phát hành theo giấy phép CC BY 3.0; Ludo Lab cũng có bản dịch đầy đủ của khoá học đó với tên *Các khái niệm thiết kế game*. Phần V cuối sách là các bài phân tích game do sinh viên của tác giả viết.

Bản dịch tiếng Việt do Ludo School thực hiện: Gemini dịch lượt đầu theo bảng thuật ngữ chung, Claude đối chiếu với bản gốc và biên tập. Bản dịch phát hành theo giấy phép CC BY 4.0, ghi công Cathie LeBlanc và Ian Schreiber. Một số đường dẫn trong sách trỏ về tài liệu gốc và có thể đã không còn.

Ảnh bìa: *Trò chơi của trẻ em* (Jeux d'enfants), tranh in thạch bản của Édouard Vuillard, 1897, Art Institute of Chicago, phạm vi công cộng (CC0).

Nguyên tác: https://pressbooks.usnh.edu/creatinggames/ · Giấy phép: https://creativecommons.org/licenses/by/4.0/
"""
md = T / "book.vi.md"; md.write_text(front + "\n\n" + "\n\n".join(parts))
css = R / "scripts/book.css"
cover = R / "assets/covers/creating-games-vi.jpg"
epub = OUT / "tao-ra-game.epub"
subprocess.run(["pandoc", str(md), "-o", str(epub), "--toc", "--toc-depth=1", "--split-level=1", f"--css={css}",
                f"--epub-cover-image={cover}", f"--epub-embed-font={R / 'scripts/fonts/Literata.ttf'}", "--resource-path", str(T)] , check=True)
pcss = T / "pdf.css"; pcss.write_text(css.read_text().replace('url("../fonts/Literata.ttf")', 'url("' + (R / 'scripts/fonts/Literata.ttf').as_uri() + '")'))
html = T / "book.vi.html"
subprocess.run(["pandoc", str(md), "-s", "-o", str(html), "--toc", "--toc-depth=1", f"--css={pcss}",
                "--resource-path", str(T), "--metadata", f"pagetitle={TITLE}"], check=True)
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(); pg.goto(html.as_uri()); pg.wait_for_timeout(500)
    pg.pdf(path=str(OUT / "tao-ra-game.pdf"), format="A5", margin={"top": "18mm", "bottom": "18mm", "left": "16mm", "right": "16mm"},
           display_header_footer=True, header_template="<span></span>",
           footer_template='<div style="font-size:8px;width:100%;text-align:center;color:#777"><span class="pageNumber"></span></div>')
    b.close()
html.unlink(); pcss.unlink()
print("ok", epub.stat().st_size // 1024, "KB epub")
