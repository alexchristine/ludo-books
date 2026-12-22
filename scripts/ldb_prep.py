"""Chuẩn bị The Level Design Book để dịch: thứ tự trang theo llms.txt, rút gọn ảnh và link thành mã (IMGn, Ln), chia phần <= 3000 từ."""
import re, json, html, pathlib
R = pathlib.Path(__file__).resolve().parents[1] / 'translations/level-design-book'; SRC = R/'src'; OUT = R; OUT.mkdir(exist_ok=True)
SKIP = {'master.md','appendix/resources/formats.md','appendix/resources/formats/fgd.md','appendix/resources/formats/map.md','appendix/resources/formats/mdl.md',
        'appendix/resources/quake/how-to-package.md','appendix/license.md'}
order = []
def walk(f):
    for line in (R/f).read_text().splitlines():
        m = re.search(r'\]\((https://book\.leveldesignbook\.com/([^)]*))\)', line)
        if not m: continue
        u, rel = m.group(1), m.group(2)
        if rel.endswith('llms.txt'):
            f2 = 'llms-' + rel.split('/')[0] + '.txt'
            if (R/f2).exists(): walk(f2)
            continue
        depth = (len(line) - len(line.lstrip())) // 2
        if rel not in [o[0] for o in order]: order.append((rel, depth))
walk('llms.txt')
# phụ lục không nằm trong llms chính: thêm cuối
for rel in sorted(p.relative_to(SRC).as_posix() for p in SRC.rglob('*.md')):
    if rel not in [o[0] for o in order]: order.append((rel, 1))
IM, LK = {}, {}
def shrink(t):
    t = re.sub(r'^> For the complete documentation index.*\n', '', t)
    t = t.replace('&#x20;', ' ').replace('&amp;', '&')
    def fig(m):
        blk = m.group(0)
        src = re.search(r'src="([^"]+)"', blk); cap = re.search(r'<figcaption>(.*?)</figcaption>', blk, re.S)
        k = f'IMG{len(IM)+1}'; IM[k] = {'src': html.unescape(src.group(1)) if src else '', 'cap_en': cap.group(1).strip() if cap else ''}
        c = re.sub(r'<a href="([^"]+)">(.*?)</a>', lambda a: f'[{a.group(2)}]({lk(a.group(1))})', cap.group(1)) if cap else ''
        c = re.sub(r'</?p>', '', c).strip()
        return f'![{c}]({k})'
    t = re.sub(r'<figure>.*?</figure>', fig, t, flags=re.S)
    def md_img(m):
        if re.fullmatch(r'(IMG|L)\d+', m.group(2)): return m.group(0)
        k = f'IMG{len(IM)+1}'; IM[k] = {'src': m.group(2).replace('\\&', '&'), 'cap_en': m.group(1)}
        return f'![{m.group(1)}]({k})'
    t = re.sub(r'!\[([^\]]*)\]\(([^)]+)\)', md_img, t)
    t = re.sub(r'(?<!!)\[([^\]]*)\]\((https?://[^)\s]+|/[^)\s]*)\)', lambda m: f'[{m.group(1)}]({lk(m.group(2))})', t)
    return t
def lk(u):
    for k, v in LK.items():
        if v == u: return k
    k = f'L{len(LK)+1}'; LK[k] = u; return k
pages = []
for rel, depth in order:
    if rel in SKIP: continue
    p = SRC/rel
    if not p.exists(): continue
    t = shrink(p.read_text())
    words = len(re.sub(r'\(\w+\)', '', t).split())
    if words < 40: continue   # trang trống / stub
    pages.append({'rel': rel, 'depth': depth, 'text': t.strip(), 'words': words})
# chia phần
parts, cur, cw = [], [], 0
def flush():
    global cur, cw
    if cur: parts.append(cur); cur, cw = [], 0
for pg in pages:
    blocks = [pg['text']] if pg['words'] <= 3000 else re.split(r'\n(?=## )', pg['text'])
    for i, b in enumerate(blocks):
        w = len(b.split())
        if cw + w > 3000: flush()
        cur.append(f"<<<PAGE {pg['rel']}{'' if i == 0 else ' (tiếp)'}>>>\n{b}"); cw += w
flush()
for i, pt in enumerate(parts, 1):
    (OUT/f'ldb-{i:02d}.txt').write_text('\n\n'.join(pt) + '\n')
json.dump({'images': IM, 'links': LK, 'pages': [{k: v for k, v in p.items() if k != 'text'} for p in pages]}, open(R/'meta.json', 'w'), ensure_ascii=False, indent=1)
print(len(pages), 'trang;', len(parts), 'phần;', len(IM), 'ảnh;', len(LK), 'link;', sum(p['words'] for p in pages), 'từ')
