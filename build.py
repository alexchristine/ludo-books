#!/usr/bin/env python3
"""Sinh site tĩnh Ludo Books vào docs/ từ data/books.json.

Chạy: python3 build.py
"""
import hashlib, html, json, shutil
from pathlib import Path

ROOT = Path(__file__).parent
OUT = ROOT / "docs"
DATA = json.loads((ROOT / "data/books.json").read_text(encoding="utf-8"))
SHELVES = {s["id"]: s for s in DATA["shelves"]}
BOOKS = DATA["books"]
LIGHT_SHELVES = {"lien-nganh"}
LEVEL_NAME = {"A": "Phạm vi công cộng", "B1": "Giấy phép mở, dịch được", "B2": "Giấy phép mở, giữ nguyên bản", "C": "Chỉ đọc tại nguồn"}
e = html.escape


REQUIRED = ["slug", "title", "authors", "year", "lang", "shelf", "license", "license_url", "level",
            "translatable", "source_name", "source_url", "files", "note", "exceptions"]


def validate():
    """Kiểm tra data/books.json trước khi build. Báo lỗi bằng tiếng Việt và dừng nếu có lỗi."""
    errs, seen = [], set()
    for i, b in enumerate(BOOKS, 1):
        name = b.get("title") or f"sách thứ {i}"
        missing = [k for k in REQUIRED if k not in b]
        if missing:
            errs.append(f"«{name}»: thiếu trường {', '.join(missing)}")
            continue
        if b["slug"] in seen:
            errs.append(f"«{name}»: slug \"{b['slug']}\" bị trùng với một cuốn khác")
        seen.add(b["slug"])
        if not b["slug"] or b["slug"] != b["slug"].lower() or " " in b["slug"]:
            errs.append(f"«{name}»: slug chỉ dùng chữ thường không dấu, số và dấu gạch ngang")
        if b["shelf"] not in SHELVES:
            errs.append(f"«{name}»: kệ \"{b['shelf']}\" không có. Kệ hợp lệ: {', '.join(SHELVES)}")
        if b["level"] not in LEVEL_NAME:
            errs.append(f"«{name}»: mức \"{b['level']}\" không hợp lệ. Chỉ dùng A, B1, B2, C")
        if b["lang"] not in ("vi", "en"):
            errs.append(f"«{name}»: lang chỉ là \"vi\" hoặc \"en\"")
        if b["level"] == "C" and b["files"]:
            errs.append(f"«{name}»: sách mức C (chỉ đọc tại nguồn) không được có file lưu trên site")
        if b["level"] == "B2" and b["translatable"]:
            errs.append(f"«{name}»: sách mức B2 (có ND) không thể đánh dấu dịch được")
        if b["level"] in ("A", "B1", "B2") and not b["license_url"]:
            errs.append(f"«{name}»: thiếu link giấy phép (license_url)")
        if not str(b["source_url"]).startswith("http"):
            errs.append(f"«{name}»: source_url phải là một đường dẫn http(s)")
        for f in b["files"]:
            if f.get("type") not in ("epub", "pdf"):
                errs.append(f"«{name}»: file chỉ nhận loại epub hoặc pdf")
            if not (ROOT / f.get("path", "")).exists():
                errs.append(f"«{name}»: không thấy file {f.get('path')} trong repo")
            elif (ROOT / f["path"]).stat().st_size > 95 * 1024 * 1024:
                errs.append(f"«{name}»: file {f['path']} lớn hơn 95 MB, GitHub không nhận")
    if errs:
        print("Dữ liệu sách có lỗi, chưa build:")
        for x in errs:
            print("  -", x)
        raise SystemExit(1)


def authors(b):
    return ", ".join(b["authors"])


def hosted(b):
    return bool(b["files"])


