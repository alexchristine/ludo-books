"""Ghép 9 phần đã dịch của Flatland (Edwin A. Abbott, 1884) thành sách tiếng Việt "Xứ Phẳng" (EPUB và PDF), và dựng bìa.
Dùng: python3 scripts/fl_build_book.py  (cần pandoc; PDF dựng bằng Chromium qua Playwright)."""
import re, pathlib, subprocess
from PIL import Image, ImageDraw, ImageFont
R = pathlib.Path(__file__).resolve().parents[1]
T = R / "translations/flatland"; OUT = R / "files/flatland-vi"; OUT.mkdir(parents=True, exist_ok=True)
TITLE = "Xứ Phẳng"
# Chú thích hình: hình vẽ của chính tác giả, chữ viết tay tiếng Anh giữ nguyên trong hình, chú thích dịch các chữ ấy.
CAP = {
    "ill_intro.png": "Trang tên của ấn bản gốc. Dòng trên cùng: \"Hỡi ngày và đêm, chuyện này lạ lùng biết bao\". Bốn góc là bốn xứ: Không chiều (Xứ Điểm), Một chiều (Xứ Thẳng), Hai chiều (Xứ Phẳng), Ba chiều (Xứ Không gian).",
    "ill_001.png": "Một Tam giác nhìn từ trên xuống (1), rồi nhìn gần ngang (2) và ngang hẳn mặt bàn (3).",
    "ill_002.png": "Ngôi nhà ngũ giác: Men's door là cửa dành cho đàn ông, Women's door là cửa dành cho phụ nữ.",
    "ill_003.png": "Eye-glance: tia nhìn. (1) Nhìn vào góc của một Tam giác; (2) nhìn vào góc của một Ngũ giác.",
    "ill_004.png": "Nhìn thẳng vào cạnh AB của một Lục giác.",
    "ill_005.png": "Một Tăng lữ (Hình Tròn) có miệng ở M, nhìn theo đường kính AB chia nửa đỏ và nửa xanh.",
    "ill_006.png": "Cảnh Xứ Thẳng theo tôi thấy (My view of Lineland): Tôi, mắt tôi; dãy Đàn bà, Một cậu bé, Đàn ông và Nhà Vua. Dòng dưới: \"Mắt Nhà Vua vẽ lớn hơn thực tế nhiều, cho thấy Hoàng thượng chẳng thấy gì ngoài một điểm.\"",
    "ill_007.png": "Thân tôi ngay trước khi tôi biến mất khỏi Xứ Thẳng (Lineland); bên phải là Nhà Vua.",
    "ill_008.png": "(1) Quả Cầu với mặt cắt lớn nhất; (2) Quả Cầu đang bay lên; (3) Quả Cầu sắp biến mất. My eye: mắt tôi.",
    "ill_009.png": "Mặt bằng nhà tôi: Đại sảnh, Phòng làm việc, Phòng ngủ, Vợ tôi, Các con trai, Các cháu trai, Con gái, Gia nhân, Hầm, Cửa đàn ông, Cửa phụ nữ, và hai Cảnh sát bên ngoài.",
    "ill_010.png": "(1) Khối Lập phương dựng từ nhiều hình vuông chồng lên nhau; (2) cùng khối ấy trong mắt người Xứ Phẳng: một hình dị dạng bị mở toang ruột.",
    "ill_ending.png": "Hết Xứ Phẳng. Dòng chữ nhỏ trích Shakespeare: \"…như cơ ngơi không nền của ảo ảnh này… tan vào không khí, vào khí trời mỏng manh… ta được làm bằng chất liệu như những giấc mơ.\"",
}
parts = []
for n in range(1, 10):
    body = "\n".join((T / f"fl-{n:02d}.vi.md").read_text(encoding="utf-8").split("\n")[1:])
    body = re.sub(r"^\[\d+\] ", "", body, flags=re.M)
    body = re.sub(r"!\[[^\]]*\]\(img/([^)]+)\)", lambda m: f"![{CAP[m.group(1)]}](img/{m.group(1)})", body)
    parts.append(body)
