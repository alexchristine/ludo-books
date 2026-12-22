"""Dựng bản tiếng Việt của The Level Design Book (book.leveldesignbook.com; Robert Yang và cộng sự; CC BY-NC-SA 4.0)
từ 52 phần dịch bằng Antigravity (raw/ldb-NN.vi.raw.md) thành EPUB và PDF, kèm đầy đủ ảnh của bản gốc.
Ảnh và link được thay bằng mã (IMGn, Ln) lúc chuẩn bị (scripts/ldb_prep.py); ở đây gắn lại: ảnh -> img/imgN.jpg, link -> URL
gốc, hoặc neo nội bộ nếu trỏ tới một trang đã có trong bản dịch.
Ảnh IMG319 (bìa tạp chí có ảnh chân dung người thật) không đưa vào, chỉ giữ chú thích và link tới bản gốc.
Dùng: python3 scripts/ldb_build_book.py"""
import re, json, pathlib, subprocess, html
from PIL import Image, ImageDraw, ImageFont
R = pathlib.Path(__file__).resolve().parents[1]
T = R / "translations/level-design-book"; OUT = R / "files/level-design-book-vi"; OUT.mkdir(parents=True, exist_ok=True)
META = json.loads((T / "meta.json").read_text(encoding="utf-8")); IMGS = json.loads((T / "img.json").read_text())
LINKS = META["links"]; DEPTH = {p["rel"]: p["depth"] for p in META["pages"]}
TITLE = "Sách Level Design"
SKIP_IMG = {"IMG319"}
PARTS = [("introduction", None), ("process", "Quyển 1. Quy trình"), ("culture", "Quyển 2. Văn hoá"), ("studies", "Quyển 3. Phân tích level"),
         ("learning", "Quyển 4. Dạy và học"), ("appendix", "Phụ lục")]

# 1) ghép các phần, tách theo trang
txt = "\n\n".join(re.sub(r"^=== FILE.*?===\s*\n", "", (T / f"raw/ldb-{i:02d}.vi.raw.md").read_text(encoding="utf-8").strip())
                  for i in range(1, 53))
pages, cur = {}, None
order = []
for blk in re.split(r"^(<<<PAGE [^>]+>>>)\s*$", txt, flags=re.M):
    m = re.match(r"<<<PAGE (\S+?)( \(tiếp\))?>>>", blk)
    if m:
        cur = m.group(1)
        if cur not in pages: pages[cur] = []; order.append(cur)
        continue
    if cur and blk.strip(): pages[cur].append(blk.strip())
anchor = lambda rel: "p-" + re.sub(r"[^a-z0-9]+", "-", rel[:-3].lower()).strip("-")


def url_of(code):
    u = LINKS.get(code, "")
    if u.startswith("/"): u = "https://book.leveldesignbook.com" + u
    m = re.match(r"https://book\.leveldesignbook\.com/([^#?]*?)(\.md)?(#.*)?$", u)
    if m:
        rel = (m.group(1) or "introduction") + ".md"
        if rel in pages: return "#" + anchor(rel)
        return "https://book.leveldesignbook.com/" + m.group(1) + (m.group(3) or "")
    return u


