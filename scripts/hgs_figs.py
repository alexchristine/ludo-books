"""Đưa hình của Historiographies of Game Studies vào bản dịch.
Hình được cắt từ PDF gốc (mediarep) vào translations/historiographies-of-game-studies/img/ (tên fig-X.Y / tab-X.Y).
Trong bản dịch, chú thích "Hình X.Y. …" / "Bảng X.Y. …" thường bị dính vào đoạn văn (do tách chữ từ PDF):
hàm này cắt chú thích ra khỏi đoạn và đặt hình + chú thích ngay sau đoạn đó.
HOLD: hình chưa rõ giấy phép (ảnh "courtesy of", ảnh chụp tác phẩm của người khác), đang chờ duyệt; giữ chú thích như cũ."""
import re, json, pathlib
D = pathlib.Path(__file__).resolve().parents[1] / "translations/historiographies-of-game-studies"
HOLD = {"fig-13.1", "fig-13.2", "fig-22.1", "fig-22.2", "fig-22.3", "fig-24.2", "fig-24.3", "fig-27.1"}
IMG = {f.stem: f.name for f in (D / "img").iterdir() if f.suffix in (".png", ".jpg")}
CAP_EN = json.loads((D / "img/captions-en.json").read_text(encoding="utf-8"))
NSENT = {"fig-27.1": 3}   # số câu của chú thích khi không đếm tự động được
def n_sent(tag):
    if tag in NSENT: return NSENT[tag]
    c = re.sub(r"^(Fig\.|Figure|Table)\s*[\d.]+\d\.\s*", "", CAP_EN[tag])
    return len(re.split(r"(?<=[.!?])[”\"]?\s+(?=[A-Z“\"])", c.strip()))
END = re.compile(r"[.!?]”?(?=\s|\)|\]|$)")
def take(text, n):
    pos = 0
    for _ in range(n):
        m = END.search(text, pos)
        if not m: return len(text)
        pos = m.end()
    return pos
def add_figs(body, log=None):
    out = []
    for blk in re.split(r"\n\s*\n", body):
        figs = []
        while True:
            m = next((m for m in re.finditer(r"(\(|\[)?(Hình|Bảng) (\d+\.\d+)\. ", blk)
                      if (("tab-" if m.group(2) == "Bảng" else "fig-") + m.group(3)) in IMG
                      and (("tab-" if m.group(2) == "Bảng" else "fig-") + m.group(3)) not in HOLD), None)
            if not m: break
            tag = ("tab-" if m.group(2) == "Bảng" else "fig-") + m.group(3)
            start = m.start(2); rest = blk[start:]
            end = start + take(rest, n_sent(tag) + 1)   # +1: câu "Hình X.Y." cũng kết thúc bằng dấu chấm
            cap = blk[start:end].strip()
            s0 = m.start() if m.group(1) else start
            e0 = end
            if m.group(1) and e0 < len(blk) and blk[e0] in ")]": e0 += 1
            blk = (blk[:s0].rstrip() + " " + blk[e0:].lstrip()).strip()
            figs.append((tag, cap))
            if log is not None: log.append((tag, cap))
        out.append(blk)
        for tag, cap in figs:
            out.append(f"![]({'img/' + IMG[tag]})" + "\n\n" + f"::: {{.figcap}}\n{cap}\n:::")
    return "\n\n".join(b for b in out if b.strip())