book = "\n\n".join(parts)
lines = book.split("\n")
# Trang tên của bản gốc: bỏ tiêu đề sách, tên tác giả, dòng "minh hoạ"; giữ hình trang tên và lời đề tặng.
out, seen_preface = [], False
for ln in lines:
    s = ln.strip()
    if not seen_preface:
        if re.match(r"^#+ ", s) and re.search(r"(?i)lời (tựa|nói đầu)|preface", s):
            seen_preface = True; out.append("# " + re.sub(r"^#+\s*", "", s).rstrip(".")); continue
        if re.match(r"^# ", s) or re.match(r"^### .*(Abbott|1838)", s) or re.match(r"^### .*(minh hoạ|minh họa|Illustrations)", s, re.I):
            continue
        if re.match(r"^### ", s):   # lời đề tặng
            out.append("*" + re.sub(r"^###\s*", "", s) + "*"); continue
        out.append(ln); continue
    m = re.match(r"^#{2,3}\s+(PHẦN|Phần)\s+([IV]+)[:.]?\s*(.*)$", s)
    if m: out.append(f"# Phần {m.group(2)}. {m.group(3).strip().rstrip('.').capitalize() if m.group(3).isupper() else m.group(3).strip().rstrip('.')}"); continue
    m = re.match(r"^###\s+(Mục|Phần mục|Phần|Chương|Section)\s+(\d+)[.:]?\s*(.*)$", s)
    if m: out.append(f"## {m.group(2)}. {m.group(3).strip().rstrip('.')}"); continue
    m = re.match(r"^####\s+(.*)$", s)
    if m: out.append(f"*{m.group(1).strip()}*"); continue
    if re.match(r"^###\s+", s): out.append("*" + re.sub(r"^###\s*", "", s) + "*"); continue   # "Bởi Người Biên tập"
    out.append(ln)
book = re.sub(r"\n{3,}", "\n\n", "\n".join(out)).strip()
front = f"""---
title: "{TITLE}"
subtitle: "Bản dịch tiếng Việt của Flatland: A Romance of Many Dimensions"
author: ["Edwin A. Abbott"]
lang: vi
toc-title: "Mục lục"
rights: "Nguyên tác (1884) thuộc phạm vi công cộng. Bản dịch: Ludo School."
publisher: "Ludo School · Ludo Lab"
---

# Về bản dịch này {{.unnumbered}}

*Flatland* (1884) là cuốn tiểu thuyết ngắn của Edwin A. Abbott, hiệu trưởng một trường học ở London, ký tên "Một Hình Vuông". Người kể sống ở Xứ Phẳng, một thế giới chỉ có hai chiều, nơi đàn bà là những Đường Thẳng, đàn ông là các đa giác và số cạnh quyết định địa vị. Phần đầu tả xã hội ấy; phần sau kể chuyện Hình Vuông được một Quả Cầu đến từ Xứ Không gian mở mắt cho thấy chiều thứ ba, rồi bị chính đồng bào mình bỏ tù vì dám nói ra.

Với người làm game, đây là một bài tập worldbuilding mẫu mực: từ một luật hình học duy nhất, Abbott suy ra kiến trúc, thời tiết, cách nhận biết nhau, giai cấp, tôn giáo và cả các cuộc nổi loạn. Cuốn sách cũng là một bài học về góc nhìn: điều gì người chơi thấy được, điều gì họ chỉ suy ra, và thật khó để giải thích một chiều mà người kia chưa từng trải qua.

Abbott viết châm biếm xã hội Anh thời Victoria, nên những lời miệt thị phụ nữ và người "dị dạng" trong sách là tiếng nói của người kể, nhằm phơi bày định kiến của thời ấy. Bản dịch giữ nguyên để trung thành với văn bản gốc.

Các hình minh hoạ do chính tác giả vẽ, chữ viết tay tiếng Anh trong hình được giữ nguyên và dịch ở phần chú thích. Tên các xứ được dịch là Xứ Điểm, Xứ Thẳng, Xứ Phẳng và Xứ Không gian.

Bản dịch tiếng Việt do Ludo School thực hiện, có đối chiếu với bản gốc. Nguyên tác thuộc phạm vi công cộng; bản dịch được chia sẻ tự do.

Nếu bạn muốn đọc trên giấy, sách đã có bản in tiếng Việt *Xứ Phẳng: Du hành vào cõi đa chiều* (Hồ Hồng Đăng dịch, Nhã Nam và NXB Dân Trí, 2020).

Nguyên tác: Project Gutenberg #201, https://www.gutenberg.org/ebooks/201
"""
md = T / "book.vi.md"; md.write_text(front + "\n\n" + book + "\n", encoding="utf-8")
# Bìa: tranh cổ điển thuộc phạm vi công cộng, theo kiểu bìa của scripts/make_art_covers.py (dải tên sách ở chân bìa).
# Tranh: Albrecht Dürer, "Melencolia I" (1514), Art Institute of Chicago, CC0: https://www.artic.edu/artworks/28260
F = R / "scripts/fonts"
def mont(sz):
    f = ImageFont.truetype(str(F / "Montserrat.ttf"), sz)
    try: f.set_variation_by_axes([700])
    except Exception: pass
    return f
