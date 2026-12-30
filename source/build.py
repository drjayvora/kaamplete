#!/usr/bin/env python3
"""Builds the Kaamplete website. Run: python3 source/build.py  (needs: pip install markdown)
Domain change: edit BASE and ROOT below, then run again."""
import html,json,os,re,sys,pathlib,datetime,shutil
import markdown
H=pathlib.Path(__file__).resolve().parent;sys.path.insert(0,str(H))
from services import S,I,T,ico
import covers
from pages import PG
OUT=pathlib.Path(os.environ.get('OUT',H.parent))
BASE='https://drjayvora.github.io/kaamplete/';ROOT='/kaamplete/'
import urllib.parse
WA='https://wa.me/919653212225?text='+urllib.parse.quote('Hi Dr Jay, I found you on the Kaamplete website. I would like to talk about automating some of our work.')
FORM_KEY='154c8a79-7ee5-4ad3-af45-bece2090129f'  # Web3Forms access key (made to be public). Empty: the form opens the visitor's email app.
DAY=datetime.date(2026,12,30);MAIL='jayhvora@hotmail.com';LI='https://www.linkedin.com/in/jayhvora'
e=html.escape
import hashlib
VER=hashlib.md5(b''.join((H/f).read_bytes() for f in('base.css','extra.css','site.js','demo.js'))).hexdigest()[:8]
CH='<svg viewBox="0 0 12 8" aria-hidden="true"><path d="M1.500 1.500L6 6l4.500-4.500"/></svg>'
LOGO=(H/'logo.svg').read_text()
BYS={s[0]:s for s in S}
def rail(steps):
    n=len(steps);return f'<ol class="rail4" style="--n:{n}">'+''.join(f'<li data-at="{i}"><i aria-hidden="true">{T if i==n else i}</i><b>{a}</b><span>{b}</span></li>' for i,(a,b) in enumerate(steps,1))+'</ol>'
# ---------- diagrams used inside articles
def fig(kind,title,body):
    q=lambda t:re.sub(r"(\w)'(\w)",r'\1’\2',re.sub(r'"([^"]*)"',r'“\1”',t))
    title,body=q(title),q(body)
    rows=[r.strip() for r in body.strip().splitlines() if r.strip()];note='';out=[]
    for r in rows:
        if r.startswith('note:'):note=f'<p class="note">{r[5:].strip()}</p>'
        else:out.append([c.strip() for c in r.split('|')])
    cap=f'<figcaption>{title}</figcaption>'
    if kind=='flow':return f'<figure class="fig play" data-n="{len(out)}">{cap}{rail(out)}{note}</figure>'
    if kind=='bars':return f'<figure class="fig play" data-n="1">{cap}<div class="hb">'+''.join(f'<div><span>{a}</span><b>{v.split(";")[1] if ";" in v else v+"%"}</b><u style="--v:{v.split(";")[0]}%'+(';--c:#8fb9ea' if len(x) else '')+'"></u></div>' for a,v,*x in out)+f'</div>{note}</figure>'
    if kind=='compare':
        a,b=out[0];return f'<figure class="fig">{cap}<div class="cmp">'+''.join(f'<div><b>{h}</b><ul>'+''.join(f'<li>{r[i]}</li>' for r in out[1:])+'</ul></div>' for i,h in enumerate((a,b)))+f'</div>{note}</figure>'
    if kind=='matrix':return f'<figure class="fig">{cap}<div class="mx">'+''.join(f'<div{" class=best" if len(x) else ""}><b>{a}</b>{b}</div>' for a,b,*x in out)+f'</div>{note}</figure>'
    if kind=='fork':
        ar='<svg class="ico" viewBox="0 0 28 12" aria-hidden="true"><path d="M2 6h23M20 1.500L25 6l-5 4.500"/></svg>'
        return f'<figure class="fig">{cap}<div class="fork">'+''.join(f'<div><span>{a}</span>{ar}<span>{b}</span></div>' for a,b in out)+f'</div>{note}</figure>'
    raise SystemExit('unknown figure '+kind)
