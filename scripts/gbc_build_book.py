"""Dựng bản tiếng Việt của Game Balance Concepts (Ian Schreiber, 2010, CC BY 3.0)
từ 41 phần dịch bằng Antigravity (raw/gbc-NN.vi.raw.md) thành EPUB và PDF. Bản gốc không có ảnh.
Các bảng phần thưởng và ma trận ở Level 9 trong bản gốc là chữ căn bằng dấu cách; ở đây chuyển thành bảng thật.
Dùng: python3 scripts/gbc_build_book.py"""
import re, json, pathlib, subprocess
from PIL import Image, ImageDraw, ImageFont
R = pathlib.Path(__file__).resolve().parents[1]
T = R / "translations/game-balance-concepts"; OUT = R / "files/game-balance-concepts-vi"; OUT.mkdir(parents=True, exist_ok=True)
TITLE = "Các khái niệm cân bằng game"; NAME = "cac-khai-niem-can-bang-game"
F = R / "scripts/fonts"
NB = "\xa0"
levels = {}
for i in range(1, 42):
    t = re.sub(r"^=== FILE.*?===\s*\n", "", (T / f"raw/gbc-{i:02d}.vi.raw.md").read_text(encoding="utf-8").strip())
    m = re.match(r"<<<LEVEL (\d+)[^>]*>>>\s*", t)
    levels.setdefault(int(m.group(1)), []).append(t[m.end():].strip())
assert sorted(levels) == list(range(11))
posts = {p["URL"].rstrip("/").split("://")[1]: p for p in json.load(open(T / "src.json"))["posts"]}
ANCH = {}
for n, ps in levels.items():
    u = re.search(r"^Nguyên tác: (\S+)", ps[0], re.M).group(1); ANCH[u.rstrip("/").split("://")[1]] = f"level-{n}"


def is_row(b):
    return bool(re.match(r"\[\d+\] ", b)) and NB * 2 in b


def cells(b):
    b = re.sub(r"^\[\d+\] ", "", b.strip())
    c = [x.strip(NB + " ") for x in re.split(rf"[{NB} ]*{NB}{{2,}}[{NB} ]*", b)]
    return [x for x in c if x not in ("", "\\[", "\\]")]


def table(rows):
    rs = [cells(r) for r in rows]
    if len(rs) == 1:                                    # một dòng kết quả, ví dụ rB = 4/12  pB = 5/12
        return ", ".join(rs[0])
    w = max(map(len, rs))
    head = len(rs[0]) < w and all(len(r) == w for r in rs[1:])
    rs = [[""] * (w - len(r)) + r for r in rs]
    ln = lambda r: "| " + " | ".join(x or " " for x in r) + " |"
    top = rs.pop(0) if head else [""] * w
    return f"::: {{.{'payoff' if head else 'eqs' if rs[0][-1].startswith('=') else 'matrix'}}}\n" + "\n".join([ln(top), "|" + "|".join([":-:"] * w) + "|"] + [ln(r) for r in rs]) + "\n:::"


out, ntab, heads = [], 0, []
for n in range(11):
    (T / f"level-{n:02d}.vi.md").write_text("\n\n".join(levels[n]) + "\n", encoding="utf-8")
    bl = re.split(r"\n\s*\n", "\n\n".join(levels[n])); res = []; k = 0
    while k < len(bl):
        b = bl[k]
        if is_row(b):
            j = k
            while j < len(bl) and is_row(bl[j]): j += 1
            res.append(table(bl[k:j])); ntab += j - k > 1; k = j; continue
        k += 1
        b = b.replace(NB, " ").strip("\n")
        if b.startswith("# "): b = f"# {b[2:].strip()} {{#level-{n}}}"
        elif b.startswith("Nguyên tác:"): b = f'<p class="src">{b}</p>'
        else:
            b = re.sub(r"^#+ ", "### ", b)
            b = re.sub(r"^(\s*(?:(?:[-*]|\d+\.)\s+)?)\[\d+\] ?", r"\1", b, flags=re.M)
            m = re.fullmatch(r"\*\*([^*]+)\*\*", b.strip())
            if m and "=" not in b and len(b) < 130 and not b.rstrip("*").endswith("."):
                b = "### " + m.group(1); heads.append(m.group(1))
        res.append(b)
    out.append("\n\n".join(res))
body = "\n\n".join(out)


def link(m):
    u = m.group(1).split("#")[0].rstrip("/").split("://")[-1]
    return f"](#{ANCH[u]})" if u in ANCH else m.group(0)
body = re.sub(r"\]\((https?://gamebalanceconcepts\.wordpress\.com[^)]*)\)", link, body)
assert not re.search(r"^\s*(?:[-*]\s+|\d+\.\s+)?\[\d+\] ", body, re.M) and "<<<" not in body

