"""Chuẩn bị Game Balance Concepts (Ian Schreiber, 2010, CC BY 3.0) để dịch bằng Antigravity.
Nguồn: src.json (WordPress API). Ra: level-NN.en.md (đánh số đoạn [n]) và gbc-NN.txt (phần <= 3000 từ)."""
import json, re, subprocess, pathlib
T = pathlib.Path(__file__).resolve().parents[1] / 'translations/game-balance-concepts'
posts = sorted(json.load(open(T/'src.json'))['posts'], key=lambda p: p['date'])
posts = [p for p in posts if p['title'].startswith('Level') or p['title'].startswith('What is')]
parts, cur, cw = [], [], 0
for n, p in enumerate(posts):
    html = re.sub(r'<img[^>]*src="(https://gamebalanceconcepts[^"?]+)[^>]*>', r'<p>IMGSRC \1</p>', p['content'])
    html = re.sub(r"<img[^>]*class='wp-smiley[^>]*alt='([^']*)'[^>]*>", r'\1', html)
    html = re.sub(r'<span[^>]*>|</span>', '', html)
    md = subprocess.run(['pandoc', '-f', 'html', '-t', 'gfm-raw_html', '--wrap=none'], input=html, capture_output=True, text=True).stdout
    md = md.replace('\\$', '$')
    md = re.sub(r'^IMGSRC (\S+)$', r'![](\1)', md, flags=re.M)
    k = 0; out = []
    for line in md.split('\n'):
        m = re.match(r'^(\s*(?:[-*]|\d+\.)\s+)(.*)$', line)
        if m and m.group(2).strip(): k += 1; out.append(f'{m.group(1)}[{k}] {m.group(2)}'); continue
        if line.strip() and not line.startswith(('![', ' ', '\t')) and (not out or not out[-1].strip()): k += 1; out.append(f'[{k}] {line}'); continue
        out.append(line)
    body = '\n'.join(out).strip()
    title = p['title'].replace('&#8217;', '’')
    doc = f"# {title}\n\nNguồn: {p['URL']} (Ian Schreiber, CC BY 3.0)\n\n{body}\n"
    (T/f'level-{n:02d}.en.md').write_text(doc)
    # chia phần theo khối
    blocks = doc.split('\n\n')
    for b in blocks:
        w = len(b.split())
        if cw + w > 3000 and cur: parts.append('\n\n'.join(cur)); cur, cw = [], 0
        if not cur: cur.append(f'<<<LEVEL {n:02d}{"" if b.startswith("# ") else " (tiếp)"}>>>')
        cur.append(b); cw += w
    parts.append('\n\n'.join(cur)); cur, cw = [], 0
    print(n, title, k, 'đoạn', len(doc.split()), 'từ')
for i, pt in enumerate(parts, 1): (T/f'gbc-{i:02d}.txt').write_text(pt + '\n')
print(len(parts), 'phần')
