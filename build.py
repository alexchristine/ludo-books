#!/usr/bin/env python3
"""Sinh site tĩnh Ludo Lab vào docs/ từ data/books.json (sách, bài viết, bài báo, video, bài nói).

Chạy: python3 build.py
"""
import hashlib, html, json, re, shutil
from pathlib import Path
import sys as _sys; _sys.stdout.reconfigure(encoding="utf-8", errors="replace")  # cửa sổ lệnh Windows

ROOT = Path(__file__).parent
OUT = ROOT / "docs"
DATA = json.loads((ROOT / "data/books.json").read_text(encoding="utf-8"))
SHELVES = {s["id"]: s for s in DATA["shelves"]}
BOOKS = DATA["books"]
COLLS = DATA.get("collections", [])
for _b in BOOKS:  # sách đã có bản tiếng Việt: hiện tên tiếng Việt, tên gốc ghi bên trong
    if _b.get("vi_title"):
        _b["orig_title"], _b["title"] = _b["title"], _b["vi_title"]
LIGHT_SHELVES = {"lien-nganh"}
# Tác giả: data/authors.json. Tên trong books.json khớp theo "name" hoặc "names"; đuôi " (chủ biên)" được bỏ khi khớp.
AUTHORS = json.loads((ROOT / "data/authors.json").read_text(encoding="utf-8"))["authors"]
AUTH_BY = {}
for _a in AUTHORS:
    for _n in [_a["name"]] + _a.get("names", []):
        AUTH_BY[_n] = _a
SKIP_AUTHORS = {"và cộng sự"}


def author_of(name):
    """(mục tác giả hoặc None, vai trò) cho một tên trong trường authors."""
    role = ""
    if name.endswith(" (chủ biên)"):
        name, role = name[:-11], "chủ biên"
    return AUTH_BY.get(name), role


def works_of(a):
    """Các mục có tác giả này, kèm vai trò; thêm các mục trong 'also'."""
    out = []
    for b in LISTED:
        for n in b["authors"]:
            x, role = author_of(n)
            if x is a:
                out.append((b, role)); break
    for sl in a.get("also", []):
        b = next(x for x in BOOKS if x["slug"] == sl)
        if all(b is not y for y, _ in out): out.append((b, "xuất hiện trong"))
    return out
# Loại tư liệu: (tên, đơn vị đếm, động từ khi mở tại nguồn, thư mục trang)
KINDS = {"sach": ("Sách", "cuốn sách", "Đọc", "sach"), "bai-viet": ("Bài viết", "bài viết", "Đọc", "tu-lieu"),
         "bai-bao": ("Bài báo nghiên cứu", "bài báo", "Đọc", "tu-lieu"), "video": ("Video essay", "video", "Xem", "tu-lieu"),
         "bai-noi": ("Bài nói", "bài nói", "Xem", "tu-lieu"), "game": ("Game", "game", "Chơi", "game")}
for _b in BOOKS:
    _b.setdefault("kind", "sach")
kind = lambda b: KINDS[b["kind"]]
# Loạt (series, khoá học nhiều video, chuỗi bài): mục cha có "series": {"label", "parts": [slug...]}.
# Thư viện chỉ hiện mục cha; từng phần vẫn có trang riêng, nối với nhau bằng mục lục loạt và nút phần trước, phần sau.
PARENT = {}
for _b in BOOKS:
    for _i, _sl in enumerate(_b.get("series", {}).get("parts", []), 1):
        PARENT[_sl] = (_b, _i)
LISTED = [b for b in BOOKS if b["slug"] not in PARENT]
def parts_of(b):
    return [by_slug(x) for x in b.get("series", {}).get("parts", [])]
def vi_any(b):
    return b["lang"] == "vi" or bool(b.get("vi_translation")) or bool(b.get("cc_vi")) or bool(b.get("vi_sub"))
url = lambda b: f'{kind(b)[3]}/{b["slug"]}.html'
noun = lambda b: "cuốn sách" if b["kind"] == "sach" else "tư liệu"
LEVEL_NAME = {"A": "Phạm vi công cộng", "B1": "Giấy phép mở, dịch được", "B2": "Giấy phép mở, giữ nguyên bản", "C": "Miễn phí tại nguồn", "D": "Giới thiệu", "E": "Tác giả cho phép"}
# Nhãn ngắn trên thẻ: mức B chỉ hiện tên giấy phép (xem row())
# Game tuyển chọn: bốn tiêu chí chọn của Ludo Lab (trường game.criteria ghi các số 1 đến 4)
CRITERIA = {1: ("Mở rộng giới hạn của game", "Thúc đẩy giới hạn của game như một loại hình biểu đạt."),
            2: ("Điển hình cho một triết lý thiết kế", "Là ví dụ tiêu biểu của một cách nghĩ rõ ràng về thiết kế game."),
            3: ("Tay nghề", "Đưa một hay nhiều khía cạnh của việc làm game lên tầm craftsmanship."),
            4: ("Giàu tính giáo dục", "Chơi và mổ xẻ nó dạy được nhiều điều.")}
TAG_NAME = {"A": "Public Domain", "C": "Miễn phí tại nguồn", "D": "Giới thiệu", "E": "Tác giả cho phép"}
e = html.escape
# Bình luận qua Giscus (GitHub Discussions). Điền category_id sau khi bật Discussions và cài ứng dụng giscus cho repo;
# để trống thì trang không hiện khung bình luận.
GISCUS = {"repo": "alexchristine/ludo-books", "repo_id": "R_kgDOWRXJVg", "category": "Announcements", "category_id": "DIC_kwDOWRXJVs4DNV4p"}

ABOUT_GAMES = ('<h2 id="game-tuyen-chon">Game tuyển chọn</h2><p>Mục Game tuyển chọn không phải danh sách game hay nhất, được khen nhiều nhất hay bán chạy nhất. '
               'Một trò chơi có mặt ở đó khi đáp ứng ít nhất một trong bốn tiêu chí:</p><ol>'
               + "".join(f"<li><b>{n}.</b> {t}</li>" for n, t in CRITERIA.values()) +
               '</ol><p>Danh mục gồm cả game điện tử, trò chơi trên bàn và trò chơi dân gian. Ludo Lab chỉ giới thiệu, không lưu và không phân phối bản sao game nào; '
               'hình ảnh là ảnh chính thức nhúng từ trang của nhà phát hành, hoặc ảnh giấy phép mở có ghi nguồn.</p>')

ABOUT_DISCUSS = ('<h2>Thảo luận</h2><p>Mỗi mục trong thư viện có khung thảo luận ở cuối trang. Ai cũng đọc được, nhưng để viết bình luận '
                 'bạn cần một tài khoản GitHub (<a href="https://github.com/signup" rel="noopener">đăng ký miễn phí</a>). '
                 'Ludo Lab dùng cách này để chặn spam. Bình luận lưu công khai trong mục Discussions của '
                 '<a href="https://github.com/alexchristine/ludo-books/discussions" rel="noopener">kho mã Ludo Lab</a>; '
                 'bình luận lạc đề, quảng cáo hoặc thiếu tôn trọng sẽ bị gỡ.</p>'
                 '<p>Bạn cũng có thể bàn về các tư liệu trong kênh <b>#ludo-lab</b> trên '
                 '<a href="https://community.ludo.school" rel="noopener">Discord của Ludo School</a>, '
                 'nơi mỗi tuần có thêm một bài "Level của tuần" để cùng đọc <i>Các khái niệm thiết kế game</i>.</p>')

DISCORD_INVITE = "https://community.ludo.school"
DISCORD_GUILD = "https://discord.com/channels/1444347005198667980/"


def discord_line(b):
    """Dòng mời bàn trên Discord. Mục có trường "discord" (id post trong kênh #ludo-lab) thì dẫn thẳng tới post đó."""
    if b.get("discord"):
        return (f'<p class="discord-cta"><a class="btn" href="{DISCORD_GUILD}{e(b["discord"])}" rel="noopener">Thảo luận trên Discord</a> '
                f'<span class="small">Chưa ở trong cộng đồng? <a href="{DISCORD_INVITE}" rel="noopener">Tham gia Discord của Ludo School</a> trước.</span></p>')
    return (f'<p class="small">Muốn bàn nhanh hơn? Hãy vào kênh <b>#ludo-lab</b> trên '
            f'<a href="{DISCORD_INVITE}" rel="noopener">Discord của Ludo School</a>.</p>')



def yt_embed(b):
    if b.get("series"): return ""
    """Nhúng trình phát YouTube (youtube-nocookie) cho video và bài nói có bản trên YouTube."""
    if b.get("kind") not in ("video", "bai-noi"): return ""
    blob = json.dumps(b, ensure_ascii=False)
    vid = (b.get("summary") or {}).get("youtube")
    if not vid:
        m = re.search(r"(?:youtube\.com/watch\?v=|youtu\.be/)([\w-]{11})", blob)
        vid = m.group(1) if m else None
    lst = re.search(r"youtube\.com/playlist\?list=([\w-]+)", blob)
    if not vid and not lst: return ""
    # cc_load_policy=1: luôn bật phụ đề; cc_lang_pref: phụ đề theo ngôn ngữ của video (tiếng Anh, hoặc tiếng Việt cho bài nói tiếng Việt);
    # hl=vi: giao diện trình phát tiếng Việt. Phụ đề tự dịch của YouTube hiện trả về rỗng (12/2026) nên không dùng.
    # Video đã có phụ đề tiếng Việt do Ludo School dịch (trường "cc_vi": true) thì bật sẵn phụ đề tiếng Việt.
    cc = "vi" if b.get("lang") == "vi" or b.get("cc_vi") else "en"
    src = (f"https://www.youtube-nocookie.com/embed/{vid or 'videoseries'}?enablejsapi=1&amp;rel=0&amp;cc_load_policy=1&amp;cc_lang_pref={cc}&amp;hl=vi"
           + (f"&amp;list={lst.group(1)}" if lst else ""))
    return (f'<div class="ytwrap"><iframe id="yt" data-cc="{cc}" src="{src}" title="{e(b["title"])}" loading="lazy" '
            'allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" '
            'referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe></div>'
            + (f'<p class="ytnote">{e(b["cc_note"])} ' if b.get("cc_note") and b.get("lang") != "vi" else
               '<p class="ytnote">Phụ đề tiếng Việt do Ludo School dịch, đăng trên kênh của tác giả với sự cho phép. ' if b.get("cc_vi") and b.get("lang") != "vi" else
               '<p class="ytnote">Phụ đề bật sẵn theo ngôn ngữ của video, phần lớn do YouTube tạo tự động nên có thể sai ở tên riêng và thuật ngữ. ') +
            'Tắt hoặc đổi phụ đề ở nút CC và biểu tượng bánh răng của trình phát.</p>'
            """<script>(function(){var f=document.getElementById('yt'),p=null;
var done=0;function cc(){if(done||!p||!p.getOption||p.getPlayerState()!==1)return;done=1;try{var l=f.dataset.cc;if(p.loadModule)p.loadModule('captions');
setTimeout(function(){try{var c=p.getOption('captions','track')||{};if(c.languageCode!==l||c.translationLanguage)p.setOption('captions','track',{languageCode:l});}catch(e){}},1200);}catch(e){}}
window.onYouTubeIframeAPIReady=function(){p=new YT.Player('yt',{events:{onStateChange:function(ev){if(ev.data===-1)done=0;if(ev.data===1)setTimeout(cc,300);}}});};
var s=document.createElement('script');s.src='https://www.youtube.com/iframe_api';document.head.appendChild(s);
document.addEventListener('click',function(ev){var a=ev.target.closest('a[data-t]');if(!a||!f)return;ev.preventDefault();var t=+a.dataset.t;
if(p&&p.seekTo){p.seekTo(t,true);p.playVideo();}else{var u=f.src.replace(/[&?](start|autoplay)=\\d+/g,'');f.src=u+'&start='+t+'&autoplay=1';}
f.scrollIntoView({behavior:'smooth',block:'center'});});})();</script>""")


