"""Lấy một bài Game Design Concepts, đánh số đoạn. Dùng: python3 gdc_extract.py <url> <out.md>"""
import re, html, sys, urllib.request
url, out = sys.argv[1], sys.argv[2]
s = urllib.request.urlopen(url).read().decode('utf-8')
title = html.unescape(re.sub(r'<[^>]+>', '', re.search(r'<title>(.*?)</title>', s, re.S).group(1))).split(' | ')[0].split(' « ')[0].strip()
i = s.index('class="entry"'); j = s.find('<div id="jp-post-flair', i)
body = re.sub(r'<script.*?</script>', '', s[i:j], flags=re.S)
blocks = [(m.group(1) or 'img', m.group(2) or m.group(0)) for m in re.finditer(r'<(p|h[1-6]|li|blockquote|table)[^>]*>(.*?)</\1>|<img[^>]*>', body, re.S)]
outp = []
imgs = len(re.findall(r'<img', body))
for tag, t in blocks:
    ims = [f'![]({x})' for x in re.findall(r'<img[^>]*src="([^"?]+)', t) if 'pixel.wp.com' not in x]
    if tag == 'img': outp += ims; continue
    t = re.sub(r'<img[^>]*>', '', t)
    if not re.sub(r'<[^>]+>', '', t).strip(): outp += ims; continue
    t = re.sub(r'<a [^>]*href="([^"]+)"[^>]*>(.*?)</a>', r'[\2](\1)', t, flags=re.S)
    t = re.sub(r'<(em|i)>(.*?)</\1>', r'*\2*', t, flags=re.S)
    t = re.sub(r'<(strong|b)>(.*?)</\1>', r'**\2**', t, flags=re.S)
    t = html.unescape(re.sub(r'<[^>]+>', '', t)).strip()
    if not t: continue
    outp.append({'li': '- ', 'h2': '## ', 'h3': '### '}.get(tag, '') + t)
    outp += ims
lines, k = [], 0
for p in outp:
    if p.startswith('!['): lines.append(p)
    else: k += 1; lines.append(f'[{k}] {p}')
num = '\n\n'.join(lines)
open(out, 'w', encoding="utf-8").write(f'# {title}\n\nNguồn: {url} (Ian Schreiber, CC BY 3.0)\n\n{num}\n')
print(title, k, sum(len(p.split()) for p in outp), 'imgs:', imgs)