def page_md(rel):
    t = "\n\n".join(pages[rel])
    # tiêu đề: trang thành cấp 2 (phần là cấp 1), tiêu đề bên trong lùi một cấp
    first = [True]
    def hd(m):
        n = len(m.group(1))
        if first[0] and n == 1:
            first[0] = False
            return f"## {m.group(2).strip()} {{#{anchor(rel)}}}"
        return "#" * min(6, n + 1) + " " + m.group(2)
    t = re.sub(r"^#{1,6}\s*$", "", t, flags=re.M)   # tiêu đề rỗng trong bản gốc
    t = re.sub(r"^(#{1,6}) (.*)$", hd, t, flags=re.M)
    # ảnh
    def img(m):
        cap, k = m.group(1), m.group(2)
        if k in SKIP_IMG or k not in IMGS:
            return f"*[Ảnh không đưa vào bản dịch: {cap}. Xem ở [bản gốc](https://book.leveldesignbook.com/{rel[:-3]}).]*"
        return f"![{cap}]({IMGS[k]['file']})"
    t = re.sub(r"!\[((?:[^\[\]]|\[[^\]]*\]\([^)]*\))*)\]\((IMG\d+)\)", img, t)
    t = re.sub(r"\]\((L\d+)\)", lambda m: f"]({url_of(m.group(1))})", t)
    # thẻ GitBook
    t = re.sub(r'\{% hint style="(\w+)" %\}', r'::: {.hint .\1}', t)
    t = re.sub(r"\{% endhint %\}", ":::", t)
    t = re.sub(r'\{% embed url="([^"]+)"[^%]*%\}', r'<\1>', t)
    t = re.sub(r'\{% tab title="([^"]+)" %\}', r'**\1**', t)
    t = re.sub(r'\{% file src="([^"]+)"[^%]*%\}', r'<\1>', t)
    t = re.sub(r'\{% content-ref url="([^"]+)" %\}', "", t)
    t = re.sub(r"\{% (end\w+|tabs|columns?|endcolumn|endcolumns)[^%]*%\}", "", t)
    t = re.sub(r"\{%[^%]*%\}", "", t)
    t = re.sub(r"</files/[^>]*>|</?files?>", "", t)
    t = re.sub(r'\s+data-[a-z-]+(="[^"]*")?', "", t)                    # thuộc tính GitBook (data-*) không cần cho EPUB
    t = re.sub(r'<img alt(?!=)', '<img alt="ảnh"', t).replace('alt=""', 'alt="ảnh"')
    def lbook(m):
        rel = (m.group(1) or "introduction") + ".md"
        return "#" + anchor(rel) if rel in pages else "https://book.leveldesignbook.com/" + m.group(1) + (m.group(2) or "")
    t = re.sub(r"https://book\.leveldesignbook\.com/([A-Za-z0-9_/-]*?)(?:\.md)?(#[\w-]+)?(?=[\s\)\"'>])", lbook, t)
    t = re.sub(r"^[ \t]+(?=\*[^*\s])", "", t, flags=re.M)          # ghi chú in nghiêng thụt lề (&#x20;) bị hiểu thành khối code
    # thuộc tính HTML không có giá trị (data-hidden, alt) không hợp lệ trong XHTML của EPUB
    t = re.sub(r"<br>", "<br />", t)
    t = re.sub(r'<img ([^>]*?)(?<!/)>', r'<img \1 />', t)
    t = t.replace("$", r"\$")
    return t


body = []
for key, part in PARTS:
    rels = [r for r in order if r.split("/")[0].removesuffix(".md") == key]
    if not rels: continue
    if part: body.append(f"# {part}")
    for r in rels:
        body.append(page_md(r))
book = re.sub(r"\n{3,}", "\n\n", "\n\n".join(body))
assert "IMG" not in re.sub(r"img/img\d+", "", book), "còn mã ảnh chưa gắn"
assert not re.search(r"\]\(L\d+\)", book), "còn mã link chưa gắn"

front = f"""---
title: "{TITLE}"
subtitle: "Bản dịch tiếng Việt của The Level Design Book"
author: ["Robert Yang và cộng sự"]
lang: vi
toc-title: "Mục lục"
rights: "Nguyên tác: The Level Design Book (book.leveldesignbook.com), Robert Yang và cộng sự, CC BY-NC-SA 4.0. Bản dịch: Ludo School, CC BY-NC-SA 4.0."
publisher: "Ludo School · Ludo Lab"
---

# Về bản dịch này {{.unnumbered}}

Đây là bản dịch tiếng Việt của **The Level Design Book**, sách mở về level design cho game 3D do Robert Yang khởi xướng, cùng các tác giả và cộng tác viên, tại <https://book.leveldesignbook.com>. Sách gồm bốn quyển: Quy trình làm một level, Văn hoá level design, Phân tích các level tiêu biểu, và Dạy và học, cùng phần phụ lục.

**Giấy phép.** Phần chữ của nguyên tác được chia sẻ theo giấy phép Creative Commons Attribution-NonCommercial-ShareAlike 4.0 (CC BY-NC-SA 4.0). Bản dịch này do Ludo School thực hiện và chia sẻ theo cùng giấy phép CC BY-NC-SA 4.0 (<https://creativecommons.org/licenses/by-nc-sa/4.0/>): bạn được sao chép, chia sẻ và phỏng theo cho mục đích phi thương mại, miễn là ghi công tác giả, dẫn link tới sách gốc và giấy phép, và chia sẻ bản phỏng theo với cùng giấy phép. Bản dịch này không bán và không thu phí dưới bất kỳ hình thức nào.

**Những thay đổi so với bản gốc.** Dịch sang tiếng Việt; bỏ các trang còn trống trong bản gốc và phần phụ lục kỹ thuật về định dạng file Quake (FGD, MAP, MDL) cùng hướng dẫn đóng gói map Quake; ảnh động được chuyển thành ảnh tĩnh; một ảnh có chân dung người thật không đưa vào, chỉ giữ chú thích và link. Link tới các trang đã dịch dẫn vào trong sách này; các link khác dẫn tới trang gốc.

**Ảnh.** Ảnh chụp game, sơ đồ và tư liệu trong sách thuộc về tác giả, studio và người chụp được ghi trong chú thích. Bản gốc dùng chúng cho mục đích giáo dục phi thương mại và luôn ghi nguồn; bản dịch giữ nguyên ảnh và chú thích nguồn như bản gốc. Những ảnh này không thuộc giấy phép CC của bản dịch.

Nội dung sách gốc vẫn được cập nhật thường xuyên; bản dịch dựa trên nội dung tháng 12/2026.
"""
md = T / "book.vi.md"; md.write_text(front + "\n\n" + book + "\n", encoding="utf-8")