def vsum(b):
    """Tóm tắt video: lấy từ công cụ AI của YouTube (nút Ask > Summarize the video), dịch sang tiếng Việt.
    Mốc thời gian dạng (m:ss) hoặc (h:mm:ss) thành link nhảy tới đúng đoạn trong video."""
    sm = b.get("summary")
    if not sm: return ""
    vid = sm["youtube"]
    def ts(m):
        parts = [int(x) for x in m.group(1).split(":")]
        sec = sum(v * 60 ** i for i, v in enumerate(reversed(parts)))
        return f' (<a href="https://www.youtube.com/watch?v={vid}&amp;t={sec}s" data-t="{sec}" rel="noopener">{m.group(1)}</a>)'
    def fmt(t):
        t = e(t)
        t = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", t)
        return re.sub(r" \((\d{1,2}(?::\d{2}){1,2})\)", ts, t)
    out, ul = [], []
    for line in sm["text"].split("\n"):
        if line.startswith("- "): ul.append(f"<li>{fmt(line[2:])}</li>"); continue
        if ul: out.append("<ul>" + "".join(ul) + "</ul>"); ul = []
        if line.strip(): out.append(f"<p>{fmt(line)}</p>")
    if ul: out.append("<ul>" + "".join(ul) + "</ul>")
    return (f'<section class="vsum"><h2>{e(sm.get("label", "Tóm tắt nội dung"))}</h2>' + "".join(out) +
            f'<p class="small">Tóm tắt do công cụ AI của YouTube tạo, Ludo Lab dịch sang tiếng Việt; có thể có sai sót. Bấm vào mốc thời gian để phát đúng đoạn đó trong trình phát phía trên, hoặc mở <a href="https://www.youtube.com/watch?v={vid}" rel="noopener">video</a>.</p></section>')

def discuss(b):
    if not GISCUS["category_id"]:
        return ""
    return (f'<section class="discuss" id="thao-luan"><h2>Thảo luận</h2>{discord_line(b)}'
            f'<p class="small">Ai cũng đọc được các bình luận. Để <b>viết bình luận</b>, bạn cần đăng nhập bằng tài khoản GitHub: '
            f'nếu chưa có, hãy <a href="https://github.com/signup" rel="noopener">đăng ký tài khoản GitHub</a> (miễn phí, khoảng hai phút), '
            f'rồi bấm "Sign in with GitHub" trong khung bên dưới. Ludo Lab dùng cách này để hạn chế spam. '
            f'Bình luận lạc đề, quảng cáo hoặc thiếu tôn trọng sẽ bị gỡ.</p>'
            f'<div class="giscus"></div>'
            f'<script src="https://giscus.app/client.js" data-repo="{GISCUS["repo"]}" data-repo-id="{GISCUS["repo_id"]}" '
            f'data-category="{e(GISCUS["category"])}" data-category-id="{GISCUS["category_id"]}" data-mapping="specific" '
            f'data-term="{e(b["slug"])}" data-strict="1" data-reactions-enabled="1" data-emit-metadata="0" '
            f'data-input-position="top" data-theme="light" data-lang="vi" data-loading="lazy" crossorigin="anonymous" async></script></section>')


REQUIRED = ["slug", "title", "authors", "year", "lang", "shelf", "license", "license_url", "level",
            "translatable", "source_name", "source_url", "files", "note", "exceptions"]


def validate():
    """Kiểm tra data/books.json trước khi build. Báo lỗi bằng tiếng Việt và dừng nếu có lỗi."""
    errs, seen = [], set()
    for b in BOOKS:   # mọi tác giả phải có trang trong data/authors.json (trừ game: studio và nhà thiết kế chỉ ghi tên)
        if b.get("kind") == "game": continue
        for n in b.get("authors", []):
            if n not in SKIP_AUTHORS and not author_of(n)[0]:
                errs.append(f'{b.get("slug")}: tác giả "{n}" chưa có trong data/authors.json')
    for i, b in enumerate(BOOKS, 1):
        name = b.get("title") or f"mục thứ {i}"
        if b.get("kind", "sach") not in KINDS:
            errs.append(f"«{name}»: kind phải là một trong {', '.join(KINDS)}")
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
            errs.append(f"«{name}»: mức \"{b['level']}\" không hợp lệ. Chỉ dùng A, B1, B2, C, D, E")
        if b["lang"] not in ("vi", "en"):
            errs.append(f"«{name}»: lang chỉ là \"vi\" hoặc \"en\"")
        if b["level"] == "C" and b["files"]:
            errs.append(f"«{name}»: sách mức C (chỉ đọc tại nguồn) không được có file lưu trên site")
        if b["level"] == "D":
            if b["files"]:
                errs.append(f"«{name}»: sách mức D (còn bản quyền) không được có file trên site")
            if b["translatable"]:
                errs.append(f"«{name}»: sách mức D (còn bản quyền) không thể đánh dấu dịch được")
            if not b.get("review"):
                errs.append(f"«{name}»: sách mức D cần có bài giới thiệu (trường review)")
        if "review" in b and not (isinstance(b["review"], list) and all(isinstance(x, str) for x in b["review"])):
            errs.append(f"«{name}»: review phải là danh sách các đoạn văn, ví dụ [\"Đoạn 1\", \"Đoạn 2\"]")
        for x in b.get("links", []):
            if not str(x.get("url", "")).startswith("http") or not x.get("label"):
                errs.append(f"«{name}»: mỗi link cần label và url http(s)")
        if b.get("cover") and not (ROOT / b["cover"].get("path", "")).exists():
            errs.append(f"«{name}»: không thấy ảnh bìa {b['cover'].get('path')}")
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
    slugs = {b.get("slug") for b in BOOKS}
    for b in BOOKS:
        for x in b.get("series", {}).get("parts", []):
            if x not in slugs: errs.append(f'{b["slug"]}: phần "{x}" của loạt không có trong books.json')
    if len(PARENT) != sum(len(b.get("series", {}).get("parts", [])) for b in BOOKS):
        errs.append("có phần thuộc hai loạt cùng lúc")
    if errs:
        print("Dữ liệu có lỗi, chưa build:")
        for x in errs:
            print("  -", x)
        raise SystemExit(1)


def authors(b):
    return ", ".join(b["authors"])


def authors_html(b, prefix=""):
    """Tên tác giả, mỗi tên dẫn tới trang tác giả."""
    out = []
    for n in b["authors"]:
        a, role = author_of(n)
        if a:
            out.append(f'<a class="au" href="{prefix}tac-gia/{a["slug"]}.html">{e(a["name"])}</a>' + (f' ({role})' if role else ""))
        else:
            out.append(e(n))
    return ", ".join(out)


def hosted(b):
    return bool(b["files"])


SITE = "https://lab.ludo.school/"
DEFAULT_DESC = "Ludo Lab: thư viện mở cho người chơi, làm và nghĩ về game. Sách, bài viết, bài báo, video essay và bài nói đáng học, chọn lọc và kiểm tra bản quyền bởi Ludo School."


def og(title, desc, path, image, otype):
    d = e(desc or DEFAULT_DESC); u = SITE + path; img = SITE + image
    return (f'<link rel="canonical" href="{u}"><link rel="icon" href="{SITE}assets/favicon.svg" type="image/svg+xml">'
            f'<meta name="theme-color" content="#e9ede8">'
            f'<meta property="og:site_name" content="Ludo Lab · Ludo School"><meta property="og:locale" content="vi_VN">'
            f'<meta property="og:type" content="{otype}"><meta property="og:title" content="{e(title)}">'
            f'<meta property="og:description" content="{d}"><meta property="og:url" content="{u}">'
            f'<meta property="og:image" content="{img}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">'
            f'<meta property="og:image:alt" content="{e(title)}">'
            f'<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{e(title)}">'
            f'<meta name="twitter:description" content="{d}"><meta name="twitter:image" content="{img}">')


def ver(path):
    """Mã phiên bản theo nội dung file, gắn vào link CSS/JS để trình duyệt không dùng bản cũ trong bộ nhớ đệm."""
    import hashlib
    return hashlib.md5((ROOT / path).read_bytes()).hexdigest()[:8]


def stats_tag(prefix=""):
    """Mã GoatCounter đặt ở trường "goatcounter" trong data/books.json; để trống thì không gắn thống kê."""
    code = DATA.get("goatcounter", "")
    if not code: return ""
    return (f'<script src="{prefix}assets/stats.js?v={ver("assets/stats.js")}"></script>'
            f'<script data-goatcounter="https://{code}.goatcounter.com/count" async src="https://gc.zgo.at/count.js"></script>')