W, H = 600, 900
cover = Image.new("RGB", (W, H), "#efe9dd"); dr = ImageDraw.Draw(cover)
tf = mont(40); band = 70 + int(tf.size * 1.3) + 40
art = Image.open(T / "img/cover-source.jpg").convert("RGB")
aw, ah = art.size; tw, th = W, H - band
cw = aw; ch = int(cw * th / tw)
if ch > ah: ch = ah; cw = int(ch * tw / th)
x0 = (aw - cw) // 2; y0 = 0
art = art.crop((x0, y0, x0 + cw, y0 + ch)).resize((tw, th), Image.LANCZOS)
cover.paste(art, (0, 0))
dr.rectangle((0, H - band, W, H - band + 10), fill="#57514a")   # màu kệ lien-nganh
yy = H - band + 40
dr.text((40, yy), "XỨ PHẲNG", font=tf, fill="#1a1a1a"); yy += int(tf.size * 1.3)
dr.text((40, yy + 8), "Edwin A. Abbott", font=ImageFont.truetype(str(F / "BeVietnamPro-Regular.ttf"), 22), fill="#57514a")
coverp = R / "assets/covers/flatland-vi.jpg"; cover.save(coverp, quality=86)
css = R / "scripts/book.css"
epub = OUT / "xu-phang.epub"
subprocess.run(["pandoc", str(md), "-o", str(epub), "--toc", "--toc-depth=2", "--split-level=1", f"--css={css}",
                f"--epub-cover-image={coverp}", f"--epub-embed-font={F / 'Literata.ttf'}", "--resource-path", str(T)], check=True)
pcss = T / "pdf.css"; pcss.write_text(css.read_text(encoding="utf-8").replace('url("../fonts/Literata.ttf")', 'url("' + (F / 'Literata.ttf').as_uri() + '")'))
html = T / "book.vi.html"
subprocess.run(["pandoc", str(md), "-s", "-o", str(html), "--toc", "--toc-depth=2", f"--css={pcss}",
                "--resource-path", str(T), "--metadata", f"pagetitle={TITLE}"], check=True)
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(); pg.goto(html.as_uri()); pg.wait_for_timeout(800)
    pg.pdf(path=str(OUT / "xu-phang.pdf"), format="A5", margin={"top": "18mm", "bottom": "18mm", "left": "16mm", "right": "16mm"},
           display_header_footer=True, header_template="<span></span>",
           footer_template='<div style="font-size:8px;width:100%;text-align:center;color:#777"><span class="pageNumber"></span></div>')
    b.close()
html.unlink(); pcss.unlink()
print("ok", epub.stat().st_size // 1024, "KB epub")