front = f"""---
title: "{TITLE}"
subtitle: "Bản dịch tiếng Việt của Game Balance Concepts"
author: "Ian Schreiber"
lang: vi
toc-title: "Mục lục"
rights: "CC BY 3.0. Nguyên tác © 2010 Ian Schreiber. Bản dịch: Ludo School."
publisher: "Ludo School · Ludo Lab"
---

# Về bản dịch này {{.unnumbered}}

*Game Balance Concepts* là khoá học trực tuyến miễn phí về cân bằng game mà Ian Schreiber mở trên blog gamebalanceconcepts.wordpress.com vào mùa hè năm 2010, một năm sau khoá *Game Design Concepts* (bản tiếng Việt: *Các khái niệm thiết kế game*). Khoá học gồm bài giới thiệu và 10 bài, gọi là "Level". Tác giả phát hành nội dung theo giấy phép Creative Commons Ghi công 3.0 (CC BY 3.0), cho phép dịch và chia sẻ với điều kiện ghi công.

Bản dịch tiếng Việt do Ludo School thực hiện và phát hành cùng giấy phép CC BY 3.0.

**Những thay đổi so với bản gốc.** Dịch sang tiếng Việt; bỏ một thông báo giảm giá ngắn không thuộc bài học; các bảng phần thưởng và ma trận ở Level 9, vốn được căn bằng dấu cách, được trình bày lại thành bảng. Bản gốc không có hình minh hoạ.

Thông tin về lịch học, học phí và lớp học trực tiếp trong sách là của năm 2010 và không còn hiệu lực. Các đường dẫn trỏ về tài liệu gốc thời đó; một số trang có thể đã không còn.

Nguyên tác: <https://gamebalanceconcepts.wordpress.com> · Giấy phép: <https://creativecommons.org/licenses/by/3.0/>
"""
md = T / "book.vi.md"; md.write_text(front + "\n\n" + body + "\n", encoding="utf-8")


def font(name, sz, wght=None):
    f = ImageFont.truetype(str(F / name), sz)
    if wght: f.set_variation_by_axes([wght])
    return f
# bìa: đường cong chi phí, các điểm nằm trên đường và một điểm lệch hẳn
S = 2; W, H = 600 * S, 900 * S
c = Image.new("RGB", (W, H), "#f6f2e8"); d = ImageDraw.Draw(c)
s = lambda *a: tuple(x * S for x in a)
d.rectangle(s(0, 0, 600, 560), fill="#2a3f6b")
for x in range(80, 561, 60): d.line(s(x, 60, x, 480), fill="#3b5284", width=S)
for y in range(60, 481, 60): d.line(s(80, y, 560, y), fill="#3b5284", width=S)
d.line(s(80, 60, 80, 480, 560, 480), fill="#f6f2e8", width=4 * S)
fx = lambda x: 480 - 380 * ((x - 80) / 450) ** 1.7
d.line([(x * S, fx(x) * S) for x in range(80, 531)], fill="#ffb648", width=6 * S, joint="curve")
for x in (170, 260, 350, 440, 510): d.ellipse(s(x - 11, fx(x) - 11, x + 11, fx(x) + 11), fill="#f6f2e8")
d.line(s(260, 200, 260, fx(260) - 16), fill="#ff751f", width=3 * S)
d.ellipse(s(244, 184, 276, 216), fill="#ff751f")
y = 592
for ln in ("CÁC KHÁI NIỆM", "CÂN BẰNG GAME"): d.text(s(40, y), ln, font=font("Montserrat.ttf", 42 * S, 700), fill="#1a1a1a"); y += 52
d.text(s(40, y + 14), "Ian Schreiber", font=font("BeVietnamPro-Regular.ttf", 24 * S), fill="#57514a")
d.text(s(40, 840), "Bản dịch tiếng Việt · Ludo School", font=font("BeVietnamPro-Regular.ttf", 18 * S), fill="#57514a")
cover = R / "assets/covers/game-balance-concepts-vi.jpg"; c.resize((600, 900), Image.LANCZOS).save(cover, quality=90)

css = R / "scripts/book.css"; extra = T / "gbc.css"
extra.write_text(".payoff,.matrix{break-inside:avoid;page-break-inside:avoid;margin:1em 0}\n.payoff table,.matrix table{width:auto;margin:0 auto}\n"
                 ".payoff th,.payoff td,.matrix td{text-align:center;padding:.35em .8em}\n.payoff td:first-child{font-weight:600;background:#eef0f3}\n"
                 ".eqs table{width:auto;margin:0 auto}\n.matrix td,.eqs td{border:0}\n.matrix table{border-left:2px solid #1b2433;border-right:2px solid #1b2433}\nh3{break-after:avoid;page-break-after:avoid}\n", encoding="utf-8")
FMT = "markdown-tex_math_dollars-tex_math_single_backslash-superscript-subscript-citations-example_lists-fancy_lists+pipe_tables"
epub = OUT / f"{NAME}.epub"
subprocess.run(["pandoc", "-f", FMT, str(md), "-o", str(epub), "--toc", "--toc-depth=1", "--split-level=1", f"--css={css}", f"--css={extra}",
                f"--epub-cover-image={cover}", f"--epub-embed-font={F / 'Literata.ttf'}"], check=True)
pcss = T / "pdf.css"; html = T / "book.vi.html"
pcss.write_text(css.read_text(encoding="utf-8").replace('url("../fonts/Literata.ttf")', 'url("' + (F / "Literata.ttf").as_uri() + '")') + extra.read_text(encoding="utf-8"), encoding="utf-8")
subprocess.run(["pandoc", "-f", FMT, str(md), "-s", "-o", str(html), "--toc", "--toc-depth=1", f"--css={pcss}", "--metadata", f"pagetitle={TITLE}"], check=True)
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(); pg.goto(html.as_uri()); pg.wait_for_timeout(800)
    pg.pdf(path=str(OUT / f"{NAME}.pdf"), format="A5", margin={"top": "18mm", "bottom": "18mm", "left": "16mm", "right": "16mm"},
           display_header_footer=True, header_template="<span></span>",
           footer_template='<div style="font-size:8px;width:100%;text-align:center;color:#777"><span class="pageNumber"></span></div>')
    b.close()
html.unlink(); pcss.unlink()
print("ok", epub.stat().st_size // 1024, "KB epub;", ntab, "bảng;", len(heads), "tiêu đề"); print("\n".join(heads))