def page(title, body, prefix="", current="", desc="", cls="", path="", image="assets/og/site.jpg", otype="website"):
    nav = [("thu-vien.html", "Thư viện"), ("tac-gia.html", "Tác giả"), ("giay-phep.html", "Giấy phép"), ("gioi-thieu.html", "Giới thiệu")]
    links = "".join(
        f'<a href="{prefix}{h}"{" aria-current=\"page\"" if h == current else ""}>{t}</a>' for h, t in nav)
    return f"""<!DOCTYPE html>
<html lang="vi"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title><meta name="claude:search" content="Ludo Lab, thư viện mở của Ludo School: sách, bài viết, bài báo nghiên cứu, video essay và bài nói về thiết kế game, lập trình game, nghiên cứu game và sáng tạo liên ngành. Sách mở đọc EPUB ngay trên trình duyệt và tải về; tư liệu còn bản quyền dẫn về nguồn gốc."><meta name="description" content="{e(desc or DEFAULT_DESC)}">
{og(title, desc, path, image, otype)}
<link rel="stylesheet" href="{prefix}assets/style.css?v={ver("assets/style.css")}"><script>try{{var t=localStorage.getItem('ludo-lab:theme');if(t)document.documentElement.dataset.theme=t}}catch(e){{}}</script></head>
<body class="{cls}"><a class="skip" href="#main">Bỏ qua tới nội dung</a>
<div class="wrap"><header class="top"><a class="mark" href="{prefix}index.html" aria-label="Ludo Lab, thư viện mở của Ludo School"><img src="{prefix}assets/brand/logo.png" alt="LUDO SCHOOL" width="150" height="30"><span>LAB</span></a><nav class="nav" aria-label="Chính">{links}<button class="themebtn" id="themebtn" type="button" aria-pressed="false">Tối</button></nav></header>
<main id="main">{body}</main>
<footer class="foot"><span>Ludo Lab là dự án phi lợi nhuận của <a href="https://ludo.school">Ludo School</a>.</span><span>Giấy phép kiểm tra lần cuối ngày {DATA['checked']}.</span><a href="{prefix}giay-phep.html#go-bo">Báo sai giấy phép hoặc yêu cầu gỡ sách</a></footer></div>
<script>(function(){{var b=document.getElementById('themebtn'),h=document.documentElement,m=window.matchMedia('(prefers-color-scheme: dark)');
function dark(){{return h.dataset.theme?h.dataset.theme==='dark':m.matches}}
var moon='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M21 12.8A9 9 0 1 1 11.2 3a7 7 0 0 0 9.8 9.8z"/></svg>',sun='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/></svg>';
function sync(){{var d=dark();b.innerHTML=(d?sun:moon)+'<span>'+(d?'Sáng':'Tối')+'</span>';b.setAttribute('aria-pressed',d);b.title=d?'Chuyển sang giao diện sáng':'Chuyển sang giao diện tối'}}
b.addEventListener('click',function(){{h.dataset.theme=dark()?'light':'dark';try{{localStorage.setItem('ludo-lab:theme',h.dataset.theme)}}catch(e){{}}sync()}});
if(m.addEventListener)m.addEventListener('change',sync);sync()}})();</script>
<script src="{prefix}assets/motion.js?v={ver("assets/motion.js")}"></script><script src="{prefix}assets/ui.js?v={ver("assets/ui.js")}"></script>{stats_tag(prefix)}</body></html>"""


def mini_cover(b, prefix="", cls="fc"):
    """Bìa nhỏ: ảnh bìa nếu có, nếu không thì bìa chữ theo màu kệ."""
    light = " light" if b["shelf"] in LIGHT_SHELVES else ""
    if b.get("cover"):
        return f'<img class="{cls}" src="{prefix}{b["cover"]["path"]}" alt="Bìa {e(b["title"])}" loading="lazy">'
    k = "" if b["kind"] == "sach" else f'<i>{e(kind(b)[0])}</i>'
    return f'<span class="{cls} tc{light}" style="background:var(--s-{b["shelf"]})">{k}<b>{e(b["title"].split(":")[0])}</b></span>'


def spine(b, prefix=""):
    cur = " cur" if b["level"] == "D" else ""
    return (f'<a class="face{cur}" href="{prefix}{url(b)}" data-slug="{b["slug"]}" '
            f'title="{e(b["title"])} — {e(authors(b))}">{mini_cover(b, prefix)}</a>')


def by_slug(slug):
    return next(b for b in BOOKS if b["slug"] == slug)


def meta_line(b):
    bits = [authors(b)]
    if b.get("venue"): bits.append(b["venue"])
    elif b["year"]: bits.append(b["year"])
    if b.get("duration"): bits.append(b["duration"].replace("khoảng ", ""))
    return " · ".join(bits)


def thumb_src(b, prefix=""):
    t = b.get("thumb")
    if not t: return ""
    return t["url"] if t.get("url") else prefix + t["path"]


def tile_label(b):
    return b["game"]["form"] if b["kind"] == "game" else kind(b)[0]


def media_tile(b, prefix="", big=False):
    """Hình đại diện cho tư liệu không phải sách: màn hình cho video và bài nói, tờ giấy cho bài viết và bài báo."""
    if b["kind"] == "sach" and not big:
        return (f'<div class="tile"><div class="ti bk">{mini_cover(b, prefix)}</div>'
                f'<div class="tt"><span class="sk">{e(tile_label(b))}</span><b>{e(b["title"])}</b><span class="sm">{e(meta_line(b))}</span></div></div>')
    big = " big" if big else ""
    if thumb_src(b):
        play = '<span class="play" aria-hidden="true"></span>' if b["kind"] in ("video", "bai-noi") else ""
        if b.get("series"): play += f'<span class="np">{len(b["series"]["parts"])} phần</span>'
        stack = " stack" if b.get("series") else ""
        fit = " fitc" if b["kind"] == "game" else ""   # poster của game: hiện trọn, không cắt mất logo
        return (f'<div class="tile{big}{stack}"><div class="ti{fit}"><img src="{e(thumb_src(b, prefix))}" alt="" loading="lazy" referrerpolicy="no-referrer">{play}</div>'
                f'<div class="tt"><span class="sk">{e(b["series"]["label"] if b.get("series") else tile_label(b))}</span><b>{e(b["title"])}</b><span class="sm">{e(meta_line(b))}</span></div></div>')
    if b["kind"] in ("video", "bai-noi"):
        return (f'<div class="screen{big}" style="--c:var(--s-{b["shelf"]})"><span class="play" aria-hidden="true"></span>'
                f'<span class="sk">{e(kind(b)[0])}</span><b>{e(b["title"])}</b><span class="sm">{e(meta_line(b))}</span></div>')
    return (f'<div class="sheet{big}" style="--c:var(--s-{b["shelf"]})"><span class="sk">{e(tile_label(b))}</span>'
            f'<b>{e(b["title"])}</b><span class="sm">{e(meta_line(b))}</span></div>')



def gt_url(b):
    """Link bản dịch máy tiếng Việt (Kagi Translate, dịch bằng mô hình ngôn ngữ) cho trang web tiếng nước ngoài đọc miễn phí tại nguồn.
    Trang gốc vẫn tải từ máy chủ của tác giả; Ludo Lab không lưu bản sao. Không áp dụng cho video, file PDF, hay mục đã có bản tiếng Việt."""
    from urllib.parse import urlsplit, quote
    u = b.get("source_url", "")
    if b["level"] != "C" or hosted(b) or b["lang"] == "vi" or b.get("vi_translation"): return ""
    if b.get("kind") == "video" or re.search(r"youtube|youtu\.be|vimeo|gdcvault|urn\.kb\.se", u) or u.lower().split("?")[0].endswith(".pdf"): return ""
    p = urlsplit(u)
    if not p.netloc or p.query: return ""
    return f"https://translate.kagi.com/vi/{p.netloc}{quote(p.path or '/')}"

# Biểu tượng cho nút: tải xuống (đổi thành dấu tích sau khi bấm) và mở trang ngoài (mũi tên chéo nhích lên khi di chuột)
DL_ICO = ('<span class="aico" aria-hidden="true"><svg class="i1" viewBox="0 0 16 16"><path d="M8 2.5v8M4.5 7.5 8 11l3.5-3.5M3 13.5h10" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg>'
          '<svg class="i2" viewBox="0 0 16 16"><path d="M3.5 8.5l3 3 6-7" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round"/></svg></span>')
EXT_ICO = '<svg class="ext" viewBox="0 0 16 16" aria-hidden="true"><path d="M6 4h6v6M12 4l-7.5 7.5" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg>'
def deco(h):
    """Gắn biểu tượng vào các link hành động: link tải có download, link ra ngoài có rel=noopener."""
    h = re.sub(r'<a ([^>]*?)download>(.*?)</a>', lambda m: f'<a {m.group(1).replace("class=\"btn", "class=\"btn dl") if "class=" in m.group(1) else "class=\"dl\" " + m.group(1)}download>{DL_ICO}{m.group(2)}</a>', h)
    h = re.sub(r'(<a [^>]*rel="noopener"[^>]*>)(.*?)</a>', lambda m: f'{m.group(1)}{m.group(2)}{EXT_ICO}</a>', h)
    return h

def card(b, prefix=""):
    return f'<a class="card k-{b["kind"]}" href="{prefix}{url(b)}" data-slug="{b["slug"]}">{media_tile(b, prefix)}</a>'


