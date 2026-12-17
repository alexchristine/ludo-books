# Trích nội dung Historiographies of Game Studies (punctum books 2025, CC BY-NC-SA 4.0) từ PDF thành markdown có cấu trúc.
# Dùng: python3 scripts/hgs_extract.py /đường/dẫn/hgs.pdf  → translations/historiographies-of-game-studies/source.md và biblio.json
import sys, re, json, pymupdf
from pathlib import Path
OUT = Path("translations/historiographies-of-game-studies")
doc = pymupdf.open(sys.argv[1])
START = 19          # trang PDF (đếm từ 0) bắt đầu Lời giới thiệu (trang sách 17)
ROMAN = re.compile(r"^(I|II|III|IV|V)\.$")

def lines_of(page):
    for b in page.get_text("dict")["blocks"]:
        for l in b.get("lines", []):
            spans = [s for s in l["spans"] if s["text"].strip() or s["text"] == " "]
            if not spans: continue
            yield l, spans

chapters = []            # mỗi chương: dict(title, num, author, items=[(kind,text)], notes={n:text}, biblio=[...])
big = []; cur = None; mode = "body"; para = None; prev = None; note_n = None; part = None; pending_title = []; pending_num = None

def flush():
    global para
    if para and cur is not None and para.strip():
        tgt = cur["biblio"] if mode == "biblio" else cur["items"]
        tgt.append(("p", para.strip()) if mode != "biblio" else para.strip())
    para = None

def add_text(t, cont_from):
    global para
    if para is None: para = t; return
    if para.endswith("\xad"): para = para[:-1] + t
    elif re.search(r"[A-Za-z]-$", para): para = para + t
    else: para = para + " " + t

for pno in range(START, len(doc)):
    page = doc[pno]
    L = 43 if pno % 2 == 0 else 65
    R = max([l["bbox"][2] for l, sp in lines_of(page) if 9.5 <= max(q["size"] for q in sp) < 11 and l["bbox"][1] > 40] or [0])
    for l, spans in lines_of(page):
        x, y = l["bbox"][0], l["bbox"][1]
        size = max(s["size"] for s in spans)
        text = ""
        for s in spans:
            t = s["text"]
            if s["size"] < 7 and re.fullmatch(r"\s*\d+\s*", t): t = f"^{t.strip()}^"
            text += t
        text = text.replace("\t", " ").rstrip()
        raw = text.strip()
        if y < 40 or (y > 512 and size <= 9.5 and len(raw) < 8): continue      # tiêu đề chạy, số trang
        if size >= 15:                                                          # tiêu đề chương / phần
            big.append(raw); continue
        if big:
            t = " ".join(big).replace("\xad", "")
            big = []
            if ROMAN.match(t.split(" ")[0]):
                flush(); part = t; chapters.append({"part": t}); 
            else:
                flush(); mode = "body"
                cur = {"title": t, "num": pending_num, "author": None, "items": [], "notes": {}, "biblio": []}
                chapters.append(cur); pending_num = None; prev = None
        if re.fullmatch(r"\d{1,2}", raw) and x > 150 and 9.5 <= size < 11 and y < 130:     # số chương trên trang mở đầu
            pending_num = raw; continue
        if cur is None: continue
        fonts = [s["font"] for s in spans if s["text"].strip()]
        allsemi = fonts and all("Semibold" in f for f in fonts)
        allital = fonts and all(f.endswith("It") or "Italic" in f for f in fonts)
        if 7 <= size < 9 and "Medium" in "".join(fonts):                        # chú thích cuối trang
            m = re.match(r"^(\d{1,3})\s*$", raw) or re.match(r"^(\d{1,3})\s+(.*)$", raw)
            if m and x < L + 20 and (int(m.group(1)) == (note_n or 0) + 1 or m.group(1) not in cur["notes"]):
                note_n = int(m.group(1)); cur["notes"][note_n] = (m.group(2) if m.lastindex and m.lastindex > 1 else "") or ""
            elif note_n is not None:
                v = cur["notes"][note_n]
                cur["notes"][note_n] = (v[:-1] + raw) if v.endswith("\xad") else (v + raw if re.search(r"[A-Za-z]-$", v) else (v + " " + raw).strip())
            continue
        if cur["author"] is None and not cur["items"] and allital and x > L + 40:
            cur["author"] = raw; note_n = 0; continue
        gap = (y - prev[1]) if prev and prev[2] == pno else 0
        if allsemi and len(raw) < 90 and not re.fullmatch(r"[^:]{1,40}:", raw):
            flush()
            if raw == "Bibliography": mode = "biblio"
            elif cur["items"] and cur["items"][-1][0] == "h" and prev and prev[2] == pno and 0 < gap <= 13:
                cur["items"][-1] = ("h", cur["items"][-1][1] + " " + raw)        # tiêu đề mục xuống dòng
            else: mode = "body"; cur["items"].append(("h", raw))
            prev = (x, y, pno, raw, l["bbox"][2]); continue
        if allital and mode == "body" and para is None and cur["items"] and cur["items"][-1][0] == "h3" and 0 < gap <= 13:
            cur["items"][-1] = ("h3", cur["items"][-1][1] + " " + raw); prev = (x, y, pno, raw, l["bbox"][2]); continue
        if allital and gap > 16 and len(raw) < 80 and mode == "body" and not raw.endswith((".", ",")):
            flush(); cur["items"].append(("h3", raw)); prev = (x, y, pno, raw, l["bbox"][2]); continue
        if mode == "biblio":
            if x <= L + 3 or raw.startswith("———"): flush(); para = raw
            else: add_text(raw, None)
            prev = (x, y, pno, raw, l["bbox"][2]); continue
        new = False
        if para is None: new = True
        elif x >= L + 8:
            if prev and prev[0] <= L + 3: new = True          # thụt dòng đầu đoạn
            elif prev and prev[2] == pno and prev[4] < R - 20: new = True   # dòng trước ngắn: hết đoạn (kể cả trong trích dẫn)
        elif fonts and "Semibold" in fonts[0] and re.match(r"^[^:]{1,40}:", raw): new = True   # người nói trong phỏng vấn
        elif gap > 16: new = True
        if new: flush()
        add_text(raw, None)
        prev = (x, y, pno, raw, l["bbox"][2])
flush()

md = []; biblio = {}
for c in chapters:
    if "part" in c: md.append(f"# {c['part']}"); continue
    title = re.sub(r"\s+", " ", c["title"]).strip()
    head = f"{c['num']}. {title}" if c["num"] else title
    md.append(f"## {head}")
    if c["author"]: md.append(f"*{c['author']}*")
    for k, t in c["items"]:
        t = re.sub(r"\s+", " ", t.replace("\xad", "")).strip()
        md.append({"h": "### ", "h3": "#### "}.get(k, "") + t)
    if c["notes"]:
        md.append("**Notes**")
        for n in sorted(c["notes"]):
            md.append(f"{n}. " + re.sub(r"\s+", " ", c["notes"][n].replace("\xad", "")).strip())
    if c["biblio"]:
        md.append(f"<<BIBLIO {len(biblio)}>>"); biblio[str(len(biblio))] = [re.sub(r"\s+", " ", b.replace("\xad", "")) for b in c["biblio"]]
OUT.mkdir(parents=True, exist_ok=True)
(OUT / "source.md").write_text("\n\n".join(md) + "\n", encoding="utf-8")
(OUT / "biblio.json").write_text(json.dumps(biblio, ensure_ascii=False, indent=1), encoding="utf-8")
print(len([c for c in chapters if "title" in c]), "chương;", len(" ".join(md).split()), "từ (không tính thư mục)")
