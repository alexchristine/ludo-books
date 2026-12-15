"""Dựng EPUB và PDF tiếng Việt cho hai bài viết của Alex Vu (Hùng Vũ) từ av-01.vi.md và av-02.vi.md, kèm hình trong img/.
Dùng: python3 scripts/av_build.py  (cần pandoc; PDF dựng bằng Chromium qua Playwright)."""
import re, pathlib, subprocess
R = pathlib.Path(__file__).resolve().parents[1]
T = R / "translations/alex-vu"
ART = [("design-for-theorycrafting", "https://www.gamedeveloper.com/design/design-for-theorycrafting", "31/10/2017"),
       ("a-different-approach-to-difficulty", "https://www.gamedeveloper.com/design/a-different-approach-to-difficulty", "24/10/2018")]
TITLES = ["Thiết kế cho theorycrafting", "Một hướng tiếp cận khác về độ khó"]
css = R / "scripts/book.css"; F = R / "scripts/fonts"
from playwright.sync_api import sync_playwright
for k, (slug, url, date) in enumerate(ART, 1):
    lines = (T / f"av-{k:02d}.vi.md").read_text(encoding="utf-8").split("\n")[1:]
    body = "\n".join(lines)
    title = TITLES[k - 1]
    body = re.sub(r"^\[\d+\] ", "", body, flags=re.M)
    body = re.sub(r"^\[(Alex Vu|Hùng Vũ)[^\n]*\]\s*$", "", body, flags=re.M)          # dòng giới thiệu tác giả năm đăng bài
    body = re.sub(r"^▶ Video: (\S+)$", r"▶ Video: <\1>", body, flags=re.M)
    body = re.sub(r"\n{3,}", "\n\n", body).strip()
    front = f"""---
title: "{title}"
author: ["Alex Vu (Hùng Vũ)"]
lang: vi
rights: "Bản quyền thuộc tác giả. Ludo Lab đăng bản dịch với sự đồng ý của tác giả."
publisher: "Ludo School · Ludo Lab"
---

*Bài viết của Alex Vu (Hùng Vũ, nhà sáng lập Ludo School), đăng lần đầu bằng tiếng Anh trên Game Developer ngày {date}: <{url}>. Bản dịch tiếng Việt do Ludo School thực hiện.*

"""
    md = T / f"{slug}.vi.md"; md.write_text(front + body + "\n", encoding="utf-8")
    out = R / f"files/{slug}-vi"; out.mkdir(parents=True, exist_ok=True)
    subprocess.run(["pandoc", str(md), "-o", str(out / f"{slug}.epub"), f"--css={css}", f"--epub-embed-font={F / 'Literata.ttf'}",
                    "--resource-path", str(T), "--metadata", f"title={title}"], check=True)
    pcss = T / "pdf.css"; pcss.write_text(css.read_text(encoding="utf-8").replace('url("../fonts/Literata.ttf")', 'url("' + (F / 'Literata.ttf').as_uri() + '")') + "\nimg{max-width:100%}\n")
    html = T / f"{slug}.html"
    subprocess.run(["pandoc", str(md), "-s", "-o", str(html), f"--css={pcss}", "--resource-path", str(T), "--metadata", f"pagetitle={title}"], check=True)
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(); pg.goto(html.as_uri()); pg.wait_for_timeout(800)
        pg.pdf(path=str(out / f"{slug}.pdf"), format="A5", margin={"top": "18mm", "bottom": "18mm", "left": "16mm", "right": "16mm"},
               display_header_footer=True, header_template="<span></span>",
               footer_template='<div style="font-size:8px;width:100%;text-align:center;color:#777"><span class="pageNumber"></span></div>')
        b.close()
    html.unlink(); pcss.unlink()
    print("ok", slug, title)
