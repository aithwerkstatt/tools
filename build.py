"""Set the owner once: python3 build.py <github-name> <repo>. Writes feedback links, landing page and sitemap."""
import sys,re,pathlib,html
from urllib.parse import quote
owner,repo=sys.argv[1:3]
base=f"https://{owner.lower()}.github.io/{repo}/" if repo.lower()!=f"{owner.lower()}.github.io" else f"https://{repo.lower()}/"
issues=f"https://github.com/{owner}/{repo}/issues/new?template=feedback.yml&title="
tools={"backup-ballast":("Backup Ballast","See what makes your Home Assistant backup so big. The file stays on your device."),
"thumb-recall":("Thumb Recall","Get forgotten controller buttons back into your thumbs after a long break from a game."),
"backup-homecoming":("Backup Homecoming","Ten questions: would your Home Assistant backup really bring your house back?"),
"issue-ferry":("Issue Ferry","Turn GitHub issues into a CSV file for Jira Cloud or Azure Boards. No account, no token.")}
# What people type into a search: page title and description
search={"backup-ballast":("Home Assistant backup too big? See what fills it | Backup Ballast","Free Home Assistant backup size analyzer. Open the .tar file in your browser, see the biggest files and apps, compare two backups. Nothing is uploaded."),
"thumb-recall":("Forgot the controls of a game? Free controller button trainer | Thumb Recall","Back after months and forgot the buttons? Type in the controls of your own game and practice them by tapping or with a controller. Free, no account."),
"backup-homecoming":("Would your Home Assistant backup restore? Two-minute check | Backup Homecoming","Free Home Assistant backup restore check. Answer ten questions and see what comes back on a new machine, what is lost and what to fix today. Nothing is sent."),
"issue-ferry":("Import GitHub issues into Jira with comments (free CSV) | Issue Ferry","Turn GitHub issues and comments into a CSV file for Jira Cloud or Azure Boards. Free, in your browser, no token. Import not yet tested in a real account.")}
guide="backup-ballast/why-is-my-backup-so-big/"
for d,(n,t) in tools.items():
    p=pathlib.Path(d,"index.html");s=p.read_text()
    s=re.sub(r'<!--fb-->.*?<!--/fb-->\n?','',s,flags=re.S)
    s=re.sub(r'<link rel="canonical"[^>]*>\n?|<meta name="description"[^>]*>\n?','',s)
    st,sd=search[d]
    s=re.sub(r'<title>.*?</title>',lambda m:f'<title>{html.escape(st)}</title>\n'+('' if pathlib.Path(d,"lang").is_dir() else f'<link rel="canonical" href="{base}{d}/">\n')+f'<meta name="description" content="{html.escape(sd)}">',s,count=1,flags=re.S)
    bar=f'<!--fb--><p style="max-width:1080px;margin:0 auto;padding:16px max(5vw,16px) 32px;font:16px/1.5 system-ui,sans-serif">Something missing or broken? <a style="color:inherit" href="{html.escape(issues+quote(n+": "))}">Tell AITH on GitHub</a>. Needs a free GitHub account, and your message is public.{' <a style="color:inherit" href="why-is-my-backup-so-big/" data-same-lang>Guide: why is my backup so big?</a>' if d=='backup-ballast' else ''}</p><!--/fb-->\n'
    i=s.index("</main>") if d=="thumb-recall" and "</main>" in s else None
    i=s.rindex("</body>");s=s[:i]+bar+s[i:]
    p.write_text(s)
items="".join(f'<li><a href="{d}/">{n}</a><p>{t}</p></li>' for d,(n,t) in tools.items())
pathlib.Path("index.html").write_text(f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="google-site-verification" content="cjeTGfL8Tw8PnW8cwYGSFA4y5Crs81Wdcms_cFAz3oY"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Free small tools: Home Assistant backups, game controls, GitHub issues to Jira | AITH</title><link rel="canonical" href="{base}"><meta name="description" content="Small free tools for one annoying problem each."><style>:root{{color-scheme:light dark}}body{{font:18px/1.5 system-ui,sans-serif;max-width:640px;margin:auto;padding:40px 16px}}h1{{line-height:1.1}}ul{{list-style:none;padding:0}}li{{border-top:1px solid #8886;padding:18px 0}}li a{{font-size:22px;font-weight:600;color:inherit}}li p{{margin:4px 0}}</style></head><body><h1>Small tools for one annoying problem each</h1><p>AITH is a new one-person workshop. We build with AI (Claude), and we say so: one AI builds, a second one checks, a human sets the rules. Everything here is free, no account. Independent, not made or endorsed by Home Assistant, any game, any console maker, GitHub, Atlassian or Microsoft.</p><ul>{items}<li><a href="{guide}">Why is my Home Assistant backup so big?</a><p>A short guide: how to look inside by hand, with or without our tool.</p></li></ul></body></html>''')
# pages that have language files get one sitemap entry per language
def entry(x):
    langs=sorted(f.stem for f in pathlib.Path(x or ".","lang").glob("*.js")) if x else []
    if not langs: return f"<url><loc>{base}{x}</loc></url>"
    urls={"en":base+x,**{{"pt":"pt-BR"}.get(l,l):f"{base}{x}?lang={l}" for l in langs},"x-default":base+x}
    alt="".join(f'<xhtml:link rel="alternate" hreflang="{l}" href="{u}"/>' for l,u in urls.items())
    return "".join(f"<url><loc>{u}</loc>{alt}</url>" for l,u in urls.items() if l!="x-default")
pathlib.Path("sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">'+"".join(entry(x) for x in ["",*[d+"/" for d in tools],guide])+"</urlset>")