# bìa chữ, theo kiểu bìa của thư viện
F = R / "scripts/fonts"
def mont(sz):
    f = ImageFont.truetype(str(F / "Montserrat.ttf"), sz)
    try: f.set_variation_by_axes([700])
    except Exception: pass
    return f
W, H = 600, 900
cover = Image.new("RGB", (W, H), "#f6f2e8"); dr = ImageDraw.Draw(cover)
dr.rectangle((0, 0, W, 560), fill="#2f6650")
# sơ đồ mặt bằng đơn giản: lưới phòng và đường đi, gợi bản vẽ layout
for x in range(40, W, 40):
    dr.line((x, 40, x, 520), fill="#3d7a62", width=1)
for y in range(40, 540, 40):
    dr.line((40, y, W - 40, y), fill="#3d7a62", width=1)
rooms = [(80, 120, 240, 280), (280, 80, 520, 240), (120, 320, 320, 480), (360, 280, 520, 480)]
for r in rooms: dr.rectangle(r, outline="#f6f2e8", width=4)
dr.line([(160, 280), (160, 320)], fill="#2f6650", width=10)
dr.line([(240, 200), (280, 200)], fill="#2f6650", width=10)
dr.line([(320, 400), (360, 400)], fill="#2f6650", width=10)
dr.line([(440, 240), (440, 280)], fill="#2f6650", width=10)
dr.line([(100, 500), (160, 400), (240, 400), (340, 400), (440, 380), (440, 160), (400, 120)], fill="#ff751f", width=6, joint="curve")
dr.ellipse((388, 108, 412, 132), fill="#ff751f")
tf = mont(40); y = 600
for ln in ("SÁCH", "LEVEL DESIGN"):
    dr.text((40, y), ln, font=tf, fill="#1a1a1a"); y += 50
dr.text((40, y + 14), "Robert Yang và cộng sự", font=ImageFont.truetype(str(F / "BeVietnamPro-Regular.ttf"), 24), fill="#57514a")
dr.text((40, H - 60), "Bản dịch tiếng Việt · Ludo School", font=ImageFont.truetype(str(F / "BeVietnamPro-Regular.ttf"), 18), fill="#57514a")
coverp = R / "assets/covers/level-design-book-vi.jpg"; cover.save(coverp, quality=88)

css = R / "scripts/book.css"
extra = T / "ldb.css"; extra.write_text(".hint{border-left:4px solid #9aa1ab;background:#f2f0ea;padding:.6em 1em;margin:1em 0}.hint.warning{border-color:#c84e00}.hint.success{border-color:#2f6650}\nfigure{margin:1em 0}figure img{max-width:100%}figcaption{font-size:.85em;color:#57514a}\n", encoding="utf-8")
epub = OUT / "sach-level-design.epub"
subprocess.run(["pandoc", str(md), "-o", str(epub), "--toc", "--toc-depth=2", "--split-level=2",
                f"--css={css}", f"--css={extra}", f"--epub-cover-image={coverp}", f"--epub-embed-font={F / 'Literata.ttf'}", "--resource-path", str(T)], check=True)
pcss = T / "pdf.css"
pcss.write_text(css.read_text(encoding="utf-8").replace('url("../fonts/Literata.ttf")', 'url("' + (F / 'Literata.ttf').as_uri() + '")')
                + extra.read_text() + "\nimg{max-width:100%;max-height:120mm;display:block;margin:0 auto}\nh1{break-before:page}\n", encoding="utf-8")
htmlf = T / "book.vi.html"
subprocess.run(["pandoc", str(md), "-s", "-o", str(htmlf), "--toc", "--toc-depth=2", f"--css={pcss}", "--resource-path", str(T),
                "--metadata", f"pagetitle={TITLE}"], check=True)
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(); pg.goto(htmlf.as_uri(), wait_until="networkidle"); pg.wait_for_timeout(1500)
    pg.pdf(path=str(OUT / "sach-level-design.pdf"), format="A5", margin={"top": "18mm", "bottom": "18mm", "left": "16mm", "right": "16mm"},
           display_header_footer=True, header_template="<span></span>",
           footer_template='<div style="font-size:8px;width:100%;text-align:center;color:#777"><span class="pageNumber"></span></div>')
    b.close()
htmlf.unlink(); pcss.unlink()
print("ok", epub.stat().st_size // 1024, "KB epub")