def load():
    ps=[]
    for f in sorted((H/'posts').glob('*.md')):
        head,body=f.read_text().split('\n---\n',1);m=dict(l.split(': ',1) for l in head.replace("'",'’').strip().splitlines())
        m['slug']=f.stem.split('-',1)[1];m['n']=int(f.stem.split('-')[0])
        body,src=body.split('\n## Sources\n') if '\n## Sources\n' in body else (body,'')
        figs=[]
        def keep(x):figs.append(fig(x[1],x[2].strip(),x[3]));return f'\n\nFIG{len(figs)-1}FIG\n\n'
        m['words']=len(re.sub(r':::|\|','',body).split())
        body=re.sub(r'^::: (\w+) (.+?)\n(.*?)^:::$',keep,body,flags=re.S|re.M)
        h=markdown.markdown(body,extensions=['smarty']);h=re.sub(r'<p>FIG(\d+)FIG</p>',lambda x:figs[int(x[1])],h)
        m['html']=re.sub(r'href="s:([\w-]+)"',r'href="../../services/\1/"',re.sub(r'href="b:([\w-]+)"',r'href="../\1/"',h))
        m['src']=markdown.markdown(src.strip(),extensions=['smarty']) if src else '';ps.append(m)
    return ps
def page(path,title,desc,body,cur='',crumbs=None,img='og.png',alt='Kaamplete: the busywork runs itself',typ='website',ld=None,js='',noindex=False,cls=''):
    R='../'*path.count('/') if path!='404' else ROOT
    url=BASE+('' if path in('','404') else path)
    at=lambda k:' aria-current="page"' if cur==k else ''
    mi=''.join(f'<li><a href="{R}services/{s[0]}/">{ico(I[s[2]])}<b>{s[1]}</b><small>{s[3]}</small></a></li>' for s in S)
    g=[]
    if path=='':g=GRAPH
    if crumbs:g=[{"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":i+1,"name":n,"item":BASE+p} for i,(n,p) in enumerate([('Home','')]+crumbs)]}]
    g=g+(ld or [])
    lds=f'<script type="application/ld+json">{json.dumps({"@context":"https://schema.org","@graph":g},ensure_ascii=False)}</script>' if g else ''
    fs=''.join(f'<li><a href="{R}services/{s[0]}/">{s[1]}</a></li>' for s in S)
    d=f'''<!DOCTYPE html>
<html lang="en-IN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<script>document.documentElement.classList.add('js')</script>
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
{'<meta name="robots" content="noindex">' if noindex else f'<link rel="canonical" href="{url}">'}
<meta property="og:type" content="{typ}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{BASE}{img}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{e(alt)}">
<meta property="og:site_name" content="Kaamplete">
<meta property="og:locale" content="en_IN">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#ffffff">
<link rel="icon" href="{R}icon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="{R}apple-touch-icon.png">
<link rel="alternate" type="application/rss+xml" title="Kaamplete blog" href="{R}feed.xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:opsz,wght@14..32,400;14..32,500;14..32,600&display=swap">
<link rel="stylesheet" href="{R}assets/site.css?v={VER}">
{lds}
</head>
<body{f' class="{cls}"' if cls else ''}>
<a class="skip" href="#main">Skip to content</a>
<header><div class="wrap">
<a class="home" href="{R}">{LOGO}</a>
<button class="burger" type="button" aria-expanded="false" aria-controls="nav" aria-label="Menu"><i></i><i></i></button>
<nav id="nav" aria-label="Main">
<div class="has"><a href="{R}services/"{at('services')}>Services</a><button type="button" aria-expanded="false" aria-controls="menu" aria-label="Show all services">{CH}</button>
<div class="menu" id="menu"><div class="wrap"><ul>{mi}</ul><a class="all" href="{R}services/">See all services</a></div></div></div>
<a href="{R}about/"{at('about')}>About</a>
<a href="{R}blog/"{at('blog')}>Blog</a>
<a class="cta" href="{R}contact/"{at('contact')}>Contact</a>
</nav></div></header>
<main id="main">
{body.replace('{R}',R)}
</main>
<footer><div class="wrap">
<div>{LOGO}<p>Digital transformation and AI automation for companies, by Dr Jay Vora.</p></div>
<div><h2>Services</h2><ul class="two">{fs}</ul></div>
<div><h2>Kaamplete</h2><ul><li><a href="{R}about/">About</a></li><li><a href="{R}blog/">Blog</a></li><li><a href="{R}contact/">Contact</a></li><li><a href="{LI}" target="_blank" rel="noopener">LinkedIn</a></li></ul></div>
<p class="base">Mumbai, India</p>
</div></footer>
<script src="{R}assets/site.js?v={VER}" defer></script>
{f'<script src="{R}assets/{js}?v={VER}" defer></script>' if js else ''}
</body>
</html>
'''
    if path=='404':(OUT/'404.html').write_text(d);return
    (OUT/path).mkdir(parents=True,exist_ok=True);(OUT/path/'index.html').write_text(d)
