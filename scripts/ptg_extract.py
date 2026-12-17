# Trích Paratextualizing Games (transcript 2021, CC BY-SA 4.0) từ PDF thành markdown có cấu trúc.
# Dùng: python3 scripts/ptg_extract.py /đường/dẫn/ptg.pdf
#   → translations/paratextualizing-games/source.md (phần cần dịch) và biblio.json (thư mục cuối chương, giữ tiếng Anh)
import sys, re, json, functools, pymupdf
from pathlib import Path
OUT = Path("translations/paratextualizing-games")
doc = pymupdf.open(sys.argv[1])
START, END = 9, 404         # trang PDF (đếm từ 0): Lời nói đầu … hết Contributors
REFHEAD = re.compile(r"^(LITERATURE|BIBLIOGRAPHY|REFERENCES|WORKS CITED|GAMOGRA?P?R?A?PHY|GAMOGRPAHY|LUDOGRAPHY|FILMOGRAPHY|FICTION|"
                     r"ONLINE-VIDEOS.*|YOUTUBE-CHANNELS.*|VIDEOGRAPHY|GAMES|MEDIA|SOURCES)$")

def lines_of(page):
    for b in page.get_text("dict")["blocks"]:
        for l in b.get("lines", []):
            spans = [s for s in l["spans"] if s["text"].strip() or s["text"] == " "]
            if spans: yield l, spans

chapters = []; cur = None; mode = "body"; para = None; ptype = "p"; prev = None; note_n = None
title_buf = []; sub_buf = []; refsec = None

def flush():
    global para, ptype
    if para and cur is not None and para.strip():
        t = para.strip()
        if mode == "biblio": cur["biblio"].append((refsec, t))
        else: cur["items"].append((ptype, t))
    para = None; ptype = "p"

def join(a, b):
    if a.endswith("\xad"): return a[:-1] + b
    if re.search(r"[a-zà-ÿ]-$", a) and b[:1].islower(): return a[:-1] + b      # gạch nối ngắt dòng
    if a.endswith("—") or a.endswith("/"): return a + b
    return a + " " + b

def start_chapter():
    global cur, title_buf, sub_buf, mode, note_n, refsec
    flush()
    cur = {"title": " ".join(title_buf).strip(), "sub": " ".join(sub_buf).strip(), "author": None,
           "items": [], "notes": {}, "biblio": []}
    chapters.append(cur); title_buf = []; sub_buf = []; mode = "body"; note_n = None; refsec = None