def row(b, prefix=""):
    meta = authors_html(b, prefix) + (f", {e(b['year'])}" if b["year"] else "")
    vi = vi_any(b)   # cc_vi: phụ đề tiếng Việt trên video gốc; vi_sub: bản có phụ đề tiếng Việt ở nơi khác
    tags = [] if b["kind"] == "sach" else [f'<span class="tag kd">{e(tile_label(b))}</span>']
    if b.get("series"): tags.append(f'<span class="tag sr">{e(b["series"]["label"])} · {len(b["series"]["parts"])} phần</span>')
    if b["kind"] == "game": pass
    elif b["level"] in TAG_NAME:
        tags.append(f'<span class="tag lv lv-{b["level"]}">{TAG_NAME[b["level"]]}</span>')
    else:   # mức B: chỉ tên giấy phép
        tags.append(f'<span class="tag lv lv-{b["level"]}">{e(b["license"])}</span>')
    if b["kind"] == "game": tags += [f'<span class="tag">{e(CRITERIA[c][0])}</span>' for c in b["game"]["criteria"]]
    else: tags.append(f'<span class="tag">{"Tiếng Việt" if vi else "Tiếng Anh"}</span>')
    if b.get("vi_translation"):
        tags.append('<span class="tag">Bài dịch</span>')
    elif (b.get("cc_vi") or b.get("vi_sub")) and b["lang"] != "vi":
        tags.append('<span class="tag">Phụ đề Việt</span>')
    elif b["translatable"] and not vi:
        tags.append('<span class="tag">Dịch được</span>')
    if b.get("series"):
        acts = f'<a href="{prefix}{url(b)}">{kind(b)[2]} cả loạt</a>'
    elif hosted(b):
        f = b["files"][0]
        acts = f'<a href="{prefix}doc.html?b={b["slug"]}">Đọc ngay</a><a href="{prefix}{f["path"]}" download>Tải {f["type"].upper()}</a>'
    elif b["kind"] == "game":
        acts = f'<a href="{prefix}{url(b)}">Vì sao được chọn</a>'
    elif b["level"] == "D":
        acts = f'<a href="{prefix}{url(b)}">Đọc giới thiệu</a>'
    else:
        acts = f'<a href="{e(b["source_url"])}" rel="noopener">{kind(b)[2]} tại nguồn</a>'
        if gt_url(b): acts += f'<a href="{e(gt_url(b))}" rel="noopener" title="Bản dịch máy của Kagi Translate">Đọc bản dịch máy</a>'
    return (f'<div class="row" data-slug="{b["slug"]}" data-kind="{b["kind"]}" data-added="{b.get("added", "9999")}" data-year="{re.sub(r"[^0-9].*", "", str(b["year"])) or 0}" data-cur="{int(b["level"] == "D")}" data-hosted="{int(hosted(b))}" data-tr="{int(b["translatable"])}" data-lang="{"vi" if vi else b["lang"]}" '
            f'data-q="{e((b["title"] + " " + b.get("orig_title", "") + " " + authors(b) + " " + b["note"] + " " + " ".join(p["title"] + " " + p.get("orig_title", "") for p in parts_of(b))).lower())}">'
            f'<a class="thumb" href="{prefix}{url(b)}" tabindex="-1" aria-hidden="true">{mini_cover(b, prefix, "fc sm") if b["kind"] == "sach" else ('<img class="mt im" src="' + e(thumb_src(b, prefix)) + '" alt="" loading="lazy" referrerpolicy="no-referrer">' if thumb_src(b, prefix) else '<span class="mt k-' + b["kind"] + '" style="--c:var(--s-' + b["shelf"] + ')"></span>')}</a>'
            f'<div><h3><a href="{prefix}{url(b)}">{e(b["title"])}</a></h3><div class="meta">{meta}</div></div>'
            f'<div class="acts">{deco(acts)}</div><div class="tags">{"".join(tags)}</div></div>')


STEAM_POSTER = "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/{}/library_600x900.jpg"
SHELF_FIRST = {"game": ["portal", "outer-wilds", "papers-please", "celeste"]}   # những mục đứng mặt kệ; kệ khác tự lấy bìa sách đầu tiên


def shelf_face(b):
    """Một món đứng trên kệ ở trang chủ: bìa sách, poster dọc của game trên Steam, hoặc khung ngang của video."""
    if b["kind"] == "sach": return mini_cover(b, "", "fc")
    m = re.search(r"/apps/(\d+)/", thumb_src(b)) if b["kind"] == "game" else None
    if m: return f'<img class="fc" src="{STEAM_POSTER.format(m.group(1))}" alt="" loading="lazy" referrerpolicy="no-referrer">'
    return f'<img class="fw" src="{e(thumb_src(b))}" alt="" loading="lazy" referrerpolicy="no-referrer">'


def shelf_card(sid, s):
    items = [b for b in LISTED if b["shelf"] == sid]
    face = [by_slug(x) for x in SHELF_FIRST.get(sid, [])] or [b for b in items if b["kind"] == "sach"] or items
    faces = "".join(shelf_face(b) for b in face[:4])
    return (f'<a class="sc" href="thu-vien.html?ke={sid}" style="--c:var(--s-{sid})"><span class="sf" aria-hidden="true">{faces}</span><span class="plank"></span>'
            f'<span class="sn"><b>{e(s["name"])}</b><i>{len(items)} mục</i></span><span class="sb">{e(s["blurb"])}</span></a>')


def newest(items, n, per_kind=3):
    """n mục thêm gần đây nhất (trường "added"; mục chưa ghi ngày coi như mới nhất), không để một loại chiếm quá per_kind chỗ."""
    order = sorted(enumerate(items), key=lambda t: (t[1].get("added", "9999"), t[0]), reverse=True)
    out, cnt = [], {}
    for _, b in order:
        if cnt.get(b["kind"], 0) < per_kind and len(out) < n:
            out.append(b); cnt[b["kind"]] = cnt.get(b["kind"], 0) + 1
    return out


def rotate(items, n):
    """Mỗi tuần (tính lúc build) đổi một nhóm n mục, để những mục nằm sâu cũng có lúc ra trang chủ."""
    import datetime
    if len(items) <= n: return items
    k = datetime.date.today().isocalendar()[1] * n % len(items)
    return (items + items)[k:k + n]


def interleave(items):
    """Trộn xen kẽ các loại, để một dải không toàn sách hay toàn video."""
    g = {}
    for b in items: g.setdefault(b["kind"], []).append(b)
    out = []
    while any(g.values()):
        for k in g:
            if g[k]: out.append(g[k].pop(0))
    return out


def band(title, items, href, more, extra=""):
    return (f'<section class="band"><div class="bh"><h2>{title}</h2>{extra}<a class="all" href="{href}">{more}</a></div>'
            f'<div class="strip">{"".join(card(b) for b in items)}</div></section>') if items else ""


SEARCH_BOX = ('<label for="q" class="skip">Tìm tư liệu</label><input id="q" name="q" type="search" placeholder="Tìm theo tên, tác giả, chủ đề" autocomplete="off">')


def scripts(*names):
    return "".join(f'<script src="assets/{n}?v={ver("assets/" + n)}"></script>' for n in names)


