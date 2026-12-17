"""Ghép 8 phần đã dịch của Game-Based and Adaptive Learning Strategies (Carrie Lewis Miller và cộng sự, CC BY-NC 4.0)
thành sách tiếng Việt "Chiến lược học qua game và học thích ứng" (EPUB và PDF), và dựng bìa.
Ảnh lấy từ bản gốc trên Pressbooks (translations/game-based-learning/img/). Ảnh trong HOLD chưa rõ giấy phép, đang chờ duyệt: tạm ghi chú thích thay cho ảnh.
Dùng: python3 scripts/gbl_build_book.py  (cần pandoc; PDF dựng bằng Chromium qua Playwright)."""
import re, pathlib, subprocess
from PIL import Image, ImageDraw, ImageFont
R = pathlib.Path(__file__).resolve().parents[1]
T = R / "translations/game-based-learning"; OUT = R / "files/game-based-learning-vi"; OUT.mkdir(parents=True, exist_ok=True)
TITLE = "Chiến lược học qua game và học thích ứng"
parts = []
for n in range(1, 9):
    body = "\n".join((T / f"gbl-{n:02d}.vi.md").read_text(encoding="utf-8").split("\n")[1:])
    body = re.sub(r"^\[\d+\] ", "", body, flags=re.M)
    parts.append(body)
book = "\n\n".join(parts)
# Ảnh: thay bằng chú thích in nghiêng. Đề mục "# Chương …" là cấp 1, còn lại giữ nguyên.
HOLD = {"Picture8", "Picture9", "Active-Learning-Techniques", "Screen-Shot-2021-05-11-at-3.49.07-PM"}
IMG = {f.stem: f.name for f in (T / "img").iterdir() if f.stem != "cover-source"}
def pic(m):
    alt, url = m.group(1).strip(), m.group(2)
    stem = re.sub(r"-\d+x\d+$", "", url.rsplit("/", 1)[-1].rsplit(".", 1)[0])
    if stem in IMG and stem not in HOLD:   # chú thích "Hình N" đã có ở đoạn kế tiếp, nên ảnh không cần chú thích riêng
        return f'![](img/{IMG[stem]}){{fig-alt="{alt.replace(chr(34), "")}"}}'
    return f"*[Hình: {alt}]*" if alt else ""
book = re.sub(r"!\[([^\]]*)\]\(([^)]*)\)", pic, book)
book = re.sub(r"\*\*(!\[\]\([^)]*\)\{[^}]*\})\*\*", r"\1", book)
book = re.sub(r"^## (Giới thiệu|Kết quả học tập gợi ý)$", r"# \1", book, count=2, flags=re.M)
book = re.sub(r"^## (Phụ lục I:)", r"# \1", book, flags=re.M)
book = re.sub(r"^# Chương (\d+) [-–] ", r"# Chương \1. ", book, flags=re.M)
book = re.sub(r"\n{3,}", "\n\n", book).strip()
front = f"""---
title: "{TITLE}"
subtitle: "Bản dịch tiếng Việt của Game-Based and Adaptive Learning Strategies"
author: ["Carrie Lewis Miller", "Odbayar Batsaikhan", "Yilin (Leon) Chen", "Elizabeth Pluskwik", "Jeffrey R. Pribyl"]
lang: vi
toc-title: "Mục lục"
rights: "Nguyên tác © 2021 các tác giả, giấy phép CC BY-NC 4.0. Bản dịch: Ludo School, chia sẻ theo CC BY-NC 4.0."
publisher: "Ludo School · Ludo Lab"
---

# Về bản dịch này {{.unnumbered}}

Đây là giáo trình mở về học qua game, game hoá, mô phỏng, thế giới ảo và học thích ứng, viết cho giảng viên và người thiết kế khoá học. Sách đi từ khái niệm (game là gì, game thủ là ai, học thích ứng khác dạy học phân hoá ra sao) tới cách làm cụ thể: các bước game hoá một trải nghiệm học tập, trao huy hiệu, phòng thoát hiểm, cùng những dự án có thật của giảng viên ở Đại học Bang Minnesota, Mankato, và một loạt bài tập gợi ý.

Người làm game sẽ thấy ở đây góc nhìn của người dạy: game được chọn và thiết kế để phục vụ một mục tiêu học tập cụ thể. Người làm giáo dục sẽ có một bộ khung và ví dụ để bắt đầu đưa game vào lớp học.

Bản dịch giữ nguyên tên game, phần mềm, tổ chức và danh sách tài liệu tham khảo bằng tiếng Anh. Ảnh minh hoạ lấy từ bản gốc. Phần lớn là ảnh và sơ đồ của chính các tác giả, cùng giấy phép CC BY-NC 4.0 với sách. Ba ảnh có giấy phép riêng, ghi công như sau: Hình 5, “Life-Sized Candyland”, Manchester City Library, CC BY-SA 2.0; Hình 9, “Cubs badge selection”, Rafmarham, CC BY-SA 4.0; Hình 12, “Augmented reality at Museu de Mataró”, Kippelboy, CC BY-SA 3.0. Một vài ảnh chưa xác định được giấy phép nên tạm thời chỉ giữ chú thích. Phụ lục II không công khai trên trang của nguyên tác nên không có trong bản dịch.

Bản dịch tiếng Việt do Ludo School thực hiện, có đối chiếu với bản gốc, và được chia sẻ theo cùng giấy phép CC BY-NC 4.0: bạn được sao chép, chia sẻ và phỏng theo cho mục đích phi thương mại, miễn là ghi công tác giả và Ludo School.

Nguyên tác: https://mlpp.pressbooks.pub/gamebasedlearning/
"""
md = T / "book.vi.md"; md.write_text(front + "\n\n" + book + "\n", encoding="utf-8")
# Bìa: tranh cổ điển thuộc phạm vi công cộng, theo kiểu bìa của scripts/make_art_covers.py (dải tên sách ở chân bìa).
# Tranh: Gerard ter Borch Con, "The Music Lesson" (khoảng 1670), Art Institute of Chicago, CC0: https://www.artic.edu/artworks/512
F = R / "scripts/fonts"
def mont(sz):
    f = ImageFont.truetype(str(F / "Montserrat.ttf"), sz)
    try: f.set_variation_by_axes([700])
    except Exception: pass
    return f
