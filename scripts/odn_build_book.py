"""Ghép 35 phần đã dịch của Open Design Now (Bas van Abel, Lucas Evers, Roel Klaassen, Peter Troxler chủ biên, 2011, CC BY-NC-SA 3.0)
thành sách tiếng Việt "Thiết kế mở ngay bây giờ" (EPUB và PDF), và dựng bìa. Chỉ có phần chữ; ảnh trong sách gốc không đưa vào.
Dùng: python3 scripts/odn_build_book.py"""
import re, json, pathlib, subprocess
from PIL import Image, ImageDraw, ImageFont
R = pathlib.Path(__file__).resolve().parents[1]
T = R / "translations/open-design-now"; OUT = R / "files/open-design-now-vi"; OUT.mkdir(parents=True, exist_ok=True)
TITLE = "Thiết kế mở ngay bây giờ"
# Sơ đồ trong các bài viết, vẽ riêng cho sách (img/, tải từ opendesignnow.org). Đặt sau đoạn văn đứng trước hình trên trang gốc.
# (phần, số đoạn) -> [(tệp, chú thích)].
FIG = {
    (6, 4): [("generative1.png", "So sánh ba mô hình mở: đổi mới mở, mã nguồn mở và thiết kế mở")],
    (6, 23): [("generative2.png", "Các lớp của thiết kế mở")],
    (6, 31): [("generative3.png", "Những đặc điểm riêng của thiết kế mở")],
    (10, 9): [("STRUCTURE-OF-intellectual-property.png", "Cấu trúc của sở hữu trí tuệ")],
    (11, 27): [("makerbot_travel_schedule.png", "Lịch trình đi qua nhiều nước của một chiếc MakerBot")],
    (13, 5): [("Libraries-of-the-Peer-Production-Era.png", "Những “thư viện” của thời đại sản xuất ngang hàng, xếp theo hai trục")],
    (18, 23): [("composition_of_sales_price.png", "Cấu thành giá bán: phần của nhà thiết kế, nhà máy, thương hiệu và nhà bán lẻ")],
    (21, 20): [("the_old_view.png", "Cách nhìn cũ: vai trò nhà thiết kế, khách hàng và người dùng tách bạch"),
               ("the_new_view.png", "Cách nhìn mới: các vai trò đan xen trong đồng sáng tạo")],
    (23, 20): [("the_educational_model.png", "Mô hình giáo dục")],
    (25, 26): [("design_for_government.png", "Thiết kế cho nhà nước")],
    (27, 23): [("design_agencies_functioning.png", "Công ty thiết kế vận hành như hợp tác xã hoặc doanh nghiệp xã hội")],
    (27, 27): [("free_time_map.png", "Bản đồ các vùng “thời gian rảnh” năm 2050")],
}
# Ảnh của phần Chỉ mục hình ảnh (Hùng duyệt đưa vào, 17/12/2026): img/index/, danh sách và chú thích trong img/index/index.json
# (tên ảnh dịch sang tiếng Việt, dòng nguồn giữ tên người và trang web như bản gốc). Đặt cuối mỗi mục, trước mục kế tiếp.
VIX = json.loads((T / "img/index/index.json").read_text(encoding="utf-8"))
def vix_block(sec):
    out = []
    for o in VIX:
        if o["section"].lower() != sec.lower(): continue
        cap = " · ".join(x for x in [o["title"], o["credit"]] if x)
        out.append(f"![]({'img/' + o['file']}){{.vix}}" + (f"\n\n::: {{.figcap}}\n{cap}\n:::" if cap else ""))
    return out
def add_figs(n, body):
    out = []
    heads = {}
    if n in (34, 35):   # tên mục tiếng Anh theo số đoạn, để khớp với ảnh
        heads = {int(a): h for a, h in re.findall(r"^\[(\d+)\] ## (.+)$", (T / f"odn-{n:02d}.en.md").read_text(encoding="utf-8"), re.M)}
    cur = None
    for blk in re.split(r"\n\s*\n", body):
        m = re.match(r"\[(\d+)\] ", blk.strip())
        if m and int(m.group(1)) in heads:
            if cur: out += vix_block(cur)
            cur = heads[int(m.group(1))]
        out.append(blk)
        if m and (n, int(m.group(1))) in FIG:
            out += [f"![{cap}](img/{fn})" for fn, cap in FIG[(n, int(m.group(1)))]]
    if cur: out += vix_block(cur)
    return "\n\n".join(out)
parts = []
for n in range(1, 36):
    body = "\n".join((T / f"odn-{n:02d}.vi.md").read_text(encoding="utf-8").split("\n")[1:])
    body = add_figs(n, body)
    body = re.sub(r"^\[\d+\] ", "", body, flags=re.M)
    parts.append(body)
