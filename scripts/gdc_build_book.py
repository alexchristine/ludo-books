"""Ghép 20 Level đã dịch của Game Design Concepts thành sách tiếng Việt (EPUB và PDF).
Dùng: python3 scripts/gdc_build_book.py  (cần pandoc; PDF dựng bằng Chromium qua Playwright)."""
import re, pathlib, subprocess, urllib.request, hashlib
R = pathlib.Path(__file__).resolve().parents[1]
T = R / "translations/game-design-concepts"; OUT = R / "files/game-design-concepts-vi"; IMG = T / "img"
IMG.mkdir(exist_ok=True); OUT.mkdir(parents=True, exist_ok=True)
TITLE = "Các khái niệm thiết kế game"
parts = []
for n in range(1, 21):
    t = (T / f"level-{n:02d}.vi.md").read_text()
    lines = t.split("\n")
    head = lines[0].lstrip("# ").strip()
    body = "\n".join(lines[1:])
    body = re.sub(r"^Nguyên tác: (.*)$", lambda m: "<p class=\"src\">Nguyên tác: " + m.group(1) + "</p>", body, flags=re.M)
    body = re.sub(r"^(- )?\[\d+\] ", lambda m: m.group(1) or "", body, flags=re.M)   # bỏ số đoạn
    body = re.sub(r"^## ", "### ", body, flags=re.M)
    def img(m):
        alt, url = m.group(1), m.group(2)
        name = url.rsplit("/", 1)[1]; f = IMG / name
        if not f.exists(): f.write_bytes(urllib.request.urlopen(url).read())
        return f"![{alt}](img/{name})"
    body = re.sub(r"!\[([^\]]*)\]\((https://gamedesignconcepts[^)]+)\)", img, body)
    parts.append(f"# {head}\n{body}\n")
front = f"""---
title: "{TITLE}"
subtitle: "Bản dịch tiếng Việt của Game Design Concepts"
author: "Ian Schreiber"
lang: vi
toc-title: "Mục lục"
rights: "CC BY 3.0. Nguyên tác © 2009 Ian Schreiber. Bản dịch: Ludo School."
publisher: "Ludo School · Ludo Books"
---

# Về bản dịch này {{.unnumbered}}

*Game Design Concepts* là khoá học thiết kế game trực tuyến miễn phí Ian Schreiber mở trên blog gamedesignconcepts.wordpress.com vào mùa hè năm 2009, gồm 20 bài (gọi là "Level"). Tác giả phát hành nội dung theo giấy phép Creative Commons Ghi công 3.0 (CC BY 3.0), cho phép dịch và chia sẻ với điều kiện ghi công.

Bản dịch tiếng Việt do Ludo School thực hiện: Gemini dịch lượt đầu theo bảng thuật ngữ chung, Claude đối chiếu với bản gốc và biên tập; biên bản soát từng Level nằm trong kho mã nguồn của Ludo Books. Bản dịch phát hành cùng giấy phép CC BY 3.0. Các đường dẫn trong sách trỏ về tài liệu gốc năm 2009; một số trang có thể đã không còn.

Một vài thuật ngữ giữ nguyên tiếng Anh vì đã quen dùng trong giới làm game Việt Nam: game, playtest, Level. "Homeplay", cách tác giả gọi bài tập về nhà, được dịch là "bài chơi về nhà".

Nguyên tác: https://gamedesignconcepts.wordpress.com · Giấy phép: https://creativecommons.org/licenses/by/3.0/
"""
md = T / "book.vi.md"; md.write_text(front + "\n\n" + "\n\n".join(parts))
css = R / "scripts/book.css"
cover = R / "assets/covers/game-design-concepts-vi.jpg"
epub = OUT / "cac-khai-niem-thiet-ke-game.epub"
subprocess.run(["pandoc", str(md), "-o", str(epub), "--toc", "--toc-depth=1", "--split-level=1", f"--css={css}",
                f"--epub-cover-image={cover}", f"--epub-embed-font={R / 'scripts/fonts/Literata.ttf'}", "--resource-path", str(T)] , check=True)
pcss = T / "pdf.css"; pcss.write_text(css.read_text().replace('url("../fonts/Literata.ttf")', 'url("' + (R / 'scripts/fonts/Literata.ttf').as_uri() + '")'))
html = T / "book.vi.html"
subprocess.run(["pandoc", str(md), "-s", "-o", str(html), "--toc", "--toc-depth=1", f"--css={pcss}",
                "--resource-path", str(T), "--metadata", f"pagetitle={TITLE}"], check=True)
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(); pg.goto(html.as_uri()); pg.wait_for_timeout(500)
    pg.pdf(path=str(OUT / "cac-khai-niem-thiet-ke-game.pdf"), format="A5", margin={"top": "18mm", "bottom": "18mm", "left": "16mm", "right": "16mm"},
           display_header_footer=True, header_template="<span></span>",
           footer_template='<div style="font-size:8px;width:100%;text-align:center;color:#777"><span class="pageNumber"></span></div>')
    b.close()
html.unlink(); pcss.unlink()
print("ok", epub.stat().st_size // 1024, "KB epub")
