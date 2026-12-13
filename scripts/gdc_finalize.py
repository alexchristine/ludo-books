"""Ghép bản dịch Gemini (raw/gemini-level-NN.md) với bản gốc (level-NN.en.md) thành level-NN.vi.md và kiểm tra tự động.
Dùng: python3 gdc_finalize.py NN"""
import re, sys, pathlib, urllib.parse
n = int(sys.argv[1]); D = pathlib.Path(__file__).resolve().parents[1] / 'translations/game-design-concepts'
en = (D / f'level-{n:02d}.en.md').read_text(encoding="utf-8"); raw = (D / f'raw/gemini-level-{n:02d}.md').read_text(encoding="utf-8")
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
    t = re.sub(r'\(https://www\.google\.com/search\?q=([^)\s]+)\)', lambda m: '(' + urllib.parse.unquote(m.group(1)) + ')', t)  # Gemini đổi link mailto thành link tìm kiếm khi chép
    for a, b in [('khóa', 'khoá'), ('Khóa', 'Khoá'), ('hóa', 'hoá'), ('Hóa', 'Hoá'), ('tùy', 'tuỳ'), ('Tùy', 'Tuỳ'), ('thúy', 'thuý'), ('hòa', 'hoà'), ('Hòa', 'Hoà'), ('họa', 'hoạ'), ('Họa', 'Hoạ'), ('thỏa', 'thoả'), ('xóa', 'xoá'), ('Xóa', 'Xoá'), ('lòa', 'loà'), ('tòa', 'toà'), ('khỏe', 'khoẻ'), ('quý', 'quý'), ('tựa game', 'game'), ('Tựa game', 'Game'), ('mỹ cảm', 'thẩm mỹ'), ('Mỹ cảm', 'Thẩm mỹ'), ('Thông báo của khoá học', 'Thông báo khoá học'), ('Black Diamond', 'Kim cương đen'), ('Blue Square', 'Ô vuông xanh dương'), ('Green Circle', 'Vòng tròn xanh lá'), ('*Chess*', 'cờ vua'), ('*Basketball*', 'bóng rổ'), ('*Go*', 'cờ vây')]:
        t = t.replace(a, b)
    t = re.sub(r'(^|[.!?:]\s+|- )(cờ|bóng) ', lambda m: m.group(1) + m.group(2).capitalize() + ' ', t)
    return t
out = [f'# {title_vi}', '',
       f'Nguyên tác: *Game Design Concepts*, {title_en}, Ian Schreiber, 2009. {url} · Giấy phép CC BY 3.0. Bản dịch tiếng Việt: Ludo School, cùng giấy phép CC BY 3.0.', '']
probs = []
SKIP = ['snidelywhiplash', 'magiccards']
ALT = {'greencircle': 'Vòng tròn xanh lá: mức dễ', 'bluesquare': 'Ô vuông xanh dương: mức vừa', 'blackdiamond': 'Kim cương đen: mức khó',
       'woodpawns': 'Quân cờ gỗ', 'storylinear': 'Sơ đồ cốt truyện tuyến tính', 'storybranching': 'Sơ đồ cốt truyện phân nhánh', 'storyparallel': 'Sơ đồ cốt truyện song song', 'storythreaded': 'Sơ đồ cốt truyện đan tuyến', 'storydynamic': 'Sơ đồ cốt truyện động', 'czikszentmihalyi': 'Biểu đồ dòng chảy của Csikszentmihalyi: thử thách so với kỹ năng', 'skiingsymbols': 'Ba ký hiệu độ khó trên đường trượt tuyết: vòng tròn xanh lá (dễ), ô vuông xanh dương (vừa), kim cương đen (khó)'}
for k in sorted(E):
    e, v = E[k], V.get(k)
    if v is None: probs.append(f'THIẾU đoạn {k}'); v = '(THIẾU)'
    v = fix(v)
    if re.fullmatch(r'\*\*[^*]+\*\*', e):  # tiêu đề mục
        v = '## ' + v.strip('*# ').strip()
    elif v.startswith('## ') is False and e.startswith('- ') and not v.startswith('- '):
        v = '- ' + v
    out += [f'[{k}] {v}', '']
    for im in imgs.get(k, []):
        if any(x in im for x in SKIP): continue  # ảnh nhân vật có bản quyền riêng, không thuộc CC BY của bài
        for key, alt in ALT.items():
            if key in im: im = im.replace('![]', f'![{alt}]')
        out += [im, '']
    ue, uv = set(re.findall(r'\]\((http[^)]+)\)', e)), set(re.findall(r'\]\((http[^)]+)\)', v))
    if ue != uv: probs.append(f'URL đoạn {k}: thiếu {ue - uv} thừa {uv - ue}')
    ne, nv = re.findall(r'\d+', re.sub(r'\(http[^)]+\)', '', e)), re.findall(r'\d+', re.sub(r'\(http[^)]+\)', '', v))
    if sorted(ne) != sorted(nv): probs.append(f'SỐ đoạn {k}: {ne} / {nv}')
    le, lv = len(e), len(v)
    if le > 80 and not (0.85 < lv / le < 1.9): probs.append(f'ĐỘ DÀI đoạn {k}: {lv}/{le}')
extra = set(V) - set(E)
if extra: probs.append(f'Đoạn thừa: {sorted(extra)}')
(D / f'level-{n:02d}.vi.md').write_text('\n'.join(out).rstrip() + '\n', encoding="utf-8")
print(f'Level {n}: {len(E)} đoạn gốc, {len(V)} đoạn dịch, {sum(len(x) for x in imgs.values())} hình')
print('\n'.join(probs) or 'Không có cảnh báo')
rv = D / f'review-level-{n:02d}.md'
if not rv.exists():
    rv.write_text(f'''# Biên bản soát Level {n} (13/12/2026)

Bản dịch: Gemini (1 lượt, theo bảng thuật ngữ). Đối chiếu và biên tập: Claude. Bản thô của Gemini: `raw/gemini-level-{n:02d}.md`; bản đã ghép và sửa: `level-{n:02d}.vi.md` (dựng bằng `scripts/gdc_finalize.py {n}`).

Kiểm tra tự động: {len(V)}/{len(E)} đoạn; {sum(len(x) for x in imgs.values())} hình lấy lại từ bản gốc; cảnh báo: {'; '.join(probs) or 'không có'}.

Sửa tự động: chính tả "khoá/hoá/tuỳ", "tựa game" → "game", "mỹ cảm" → "thẩm mỹ", tiêu đề mục theo bản gốc.

## Ghi chú đối chiếu
''', encoding="utf-8")
