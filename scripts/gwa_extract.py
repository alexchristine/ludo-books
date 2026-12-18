# Trích Game | World | Architectonics (Marc Bonner chủ biên, Heidelberg University Publishing 2021, CC BY-SA 4.0) từ PDF thành markdown.
# Dùng: python3 scripts/gwa_extract.py /đường/dẫn/gwa.pdf
#   → translations/game-world-architectonics/source.md (phần cần dịch) và biblio.json (nguồn hình, ludography, thư mục cuối chương: giữ tiếng Anh)
import sys, re, json, pymupdf
from pathlib import Path
OUT = Path("translations/game-world-architectonics")
doc = pymupdf.open(sys.argv[1])
START, END = 10, 268                       # trang PDF (đếm từ 0): Introduction … hết On the Contributors
PARTS = {26, 72, 160, 210}                 # trang tên phần
BIBHEAD = re.compile(r"^(Figures?|References)$")

chapters = []; cur = None; mode = "body"; para = None; ptype = "p"; prev = None; note_n = None; refsec = None
title_buf = []

def flush():
    global para, ptype
    if para and cur is not None and para.strip():
        t = para.strip()
        if mode == "biblio": cur["biblio"].append((refsec, t))
        else: cur["items"].append((ptype, t))
    para = None; ptype = "p"

def join(a, b):
    if a.endswith("\xad"): return a[:-1] + b
    if re.search(r"[a-zà-ÿ]-$", a) and b[:1].islower(): return a[:-1] + b
    if a.endswith("—") or a.endswith("/"): return a + b
    return a + " " + b

for pno in range(START, END):
    page = doc[pno]
    lines = []
    for b in page.get_text("dict")["blocks"]:
        for l in b.get("lines", []):
            sp = [s for s in l["spans"] if s["text"].strip()]
            if sp: lines.append((l, sp))
    if pno in PARTS:
        big = [(("Med" in sp[0]["font"]), re.sub(r"\s+", " ", "".join(s["text"] for s in l["spans"])).strip()) for l, sp in lines if sp[0]["size"] >= 15]
        txt = " ".join(t for m, t in big if m) + ": " + " ".join(t for m, t in big if not m)
        flush(); chapters.append({"part": txt}); cur = None; continue
    # trích dẫn khối: chuỗi ≥2 dòng thân bài liền nhau đều thụt lề (x≈78, dòng tiếp x≈92/99), cỡ chữ ~11
    body = [i for i, (l, sp) in enumerate(lines) if 10.5 <= sp[0]["size"] < 11.5 and 52 <= l["bbox"][1] <= 615
            and not re.match(r"^(Abstract|Keywords)\b", "".join(s["text"] for s in l["spans"]).strip())]
    inq = set(); run = []
    def endrun():
        if len(run) >= 2: inq.update(run)
        run.clear()
    for i in body:
        l = lines[i][0]; x = l["bbox"][0]
        if 70 <= x <= 102 and (not run or 0 < l["bbox"][1] - lines[run[-1]][0]["bbox"][1] <= 16): run.append(i)
        else:
            endrun()
            if 70 <= x <= 102: run.append(i)
    endrun()
    for li, (l, spans) in enumerate(lines):
        x, y = l["bbox"][0], l["bbox"][1]
        size = round(spans[0]["size"], 1); font = spans[0]["font"]
        lead = "".join(s["text"] for s in l["spans"]).lstrip(" \t").startswith("\x03")
        raw = re.sub(r"\s+", " ", "".join(s["text"] for s in l["spans"]).replace("\t", " ").replace("\x03", " ").replace("\x07", "")).strip()
        if not raw or y < 52 or y > 615: continue                              # tiêu đề chạy, số trang, chân trang DOI
        fut = font.startswith("Futura")
        if fut and size >= 21:                                                  # tên chương (2 cỡ: tên + phụ đề)
            if cur is not None and (cur["items"] or cur["author"]): flush(); cur = None
            title_buf.append((("Med" in font), raw)); continue
        if fut and 13.5 <= size < 14.5 and title_buf:                           # tác giả
            flush()
            main = " ".join(t for m, t in title_buf if m); sub = " ".join(t for m, t in title_buf if not m)
            cur = {"title": main, "sub": sub, "author": raw, "items": [], "notes": {}, "biblio": []}
            chapters.append(cur); title_buf = []; mode = "body"; note_n = None; refsec = None; prev = None; continue
        if title_buf and cur is None:                                           # chương không ghi tác giả (On the Contributors)
            main = " ".join(t for m, t in title_buf if m); sub = " ".join(t for m, t in title_buf if not m)
            cur = {"title": main, "sub": sub, "author": None, "items": [], "notes": {}, "biblio": []}
            chapters.append(cur); title_buf = []; mode = "body"; prev = None
        if cur is None: continue
        gap = (y - prev[1]) if prev and prev[2] == pno else 0
        if fut and 15.5 <= size < 16.5:                                         # tiêu đề mục
            flush()
            if BIBHEAD.match(raw): mode = "biblio"; refsec = raw; prev = (x, y, pno, "H"); continue
            if mode == "biblio": refsec = raw; prev = (x, y, pno, "H"); continue
            if cur["items"] and cur["items"][-1][0] == "h" and prev and prev[3] == "h" and 0 < gap <= 22:
                cur["items"][-1] = ("h", join(cur["items"][-1][1], raw))
            else: cur["items"].append(("h", raw))
            prev = (x, y, pno, "h"); continue
        if fut and 13.5 <= size < 14.5:                                         # mục con, hoặc nhóm thư mục (Ludography…)
            flush()
            if mode == "biblio": refsec = raw; prev = (x, y, pno, "H"); continue
            cur["items"].append(("h3", raw)); prev = (x, y, pno, "h3"); continue
        if mode == "biblio":
            # mục mới: chữ Futura-Med (tên tác giả / tên game) ở lề cột; dòng tiếp theo thụt vào
            colx = 57 if x < 150 else 244
            if refsec != "Bibliography" and (lead or re.match(r"^Fig", raw)): flush(); para = raw
            elif refsec != "Bibliography": para = join(para, raw) if para else raw
            elif abs(x - colx) < 4 and fut and "Med" in font and not (para and gap and gap < 14 and prev and prev[3] == "bm"):
                flush(); para = raw
            else: para = join(para, raw) if para else raw
            prev = (x, y, pno, "bm" if fut else "b"); continue
        if fut and re.match(r"^(Fig\.|Table)\s*\d", raw) and 9 <= size < 10:   # chú thích hình
            flush(); para = raw; ptype = "fig"; prev = (x, y, pno, "fig"); continue
        if ptype == "fig" and para is not None and fut and 8.5 <= size < 10 and gap and gap < 16:
            para = join(para, raw); prev = (x, y, pno, "fig"); continue
        if not fut and size <= 10.0:                                            # chú thích cuối trang
            m = re.match(r"^(\d{1,3})\s+(\S.*)$", raw)
            if m and x < 66:
                note_n = int(m.group(1)); cur["notes"][note_n] = m.group(2)
            elif note_n is not None:
                cur["notes"][note_n] = join(cur["notes"][note_n], raw)
            continue
        if fut and "Med" in font and size == 11.0 and re.match(r"^(Abstract|Keywords)\b", raw):
            flush(); para = raw; ptype = "abs"; prev = (x, y, pno, "abs"); continue
        quote = li in inq
        new = False
        if para is None or ptype in ("fig", "h"): new = True
        elif ptype == "abs" and not (63 <= x <= 66): new = True
        elif quote != (ptype == "q"): new = True
        elif not quote and ptype != "abs" and abs(x - 78) < 3: new = True       # thụt dòng đầu đoạn
        elif gap > 18: new = True
        elif fut and "Med" in font and size == 11.0: new = True                 # tiểu sử tác giả (tên in đậm)
        elif quote and fut: new = True                                          # lời thoại mới trong đoạn hội thoại
        if new: flush(); ptype = "q" if quote else ("abs" if ptype == "abs" and 63 <= x <= 66 else "p")
        para = join(para, raw) if para else raw
        prev = (x, y, pno, ptype)
