# Trích Serious Games Cookbook (Whitby, Mao, Stawarz, Marrero, Walton; University of Warwick Press 2024; CC BY-NC 4.0) thành markdown.
# Dùng: python3 scripts/sgc_extract.py sgc.pdf  → translations/serious-games-cookbook/source.md, biblio.json, img/fig-NN.jpg, img/tab-NN.md
import sys, re, json, pymupdf
from pathlib import Path
OUT = Path(__file__).resolve().parents[1] / "translations/serious-games-cookbook"; (OUT / "img").mkdir(parents=True, exist_ok=True)
doc = pymupdf.open(sys.argv[1])
SKIP = {0, 1, 2, 3, 54, 55}         # bìa, trang bản quyền và tác giả (viết lại trong phần "Về bản dịch"), mục lục, trang Notes trống, bìa sau
items = []; biblio = []; mode = "body"

def styled(spans):
    out = ""
    for s in spans:
        t = s["text"].replace("\t", " ")
        if not t.strip(): out += t; continue
        b, i = "Bold" in s["font"], "Italic" in s["font"]
        lead = t[:len(t) - len(t.lstrip())]; trail = t[len(t.rstrip()):]; core = t.strip()
        if b and i: core = f"***{core}***"
        elif b: core = f"**{core}**"
        elif i: core = f"*{core}*"
        out += lead + core + trail
    out = re.sub(r"\*\*\*\s*\*\*\*", " ", out); out = re.sub(r"(?<!\*)\*\*\s+\*\*(?!\*)", " ", out); out = re.sub(r"(?<![*\w])\*\s+\*(?![*\w])", " ", out)
    return re.sub(r"\s+", " ", out).strip()

def join(a, b):
    if re.search(r"[a-z]-$", a) and b[:1].islower(): return a[:-1] + b
    return a + " " + b

figs = 0; tabs = 0
for pno in range(len(doc)):
    if pno in SKIP: continue
    page = doc[pno]
    tboxes = []
    for t in page.find_tables().tables:
        tabs += 1
        grid = []
        for row in t.rows:
            cells = []
            for c in row.cells:
                cells.append(re.sub(r"\s+", " ", page.get_textbox(pymupdf.Rect(c)) if c else "").strip())
            grid.append(cells)
        keep = [j for j in range(len(grid[0])) if any(r[j] for r in grid)]          # bỏ cột rỗng
        grid = [[r[j] for j in keep] for r in grid if any(r[j] for j in keep)]
        md = "| " + " | ".join(grid[0]) + " |\n|" + "---|" * len(grid[0]) + "\n" + "\n".join("| " + " | ".join(r) + " |" for r in grid[1:])
        tboxes.append((pymupdf.Rect(t.bbox), md))
    lines = []
    for b in page.get_text("dict")["blocks"]:
        for l in b.get("lines", []):
            sp = [s for s in l["spans"] if s["text"].strip()]
            if not sp: continue
            y = l["bbox"][1]
            if y < 45 or y > 680: continue
            r = pymupdf.Rect(l["bbox"])
            if any(tb[0].contains(r) or tb[0].intersects(r) and r.y0 > tb[0].y0 - 2 for tb in tboxes): continue
            lines.append((l, sp))
    # chèn bảng theo vị trí
    events = [(l["bbox"][1], "line", (l, sp)) for l, sp in lines] + [(tb[0].y0, "table", tb[1]) for tb in tboxes]
    events.sort(key=lambda e: e[0])
    para = None; ptype = "p"; prev = None
    def flush():
        global para, ptype
        if para:
            if mode == "biblio": biblio.append(para)
            else: items.append((ptype, para))
        para = None; ptype = "p"
    for y, kind, data in events:
        if kind == "table":
            flush(); items.append(("table", data)); prev = None; continue
        l, sp = data
        x = l["bbox"][0]; size = round(sp[0]["size"]); bold = "Bold" in sp[0]["font"]
        raw = re.sub(r"\s+", " ", "".join(s["text"] for s in l["spans"])).strip()
        txt = styled(l["spans"])
        gap = (y - prev) if prev is not None else 99
        if size >= 14 and bold:
            flush()
            if raw == "References": mode = "biblio"; items.append(("h2", "References")); prev = y; continue
            if mode == "biblio": prev = y; continue
            lvl = {32: "h1", 20: "h1", 16: "h2", 14: "h3"}.get(size, "h3")
            if items and items[-1][0] == lvl and gap < 30: items[-1] = (lvl, items[-1][1] + " " + raw)
            else: items.append((lvl, raw))
            prev = y; continue
        if mode == "biblio":
            if re.match(r"^\d+\.\s", raw) or para is None: flush(); para = raw
            else: para = join(para, raw)
            prev = y; continue
        if size == 12 and bold:
            flush(); items.append(("h4", raw)); prev = y; continue
        if re.match(r"^(Figure|Table) \d+\.", raw) and bold:
            flush(); para = txt; ptype = "cap"
            if raw.startswith("Figure"): figs += 1
            prev = y; continue
        new = para is None or gap > 17 or raw.startswith("●") or re.match(r"^\d+\.\s", raw) and x < 100
        if ptype == "cap" and gap <= 17: new = False
        if new:
            flush(); para = re.sub(r"^●\s*", "- ", txt)
        else: para = join(para, txt)
        prev = y
    flush()

md = []
for k, t in items:
    if k == "h1": md.append("# " + t)
    elif k == "h2": md.append("## " + t)
    elif k == "h3": md.append("### " + t)
    elif k == "h4": md.append("#### " + t)
    elif k == "cap": md.append("*" + re.sub(r"\*", "", t) + "*")
    else: md.append(t)
md.append("<<BIBLIO>>")
(OUT / "source.md").write_text("\n\n".join(md) + "\n", encoding="utf-8")
(OUT / "biblio.json").write_text(json.dumps(biblio, ensure_ascii=False, indent=1), encoding="utf-8")
print(len(md), "khối;", figs, "hình;", tabs, "bảng;", len(biblio), "tài liệu;", len(" ".join(md).split()), "từ")