def band(h='What would you hand over first?',p='Tell me the task that eats your week. I will say whether it is worth automating.'):
    return f'<section class="contact"><div class="wrap"><h2>{h}</h2><p>{p}</p><p style="margin-top:28px"><a class="btn" href="{{R}}contact/">Tell me about it</a></p></div></section>'
BIZ="Kaamplete helps companies go digital with AI automation, ERP, CRM, HR, e-learning and custom apps your team will use. By Dr Jay Vora, Mumbai, India."
GRAPH=[{"@type":"WebSite","@id":BASE+"#site","url":BASE,"name":"Kaamplete","inLanguage":"en-IN","publisher":{"@id":BASE+"#business"}},
{"@type":"ProfessionalService","@id":BASE+"#business","name":"Kaamplete","url":BASE,"description":BIZ,"image":BASE+"og.png","logo":BASE+"apple-touch-icon.png","email":MAIL,"address":{"@type":"PostalAddress","addressLocality":"Mumbai","addressCountry":"IN"},"founder":{"@id":BASE+"#jay"},"knowsAbout":["Digital transformation","AI automation"]+[s[1] for s in S],"makesOffer":[{"@type":"Offer","itemOffered":{"@type":"Service","name":s[1],"url":BASE+"services/"+s[0]+"/"}} for s in S]},
{"@type":"Person","@id":BASE+"#jay","name":"Dr Jay Vora","jobTitle":"Founder","url":BASE+"about/","image":BASE+"jay-vora.jpg","worksFor":{"@id":BASE+"#business"},"sameAs":[LI]}]
P=load();BYP={p['slug']:p for p in P}
def tile(p,lead=False):
    img=f'<img src="{{R}}blog/{p["slug"]}/cover.svg" width="1200" height="675" alt="" loading="{"eager" if lead else "lazy"}">'
    return f'<li data-c="{p["cat"]}"{" class=lead1 data-lead" if lead else ""}><a href="{{R}}blog/{p["slug"]}/">{img}<div><h3>{p["title"]}</h3>{"<p>"+p["desc"]+"</p>" if lead else ""}<small>{mins(p)} min read</small></div></a></li>'
mins=lambda p:max(2,round(p['words']/220))
# ---------- home
old=(H/'home.html').read_text()
hero=old[old.index('<div class="hero">'):old.index('<section id="services">')].replace('href="#contact"','href="{R}contact/"')
serv=old[old.index('<section id="services">'):old.index('<section id="about"')]
hero=re.sub(r'<p class="lead">.*?</p>','<p class="lead">AI automation for growing companies. Your team keeps the decisions.</p>',hero)
top=serv[serv.index('<ul class="bento">'):serv.index('</ul>\n<ul class="bento rail"')]
top=re.sub(r'<ul class="kinds">.*?</ul>','',top,flags=re.S)
for n,t in(('Process automation','Scattered steps become one flow.'),('AI assistants','They draft. You decide.'),('Learning and training','Portals, live training and AI-made lessons for your team.')):
    k=next(x[0] for x in S if x[1]==n)
    top,c=re.subn(f'<h3>{n}</h3><p>.*?</p>',f'<h3><a href="{{R}}services/{k}/">{n}</a></h3><p>{t}</p>',top,flags=re.S);assert c==1,n