def page(title, body, prefix="", current="", desc="", cls=""):
    nav = [("index.html", "Kệ sách"), ("giay-phep.html", "Giấy phép"), ("gioi-thieu.html", "Giới thiệu")]
    links = "".join(
        f'<a href="{prefix}{h}"{" aria-current=\"page\"" if h == current else ""}>{t}</a>' for h, t in nav)
    return f"""<!DOCTYPE html>
<html lang="vi"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title><meta name="claude:search" content="Ludo Books, thư viện sách mở miễn phí của Ludo School về thiết kế game, lập trình game, nghiên cứu game và sáng tạo liên ngành. Người đọc duyệt kệ sách dạng gáy sách màu, lọc theo giấy phép, đọc EPUB ngay trên trình duyệt và tải sách về."><meta name="description" content="{e(desc or 'Thư viện sách mở, miễn phí và hợp pháp cho người chơi, làm và nghiên cứu game, và người làm sáng tạo.')}">
<link rel="stylesheet" href="{prefix}assets/style.css"></head>
<body class="{cls}"><a class="skip" href="#main">Bỏ qua tới nội dung</a>
<div class="wrap"><header class="top"><a class="mark" href="{prefix}index.html">Ludo Books <span>· Ludo School</span></a><nav class="nav" aria-label="Chính">{links}</nav></header>
<main id="main">{body}</main>
<footer class="foot"><span>Ludo Books là dự án phi lợi nhuận của <a href="https://ludo.school">Ludo School</a>.</span><span>Giấy phép kiểm tra lần cuối ngày {DATA['checked']}.</span><a href="{prefix}giay-phep.html#go-bo">Báo sai giấy phép hoặc yêu cầu gỡ sách</a></footer></div>
</body></html>"""


def spine(b, prefix=""):
    h = int(hashlib.md5(b["slug"].encode()).hexdigest(), 16)
    width = 30 + min(len(b["title"]), 40) // 2 + h % 9
    height = 168 + (h >> 4) % 74
    band = 14 + (h >> 9) % 30
    light = " light" if b["shelf"] in LIGHT_SHELVES else ""
    short = b["title"].split(":")[0]
    return (f'<a class="spine{light}" href="{prefix}sach/{b["slug"]}.html" data-slug="{b["slug"]}" '
            f'style="width:{width}px;height:{height}px;background:var(--s-{b["shelf"]})" '
            f'title="{e(b["title"])} — {e(authors(b))}"><i style="top:{band}px"></i><b>{e(short)}</b></a>')


def row(b):
    meta = authors(b) + (f", {b['year']}" if b["year"] else "")
    lang = "Tiếng Việt" if b["lang"] == "vi" else "Tiếng Anh"
    tags = [f'<span class="tag lv lv-{b["level"]}">{LEVEL_NAME[b["level"]]}</span>', f'<span class="tag">{e(b["license"])}</span>', f'<span class="tag">{lang}</span>']
    if b["translatable"]:
        tags.append('<span class="tag">Dịch được</span>')
    if hosted(b):
        f = b["files"][0]
        acts = f'<a href="doc.html?b={b["slug"]}">Đọc ngay</a><a href="{f["path"]}" download>Tải {f["type"].upper()}</a>'
    else:
        acts = f'<a href="{e(b["source_url"])}" rel="noopener">Đọc tại nguồn</a>'
    return (f'<div class="row" data-slug="{b["slug"]}" data-hosted="{int(hosted(b))}" data-tr="{int(b["translatable"])}" data-lang="{b["lang"]}" '
            f'data-q="{e((b["title"] + " " + authors(b) + " " + b["note"]).lower())}">'
            f'<div><h3><a href="sach/{b["slug"]}.html">{e(b["title"])}</a></h3><div class="meta">{e(meta)}</div></div>'
            f'<div class="acts">{acts}</div><div class="tags">{"".join(tags)}</div></div>')


