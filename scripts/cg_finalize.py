"""Creating Games: tách bản thô Gemini (raw/gemini-*.md, có thể chứa nhiều file) thành cg-NN.vi.md, kiểm tra với cg-NN.en.md.
Dùng: python3 scripts/cg_finalize.py raw/gemini-cg-01-06.md   (chạy trong translations/creating-games)"""
import re, sys, pathlib, importlib.util
D = pathlib.Path(__file__).resolve().parents[1] / "translations/creating-games"
spec = importlib.util.spec_from_file_location("gf", pathlib.Path(__file__).with_name("gdc_fix.py")); gf = importlib.util.module_from_spec(spec); spec.loader.exec_module(gf)
raw = (D / sys.argv[1]).read_text(encoding="utf-8")
chunks = re.split(r'^=+\s*FILE\s+(cg-\d+)(?:\.txt)?\s*=+\s*$', raw, flags=re.M)
if len(chunks) == 1: chunks = ["", sys.argv[2], raw]
P = lambda t: {int(m.group(1)): m.group(2).strip() for m in re.finditer(r'^(?:- |#+ )?\[(\d+)\] ?(.*?)(?=\n\n|\Z)', t, re.M | re.S)}
for i in range(1, len(chunks), 2):
    k, v = chunks[i], chunks[i + 1]
    en = (D / f"{k}.en.md").read_text(encoding="utf-8"); E, V = P(en), P(v)
    imgs, last = {}, 0
    for line in en.split("\n"):
        m = re.match(r'\[(\d+)\]', line)
        if m: last = int(m.group(1))
        elif line.startswith("!["): imgs.setdefault(last, []).append(line)
    out, probs = [f"# {k}", ""], []
    for n in sorted(E):
        e, t = E[n], gf.fix(V.get(n, "(THIẾU)"))
        if n not in V: probs.append(f"THIẾU {n}")
        for pre in ("## ", "# ", "- ", "> "):
            if e.startswith(pre) and not t.startswith(pre): t = pre + t.lstrip("#-> ").strip()
        if not t.strip(): continue
        out += [f"[{n}] {t}", ""]
        for im in imgs.get(n, []):
            if "creativecommons.org" not in im: out += [im, ""]
        ue, uv = set(re.findall(r'\]\((http[^)]+)\)', e)), set(re.findall(r'\]\((http[^)]+)\)', t))
        if ue != uv: probs.append(f"URL {n}: thiếu {ue - uv} thừa {uv - ue}")
        ne, nv = re.findall(r'\d+', re.sub(r'\(http[^)]+\)', '', e)), re.findall(r'\d+', re.sub(r'\(http[^)]+\)', '', t))
        if sorted(ne) != sorted(nv): probs.append(f"SỐ {n}: {ne} / {nv}")
        if len(e) > 80 and not (0.8 < len(t) / len(e) < 1.9): probs.append(f"ĐỘ DÀI {n}: {len(t)}/{len(e)}")
    (D / f"{k}.vi.md").write_text("\n".join(out).rstrip() + "\n", encoding="utf-8")
    print(k, f"{len(V)}/{len(E)} đoạn;", "; ".join(probs) or "không cảnh báo")
