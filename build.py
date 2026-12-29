"""Set the owner once: python3 build.py <github-name> <repo>. Writes feedback links, landing page and sitemap."""
import sys,re,pathlib,html
from urllib.parse import quote
owner,repo=sys.argv[1:3]
base=f"https://{owner.lower()}.github.io/{repo}/" if repo.lower()!=f"{owner.lower()}.github.io" else f"https://{repo.lower()}/"
issues=f"https://github.com/{owner}/{repo}/issues/new?template=feedback.yml&title="
tools={"backup-ballast":("Backup Ballast","See what makes your Home Assistant backup so big. The file stays on your device."),
"thumb-recall":("Thumb Recall","Get forgotten controller buttons back into your thumbs after a long break from a game.")}
for d,(n,t) in tools.items():
    p=pathlib.Path(d,"index.html");s=p.read_text()
    s=re.sub(r'<!--fb-->.*?<!--/fb-->\n?','',s,flags=re.S)
    s=re.sub(r'<link rel="canonical"[^>]*>\n?|<meta name="description"[^>]*>\n?','',s)
    s=s.replace("</title>",f'</title>\n<link rel="canonical" href="{base}{d}/">\n<meta name="description" content="{html.escape(t)}">',1)
    bar=f'<!--fb--><p style="max-width:1080px;margin:0 auto;padding:16px max(5vw,16px) 32px;font:16px/1.5 system-ui,sans-serif">Something missing or broken? <a style="color:inherit" href="{html.escape(issues+quote(n+": "))}">Tell AITH on GitHub</a>. Needs a free GitHub account, and your message is public.</p><!--/fb-->\n'
    i=s.index("</main>") if d=="thumb-recall" and "</main>" in s else None
    i=s.rindex("</body>");s=s[:i]+bar+s[i:]
    p.write_text(s)
items="".join(f'<li><a href="{d}/">{n}</a><p>{t}</p></li>' for d,(n,t) in tools.items())
pathlib.Path("index.html").write_text(f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>AITH small tools</title><link rel="canonical" href="{base}"><meta name="description" content="Small free tools for one annoying problem each."><style>:root{{color-scheme:light dark}}body{{font:18px/1.5 system-ui,sans-serif;max-width:640px;margin:auto;padding:40px 16px}}h1{{line-height:1.1}}ul{{list-style:none;padding:0}}li{{border-top:1px solid #8886;padding:18px 0}}li a{{font-size:22px;font-weight:600;color:inherit}}li p{{margin:4px 0}}</style></head><body><h1>Small tools for one annoying problem each</h1><p>AITH is a new one-person workshop. We build with AI (Claude), and we say so: one AI builds, a second one checks, a human sets the rules. Everything here is free, no account. Independent, not made or endorsed by Home Assistant, any game or any console maker.</p><ul>{items}</ul></body></html>''')
pathlib.Path("sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+"".join(f"<url><loc>{base}{x}</loc></url>" for x in ["",*[d+"/" for d in tools]])+"</urlset>")