def build_index():
    spines = "".join(spine(b) for b in sorted(BOOKS, key=lambda b: list(SHELVES).index(b["shelf"])))
    legend = "".join(f'<li style="--c:var(--s-{s})">{e(v["name"])}</li>' for s, v in SHELVES.items())
    sections = ""
    for sid, s in SHELVES.items():
        rows = "".join(row(b) for b in BOOKS if b["shelf"] == sid)
        sections += f'<section class="section" style="--c:var(--s-{sid})" data-shelf="{sid}"><h2 id="{sid}">{e(s["name"])}</h2><p>{e(s["blurb"])}</p>{rows}</section>'
    n_host = sum(hosted(b) for b in BOOKS)
    body = f"""
<section class="hero"><h1>Sách mở cho người chơi, làm và nghĩ về game.</h1>
<p>Mọi cuốn ở đây đều đọc miễn phí và hợp pháp. {n_host} cuốn có giấy phép cho phép chia sẻ được đọc ngay trên trang và tải về; các cuốn còn lại dẫn bạn tới nơi tác giả đăng.</p>
<form class="search" role="search" onsubmit="return false"><label for="q" class="skip">Tìm sách</label><input id="q" type="search" placeholder="Tìm theo tên sách, tác giả, chủ đề" autocomplete="off"></form>
<div class="shelf" aria-label="Kệ sách"><div class="spines">{spines}</div><div class="plank"></div></div>
<ul class="legend">{legend}</ul></section>
<div class="filters" role="group" aria-label="Lọc"><button class="chip" data-f="hosted" aria-pressed="false">Đọc ngay trên trang</button><button class="chip" data-f="tr" aria-pressed="false">Dịch được sang tiếng Việt</button><button class="chip" data-f="vi" aria-pressed="false">Sách tiếng Việt</button><span class="count" id="count" aria-live="polite"></span></div>
{sections}
<p class="empty" id="empty" hidden>Không có cuốn nào khớp. Thử bỏ bớt bộ lọc hoặc tìm từ khác.</p>
<script src="assets/app.js"></script>"""
    (OUT / "index.html").write_text(page("Ludo Books · Thư viện sách mở của Ludo School", body, current="index.html"), encoding="utf-8")


def yes(t):
    return f'<span class="yes">Được.</span> {t}'


def no(t):
    return f'<span class="no">Không.</span> {t}'


def rights(b):
    lv, lic = b["level"], b["license"]
    nc, sa = "NC" in lic, "SA" in lic
    r = []
    r.append(("Đọc trên Ludo Books", yes("Có bản đọc ngay trên trang.") if hosted(b) else no("Đọc miễn phí tại trang nguồn.")))
    r.append(("Tải về, lưu bản sao", no("Chỉ đọc tại trang của tác giả hoặc nhà xuất bản.") if lv == "C" else yes("Miễn phí.")))
    if lv == "A":
        share = yes("Không giới hạn.")
    elif lv == "C":
        share = no("Hãy chia sẻ đường dẫn tới trang nguồn.")
    else:
        share = yes("Ghi tên tác giả và giấy phép" + (", không dùng để kiếm tiền." if nc else "."))
    r.append(("Chia sẻ lại nguyên bản", share))
    if lv == "A":
        tr = yes("Bản dịch thuộc về người dịch.")
    elif lv == "B1" and b["translatable"]:
        tr = yes("Ghi công tác giả" + (", giữ nguyên giấy phép cho bản dịch" if sa else "") + (", không bán" if nc else "") + ".")
    elif lv == "B1":
        tr = no("Quyền dịch được giữ riêng, cần xin phép.")
    else:
        tr = no("Cần xin phép bên giữ quyền.")
    r.append(("Dịch, chuyển thể", tr))
    if lv == "A":
        com = yes("Không giới hạn.")
    elif lv == "C" or nc:
        com = no("Chỉ dùng phi thương mại.") if lv != "C" else no("Mọi quyền thuộc bên giữ bản quyền.")
    else:
        com = yes("Kèm ghi công.")
    r.append(("Dùng cho mục đích thương mại", com))
    lic_html = f'<a href="{e(b["license_url"])}" rel="license noopener">{e(lic)}</a>' if b["license_url"] else e(lic)
    r.append(("Giấy phép", lic_html))
    if b["exceptions"]:
        r.append(("Lưu ý", e(b["exceptions"])))
    r.append(("Nguồn", f'<a href="{e(b["source_url"])}" rel="noopener">{e(b["source_name"])}</a>'))
    return "".join(f"<tr><th scope=\"row\">{k}</th><td>{v}</td></tr>" for k, v in r)