book = "\n\n".join(parts)
# Chuẩn hoá cấu trúc lấy từ trang web gốc.
book = re.sub(r"!\[[^\]]*\]\((?!img/)[^)]*\)", "", book)
book = book.replace(" ↩", "").replace("↩", "")
book = re.sub(r"\^\((\d+)\)", r"^\1^", book)                      # chỉ số chú thích
def authors(m):                                                     # dòng tác giả chỉ gồm link tới trang tag
    names = re.findall(r"\[([^\]]+)\]\(http://opendesignnow[^)]*\)", m.group(0))
    return "*" + ", ".join(names) + "*"
book = re.sub(r"^(?:\[[^\]]+\]\(http://opendesignnow[^)]*\)\s*)+$", authors, book, flags=re.M)
book = re.sub(r"\[([^\]]+)\]\(http://opendesignnow[^)]*\)", r"\1", book)
out, sec, prev_title = [], None, False
for ln in book.split("\n"):
    m = re.match(r"^(#{1,6}) (.*)$", ln)
    if m:
        lv, tx = len(m.group(1)), m.group(2).strip()
        if lv == 1: sec = tx; out.append(ln); prev_title = False; continue
        if lv == 6 and tx.startswith("Chú thích"):                  # khối chú thích dồn một dòng → danh sách
            items = re.split(r"(?:(?<=^)|(?<=[.)”’\s])) ?(\d{1,2}) (?=\S)", tx[len("Chú thích"):].strip())
            out.append("**Chú thích**\n")
            k = 1
            while k < len(items) - 1:
                out.append(f"{items[k]}. {items[k+1].strip()}"); k += 2
            continue
        if lv == 2 and (tx.startswith("**") or (prev_title and len(tx.split()) > 10)):
            out.append(f"*{tx.replace('**', '')}*" if not tx.startswith("**") else tx); prev_title = False; continue
        if lv == 2 and len(tx.split()) > 12:
            out.append(f"*{tx}*"); continue
        if lv >= 3 and (len(tx.split()) > 12 or sec == "Chỉ mục hình ảnh"):
            out.append(f"**{tx}**" if sec != "Chỉ mục hình ảnh" else tx); continue
        prev_title = lv == 2
        out.append(ln); continue
    if re.match(r"^1\.\s+", ln) and out and not any("Chú thích" in x for x in out[-3:]) and re.search(r"(truy cập|accessed|http|\d{4})", ln):
        out.append("**Chú thích**\n")
    out.append(ln)
book = "\n".join(out)
book = re.sub(r"\n{3,}", "\n\n", book).strip()
front = f"""---
title: "{TITLE}"
subtitle: "Vì sao thiết kế không thể mãi độc quyền. Bản dịch tiếng Việt của Open Design Now"
author: ["Bas van Abel", "Lucas Evers", "Roel Klaassen", "Peter Troxler (chủ biên)"]
lang: vi
toc-title: "Mục lục"
rights: "Nguyên tác © 2011 Creative Commons Nederland, Premsela, Waag Society và BIS Publishers, giấy phép CC BY-NC-SA 3.0. Bản dịch: Ludo School, chia sẻ theo CC BY-NC-SA 3.0."
publisher: "Ludo School · Ludo Lab"
---

# Về bản dịch này {{.unnumbered}}

Open Design Now (2011) là tuyển tập tiểu luận, phỏng vấn và tình huống về thiết kế mở: những thiết kế mà người làm ra chúng cho phép người khác tự do tải về, làm theo, sửa đổi và phát triển tiếp. Sách do Creative Commons Nederland, Premsela (Viện Thiết kế và Thời trang Hà Lan) và Waag Society thực hiện, với các tác giả từ thiết kế, công nghệ, luật, giáo dục và chính sách.

Sách gồm ba phần. Phần Bài viết bàn về lịch sử, luật sở hữu trí tuệ, mô hình kinh doanh, giáo dục và vai trò của nhà nước. Phần Tình huống kể lại các dự án cụ thể như RepRap, Thingiverse, Ponoko, Fritzing, IKEA Hackers và FairPhone. Phần Chỉ mục hình ảnh là các mục từ ngắn về những khái niệm then chốt.

Người làm game sẽ gặp lại ở đây nhiều câu hỏi quen thuộc với cộng đồng mod, game mã nguồn mở và nội dung do người chơi tạo: ai sở hữu một thiết kế khi nhiều người cùng làm, làm sao kiếm sống khi chia sẻ, và nhà thiết kế làm gì khi người dùng cũng là người sáng tạo.

Các sơ đồ trong phần Bài viết được giữ lại từ bản gốc, chữ trong sơ đồ vẫn bằng tiếng Anh, kèm chú thích tiếng Việt. Phần Chỉ mục hình ảnh giữ đủ ảnh của bản gốc; tên ảnh được dịch sang tiếng Việt, còn dòng ghi nguồn giữ tên tác giả và trang web như bản gốc. Ảnh trong phần này thuộc nhiều chủ sở hữu khác nhau. Tên người, dự án và tài liệu tham khảo được giữ nguyên. Một số thông tin (giá, số liệu, dự án) là của thời điểm năm 2011.

Bản dịch tiếng Việt do Ludo School thực hiện, có đối chiếu với bản gốc, và được chia sẻ theo cùng giấy phép CC BY-NC-SA 3.0: bạn được sao chép, chia sẻ và phỏng theo cho mục đích phi thương mại, miễn là ghi công tác giả và Ludo School, và chia sẻ bản phỏng theo với cùng giấy phép.

Nguyên tác: https://opendesignnow.org/
"""
md = T / "book.vi.md"; md.write_text(front + "\n\n" + book + "\n", encoding="utf-8")
# Bìa: tranh cổ điển thuộc phạm vi công cộng, theo kiểu bìa của scripts/make_art_covers.py (dải tên sách ở chân bìa).
# Tranh: William Morris, mẫu vải "Strawberry Thief" (1883), Art Institute of Chicago, CC0: https://www.artic.edu/artworks/149052
F = R / "scripts/fonts"
def mont(sz):
    f = ImageFont.truetype(str(F / "Montserrat.ttf"), sz)
    try: f.set_variation_by_axes([700])
    except Exception: pass
    return f