def build_search_index():
    """Dữ liệu cho gợi ý khi gõ ở trang chủ và dải "Đang đọc dở"; trình duyệt chỉ tải khi cần."""
    out = [{"s": b["slug"], "t": b["title"], "o": b.get("orig_title", ""), "a": authors(b), "k": tile_label(b), "u": url(b)[:-5],
            "i": b["cover"]["path"] if b["kind"] == "sach" and b.get("cover") else thumb_src(b), "b": int(b["kind"] == "sach"),
            "q": (b["note"] + " " + " ".join(p["title"] for p in parts_of(b))).lower()} for b in LISTED]
    (OUT / "search.json").write_text(json.dumps(out, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")


def build_index():
    """Trang chủ là lối vào: tìm, chọn kệ, vài mục mới. Danh sách đầy đủ nằm ở build_catalog() (thu-vien.html)."""
    build_search_index()
    n_kind = {k: sum(b["kind"] == k for b in LISTED) for k in KINDS}
    kinds = "".join(f'<a href="thu-vien.html?loai={k}">{e(v[0])}</a>' for k, v in KINDS.items() if n_kind[k])
    colls = "".join(coll_card(c) for c in COLLS)
    new = newest(LISTED, 8)
    vi = [b for b in LISTED if vi_any(b)]
    games = [b for b in LISTED if b["kind"] == "game" and b.get("thumb")]
    body = f"""
<section class="hero home"><div><h1>Thư viện mở cho người chơi, làm và nghĩ về game.</h1>
<p>Sách, bài viết, video và bài nói về thiết kế game, nghề thủ công và tư duy liên ngành, cùng những game đáng chơi để học.</p>
<form class="search" role="search" action="thu-vien" method="get">{SEARCH_BOX}</form>
<nav class="bykind" aria-label="Duyệt theo loại"><span>Duyệt theo loại</span>{kinds}</nav></div>
<figure class="hpic"><a class="gs lensbox" id="lensbox" href="assets/brand/hero-bruegel-full.webp" data-lens="assets/brand/hero-bruegel-lens.webp" aria-label="Xem cả bức tranh"><img src="assets/brand/hero-bruegel.webp?v={ver("assets/brand/hero-bruegel.webp")}" alt="Trích tranh Trò chơi của trẻ em: trẻ con lăn vòng, cưỡi thùng gỗ, nhảy cừu trên quảng trường" width="880" height="880" loading="lazy"></a><figcaption><a href="https://commons.wikimedia.org/wiki/File:Pieter_Bruegel_the_Elder_-_Children%E2%80%99s_Games_-_Google_Art_Project.jpg" rel="noopener">Trò chơi của trẻ em</a>, Pieter Bruegel Cha, 1560 (trích)</figcaption></figure>
</section>
<section class="band" id="resume" hidden><div class="bh"><h2>Đang đọc dở</h2></div><div class="rlist"></div></section>
{f'<section class="band"><div class="bh"><h2>Tuyển tập</h2><a class="all" href="tuyen-tap.html">Xem tất cả</a></div>{colls}</section>' if colls else ""}
<section class="band"><div class="bh"><h2>Kệ</h2><a class="all" href="thu-vien.html">Xem toàn bộ thư viện</a></div>
<div class="shelves">{"".join(shelf_card(sid, s) for sid, s in SHELVES.items())}</div></section>
{band("Mới thêm", new, "thu-vien.html?xep=moi", "Xem theo ngày thêm")}
{band("Có tiếng Việt", rotate(interleave([b for b in vi if b not in new]), 8), "thu-vien.html?vi=1", f"Xem cả {len(vi)} mục")}
{band("Game tuyển chọn", rotate(games, 8), "thu-vien.html?loai=game", f"Xem cả {n_kind['game']} game", '<a href="gioi-thieu.html#game-tuyen-chon">Tiêu chí chọn</a>')}
<a id="lib" href="thu-vien.html" hidden></a>
{scripts("motion.js", "app.js")}"""
    (OUT / "index.html").write_text(page("Ludo Lab · Thư viện mở của Ludo School", body, current="index.html"), encoding="utf-8")


def build_catalog():
    sections = ""
    for sid, s in SHELVES.items():
        items = [b for b in LISTED if b["shelf"] == sid]
        sections += (f'<section class="section" style="--c:var(--s-{sid})" data-shelf="{sid}"><h2 id="{sid}">{e(s["name"])}</h2><p>{e(s["blurb"])}</p>'
                     f'<div class="rows">{"".join(row(b) for b in items)}</div><button type="button" class="more-s" hidden></button></section>')
    cnt = {k: sum(b["kind"] == k for b in LISTED) for k in KINDS}
    kinds = "".join(f'<button class="chip" data-k="{k}" aria-pressed="false">{e(v[0])}</button>' for k, v in KINDS.items() if cnt[k])
    shelves = "".join(f'<button type="button" data-s="{sid}" aria-pressed="false" style="--c:var(--s-{sid})"><span>{e(s["name"])}</span><i>{sum(b["shelf"] == sid for b in LISTED)}</i></button>' for sid, s in SHELVES.items())
    checks = "".join(f'<button class="chip" data-f="{f}" aria-pressed="false">{t}</button>' for f, t in
                     (("vi", "Có tiếng Việt"), ("hosted", "Đọc ngay trên trang"), ("tr", "Dịch được sang tiếng Việt"), ("cur", "Chỉ giới thiệu, không có bản đọc")))
    body = f"""
<header class="cathead"><h1>Thư viện</h1><form class="search" role="search" action="thu-vien" method="get">{SEARCH_BOX}</form></header>
<div class="cat"><aside class="side"><details class="fbox" id="fbox" open><summary>Kệ và bộ lọc<span id="fnum"></span></summary>
<div class="sgroup" role="group" aria-label="Kệ"><h2>Kệ</h2><button type="button" data-s="" aria-pressed="true"><span>Tất cả các kệ</span><i>{len(LISTED)}</i></button>{shelves}</div>
<div class="filters" role="group" aria-label="Điều kiện"><h2>Điều kiện</h2>{checks}</div></details></aside>
<div class="list"><div class="filters kinds" role="group" aria-label="Loại tư liệu"><button class="chip" data-k="" aria-pressed="true">Tất cả</button>{kinds}</div>
<div class="lbar"><span class="count" id="count" aria-live="polite"></span><button type="button" class="ereset" id="clear" hidden>Bỏ lọc</button><label class="sort">Xếp theo <select id="sort"><option value="">Kệ</option><option value="moi">Mới thêm</option><option value="ten">Tên A–Z</option><option value="nam">Năm, mới trước</option></select></label></div>
<div id="flat" class="rows" hidden></div>
{sections}
<button type="button" class="more-s" id="more" hidden></button>
<div class="empty" id="empty" hidden></div></div></div>
{scripts("motion.js", "app.js")}"""
    (OUT / "thu-vien.html").write_text(page("Thư viện · Ludo Lab", body, current="thu-vien.html", path="thu-vien.html", desc="Danh mục đầy đủ của Ludo Lab: tìm và lọc sách, bài viết, video, bài nói và game theo kệ, loại, ngôn ngữ."), encoding="utf-8")


def coll_card(c, prefix=""):
    items = [by_slug(x["slug"]) for x in c["items"]]
    li = "".join(f'<li><span class="ki">{e(kind(b)[0])}</span> {e(b["title"])}</li>' for b in items)
    return (f'<a class="coll" href="{prefix}tuyen-tap/{c["id"]}.html"><div><span class="sk">Tuyển tập của {e(c["curator"])}</span>'
            f'<h3>{e(c["title"])}</h3><p>{e(c["intro"][0])}</p><span class="go">Mở tuyển tập, {len(items)} mục</span></div><ol>{li}</ol></a>')


def build_collections():
    (OUT / "tuyen-tap").mkdir(exist_ok=True)
    for c in COLLS:
        items = ""
        for i, x in enumerate(c["items"], 1):
            b = by_slug(x["slug"])
            tile = mini_cover(b, "../", "fc") if b["kind"] == "sach" else media_tile(b, "../")
            act = f'<a class="btn" href="{e(b["source_url"])}" rel="noopener">{kind(b)[2]} tại {e(b["source_name"])}</a>' if not hosted(b) else f'<a class="btn" href="../doc.html?b={b["slug"]}">Đọc ngay</a>'
            items += (f'<li class="ci"><a class="cit" href="../{url(b)}">{tile}</a><div><span class="num">{i:02d}</span>'
                      f'<h3><a href="../{url(b)}">{e(b["title"])}</a></h3><p class="by">{e(meta_line(b))}</p>'
                      f'<p class="why">{e(x["why"])}</p><p class="note">{e(b["note"])}</p><div class="cta">{act}</div></div></li>')
        src = f'<p class="small">Nguồn: <a href="{e(c["source"]["url"])}" rel="noopener">{e(c["source"]["label"])}</a>.</p>' if c.get("source") else ""
        body = (f'<p class="crumb"><a href="../tuyen-tap.html">Tuyển tập</a></p><article class="collpage"><header><span class="sk">Tuyển tập của {e(c["curator"])}</span>'
                f'<h1>{e(c["title"])}</h1>{"".join(f"<p>{e(x)}</p>" for x in c["intro"])}{src}</header><ol class="clist">{items}</ol></article>')
        (OUT / "tuyen-tap" / f'{c["id"]}.html').write_text(page(f'{c["title"]} · Ludo Lab', body, prefix="../", desc=c["intro"][0], path=f'tuyen-tap/{c["id"]}.html', otype="article"), encoding="utf-8")
    body = ('<div class="prose wide"><h1>Tuyển tập</h1><p>Những danh sách đọc và nghe do người trong cộng đồng Ludo School soạn, mỗi mục kèm lời giải thích vì sao nên đọc. Bạn muốn góp một tuyển tập? Gửi email tới <a href="mailto:contact@ludo.school">contact@ludo.school</a>.</p></div>'
            + "".join(coll_card(c) for c in COLLS))
    (OUT / "tuyen-tap.html").write_text(page("Tuyển tập · Ludo Lab", body, current="tuyen-tap.html", path="tuyen-tap.html", desc="Những danh sách đọc và nghe cho người làm game, do cộng đồng Ludo School soạn."), encoding="utf-8")


def yes(t):
    return f'<span class="yes">Được.</span> {t}'


def no(t):
    return f'<span class="no">Không.</span> {t}'


def gshots(g):
    """Vài ảnh của game: ảnh chính thức nhúng từ nguồn, hoặc ảnh giấy phép mở kèm tên tác giả. Bấm để xem lớn."""
    if not g.get("shots"): return ""
    figs = ""
    for x in g["shots"]:
        cap = f'<figcaption><a href="{e(x["credit_url"])}" rel="noopener">{e(x["credit"])}</a></figcaption>' if x.get("credit") else ""
        figs += f'<figure><a class="gs" href="{e(x.get("full") or x["url"])}" data-img="{e(x["url"] if x.get("credit") else (x.get("full") or x["url"]))}" rel="noopener"><img src="{e(x["url"])}" alt="" loading="lazy" referrerpolicy="no-referrer"></a>{cap}</figure>'
    note = f'<p class="small">{e(g["shots_note"])} <a href="{e(g["shots_src"])}" rel="noopener">Nguồn</a>.</p>' if g.get("shots_note") else '<p class="small">Ảnh giấy phép mở từ Wikimedia Commons, ghi tác giả và giấy phép dưới từng ảnh.</p>' if all(x.get("credit") for x in g["shots"]) else ""
    return f'<section class="gshots"><h2>Hình ảnh</h2><div class="gsgrid">{figs}</div>{note}</section>'


def rights_d(b):
    r = [("Đọc trên Ludo Lab", no("Sách còn bản quyền. Ludo Lab chỉ giới thiệu.")),
         ("Tải về, lưu bản sao", no("Hãy mua sách hoặc mượn ở thư viện.")),
         ("Chia sẻ", yes("Chia sẻ trang giới thiệu này; không chia sẻ file sách.")),
         ("Dịch, chuyển thể", no("Cần xin phép nhà xuất bản.")),
         ("Bản quyền", "Còn bản quyền")]
    if b["exceptions"]:
        r.append(("Xuất bản", e(b["exceptions"])))
    r.append(("Tìm sách", f'<a href="{e(b["source_url"])}" rel="noopener">{e(b["source_name"])}</a>'))
    return "".join(f"<tr><th scope=\"row\">{k}</th><td>{v}</td></tr>" for k, v in r)


def rights(b):
    if b["kind"] == "game":
        g = b["game"]
        r = [("Loại hình", e(g["form"])), ("Ra đời", e(b["year"])), ("Chơi trên", e(g["platforms"])), ("Bản quyền", e(b["license"])),
             ("Tìm game", f'<a href="{e(b["source_url"])}" rel="noopener">{e(b["source_name"])}</a>')]
        return "".join(f"<tr><th scope=\"row\">{k}</th><td>{v}</td></tr>" for k, v in r)
    if b["level"] == "D":
        return rights_d(b)
    lv, lic = b["level"], b["license"]
    nc, sa = "NC" in lic, "SA" in lic
    r = []
    r.append((f"{kind(b)[2]} trên Ludo Lab", yes("Có bản đọc ngay trên trang.") if hosted(b) else no(f"{kind(b)[2]} miễn phí tại trang nguồn.")))
    r.append(("Tải về, lưu bản sao", no("Chỉ có tại trang nguồn.") if lv == "C" else yes("Miễn phí, để đọc cá nhân.") if lv == "E" else yes("Miễn phí.")))
    if lv == "A":
        share = yes("Không giới hạn.")
    elif lv == "C":
        share = no("Hãy chia sẻ đường dẫn tới trang nguồn.")
    elif lv == "E":
        share = no("Hãy chia sẻ đường dẫn tới trang này hoặc trang nguồn.")
    else:
        share = yes("Ghi tên tác giả và giấy phép" + (", không dùng để kiếm tiền." if nc else "."))
    r.append(("Chia sẻ lại nguyên bản", share))
    if lv == "A":
        tr = yes("Bản dịch thuộc về người dịch.")
    elif lv == "B1" and b["translatable"]:
        tr = yes("Ghi công tác giả" + (", giữ nguyên giấy phép cho bản dịch" if sa else "") + (", không bán" if nc else "") + ".")
    elif lv == "B1":
        tr = no("Quyền dịch được giữ riêng, cần xin phép.")
    elif lv == "E":
        tr = no("Bản dịch trên Ludo Lab có sự đồng ý của tác giả; dịch hay chuyển thể khác cần xin phép tác giả.")
    else:
        tr = no("Cần xin phép bên giữ quyền.")
    r.append(("Dịch, chuyển thể", tr))
    if lv == "A":
        com = yes("Không giới hạn.")
    elif lv in ("C", "E") or nc:
        com = no("Chỉ dùng phi thương mại.") if lv not in ("C", "E") else no("Mọi quyền thuộc bên giữ bản quyền.")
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
    if b.get("series"):
        p1 = parts_of(b)[0]
        cta += f'<a class="btn primary" href="../{url(p1)}">{"Bắt đầu từ phần 1" if b["kind"] in ("video", "bai-noi") else "Đọc từ phần 1"}</a>'
        cta += f'<a class="btn" href="{e(b["source_url"])}" rel="noopener">{kind(b)[2]} tại {e(b["source_name"])}</a>'
    elif hosted(b):
        f = b["files"][0]
        cta += f'<a class="btn primary" href="../doc.html?b={b["slug"]}">Đọc ngay</a>'
        for f in b["files"]:
            cta += f'<a class="btn" href="../{f["path"]}" download>Tải {f["type"].upper()}</a>'
        cta += f'<a class="btn" href="{e(b["source_url"])}" rel="noopener">Xem tại nguồn</a>'
    elif b["kind"] == "game":
        cta += f'<a class="btn primary" href="{e(b["source_url"])}" rel="noopener">{e(b["game"]["cta"])}</a>'
    elif b["level"] == "D":
        cta += f'<a class="btn primary" href="{e(b["source_url"])}" rel="noopener">{"Tìm ở thư viện gần bạn" if "WorldCat" in b["source_name"] else "Mua tại " + e(b["source_name"])}</a>'
    else:
        cta += f'<a class="btn primary" href="{e(b["source_url"])}" rel="noopener">{kind(b)[2]} tại {e(b["source_name"])}</a>'
        if b.get("vi_sub"): cta += f'<a class="btn" href="{e(b["vi_sub"]["url"])}" rel="noopener">Xem bản phụ đề tiếng Việt</a>'
        if b.get("doc_kem"): cta += '<a class="btn" href="#doc-kem">Đọc kèm bằng tiếng Việt</a>'
        if gt_url(b): cta += f'<a class="btn" href="{e(gt_url(b))}" rel="noopener">Đọc bản dịch máy (Kagi Translate)</a>'
    if b.get("cover"):
        c = b["cover"]
        cover_html = (f'<figure class="cimg"><img src="../{c["path"]}" alt="Bìa {e(b["title"])}">'
                      + (f'<figcaption>{e(c["source_name"])}, {e(c.get("license", ""))}</figcaption></figure>' if c["source_name"].startswith("Bìa do Ludo School") else f'<figcaption>Bìa do Ludo Lab dựng từ tranh <i>{e(c["art"])}</i>, {e(c.get("license", ""))}, qua <a href="{e(c["source_url"])}" rel="noopener">{e(c["source_name"])}</a></figcaption></figure>' if c.get("art") else f'<figcaption>Ảnh bìa: <a href="{e(c["source_url"])}" rel="noopener">{e(c["source_name"])}</a></figcaption></figure>'))
    else:
        t = b.get("thumb") or {}
        cap = (f'{e(t["credit"])} (<a href="{e(t["source_url"])}" rel="noopener">nguồn</a>)' if t.get("credit")
               else f'Ảnh: tranh <i>{e(t["art"])}</i>, {e(t.get("license", ""))}, qua <a href="{e(t["source_url"])}" rel="noopener">{e(t["source_name"])}</a>' if t.get("art")
               else f'Ảnh: {e(t["game"])}, ảnh chụp màn hình chính thức của nhà phát hành, nhúng từ <a href="{e(t["source_url"])}" rel="noopener">Steam</a>' if t.get("game")
               else f'Ảnh: <a href="{e(t["source_url"])}" rel="noopener">{e(t["source_name"])}</a>' if t else "")
        cover_html = (f'<figure class="tfig">{media_tile(b, "../", True)}<figcaption>{cap}</figcaption></figure>' if t else media_tile(b, "../", True)) if b["kind"] != "sach" else (f'<div class="cover{light}" style="--c:var(--s-{b["shelf"]})" aria-hidden="true"><div class="ct">{e(b["title"])}</div>'
                      f'<div><div class="ca">{e(authors(b))}</div><div class="cl">Ludo Lab</div></div></div>')
    links = ""
    if b.get("links"):
        links = '<section class="more"><h2>Tìm hiểu thêm và tìm mua</h2><ul>' + "".join(
            f'<li><a href="{e(x["url"])}" rel="noopener">{e(x["label"])}</a></li>' for x in b["links"]) + "</ul></section>"
    readers = ""
    r = b.get("readers")
    if r:
        rat = "".join(f'<li><a href="{e(x["url"])}" rel="noopener">{e(x["site"])}</a>' + (f': {e(x["value"])}' if x.get("value") else "") + (f' ({e(x["count"])})' if x.get("count") else "") + "</li>" for x in r.get("ratings", []))
        quotes = "".join(f'<figure class="rq"><blockquote><p>“{e(q["text"])}”</p></blockquote><figcaption>{e(q["who"])}, <a href="{e(q["url"])}" rel="noopener">{e(q["site"])}</a> (Ludo Lab dịch)</figcaption></figure>' for q in r.get("quotes", []))
        readers = ('<section class="readers"><h2>Độc giả nói gì?</h2>' + quotes + "".join(f"<p>{e(x)}</p>" for x in r.get("summary", []))
                   + (f'<ul class="rat">{rat}</ul>' if rat else "")
                   + f'<p class="small">Tổng hợp và diễn đạt lại từ nhận xét của độc giả trên các trang trên, cập nhật {e(r.get("checked", ""))}. Điểm số có thể đã thay đổi; bấm vào từng trang để đọc nhận xét gốc.</p></section>')
    vi = f'<p class="small">Bản tiếng Việt: {e(b["vi_translation"])}.</p>' if b.get("vi_translation") else ""
    if b.get("vi_sub"):
        vs = b["vi_sub"]
        vi += f'<p class="small">Bản có phụ đề tiếng Việt{(" do " + e(vs["by"]) + " dịch") if vs.get("by") else ""}, đăng trên <a href="{e(vs["url"])}" rel="noopener">vutrihung.com</a>.</p>'
    # Loạt: mục lục các phần. Một phần: dòng "Phần i/N" và nút phần trước, phần sau.
    series = snav = ""
    if b.get("series"):
        ps = parts_of(b)
        li = ""
        for i, x in enumerate(ps, 1):
            im = thumb_src(x, "../")
            th = f'<img src="{e(im)}" alt="" loading="lazy">' if im else f'<span class="mt k-{x["kind"]}" style="--c:var(--s-{x["shelf"]})"></span>'
            meta = " · ".join(y for y in [x.get("duration", "").replace("khoảng ", ""), x["year"] if x["year"] != b["year"] else ""] if y)
            li += (f'<li><a class="sth" href="../{url(x)}" tabindex="-1" aria-hidden="true">{th}</a><div><span class="snum">Phần {i}</span>'
                   f'<h3><a href="../{url(x)}">{e(x["title"])}</a></h3>{f"<p class=\"sm\">{e(meta)}</p>" if meta else ""}<p>{e(x["note"])}</p></div></li>')
        series = f'<section class="series" id="cac-phan"><h2>{e(b["series"]["label"])} gồm {len(ps)} phần</h2><ol class="slist">{li}</ol></section>'
    elif b["slug"] in PARENT:
        par, i = PARENT[b["slug"]]; ps = parts_of(par); n = len(ps)
        prv = f'<a class="sprev" href="../{url(ps[i - 2])}"><span>Phần trước</span>{e(ps[i - 2]["title"])}</a>' if i > 1 else '<span></span>'
        nxt = f'<a class="snext" href="../{url(ps[i])}"><span>Phần tiếp theo</span>{e(ps[i]["title"])}</a>' if i < n else '<span></span>'
        vi = f'<p class="spart">Phần {i}/{n} của <a href="../{url(par)}#cac-phan">{e(par["title"])}</a></p>' + vi
        snav = f'<nav class="snav" aria-label="Các phần trong loạt">{prv}{nxt}</nav>'
    review = ""
    if b.get("review"):
        review = f'<section class="review"><h2>{"Vì sao được chọn" if b["kind"] == "game" else "Giới thiệu"}</h2>' + "".join(f"<p>{e(x)}</p>" for x in b["review"]) + "</section>"
    if b["kind"] == "game":
        g = b["game"]
        review = ('<ul class="crit">' + "".join(f'<li><b>{e(CRITERIA[c][0])}</b><span>{e(CRITERIA[c][1])}</span></li>' for c in g["criteria"]) + "</ul>" + review
                  + gshots(g)
                  + '<section class="about"><h2>Chơi để học gì</h2><ul class="whyfor">' + "".join(f"<li>{e(x)}</li>" for x in g["learn"]) + "</ul></section>"
                  + ('<section class="grel"><h2>Đọc và xem cùng</h2>' + "".join(row(by_slug(x), "../") for x in g["related"]) + "</section>" if g.get("related") else ""))
    about = ""
    if b.get("about"):
        ab = b["about"]
        verb = "xem" if b["kind"] in ("video", "bai-noi") and b.get("summary") or b["kind"] == "video" else "đọc"
        if ab.get("tom_tat"):
            about += '<section class="about"><h2>Nội dung chính</h2>' + "".join(f"<p>{e(x)}</p>" for x in ab["tom_tat"]) + "</section>"
        if ab.get("vi_sao"):
            about += (f'<section class="about"><h2>Vì sao đáng {verb}</h2><ul class="whyfor">' +
                      "".join(f'<li><b>{e(x["doi_tuong"])}:</b> {e(x["ly_do"])}</li>' for x in ab["vi_sao"]) + "</ul></section>")
    if b.get("doc_kem"):
        dk = b["doc_kem"]
        about += ('<section class="about dockem" id="doc-kem"><h2>Đọc kèm bằng tiếng Việt</h2>'
                  '<p class="small">Đây không phải bản dịch. Ludo Lab tóm lược từng phần của bài gốc bằng lời của mình để bạn đọc song song với bản tiếng Anh; '
                  'mọi câu chữ và lập luận đầy đủ thuộc về tác giả, ở bài gốc.</p><ol class="dkmuc">' +
                  "".join(f'<li><h3>{e(m["ten"])}<span class="goc">{e(m["goc"])}</span></h3><p>{e(m["y"])}</p></li>' for m in dk["muc"]) + "</ol>")
        if dk.get("thuat_ngu"):
            about += ('<h3>Thuật ngữ</h3><table class="dktn"><thead><tr><th>Tiếng Anh</th><th>Tiếng Việt</th></tr></thead><tbody>' +
                      "".join(f'<tr><td lang="en">{e(t["en"])}</td><td>{e(t["vi"])}</td></tr>' for t in dk["thuat_ngu"]) + "</tbody></table>")
        if dk.get("cau_hoi"):
            about += '<h3>Câu hỏi để suy ngẫm</h3><ul class="whyfor">' + "".join(f"<li>{e(q)}</li>" for q in dk["cau_hoi"]) + "</ul>"
        about += "</section>"
    inc = [c for c in COLLS if any(x["slug"] == b["slug"] for x in c["items"])]
    incl = "".join(f'<p class="incoll">Có trong tuyển tập <a href="../tuyen-tap/{c["id"]}.html">{e(c["title"])}</a> của {e(c["curator"])}: {e(next(x["why"] for x in c["items"] if x["slug"] == b["slug"]))}</p>' for c in inc)
    year = f", {b['year']}" if b["year"] else ""
    # trích dẫn kiểu APA rút gọn, để người đọc chép vào bài nghiên cứu
    orig = b.get("orig_title") or b["title"]
    cite = f'{", ".join(b["authors"])}. ({b["year"] or "không rõ năm"}). {orig}. {b.get("source_name") or ""}. {b.get("source_url") or ""}'.replace(". .", ".").strip()
    if b.get("vi_translation"):
        cite += f' Bản tiếng Việt: {b["title"]}, {b["vi_translation"]}. https://lab.ludo.school/{url(b)[:-5]}'
    cite_btn = (f'<button type="button" class="cite" data-cite="{e(cite)}"><span class="cico" aria-hidden="true">'
                '<svg class="i1" viewBox="0 0 16 16"><rect x="5.5" y="5.5" width="8" height="8" rx="1.5" fill="none" stroke="currentColor" stroke-width="1.5"/><path d="M3.5 10.5h-1v-8h8v1" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round"/></svg>'
                '<svg class="i2" viewBox="0 0 16 16"><path d="M3.5 8.5l3 3 6-7" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round"/></svg>'
                '</span><span class="ctxt">Sao chép trích dẫn</span><span class="tip" role="status"></span></button>')
    crumb_par = f' · <a href="../{url(PARENT[b["slug"]][0])}">{e(PARENT[b["slug"]][0]["title"])}</a>' if b["slug"] in PARENT else ""
    body = f"""<p class="crumb"><a href="../thu-vien.html?ke={b['shelf']}">{e(s['name'])}</a>{crumb_par}{"" if b["kind"] == "sach" else " · " + e(kind(b)[0]) + (f" · {e(b['venue'])}" if b.get("venue") else "") + (f" · {e(b['duration'])}" if b.get("duration") else "")}</p>
{yt_embed(b)}<article class="book{' hasyt' if yt_embed(b) else ''}">{'' if yt_embed(b) else cover_html}
<div><h1>{e(b['title'])}</h1>{f'<p class="orig">Tên gốc: <i>{e(b["orig_title"])}</i></p>' if b.get("orig_title") else ""}<p class="by">{authors_html(b, "../")}{e(year)}</p>{vi}
<p class="why">{e(b['note'])}</p>{incl}<div class="cta">{deco(cta)}{cite_btn}</div>{series}{about}{review}{vsum(b)}{snav}
<h2 class="skip">{"Thông tin về game" if b["kind"] == "game" else f"Bạn được làm gì với {noun(b)} này"}</h2>
<table class="rights"><caption class="skip">{"Thông tin" if b["kind"] == "game" else "Quyền sử dụng"}</caption>{rights(b)}</table>{links}
<p class="small">{"Ludo Lab chỉ giới thiệu, không lưu và không phân phối bản sao của game. Tên game và hình ảnh thuộc về nhà phát hành." if b["kind"] == "game" else "Sách còn bản quyền, có mặt trên Ludo Lab dưới dạng bài giới thiệu." if b['level'] == "D" else f"Mức {b['level']}: {LEVEL_NAME[b['level']]}. Tóm tắt này giúp bạn đọc nhanh, không thay cho văn bản giấy phép."} <a href="../giay-phep.html">Cách Ludo Lab kiểm tra giấy phép</a>.</p>{readers}{discuss(b)}</div></article>"""
    (OUT / url(b)).write_text(page(f"{b['title']} · Ludo Lab", body, prefix="../", desc=b["note"], path=url(b), image=(f"assets/og/{b['slug']}.jpg" if (ROOT / "assets/og" / f"{b['slug']}.jpg").exists() else "assets/og/site.jpg"), otype="book" if b["kind"] == "sach" else ("video.other" if b["kind"] in ("video", "bai-noi") else "article")), encoding="utf-8")


def build_reader():
    data = {b["slug"]: {"title": b["title"], "files": b["files"], "page": url(b)[:-5], "sz": (ROOT / b["files"][0]["path"]).stat().st_size} for b in BOOKS if hosted(b)}
    html_ = f"""<!DOCTYPE html>
<html lang="vi"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>Đọc sách · Ludo Lab</title><meta name="robots" content="noindex"><link rel="stylesheet" href="assets/style.css?v={ver("assets/style.css")}"><script>try{{var t=localStorage.getItem('ludo-lab:theme');if(t)document.documentElement.dataset.theme=t}}catch(e){{}}</script></head>
<body class="reader">
<div class="rbar" id="rbar"><a href="thu-vien.html" id="back">Thư viện</a><span class="rt" id="rt">Đang mở sách…</span>
<select id="toc" aria-label="Mục lục" hidden></select>
<button id="findbtn" type="button" hidden>Tìm</button><button id="notesbtn" type="button" hidden>Ghi chú</button><button id="combtn" type="button" hidden>Cộng đồng</button>
<button id="aabtn" type="button" aria-haspopup="dialog" aria-expanded="false" aria-label="Chỉnh chữ và nền" hidden>Aa</button>
<a id="dl" download>Tải về</a></div>
<div id="viewer" tabindex="0"></div>
<div class="rprog" id="rprog" hidden><i></i></div>
<div class="rnav" id="rnav" hidden><button id="prev">Trang trước</button><span id="pos"></span><button id="next">Trang sau</button></div>
<script>window.LUDO_BOOKS={json.dumps(data, ensure_ascii=False)};window.LUDO_GISCUS={json.dumps(GISCUS if GISCUS["category_id"] else None)};</script>
<script src="assets/vendor/jszip.min.js"></script><script src="assets/vendor/epub.min.js"></script><script src="assets/motion.js?v={ver("assets/motion.js")}"></script><script src="assets/reader.js?v={ver("assets/reader.js")}"></script>
{stats_tag()}</body></html>"""
    (OUT / "doc.html").write_text(html_, encoding="utf-8")


def build_static_pages():
    rows = "".join(f"<tr><td>{lv}</td><td>{LEVEL_NAME[lv]}</td></tr>" for lv in LEVEL_NAME)
    lic = f"""<div class="prose"><h1>Giấy phép và cách chúng tôi kiểm tra</h1>
<p>Ludo Lab chỉ lưu bản sao những tác phẩm mà giấy phép cho phép chia sẻ lại. Sách, bài viết, video hay bài nói chỉ được xem miễn phí tại trang của tác giả, nhà xuất bản hoặc nơi tổ chức thì chúng tôi dẫn link, không lưu bản sao, không tải lại video.</p>
<h2>Sáu mức</h2>
<table><thead><tr><th>Mức</th><th>Ý nghĩa</th></tr></thead><tbody>{rows}</tbody></table>
<p><strong>A, phạm vi công cộng:</strong> tác phẩm đã hết thời hạn bảo hộ. Ở Việt Nam, quyền tài sản với sách được bảo hộ suốt đời tác giả và 50 năm tiếp theo năm tác giả mất (Điều 27 Luật Sở hữu trí tuệ). Bản dịch của một tác phẩm đã hết bảo hộ vẫn có thể còn bản quyền riêng.</p>
<p><strong>B1, giấy phép Creative Commons không có điều khoản ND:</strong> được chia sẻ và dịch, kèm điều kiện ghi công; NC là không dùng để kiếm tiền; SA là bản phái sinh giữ nguyên giấy phép. Một số sách loại trừ riêng quyền dịch, trang sách sẽ ghi rõ.</p>
<p><strong>B2, giấy phép Creative Commons có điều khoản ND:</strong> được chia sẻ nguyên bản, không được dịch hay chỉnh sửa nếu chưa xin phép.</p>
<p><strong>C, miễn phí tại nguồn:</strong> tác giả hoặc nơi tổ chức cho đọc, xem miễn phí nhưng vẫn giữ bản quyền. Phần lớn bài viết, video và bài nói thuộc mức này.</p>
<p><strong>D, Giới thiệu:</strong> sách hay nhưng còn bản quyền và không có bản đọc miễn phí. Ludo Lab không lưu và không dịch những cuốn này, mà viết bài giới thiệu và chỉ chỗ tìm sách: hiệu sách, nhà xuất bản, hoặc thư viện gần bạn.</p>
<p><strong>E, tác giả cho phép đăng:</strong> tác phẩm vẫn thuộc bản quyền của tác giả, nhưng tác giả đã đồng ý cho Ludo Lab đăng bản gốc hoặc bản dịch để mọi người đọc miễn phí. Bạn được đọc và lưu để đọc cá nhân; muốn chia sẻ thì hãy gửi đường dẫn, muốn dịch hay dùng lại thì cần hỏi tác giả.</p>
<h2>Quy trình với mỗi mục</h2>
<p>Chúng tôi đọc trang bản quyền trong chính file sách, ghi lại giấy phép và phiên bản, đường dẫn nguồn, ngày kiểm tra và các ngoại lệ (thường là hình ảnh không thuộc giấy phép mở). Nếu hai nguồn ghi khác nhau, chúng tôi theo giấy phép chặt hơn. File lưu trên Ludo Lab được tải từ nguồn chính thức, không qua trang trung gian.</p>
<h2 id="go-bo">Báo sai giấy phép hoặc yêu cầu gỡ</h2>
<p>Nếu bạn là tác giả hoặc bên giữ quyền và thấy thông tin chưa đúng, hãy gửi email tới <a href="mailto:contact@ludo.school?subject=Ludo%20Lab%3A%20gi%E1%BA%A5y%20ph%C3%A9p">contact@ludo.school</a> kèm tên tác phẩm. Chúng tôi tạm gỡ mục đó trong lúc kiểm tra lại.</p>
<p class="small">Trang này là hướng dẫn vận hành của thư viện, không phải tư vấn pháp lý.</p></div>"""
    (OUT / "giay-phep.html").write_text(page("Giấy phép · Ludo Lab", lic, current="giay-phep.html", path="giay-phep.html", desc="Cách Ludo Lab kiểm tra giấy phép: năm mức từ phạm vi công cộng đến sách còn bản quyền được giới thiệu."), encoding="utf-8")
    about = f"""<div class="prose"><h1>Giới thiệu Ludo Lab</h1>
<p>Ludo Lab là thư viện mở của cộng đồng <a href="https://ludo.school">Ludo School</a>, dành cho người chơi game, làm game, làm việc và nghiên cứu trong ngành game, và rộng hơn là những người làm sáng tạo, quý tay nghề và thích nối các ngành với nhau.</p>
<p>Ở đây có sách, bài viết, bài báo nghiên cứu, video essay và bài nói đáng học, bằng tiếng Việt và tiếng Anh. Mỗi mục đều được kiểm tra bản quyền: tác phẩm có giấy phép mở thì đọc và tải ngay tại đây, tác phẩm còn bản quyền thì dẫn về nơi tác giả đăng hoặc chỗ mua.</p>
<h2>Vì sao thư viện không chỉ có sách về game</h2>
<p>Thiết kế game là một nghề trẻ, nhưng những câu hỏi của nó thì rất cũ. Chơi là gì và vì sao con người cần chơi; luật lệ tạo ra ý nghĩa thế nào; làm sao để một trải nghiệm được dựng nên cẩn thận chạm tới người khác. Nhiều câu trả lời hay nhất được viết từ trước khi có máy tính, bởi những người chưa từng gọi mình là nhà thiết kế game.</p>
<p>Vì vậy, bên cạnh sách giáo khoa thiết kế game, Ludo Lab có thêm bốn nhóm tư liệu. Một là những trò chơi được viết ra từ trước kỷ nguyên số, như các bộ luật chơi lính chì của H. G. Wells hay trò chơi logic của Lewis Carroll: thiết kế game ở dạng thuần khiết nhất, chỉ có luật và người chơi. Hai là lý thuyết về sự chơi và cái đẹp, như tiểu luận của Schiller về bản năng chơi hay Homo Ludens của Huizinga. Ba là sách về tay nghề và cách dựng nên không gian sống, như Morris, Okakura hay Christopher Alexander, dạy sự tận tâm với nghề và cách nghĩ về trải nghiệm của con người. Bốn là tư liệu về trò chơi dân gian Việt Nam, để người làm game Việt hiểu những gì ông bà mình đã chơi.</p>
<p>Tiêu chí chọn chung là: đọc xong, người làm game nhìn công việc của mình khác đi.</p>
<h2>Đọc thế nào</h2>
<p>Sách EPUB đọc ngay trên trình duyệt: lật trang hoặc cuộn dọc, đổi cỡ chữ, chọn nền sáng, nền giấy hoặc nền tối. Sách PDF mở bằng trình xem của trình duyệt. Cuốn nào lưu trên Ludo Lab cũng tải về được. Bài viết, video và bài nói mở tại trang gốc.</p>
<h2>Bản dịch của Ludo School</h2>
<p>Ludo School chỉ dịch những tác phẩm được phép dịch: tác phẩm đã thuộc phạm vi công cộng, tác phẩm có giấy phép mở cho phép phỏng theo, hoặc khi tác giả đồng ý bằng văn bản. Tác phẩm còn bản quyền thì Ludo Lab không dịch, chỉ giới thiệu và dẫn về nơi mua hoặc mượn; với bài viết tiếng nước ngoài, Ludo Lab có thể soạn phần đọc kèm bằng tiếng Việt, tóm lược ý chính bằng lời của mình.</p>
<p>Mỗi bản dịch được đối chiếu với bản gốc từng đoạn để không sót ý, giữ nguyên tên riêng và tài liệu tham khảo, rồi được duyệt trước khi đăng. Bản dịch chia sẻ theo đúng giấy phép của bản gốc và ghi công cả tác giả lẫn Ludo School.</p>
<p>Thấy lỗi dịch, hay muốn đề xuất một tác phẩm nên dịch? Hãy nói với chúng tôi ở kênh #ludo-lab trên <a href="https://community.ludo.school">Discord Ludo School</a> (tag Góp ý bản dịch hoặc Đề xuất tư liệu), hoặc gửi email tới <a href="mailto:contact@ludo.school">contact@ludo.school</a>.</p>{ABOUT_GAMES}{ABOUT_DISCUSS if GISCUS["category_id"] else ""}</div>"""
    (OUT / "gioi-thieu.html").write_text(page("Giới thiệu · Ludo Lab", about, current="gioi-thieu.html", path="gioi-thieu.html"), encoding="utf-8")
    nf = '<div class="prose"><h1>Không tìm thấy trang này</h1><p>Đường dẫn có thể đã đổi. <a href="thu-vien.html">Mở thư viện</a>.</p></div>'
    (OUT / "404.html").write_text(page("Không tìm thấy · Ludo Lab", nf), encoding="utf-8")



def build_authors():
    import unicodedata
    (OUT / "tac-gia").mkdir(exist_ok=True)
    rows_idx = []
    for a in AUTHORS:
        ws = works_of(a)
        if not ws:
            continue
        sub = " · ".join(x for x in [a.get("aka", ""), a.get("years", "")] if x)
        links = "".join(f'<a href="{e(l["url"])}" rel="noopener">{e(l["label"])}</a>' for l in a.get("links", []))
        lst = "".join(row(b, "../").replace('<div class="meta">', f'<div class="meta">{"<span class=\"role\">" + e(role[0].upper() + role[1:]) + "</span> · " if role else ""}', 1) for b, role in ws)
        n = len(ws)
        # Ảnh tác giả: chỉ dùng ảnh do Hùng thêm vào (field "photo": {"path", "credit", "license"}); không có thì dùng chữ cái đầu
        ph = a.get("photo")
        ini = "".join(w[0] for w in a["name"].replace("&", "").split()[:2]).upper() if a["name"] else ""
        portrait = (f'<figure class="aph"><img src="../{e(ph["path"])}" alt="Ảnh {e(a["name"])}" loading="lazy"><figcaption>{(f'<a href="{e(ph["source"])}" rel="noopener">' + e(ph.get("credit", "")) + '</a>') if ph.get("source") else e(ph.get("credit", ""))}{(" · " + e(ph["license"])) if ph.get("license") else ""}</figcaption></figure>'
                    if ph else f'<div class="aph mono" aria-hidden="true">{e(ini)}</div>')
        body = (f'<p class="crumb"><a href="../tac-gia.html">Tác giả</a></p><article class="author">{portrait}'
                f'<header><h1>{e(a["name"])}</h1>{f"<p class=\"sub\">{e(sub)}</p>" if sub else ""}<p class="bio">{e(a["bio"])}</p>'
                f'{f"<p class=\"alinks\">{links}</p>" if links else ""}</header>'
                f'<section class="aworks"><h2>Trên Ludo Lab <span>{n} mục</span></h2>{lst}</section></article>')
        (OUT / "tac-gia" / f'{a["slug"]}.html').write_text(page(f'{a["name"]} · Ludo Lab', body, prefix="../", desc=a["bio"], path=f'tac-gia/{a["slug"]}.html', otype="profile"), encoding="utf-8")
        key = unicodedata.normalize("NFD", (a["name"] if (" " not in a["name"] or any(ch in a["name"] for ch in "ăâđêôơưàáảãạễếềểệìíỉĩịòóỏõọùúủũụỳýỷỹỵ") or a["slug"] in {"okakura-kakuzo", "phung-ky", "feng-mao", "arte", "games-and-culture"}) else a["name"].split()[-1] + " " + a["name"]).lower())
        first = a["bio"].split(". ")[0].rstrip(".")
        titles = ", ".join(b["title"].split(":")[0] for b, _ in ws[:2]) + (f" và {n - 2} mục khác" if n > 2 else "")
        av = (f'<img class="av" src="{e(ph["path"])}" alt="" loading="lazy">' if ph else f'<span class="av mono" aria-hidden="true">{e(ini)}</span>')
        rows_idx.append((key, f'<li>{av}<a href="tac-gia/{a["slug"]}.html"><b>{e(a["name"])}</b></a><span class="ad">{e(first)}</span><span class="aw">{e(titles)}</span></li>'))
    rows_idx.sort()
    body = (f'<div class="prose wide"><h1>Tác giả</h1><p>{len(rows_idx)} người viết, nói và làm những tư liệu đang có trên Ludo Lab, '
            f'từ nhà văn thế kỷ 19 tới người làm game độc lập hôm nay. Mỗi trang có tiểu sử ngắn và các tác phẩm của họ trong thư viện.</p></div>'
            f'<ul class="alist">{"".join(r for _, r in rows_idx)}</ul>')
    (OUT / "tac-gia.html").write_text(page("Tác giả · Ludo Lab", body, current="tac-gia.html", path="tac-gia.html", desc="Các tác giả có tác phẩm trên Ludo Lab: tiểu sử ngắn và danh sách tư liệu của từng người."), encoding="utf-8")


def clean_urls():
    """Đường dẫn gọn: bỏ đuôi .html và index.html trong mọi liên kết nội bộ (GitHub Pages tự phục vụ x.html khi gọi /x)."""
    def fix(u):
        if re.match(r"(https?:(?!//lab\.ludo\.school)|mailto:|#|data:)", u) or "files/" in u or "assets/" in u:
            return u
        m = re.match(r"([^?#]*)(.*)", u); path, rest = m.group(1), m.group(2)
        if path.endswith("index.html"): path = path[:-10] or "./"
        elif path.endswith(".html"): path = path[:-5]
        return path + rest
    for f in OUT.rglob("*.html"):
        t = f.read_text(encoding="utf-8")
        t2 = re.sub(r'(href|content)="([^"]*)"', lambda m: f'{m.group(1)}="{fix(m.group(2))}"' if m.group(1) == "href" or m.group(2).startswith(SITE) else m.group(0), t)
        t2 = re.sub(r'url=(https://lab\.ludo\.school/[^"]*)"', lambda m: f'url={fix(m.group(1))}"', t2)
        if t2 != t: f.write_text(t2, encoding="utf-8")

def main():
    validate()
    if OUT.exists():
        shutil.rmtree(OUT)
    (OUT / "sach").mkdir(parents=True); (OUT / "tu-lieu").mkdir(); (OUT / "game").mkdir()
    shutil.copytree(ROOT / "assets", OUT / "assets")
    shutil.copytree(ROOT / "files", OUT / "files")
    for b in BOOKS:
        build_book(b)
    build_index()
    build_catalog()
    build_reader()
    build_static_pages()
    if COLLS:
        build_collections()
    build_authors()
    shutil.copy(ROOT / "sw.js", OUT / "sw.js")
    (OUT / "CNAME").write_text("lab.ludo.school\n", encoding="utf-8")
    (OUT / ".nojekyll").write_text("", encoding="utf-8")
    for old, new in DATA.get("redirects", {}).items():  # đường dẫn cũ chuyển sang trang mới
        (OUT / old).parent.mkdir(parents=True, exist_ok=True)
        (OUT / old).write_text(f'<!DOCTYPE html><meta charset="utf-8"><meta http-equiv="refresh" content="0; url={SITE}{new}"><link rel="canonical" href="{SITE}{new}"><a href="{SITE}{new}">{SITE}{new}</a>', encoding="utf-8")
    clean_urls()
    print(f"Đã build {len(BOOKS)} mục vào {OUT}")


if __name__ == "__main__":
    main()
