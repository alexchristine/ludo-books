"""Ghép bản dịch Gemini (raw/gemini-level-NN.md) với bản gốc (level-NN.en.md) thành level-NN.vi.md và kiểm tra tự động.
Dùng: python3 gdc_finalize.py NN"""
import re, sys, pathlib
n = int(sys.argv[1]); D = pathlib.Path(__file__).resolve().parents[1] / 'translations/game-design-concepts'
en = (D / f'level-{n:02d}.en.md').read_text(); raw = (D / f'raw/gemini-level-{n:02d}.md').read_text()
def paras(t):
    out = {}
    for m in re.finditer(r'^(?:- |#+ )?\[(\d+)\] ?(.*?)(?=\n\n|\n(?:- |#+ )?\[\d+\]|\Z)', t, re.M | re.S):
        out[int(m.group(1))] = m.group(2).strip()
    return out
E, V = paras(en), paras(raw)
url = re.search(r'^Nguồn: (\S+)', en, re.M).group(1)
title_en = en.split('\n', 1)[0][2:].strip()
title_vi = re.search(r'^#\s*(.+)$', raw, re.M).group(1).strip()
# hình: ảnh đứng sau đoạn [k]
imgs, last = {}, 0
for line in en.split('\n'):
    m = re.match(r'(?:- |#+ )?\[(\d+)\]', line)
    if m: last = int(m.group(1))
    elif line.startswith('!['): imgs.setdefault(last, []).append(line)
def fix(t):
    for a, b in [('khóa', 'khoá'), ('Khóa', 'Khoá'), ('hóa', 'hoá'), ('Hóa', 'Hoá'), ('tùy', 'tuỳ'), ('Tùy', 'Tuỳ'), ('thúy', 'thuý'), ('hòa', 'hoà'), ('Hòa', 'Hoà'), ('họa', 'hoạ'), ('Họa', 'Hoạ'), ('thỏa', 'thoả'), ('xóa', 'xoá'), ('Xóa', 'Xoá'), ('lòa', 'loà'), ('tòa', 'toà'), ('khỏe', 'khoẻ'), ('quý', 'quý')]:
        t = t.replace(a, b)
    return t
out = [f'# {title_vi}', '',
       f'Nguyên tác: *Game Design Concepts*, {title_en}, Ian Schreiber, 2009. {url} · Giấy phép CC BY 3.0. Bản dịch tiếng Việt: Ludo School (Gemini dịch, Claude đối chiếu và biên tập), cùng giấy phép CC BY 3.0.', '']
probs = []
for k in sorted(E):
    e, v = E[k], V.get(k)
    if v is None: probs.append(f'THIẾU đoạn {k}'); v = '(THIẾU)'
    v = fix(v)
    if re.fullmatch(r'\*\*[^*]+\*\*', e):  # tiêu đề mục
        v = '## ' + v.strip('*# ').strip()
    elif v.startswith('## ') is False and e.startswith('- ') and not v.startswith('- '):
        v = '- ' + v
    out += [f'[{k}] {v}', '']
    for im in imgs.get(k, []): out += [im, '']
    ue, uv = set(re.findall(r'\]\((http[^)]+)\)', e)), set(re.findall(r'\]\((http[^)]+)\)', v))
    if ue != uv: probs.append(f'URL đoạn {k}: thiếu {ue - uv} thừa {uv - ue}')
    ne, nv = re.findall(r'\d+', re.sub(r'\(http[^)]+\)', '', e)), re.findall(r'\d+', re.sub(r'\(http[^)]+\)', '', v))
    if sorted(ne) != sorted(nv): probs.append(f'SỐ đoạn {k}: {ne} / {nv}')
    le, lv = len(e), len(v)
    if le > 80 and not (0.85 < lv / le < 1.9): probs.append(f'ĐỘ DÀI đoạn {k}: {lv}/{le}')
extra = set(V) - set(E)
if extra: probs.append(f'Đoạn thừa: {sorted(extra)}')
(D / f'level-{n:02d}.vi.md').write_text('\n'.join(out).rstrip() + '\n')
print(f'Level {n}: {len(E)} đoạn gốc, {len(V)} đoạn dịch, {sum(len(x) for x in imgs.values())} hình')
print('\n'.join(probs) or 'Không có cảnh báo')
