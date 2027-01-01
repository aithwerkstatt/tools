"""Make the download files for a release: python3 offline.py <YYYY-MM-DD> <output folder>. Run build.py first.
Every release marked latest must contain all four files, because the pages link to releases/latest."""
import re,sys,pathlib
from urllib.parse import urljoin
day,out=sys.argv[1],pathlib.Path(sys.argv[2]);out.mkdir(parents=True,exist_ok=True)
for p in sorted(pathlib.Path().glob("*/index.html")):
    s=p.read_text(encoding="utf-8");d=p.parent.name
    url=re.search(r'<link rel="(?:canonical|alternate" hreflang="x-default)" href="([^"]+)"',s)[1]
    # a copy runs in English and loads no code from the net
    s=re.sub(r'<script src="\.\./sprache\.js"></script>\n?|<link rel="alternate" hreflang="[^>]*>\n?','',s)
    note=f'<!--fb--><p style="max-width:1080px;margin:0 auto;padding:16px max(5vw,16px) 32px;font:16px/1.5 system-ui,sans-serif">This is a copy from {day}. It does not update itself. <a style="color:inherit" href="{url}">Open the current version</a>, or use the link there to tell us what is missing or broken.</p><!--/fb-->'
    s,n=re.subn(r'<!--fb-->.*?<!--/fb-->',lambda m:note,s,flags=re.S)
    assert n==1,(d,n)
    s=re.sub(r'((?:href|src)=")((?:\.\.?/|[a-z][a-z-]*/)[^"]*)"',lambda m:f'{m[1]}{urljoin(url,m[2])}"',s)
    (out/f"{d}.html").write_text(s,encoding="utf-8");print(d,len(s))