rest=[x for x in S if x[0] not in('process-automation','ai-assistants','learning-and-training')]
names=[f'<a href="{{R}}services/{x[0]}/">{x[1]}</a>' for x in rest]
serv='<section id="services"><div class="wrap"><div class="intro"><h2>What I can take off your plate.</h2></div>'+top+'</ul><p class="also-do">Also '+', '.join(names[:-1])+' and '+names[-1]+'.</p><p><a class="btn" href="{R}services/">See all ten at work</a></p></div></section>'
ab='<section class="about"><div class="wrap"><div class="panel"><img src="{R}jay-vora.jpg" width="720" height="900" alt="Dr Jay Vora, smiling, in a navy suit and light blue shirt" loading="lazy"><div><h2>AI pays off when people use it.</h2><p>I’m <strong>Dr Jay Vora</strong>. I have transformed how work gets done across multiple MNCs, with a strong impact on the top and bottom line.</p><a class="btn" href="{R}about/">About me</a></div></div></div></section>'
top3=[BYP[x] for x in('what-281-firms-taught-me-about-ai','which-process-to-automate-first','manuals-into-training-with-ai')]
latest='<section class="blog latest"><div class="wrap"><div class="intro"><h2>Read before you spend.</h2><p><a href="{R}blog/">All articles</a></p></div><ul class="posts">'+''.join(tile(p) for p in top3)+'</ul></div></section>'
page('','AI automation and digital transformation, Mumbai | Kaamplete',BIZ,hero+serv+ab+latest+band(),js='demo.js')
# ---------- services
def stage(s):return f'<div class="stage {s[7]}" aria-hidden="true">{s[8]}<button class="again" type="button" tabindex="-1">Play again</button></div>'
AREA={"@type":"Country","name":"India"};PROV={"@type":"ProfessionalService","@id":BASE+"#business","name":"Kaamplete","url":BASE}
sv='<div class="wrap ptop"><h1>AI automation services, shown at work.</h1><p>Ten things I build for companies. Pick one to see how it runs.</p></div><section class="all10"><div class="wrap"><ul>'
for s in S:
    sv+=f'''<li class="play" data-n="4" id="{s[0]}">{stage(s)}<h2><a href="{{R}}services/{s[0]}/">{s[1]}</a></h2><p>{s[4]}</p></li>'''
sv+='</ul></div></section>'
page('services/','AI automation, ERP, CRM and training services | Kaamplete','See how process automation, AI assistants, e-learning portals, CRM, ERP, HR, support, dashboards, portals and custom apps work, step by step.',sv+band('Not sure which one you need?','Describe the problem in a line or two. Picking the right place to start is my job.'),cur='services',crumbs=[('Services','services/')],
 ld=[{"@type":"ItemList","itemListElement":[{"@type":"ListItem","position":i+1,"name":s[1],"url":BASE+"services/"+s[0]+"/"} for i,s in enumerate(S)]}])
def faqs(q):return ''.join(f'<details><summary>{a}<svg viewBox="0 0 12 8" aria-hidden="true"><path d="M1.500 1.500L6 6l4.500-4.500"/></svg></summary><p>{b}</p></details>' for a,b in q)
def faqld(q):return {"@type":"FAQPage","mainEntity":[{"@type":"Question","name":a,"acceptedAnswer":{"@type":"Answer","text":b}} for a,b in q]}
for s in S:
    g=PG[s[0]];path=f'services/{s[0]}/';low=s[1] if s[1][:2] in('AI','CR','ER','HR') else s[1][0].lower()+s[1][1:]
    b=f'''<section class="sp play" data-n="4"><div class="wrap"><div class="txt"><p class="crumb"><a href="{{R}}services/">Services</a></p><h1>{g['h1']}</h1><p>{s[5]}</p><a class="btn" href="{{R}}contact/">Talk to me</a></div>
{stage(s)}
{rail(s[9])}</div></section>
<section class="chg"><div class="wrap"><h2>What changes.</h2><div class="cmp"><div><h3>Today</h3><ul>{''.join(f'<li>{x}</li>' for x in g['today'])}</ul></div><div><h3>After</h3><ul>{''.join(f'<li>{T}{x}</li>' for x in g['after'])}</ul></div></div></div></section>
<section class="exs"><div class="wrap"><h2>Where it helps.</h2><ul>{''.join(f'<li><h3>{x}</h3><p>{y}</p></li>' for x,y in g['ex'])}</ul></div></section>
<section class="ask2"><div class="wrap"><h2>Before you ask.</h2><div class="faq">{faqs(g['faq'])}</div></div></section>
<section class="blog more2"><div class="wrap"><h2>Read more on {low}.</h2><ul class="posts">{''.join(tile(BYP[x]) for x in g['posts'])}</ul><p class="also-do">Works well with {'{}, {} and {}'.format(*[f'<a href="{{R}}services/{x}/">{BYS[x][1]}</a>' for x in g['rel']])}.</p></div></section>'''
    page(path,g['seo']+' | Kaamplete',g['desc'],b+band(),cur='services',crumbs=[('Services','services/'),(s[1],path)],
     ld=[{"@type":"Service","name":s[1],"serviceType":g['seo'],"description":g['desc'],"url":BASE+path,"provider":PROV,"areaServed":AREA},faqld(g['faq'])])
