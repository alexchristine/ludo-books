# Trích nội dung Open Design Now từ opendesignnow.org (trang đã tải về /tmp/odn/raw-NN.html) thành /tmp/odnw/pages.json.
import re,html,subprocess,json,sys
src=open('/tmp/odn.html',encoding='utf-8',errors='replace').read()
items=re.findall(r'<a[^>]+href="(index[^"]*p=\d+\.html)"[^>]*>(.*?)</a>',src,re.S)
seen=[]
for h,t in items:
    if h not in [x[0] for x in seen]: seen.append((h,html.unescape(re.sub(r'\s+',' ',re.sub('<[^>]+>',' ',t))).strip()))
out=[]
for i,(h,t) in enumerate(seen):
    s=open(f'/tmp/odn/raw-{i:02d}.html',encoding='utf-8',errors='replace').read()
    m=re.search(r'<div class="entry-content">(.*?)<div class="entry-utility">',s,re.S)
    c=m.group(1)
    c=re.sub(r'<a [^>]*href="[^"]*/tag/[^"]*"[^>]*>\s*([A-ZÀ-Ý0-9 &’\'\-\.:≠/()]+)\s*</a>','',c)  # chú dẫn lề viết hoa
    c=re.sub(r'<(img|figure)[^>]*>(.*?</figure>)?','',c,flags=re.S)
    c=re.sub(r'<div[^>]*wp-caption[^>]*>.*?</div>','',c,flags=re.S)
    md=subprocess.run(['pandoc','-f','html','-t','gfm-raw_html','--wrap=none'],input=c,capture_output=True,text=True).stdout
    md=re.sub(r'\[([^\]]+)\]\(index[^)]*\)',r'\1',md)
    md=re.sub(r'<sup>\s*(\d+)\s*</sup>',r'^\1^',md); md=re.sub(r'</?sup>','',md)
    md=re.sub(r'<[^>]+>','',md); md=re.sub(r'\n{3,}','\n\n',md).strip()
    kind='article' if i<21 else ('case' if i<41 else 'index')
    out.append({'i':i,'kind':kind,'title':t,'md':md,'words':len(md.split())})
json.dump(out,open('/tmp/odnw/pages.json','w'),ensure_ascii=False,indent=1)
for o in out: print(o['i'],o['kind'],o['words'],o['title'][:50])
print(sum(o['words'] for o in out))
