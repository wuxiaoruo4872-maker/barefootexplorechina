import json, pathlib, datetime
from html.parser import HTMLParser
class Meta(HTMLParser):
    def __init__(self): super().__init__(); self.data={}
    def handle_starttag(self,tag,attrs):
        a=dict(attrs); n=a.get('name','')
        if tag=='meta' and n.startswith('barefoot:'): self.data[n[9:]]=a.get('content','')
rows=[]
for p in pathlib.Path('.').glob('article-*.html'):
    if p.name=='article-template.html': continue
    m=Meta(); m.feed(p.read_text(encoding='utf-8')); d=m.data
    for k in ('title','category','date','summary','cover'):
        if not d.get(k): raise ValueError(f'{p}: missing {k}')
    datetime.date.fromisoformat(d['date'])
    if d['category'] not in ('Food','Culture','Outdoors','Travel Tips'): raise ValueError(f'{p}: invalid category')
    rows.append(dict(d,url=p.name))
rows.sort(key=lambda d:(d['date'],d['url']),reverse=True)
pathlib.Path('articles.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