def build_book(b):
    s = SHELVES[b["shelf"]]
    light = " light" if b["shelf"] in LIGHT_SHELVES else ""
    cta = ""
    if hosted(b):
        f = b["files"][0]
        cta += f'<a class="btn primary" href="../doc.html?b={b["slug"]}">Đọc ngay</a>'
        for f in b["files"]:
            cta += f'<a class="btn" href="../{f["path"]}" download>Tải {f["type"].upper()}</a>'
        cta += f'<a class="btn" href="{e(b["source_url"])}" rel="noopener">Xem tại nguồn</a>'
    else:
        cta += f'<a class="btn primary" href="{e(b["source_url"])}" rel="noopener">Đọc tại {e(b["source_name"])}</a>'
    year = f", {b['year']}" if b["year"] else ""
    body = f"""<p class="crumb"><a href="../index.html#{b['shelf']}">{e(s['name'])}</a></p>
<article class="book"><div class="cover{light}" style="--c:var(--s-{b['shelf']})" aria-hidden="true"><div class="ct">{e(b['title'])}</div><div><div class="ca">{e(authors(b))}</div><div class="cl">Ludo Books</div></div></div>
<div><h1>{e(b['title'])}</h1><p class="by">{e(authors(b))}{e(year)}</p>
<p class="why">{e(b['note'])}</p><div class="cta">{cta}</div>
<h2 class="skip">Bạn được làm gì với cuốn sách này</h2>
<table class="rights"><caption class="skip">Quyền sử dụng</caption>{rights(b)}</table>
<p class="small">Mức {b['level']}: {LEVEL_NAME[b['level']]}. Tóm tắt này giúp bạn đọc nhanh, không thay cho văn bản giấy phép. <a href="../giay-phep.html">Cách Ludo Books kiểm tra giấy phép</a>.</p></div></article>"""
    (OUT / "sach" / f"{b['slug']}.html").write_text(page(f"{b['title']} · Ludo Books", body, prefix="../", desc=b["note"]), encoding="utf-8")


def build_reader():
    data = {b["slug"]: {"title": b["title"], "files": b["files"]} for b in BOOKS if hosted(b)}
    html_ = f"""<!DOCTYPE html>
<html lang="vi"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Đọc sách · Ludo Books</title><meta name="robots" content="noindex"><link rel="stylesheet" href="assets/style.css"></head>
<body class="reader">
<div class="rbar"><a href="index.html" id="back">Kệ sách</a><span class="rt" id="rt">Đang mở sách…</span>
<select id="toc" aria-label="Mục lục" hidden></select>
<button id="mode" aria-pressed="false" hidden>Cuộn dọc</button>
<button id="smaller" aria-label="Chữ nhỏ hơn" hidden>A−</button><button id="bigger" aria-label="Chữ lớn hơn" hidden>A+</button>
<select id="theme" aria-label="Nền" hidden><option value="">Nền sáng</option><option value="sepia">Nền giấy</option><option value="dark">Nền tối</option></select>
<a id="dl" download>Tải về</a></div>
<div id="viewer" tabindex="0"></div>
<div class="rnav" id="rnav" hidden><button id="prev">Trang trước</button><span id="pos"></span><button id="next">Trang sau</button></div>
<script>window.LUDO_BOOKS={json.dumps(data, ensure_ascii=False)};</script>
<script src="assets/vendor/jszip.min.js"></script><script src="assets/vendor/epub.min.js"></script><script src="assets/reader.js"></script>
</body></html>"""
    (OUT / "doc.html").write_text(html_, encoding="utf-8")