W, H = 600, 900
SHELF = "#c84e00"   # màu kệ thiet-ke
cover = Image.new("RGB", (W, H), "#efe9dd"); dr = ImageDraw.Draw(cover)
tf = mont(31); band = 70 + int(tf.size * 1.25) * 2 + 40
art = Image.open(T / "img/cover-source.jpg").convert("RGB")
aw, ah = art.size; tw, th = W, H - band
x0, y0 = int(aw * 0.03), int(ah * 0.03); cw = aw - 2 * x0; ch = int(cw * th / tw)
if y0 + ch > ah: ch = ah - y0; cw = int(ch * tw / th); x0 = (aw - cw) // 2
art = art.crop((x0, y0, x0 + cw, y0 + ch)).resize((tw, th), Image.LANCZOS)
cover.paste(art, (0, 0))
dr.rectangle((0, H - band, W, H - band + 10), fill=SHELF)
yy = H - band + 40
for ln in ("CHIẾN LƯỢC HỌC QUA GAME", "VÀ HỌC THÍCH ỨNG"):
    dr.text((40, yy), ln, font=tf, fill="#1a1a1a"); yy += int(tf.size * 1.25)
dr.text((40, yy + 8), "Carrie Lewis Miller và cộng sự", font=ImageFont.truetype(str(F / "BeVietnamPro-Regular.ttf"), 22), fill="#57514a")
coverp = R / "assets/covers/game-based-learning-vi.jpg"; cover.save(coverp, quality=86)
css = R / "scripts/book.css"
epub = OUT / "chien-luoc-hoc-qua-game-va-hoc-thich-ung.epub"
subprocess.run(["pandoc", str(md), "-o", str(epub), "--toc", "--toc-depth=2", "--split-level=1", f"--css={css}",
                f"--epub-cover-image={coverp}", f"--epub-embed-font={F / 'Literata.ttf'}", "--resource-path", str(T)], check=True)
pcss = T / "pdf.css"; pcss.write_text(css.read_text(encoding="utf-8").replace('url("../fonts/Literata.ttf")', 'url("' + (F / 'Literata.ttf').as_uri() + '")'))
html = T / "book.vi.html"
subprocess.run(["pandoc", str(md), "-s", "-o", str(html), "--toc", "--toc-depth=1", f"--css={pcss}",
                "--resource-path", str(T), "--metadata", f"pagetitle={TITLE}"], check=True)
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(); pg.goto(html.as_uri()); pg.wait_for_timeout(500)
    pg.pdf(path=str(OUT / "chien-luoc-hoc-qua-game-va-hoc-thich-ung.pdf"), format="A5", margin={"top": "18mm", "bottom": "18mm", "left": "16mm", "right": "16mm"},
           display_header_footer=True, header_template="<span></span>",
           footer_template='<div style="font-size:8px;width:100%;text-align:center;color:#777"><span class="pageNumber"></span></div>')
    b.close()
html.unlink(); pcss.unlink()
print("ok", epub.stat().st_size // 1024, "KB epub")