# ---------- about
abt=f'''<div class="wrap who"><div><h1>AI pays off when people use it.</h1><p>I’m <strong>Dr Jay Vora</strong>. I have transformed how work gets done across <strong>multiple MNCs</strong>, with a <strong>strong impact on both the top and bottom line</strong>. Now I do it for growing companies, directly.</p><a class="btn" href="{{R}}contact/">Talk to me</a></div>
<img src="{{R}}jay-vora.jpg" width="720" height="900" alt="Dr Jay Vora, smiling, in a navy suit and light blue shirt"></div>
<section class="dark play" data-n="4"><div class="wrap"><div class="intro"><h2>What 281 firms showed me.</h2><p>Growth went with everyday use, not with the purchase.</p></div>
{rail([('AI is bought','On its own, this did not link to growth.'),('Teams use it daily','The deeper the use, the stronger the effect.'),('Work gets easier','This is the step that carries the value.'),('The business grows','Growth followed the easier work.')])}
<p class="note">A survey shows links between things, not proof that one caused the other. <a href="{{R}}blog/what-281-firms-taught-me-about-ai/">Read what I take from it</a></p></div></section>
<section><div class="wrap"><h2>Three promises.</h2><div class="vow"><div><h3>Results first</h3><p>We start where time or money is leaking, not with a tool.</p></div><div><h3>Direct with me</h3><p>The person you talk to is the person who builds it.</p></div><div><h3>Yours to run</h3><p>Your team learns it, uses it and owns it.</p></div></div></div></section>
{old[old.index('<section class="how">'):old.index('<section id="contact"')]}'''
page('about/','About Dr Jay Vora and Kaamplete | AI automation, Mumbai','Dr Jay Vora has transformed how work gets done across multiple MNCs. Kaamplete brings that to your company: results first, direct with me, yours to run.',abt+band(),cur='about',crumbs=[('About','about/')],img='og.png',ld=[{"@type":"ProfilePage","url":BASE+"about/","mainEntity":GRAPH[2]}])
# ---------- contact
FAQ=[('Do we need to replace the software we have?','Usually not. Most first projects connect the tools you already use. I suggest a new system only when the old one is the reason the work is slow.'),
('Will AI make decisions for us?','Only where you say so. It reads, sorts and drafts. Anything that spends money, goes to a customer or affects a person waits for someone to approve it, until you decide otherwise.'),
('Is our company too small?','If one task takes a person several hours every week, it is worth a look. Small teams often feel the difference first, because the same person does everything.'),
('What should I bring to the first conversation?','One real example: an invoice, a report, an enquiry, or the spreadsheet everyone is afraid to touch. Please remove private details before you send it.'),
('What will it cost?','It depends on the process, so I would rather look before quoting. You will know the price and what is included before any work starts.')]
def way(href,icon,name,sub,ext=True):return f'<a class="way" href="{href}"'+(' target="_blank" rel="noopener"' if ext else '')+f'>{icon}<span><b>{name}</b><small>{sub}</small></span><svg class="go" viewBox="0 0 8 12" aria-hidden="true"><path d="M1.500 1.500L6 6l-4.500 4.500"/></svg></a>'
IC_WA='<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M17.472 14.382c-.297-.149-1.758-.867-2.030-.967-.273-.099-.471-.148-.670.150-.197.297-.767.966-.940 1.164-.173.199-.347.223-.644.075-.297-.150-1.255-.463-2.390-1.475-.883-.788-1.480-1.761-1.653-2.059-.173-.297-.018-.458.130-.606.134-.133.298-.347.446-.520.149-.174.198-.298.298-.497.099-.198.050-.371-.025-.520-.075-.149-.669-1.612-.916-2.207-.242-.579-.487-.500-.669-.510-.173-.008-.371-.010-.570-.010-.198 0-.520.074-.792.372-.272.297-1.040 1.016-1.040 2.479 0 1.462 1.065 2.875 1.213 3.074.149.198 2.096 3.200 5.077 4.487.709.306 1.262.489 1.694.625.712.227 1.360.195 1.871.118.571-.085 1.758-.719 2.006-1.413.248-.694.248-1.289.173-1.413-.074-.124-.272-.198-.570-.347m-5.421 7.403h-.004a9.870 9.870 0 01-5.031-1.378l-.361-.214-3.741.982.998-3.648-.235-.374a9.860 9.860 0 01-1.510-5.260c.001-5.450 4.436-9.884 9.888-9.884 2.640 0 5.122 1.030 6.988 2.898a9.825 9.825 0 012.893 6.994c-.003 5.450-4.437 9.884-9.885 9.884m8.413-18.297A11.815 11.815 0 0012.050 0C5.495 0 .160 5.335.157 11.892c0 2.096.547 4.142 1.588 5.945L.057 24l6.305-1.654a11.882 11.882 0 005.683 1.448h.005c6.554 0 11.890-5.335 11.893-11.893a11.821 11.821 0 00-3.480-8.413z"/></svg>'
IC_EM='<svg class="ic ln" viewBox="0 0 24 24" aria-hidden="true"><rect x="2.500" y="5" width="19" height="14" rx="3"/><path d="M3.500 7l8.500 6.500L20.500 7"/></svg>'
IC_LI='<svg class="ic ln" viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="4"/><path d="M7.700 10.800v5.700M7.700 7.500v.1M11.500 16.500v-5.700M11.500 13.300c0-3.300 4.900-3.300 4.900 0v3.200"/></svg>'
ct=f'''<section class="talk"><div class="wrap"><form id="write" data-key="{FORM_KEY}"><h1>Tell me what slows you down.</h1>
<div class="chips" role="group" aria-label="What is it about?">{''.join(f'<button type="button" aria-pressed="false">{c}</button>' for c in('Automation','AI assistant','Training','CRM or ERP','Something else'))}</div>
<div class="pair"><div><label for="name">Your name</label><input id="name" name="name" autocomplete="name" required></div><div><label for="email">Your email</label><input id="email" name="email" type="email" autocomplete="email" required></div></div>
<label for="task">What takes too long?</label><textarea id="task" name="message" required></textarea>
<input class="trap" type="checkbox" name="botcheck" tabindex="-1" autocomplete="off" aria-hidden="true">
<div class="send"><button class="btn" type="submit">{'Send message' if FORM_KEY else 'Open the email'}</button><p id="sent" role="status">{'Goes straight to my inbox, delivered by Web3Forms.' if FORM_KEY else 'This opens your own email app with the message written.'}</p></div></form>
<aside aria-label="Other ways to reach me"><div class="me"><img src="{{R}}jay-vora.jpg" alt="" width="64" height="64"><p><b>Dr Jay Vora</b><br>I read every message myself.</p></div>
{way(WA,IC_WA,'WhatsApp me','Opens a chat')}{way('mailto:'+MAIL,IC_EM,'Email me',MAIL,False)}{way(LI,IC_LI,'LinkedIn','in/jayhvora')}
<p class="at">Mumbai, India. We can meet, call or work online.</p></aside></div></section>
<section class="ask2"><div class="wrap"><h2>Before you ask.</h2><div class="faq">{''.join(f'<details><summary>{q}<svg viewBox="0 0 12 8" aria-hidden="true"><path d="M1.500 1.500L6 6l4.500-4.500"/></svg></summary><p>{a}</p></details>' for q,a in FAQ)}</div></div></section>'''
page('contact/','Contact Kaamplete | Talk to Dr Jay Vora about automation','Tell Dr Jay Vora which task slows your company down, and find out whether it is worth automating. WhatsApp, email or a call, from Mumbai, India.',ct,cur='contact',crumbs=[('Contact','contact/')],ld=[{"@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in FAQ]}])
# ---------- blog
cats=[];[cats.append(p['cat']) for p in P if p['cat'] not in cats]
lead=BYP['what-281-firms-taught-me-about-ai'];rest=[lead]+[p for p in P if p is not lead]
bl='<div class="wrap ptop"><h1>Plain answers about automation.</h1><p>What to fix first, what to leave alone, and how to get your team to use it.</p></div><section class="blog"><div class="wrap"><div class="filters" role="group" aria-label="Choose a topic"><button type="button" aria-pressed="true" data-c="">All</button>'+''.join(f'<button type="button" aria-pressed="false" data-c="{c}">{c}</button>' for c in cats)+'</div><h2 class="vh">All articles</h2><ul class="posts">'+''.join(tile(p,p is lead) for p in rest)+'</ul></div></section>'
page('blog/','Blog: AI automation, ERP, CRM and training guides | Kaamplete','Practical guides by Dr Jay Vora on AI automation, ERP, CRM, payroll, dashboards and staff training for growing companies in India.',bl+band(),cur='blog',crumbs=[('Blog','blog/')],ld=[{"@type":"Blog","name":"Kaamplete blog","url":BASE+"blog/","author":GRAPH[2]}])
nice=f'{DAY.day} {DAY:%B %Y}'
for p in P:
    s=BYS[p['service']];rel=[BYP[x.strip()] for x in p['related'].split(',')];path=f'blog/{p["slug"]}/'
    b=f'''<article><div class="wrap"><p class="crumb"><a href="{{R}}blog/">Blog</a></p><h1>{p['title']}</h1><p class="sum">{p['desc']}</p>
<div class="byl"><img src="{{R}}jay-vora.jpg" width="44" height="44" alt=""><div><a href="{{R}}about/">Dr Jay Vora</a><span><time datetime="{DAY}">{nice}</time>, {mins(p)} min read</span></div></div></div>
<div class="cover"><img src="cover.svg" width="1200" height="675" alt="{e(p['alt'])}"></div>
<div class="wrap"><div class="prose">{p['html']}</div>
{f'<div class="srcl"><h2>Sources</h2>{p["src"]}</div>' if p['src'] else ''}
<aside class="next"><h2>{p['ask']}</h2><p>{s[4]} That is what I build under {s[1]}.</p><a class="btn" href="{{R}}services/{s[0]}/">See how it works</a></aside></div></article>
<section class="more"><div class="wrap"><h2>Read next.</h2><ul class="posts">{''.join(tile(r) for r in rel)}</ul></div></section>'''
    page(path,p['seo']+' | Kaamplete',p['desc'],b,cur='blog',crumbs=[('Blog','blog/'),(p['title'],path)],img=path+'share.jpg',alt=p['title'],typ='article',
      ld=[{"@type":"BlogPosting","headline":p['title'],"description":p['desc'],"image":BASE+path+'share.jpg',"datePublished":str(DAY),"dateModified":str(DAY),"inLanguage":"en-IN","mainEntityOfPage":BASE+path,"author":{"@type":"Person","name":"Dr Jay Vora","url":BASE+"about/"},"publisher":{"@type":"Organization","name":"Kaamplete","url":BASE,"logo":BASE+"apple-touch-icon.png"}}])
    (OUT/path/'cover.svg').write_text(covers.cover(p['slug']))
page('404','Page not found | Kaamplete','This page does not exist.','<div class="wrap ptop"><h1>This page is not here.</h1><p>The link may be old. Try the <a href="{R}">home page</a>, the <a href="{R}services/">services</a> or the <a href="{R}blog/">blog</a>.</p></div>',noindex=True)
# ---------- files
a=OUT/'assets';a.mkdir(exist_ok=True)
(a/'site.css').write_text((H/'base.css').read_text()+(H/'extra.css').read_text())
for f in('site.js','demo.js'):shutil.copy(H/f,a/f)
urls=['','services/']+[f'services/{x[0]}/' for x in S]+['about/','contact/','blog/']+[f'blog/{p["slug"]}/' for p in P]
(OUT/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'<url><loc>{BASE}{u}</loc><lastmod>{DAY}</lastmod></url>\n' for u in urls)+'</urlset>\n')
(OUT/'feed.xml').write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<rss version="2.0"><channel><title>Kaamplete blog</title><link>{BASE}blog/</link><description>Plain answers about automation, by Dr Jay Vora.</description><language>en-in</language>'+''.join(f'<item><title>{e(p["title"])}</title><link>{BASE}blog/{p["slug"]}/</link><guid>{BASE}blog/{p["slug"]}/</guid><description>{e(p["desc"])}</description><pubDate>{DAY:%a, %d %b %Y} 00:00:00 +0530</pubDate></item>' for p in rest)+'</channel></rss>\n')
(OUT/'.nojekyll').touch()

print(len(P),'posts',[(p['slug'],p['words']) for p in P])