flush()

md = []; biblio = {}
for c in chapters:
    if "part" in c: md.append(f"# {c['part']}"); continue
    c["title"] = re.sub(r"(?<=[a-z])\d+$", "", c["title"]); c["sub"] = re.sub(r"(?<=[a-z.])\d+$", "", c["sub"])
    head = c["title"] + (f": {c['sub']}" if c["sub"] else "")
    md.append(f"## {head}")
    if c["author"]: md.append(f"*{c['author']}*")
    for k, t in c["items"]:
        t = re.sub(r"\s+", " ", t.replace("\xad", "")).strip()
        if k == "h": md.append("### " + t)
        elif k == "h3": md.append("#### " + t)
        elif k == "q": md.append("> " + t)
        elif k == "fig": md.append("*" + t + "*")
        else: md.append(t)
    if c["notes"]:
        md.append("**Notes**")
        for n in sorted(c["notes"]):
            md.append(f"{n}. " + re.sub(r"\s+", " ", c["notes"][n].replace("\xad", "")).strip())
    if c["biblio"]:
        md.append(f"<<BIBLIO {len(biblio)}>>")
        biblio[str(len(biblio))] = [[s, re.sub(r"\s+", " ", b.replace("\xad", ""))] for s, b in c["biblio"]]
OUT.mkdir(parents=True, exist_ok=True)
(OUT / "source.md").write_text("\n\n".join(md) + "\n", encoding="utf-8")
(OUT / "biblio.json").write_text(json.dumps(biblio, ensure_ascii=False, indent=1), encoding="utf-8")
print(len([c for c in chapters if "title" in c]), "chương;", len(" ".join(md).split()), "từ (không tính thư mục)")
for c in chapters:
    if "title" in c: print(" -", c["title"][:50], "|", c["author"], "|", len(c["items"]), "đoạn,", len(c["notes"]), "chú thích,", len(c["biblio"]), "mục thư mục")
    else: print("#", c["part"])