for pno in range(START, END):
    page = doc[pno]
    L = 77 if pno % 2 == 0 else 54
    lines = list(lines_of(page))
    # vùng chú thích cuối trang: các dòng cỡ 8.4 nằm dưới dòng chữ thân bài cuối cùng.
    # Trích dẫn khối cũng cỡ 8.4 nhưng nằm giữa thân bài; nếu trang kết thúc bằng trích dẫn rồi tới chú thích
    # thì có hai khoảng trống, chú thích bắt đầu sau khoảng trống cuối.
    def sz(l, sp): return max([s["size"] for s in sp if s["text"].strip()] or [0])
    # Khối chú thích = khối dòng liền nhau (cách nhau ≤ 15pt) ở đáy trang, chữ nhỏ (đôi khi PDF ghi nhầm cỡ 9.6 ở dòng cuối),
    # và có ít nhất một dòng bắt đầu bằng số chú thích ở lề trái. Trích dẫn khối ở cuối trang thì không có số ở lề.
    rows = sorted([(l["bbox"][1], l["bbox"][0], sz(l, sp), "".join(s["text"] for s in l["spans"]).strip()) for l, sp in lines
                   if l["bbox"][1] > 55 and "".join(s["text"] for s in l["spans"]).strip()], key=lambda t: t[0])
    note_y = None
    blk = []
    for r in reversed(rows):
        if blk and blk[-1][0] - r[0] > 15: break
        if r[2] >= 9.2 and blk and not (abs(r[1] - L - 14) < 3): break
        blk.append(r)
    blk = [r for r in blk if r[2] < 9.2 or r is blk[0]]
    if blk and any(abs(x - L) < 3 and re.match(r"^\d{1,3}(\s*\S|$)", t) and size < 9.2 for _, x, size, t in blk):
        note_y = min(r[0] for r in blk)
    for l, spans in lines:
        x, y = l["bbox"][0], l["bbox"][1]
        size = max([s["size"] for s in spans if s["text"].strip()] or [0])
        fonts = [s["font"] for s in spans if s["text"].strip()]
        text = ""
        for s in spans:
            t = s["text"]
            if s["size"] <= 6.1 and "Times" in s["font"] and re.fullmatch(r"\s*\d+\s*", t): t = f"^{t.strip()}^"
            text += t
        raw = re.sub(r"\s+", " ", text.replace("\t", " ")).strip()
        if not fonts or not raw: continue
        if y < 55: continue                                                    # tiêu đề chạy
        if y > 590 and len(raw) < 5: continue
        arial = fonts and all("Arial" in f for f in fonts)
        if arial and size >= 16:                                               # trang tên phần
            flush(); chapters.append({"part": raw}); cur = None; continue
        if arial and 13 <= size < 14 and "Bold" in fonts[0]:
            if cur is not None and (cur["items"] or cur["author"]): flush(); cur = None
            title_buf.append(raw); continue
        if arial and 10.5 <= size < 11.5 and title_buf and not any("Bold" in f for f in fonts):
            sub_buf.append(raw); continue
        if title_buf and "Times" in fonts[0] and 9.8 <= size < 10.5:         # tên tác giả (in hoa)
            start_chapter(); cur["author"] = raw; prev = None; continue
        if cur is not None and cur["author"] and not cur["items"] and para is None and "Times" in fonts[0] and 9.8 <= size < 10.5:
            cur["author"] = (cur["author"] + " " + raw).replace(", ,", ","); continue
        if title_buf and cur is None and raw:                                   # chương không có tác giả (Contributors)
            start_chapter()
        if cur is None: continue
        # chú thích cuối trang
        if note_y is not None and y >= note_y - 1 and 7.5 <= size < 9.8:
            m = re.match(r"^(\d{1,3})(?:\s*(\D.*))?$", raw)
            if m and abs(x - L) < 3:
                note_n = int(m.group(1)); cur["notes"][note_n] = m.group(2) or ""
            elif note_n is not None:
                cur["notes"][note_n] = join(cur["notes"][note_n], raw)
            continue
        gap = (y - prev[1]) if prev and prev[2] == pno else 0
        if arial and size >= 11.5:                                             # tiêu đề mục (in hoa)
            flush()
            if REFHEAD.match(raw.upper()):
                mode = "biblio"; refsec = raw
            elif cur["items"] and cur["items"][-1][0] == "h" and prev and prev[2] == pno and 0 < gap <= 16 and prev[5] == "h":
                cur["items"][-1] = ("h", cur["items"][-1][1] + " " + raw);
            else:
                mode = "body"; cur["items"].append(("h", raw))
            prev = (x, y, pno, raw, l["bbox"][2], "h"); continue
        if arial and 9 <= size < 11:                                           # tiêu đề cấp dưới
            flush(); mode = "body"
            if cur["items"] and cur["items"][-1][0] == "h3" and prev and prev[5] == "h3" and 0 < gap <= 14:
                cur["items"][-1] = ("h3", cur["items"][-1][1] + " " + raw)
            else: cur["items"].append(("h3", raw))
            prev = (x, y, pno, raw, l["bbox"][2], "h3"); continue
        ital = fonts and all("Italic" in f for f in fonts)
        if ital and re.match(r"^(Figure|Fig\.|Table)\s*\d+", raw):            # chú thích hình
            flush(); para = raw; ptype = "fig"; prev = (x, y, pno, raw, l["bbox"][2], "fig"); continue
        if 7.5 <= size < 9 and re.match(r"^(Source|Sources|Screenshot)\b", raw):
            flush(); para = raw; ptype = "src"; prev = (x, y, pno, raw, l["bbox"][2], "src"); continue
        if ptype in ("fig", "src") and para is not None and gap and gap <= 14 and (ital or 7.5 <= size < 9):
            para = join(para, raw); prev = (x, y, pno, raw, l["bbox"][2], ptype); continue
        if mode == "biblio":
            if abs(x - L) < 3: flush(); para = raw
            else: para = join(para, raw) if para else raw
            prev = (x, y, pno, raw, l["bbox"][2], "b"); continue
        quote = 7.5 <= size < 9.2
        new = False
        if para is None or ptype in ("fig", "src", "h"): new = True
        elif quote != (ptype == "q"): new = True
        elif not quote and x >= L + 10 and prev and prev[0] < L + 10: new = True   # thụt dòng đầu đoạn
        elif gap > 17: new = True
        elif raw == "***": new = True
        if new: flush(); ptype = "q" if quote else "p"
        para = join(para, raw) if para else raw
        prev = (x, y, pno, raw, l["bbox"][2], ptype)
flush()

md = []; biblio = {}
for c in chapters:
    if "part" in c: md.append(f"# {c['part']}"); continue
    head = c["title"] + (f": {c['sub']}" if c["sub"] else "")
    md.append(f"## {head}")
    if c["author"]: md.append(f"*{c['author']}*")
    for k, t in c["items"]:
        t = re.sub(r"\s+", " ", t.replace("\xad", "")).strip()
        if k == "h": md.append("### " + t)
        elif k == "h3": md.append("#### " + t)
        elif k == "q": md.append("> " + t)
        elif k == "fig": md.append("*" + t + "*")
        elif k == "src": md.append("<<SRC " + t + ">>")
        else: md.append(t)
    if c["notes"]:
        md.append("**Notes**")
        for n in sorted(c["notes"]):
            md.append(f"{n}. " + re.sub(r"\s+", " ", c["notes"][n].replace("\xad", "")).strip())
    if c["biblio"]:
        md.append(f"<<BIBLIO {len(biblio)}>>")
        biblio[str(len(biblio))] = [[s, re.sub(r"\s+", " ", b.replace("\xad", ""))] for s, b in c["biblio"]]
# sửa lỗi mã hoá chữ trong PDF gốc
FIX = {"\x00": "—", "!?D&C@AD&BV&A!CD1S@MR&ADCQ@)DA": "THE RISE OF STREAMING SERVICES"}
md = [functools.reduce(lambda a, kv: a.replace(*kv), FIX.items(), x) for x in md]
OUT.mkdir(parents=True, exist_ok=True)
(OUT / "source.md").write_text("\n\n".join(md) + "\n", encoding="utf-8")
(OUT / "biblio.json").write_text(json.dumps(biblio, ensure_ascii=False, indent=1), encoding="utf-8")
print(len([c for c in chapters if "title" in c]), "chương;", len(" ".join(md).split()), "từ (không tính thư mục)")
for c in chapters:
    if "title" in c: print(" -", c["title"][:50], "|", c["author"], "|", len(c["items"]), "đoạn,", len(c["notes"]), "chú thích,", len(c["biblio"]), "tài liệu")
    else: print("#", c["part"])
