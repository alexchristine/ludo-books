"""Little Wars: tách bản thô (raw/*.md, có thể chứa nhiều phần, ngăn bởi '=== FILE lw-NN ===') thành lw-NN.vi.md, kiểm tra với lw-NN.en.md.
Dùng: python3 scripts/lw_finalize.py raw/<file>.md [lw-NN nếu file chỉ có một phần]"""
import re, sys, pathlib, importlib.util
D = pathlib.Path(__file__).resolve().parents[1] / "translations/little-wars"
spec = importlib.util.spec_from_file_location("gf", pathlib.Path(__file__).with_name("gdc_fix.py")); gf = importlib.util.module_from_spec(spec); spec.loader.exec_module(gf)
raw = (D / sys.argv[1]).read_text(encoding="utf-8")


def lw_fix(t):
    t = re.sub(r'\$(\w{1,3})\$', r'(\1)', t)          # Gemini biến "\(3\)" thành công thức "$3$"
    t = t.replace('\\(', '(').replace('\\)', ')')
    for a, b in [('trò chơi chiến trận', 'trò chơi chiến tranh'), ('TRÒ CHƠI CHIẾN TRẬN', 'TRÒ CHƠI CHIẾN TRANH')]:
        t = t.replace(a, b)
    return t
raw = re.sub(r'^\[(\d+)\] *\n\n\$\$(.*?)\$\$', lambda m: f'[{m.group(1)}] [{m.group(2).replace(chr(92) + "*", "*")}]', raw, flags=re.M | re.S)  # chú thích "[* ...]" bị Gemini biến thành công thức
chunks = re.split(r'^=+\s*FILE\s+(lw-\d+)(?:\.txt)?\s*=+\s*$', raw, flags=re.M)
if len(chunks) == 1: chunks = ["", sys.argv[2], raw]
P = lambda t: {int(m.group(1)): m.group(2).strip() for m in re.finditer(r'^(?:- |#+ )?\\?\[(\d+)\\?\] ?(.*?)(?=\n\n|\n!\[|\Z)', t, re.M | re.S)}
for i in range(1, len(chunks), 2):
    k, v = chunks[i], chunks[i + 1]
    en = (D / f"{k}.en.md").read_text(encoding="utf-8"); E, V = P(en), P(v)
    alt_vi = {m.group(2): m.group(1) for m in re.finditer(r'!\[([^\]]*)\]\((img/[^)]+)\)', v)}
    imgs, last = {}, 0
    for line in en.split("\n"):
        m = re.match(r'\[(\d+)\]', line)
        if m: last = int(m.group(1))
        elif line.startswith("!["):
            src = re.search(r'\((img/[^)]+)\)', line).group(1)
            imgs.setdefault(last, []).append(f"![{alt_vi.get(src) or re.search(r'!\[([^\]]*)', line).group(1)}]({src})")
    out, probs = [f"# {k}", ""], []
    for n in sorted(E):
        e, t = E[n], lw_fix(gf.fix(V.get(n, "(THIẾU)")))
        if n not in V: probs.append(f"THIẾU {n}")
        m = re.match(r'(#+ )', e)
        if m and not t.startswith("#"): t = m.group(1) + t
        out += [f"[{n}] {t}", ""]
        for im in imgs.get(n, []): out += [im, ""]
        ne = re.findall(r'\d+', e); nv = re.findall(r'\d+', t)
        if sorted(ne) != sorted(nv): probs.append(f"SỐ {n}: {ne} / {nv}")
        if len(e) > 80 and not (0.8 < len(t) / len(e) < 1.9): probs.append(f"ĐỘ DÀI {n}: {len(t)}/{len(e)}")
    extra = set(V) - set(E)
    if extra: probs.append(f"THỪA {sorted(extra)}")
    (D / f"{k}.vi.md").write_text("\n".join(out).rstrip() + "\n", encoding="utf-8")
    print(k, f"{len(V)}/{len(E)} đoạn;", "; ".join(probs) or "không cảnh báo")