def build_static_pages():
    rows = "".join(f"<tr><td>{lv}</td><td>{LEVEL_NAME[lv]}</td></tr>" for lv in LEVEL_NAME)
    lic = f"""<div class="prose"><h1>Giấy phép và cách chúng tôi kiểm tra</h1>
<p>Ludo Books chỉ đưa lên những cuốn sách mà giấy phép cho phép chia sẻ lại. Sách chỉ được đọc miễn phí tại trang của tác giả hoặc nhà xuất bản thì chúng tôi dẫn link, không lưu bản sao.</p>
<h2>Bốn mức</h2>
<table><thead><tr><th>Mức</th><th>Ý nghĩa</th></tr></thead><tbody>{rows}</tbody></table>
<p><strong>A, phạm vi công cộng:</strong> tác phẩm đã hết thời hạn bảo hộ. Ở Việt Nam, quyền tài sản với sách được bảo hộ suốt đời tác giả và 50 năm tiếp theo năm tác giả mất (Điều 27 Luật Sở hữu trí tuệ). Bản dịch của một tác phẩm đã hết bảo hộ vẫn có thể còn bản quyền riêng.</p>
<p><strong>B1, giấy phép Creative Commons không có điều khoản ND:</strong> được chia sẻ và dịch, kèm điều kiện ghi công; NC là không dùng để kiếm tiền; SA là bản phái sinh giữ nguyên giấy phép. Một số sách loại trừ riêng quyền dịch, trang sách sẽ ghi rõ.</p>
<p><strong>B2, giấy phép Creative Commons có điều khoản ND:</strong> được chia sẻ nguyên bản, không được dịch hay chỉnh sửa nếu chưa xin phép.</p>
<p><strong>C, đọc tại nguồn:</strong> tác giả cho đọc miễn phí nhưng vẫn giữ bản quyền.</p>
<h2>Quy trình với mỗi cuốn</h2>
<p>Chúng tôi đọc trang bản quyền trong chính file sách, ghi lại giấy phép và phiên bản, đường dẫn nguồn, ngày kiểm tra và các ngoại lệ (thường là hình ảnh không thuộc giấy phép mở). Nếu hai nguồn ghi khác nhau, chúng tôi theo giấy phép chặt hơn. File lưu trên Ludo Books được tải từ nguồn chính thức, không qua trang trung gian.</p>
<h2 id="go-bo">Báo sai giấy phép hoặc yêu cầu gỡ sách</h2>
<p>Nếu bạn là tác giả hoặc bên giữ quyền và thấy thông tin chưa đúng, hãy gửi email tới <a href="mailto:contact@ludo.school?subject=Ludo%20Books%3A%20gi%E1%BA%A5y%20ph%C3%A9p">contact@ludo.school</a> kèm tên sách. Chúng tôi tạm gỡ cuốn sách trong lúc kiểm tra lại.</p>
<p class="small">Trang này là hướng dẫn vận hành của thư viện, không phải tư vấn pháp lý.</p></div>"""
    (OUT / "giay-phep.html").write_text(page("Giấy phép · Ludo Books", lic, current="giay-phep.html"), encoding="utf-8")
    about = f"""<div class="prose"><h1>Giới thiệu Ludo Books</h1>
<p>Ludo Books là kệ sách chung của cộng đồng <a href="https://ludo.school">Ludo School</a>: sách tiếng Việt và tiếng Anh cho người chơi game, làm game, làm việc và nghiên cứu trong ngành game, và rộng hơn là những người làm sáng tạo, quý tay nghề và thích nối các ngành với nhau.</p>
<h2>Vì sao có cả Wells, Okakura và Morris</h2>
<p>Game không bắt đầu từ máy tính. Một bộ luật wargame năm 1913, một cuốn sách về trà đạo, một bài diễn thuyết về niềm vui lao động thủ công đều dạy những điều người làm game cần: luật chơi, trải nghiệm, và sự tận tâm với nghề.</p>
<h2>Đọc thế nào</h2>
<p>Sách EPUB đọc ngay trên trình duyệt: lật trang hoặc cuộn dọc, đổi cỡ chữ, chọn nền sáng, nền giấy hoặc nền tối. Sách PDF mở bằng trình xem của trình duyệt. Cuốn nào lưu trên Ludo Books cũng tải về được.</p>
<h2>Sắp tới</h2>
<p>Bản dịch tiếng Việt của những cuốn có giấy phép cho phép dịch, bắt đầu với Game Design Concepts của Ian Schreiber.</p></div>"""
    (OUT / "gioi-thieu.html").write_text(page("Giới thiệu · Ludo Books", about, current="gioi-thieu.html"), encoding="utf-8")
    nf = '<div class="prose"><h1>Không tìm thấy trang này</h1><p>Đường dẫn có thể đã đổi. <a href="index.html">Quay lại kệ sách</a>.</p></div>'
    (OUT / "404.html").write_text(page("Không tìm thấy · Ludo Books", nf), encoding="utf-8")


def main():
    validate()
    if OUT.exists():
        shutil.rmtree(OUT)
    (OUT / "sach").mkdir(parents=True)
    shutil.copytree(ROOT / "assets", OUT / "assets")
    shutil.copytree(ROOT / "files", OUT / "files")
    for b in BOOKS:
        build_book(b)
    build_index()
    build_reader()
    build_static_pages()
    (OUT / "CNAME").write_text("books.ludo.school\n")
    (OUT / ".nojekyll").write_text("")
    print(f"Đã build {len(BOOKS)} sách vào {OUT}")


if __name__ == "__main__":
    main()