W, H = 600, 900
SHELF = "#57514a"   # màu kệ lien-nganh
cover = Image.new("RGB", (W, H), "#efe9dd"); dr = ImageDraw.Draw(cover)
tf = mont(36); band = 70 + int(tf.size * 1.25) * 2 + 40
art = Image.open(T / "img/cover-source.jpg").convert("RGB")
aw, ah = art.size; tw, th = W, H - band
x0, y0 = int(aw * 0.03), int(ah * 0.03); cw = aw - 2 * x0; ch = int(cw * th / tw)
if y0 + ch > ah: ch = ah - y0; cw = int(ch * tw / th); x0 = (aw - cw) // 2
art = art.crop((x0, y0, x0 + cw, y0 + ch)).resize((tw, th), Image.LANCZOS)
cover.paste(art, (0, 0))
dr.rectangle((0, H - band, W, H - band + 10), fill=SHELF)
yy = H - band + 40
for ln in ("THIẾT KẾ MỞ", "NGAY BÂY GIỜ"):
    dr.text((40, yy), ln, font=tf, fill="#1a1a1a"); yy += int(tf.size * 1.25)
dr.text((40, yy + 8), "Van Abel, Evers, Klaassen, Troxler (chủ biên)", font=ImageFont.truetype(str(F / "BeVietnamPro-Regular.ttf"), 22), fill="#57514a")
coverp = R / "assets/covers/open-design-now-vi.jpg"; cover.save(coverp, quality=86)
css = R / "scripts/book.css"
epub = OUT / "thiet-ke-mo-ngay-bay-gio.epub"
subprocess.run(["pandoc", str(md), "-o", str(epub), "--toc", "--toc-depth=2", "--split-level=1", f"--css={css}",
                f"--epub-cover-image={coverp}", f"--epub-embed-font={F / 'Literata.ttf'}", "--resource-path", str(T)], check=True)
pcss = T / "pdf.css"; pcss.write_text(css.read_text(encoding="utf-8").replace('url("../fonts/Literata.ttf")', 'url("' + (F / 'Literata.ttf').as_uri() + '")'))
html = T / "book.vi.html"
subprocess.run(["pandoc", str(md), "-s", "-o", str(html), "--toc", "--toc-depth=1", f"--css={pcss}",
                "--resource-path", str(T), "--metadata", f"pagetitle={TITLE}"], check=True)
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(); pg.goto(html.as_uri()); pg.wait_for_timeout(500)
    pg.pdf(path=str(OUT / "thiet-ke-mo-ngay-bay-gio.pdf"), format="A5", margin={"top": "18mm", "bottom": "18mm", "left": "16mm", "right": "16mm"},
           display_header_footer=True, header_template="<span></span>",
           footer_template='<div style="font-size:8px;width:100%;text-align:center;color:#777"><span class="pageNumber"></span></div>')
    b.close()
html.unlink(); pcss.unlink()
print("ok", epub.stat().st_size // 1024, "KB epub")
