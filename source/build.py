#!/usr/bin/env python3
"""Builds the Kaamplete website. Run: python3 source/build.py  (needs: pip install markdown)
Domain change: edit BASE and ROOT below, then run again."""
import html,json,os,re,sys,pathlib,datetime,shutil
import markdown
H=pathlib.Path(__file__).resolve().parent;sys.path.insert(0,str(H))
from services import S,I,T,ico
import covers,art
from pages import PG
from industries import IN
OUT=pathlib.Path(os.environ.get('OUT',H.parent))
BASE='https://kaamplete.in/';ROOT='/'
import urllib.parse
WA='https://wa.me/919653212225?text='+urllib.parse.quote('Hi Dr Jay, I found you on the Kaamplete website. I would like to talk about automating some of our work.')
FORM_KEY='154c8a79-7ee5-4ad3-af45-bece2090129f'  # Web3Forms access key (made to be public). Empty: the form opens the visitor's email app.
GA='G-9SGNPKMT0F'  # Google Analytics 4 measurement ID. Loads only after the visitor allows it (site.js). Empty: no analytics, no question.
INDEXNOW='7d1f4c0be29a4e5f9b63a8c2d5170e4b'  # public key that lets Bing and others accept page updates
DAY=datetime.date(2026,12,30);MAIL='jayhvora@hotmail.com';LI='https://www.linkedin.com/in/jayhvora'
e=html.escape
import hashlib
VER=hashlib.md5(b''.join((H/f).read_bytes() for f in('base.css','extra.css','site.js','demo.js'))).hexdigest()[:8]
CH='<svg viewBox="0 0 12 8" aria-hidden="true"><path d="M1.500 1.500L6 6l4.500-4.500"/></svg>'
LOGO=(H/'logo.svg').read_text()
BYS={s[0]:s for s in S}
def rail(steps):
    n=len(steps);return f'<ol class="rail4" style="--n:{n}">'+''.join(f'<li data-at="{i}"><i aria-hidden="true">{T if i==n else i}</i><b>{a}</b><span>{b}</span></li>' for i,(a,b) in enumerate(steps,1))+'</ol>'
# ---------- small calculators inside articles: the sums run here too, so nothing starts empty
import math
def inr(v,d):
    a=f'{math.floor(abs(v)*10**d+.5+1e-9)/10**d:.{d}f}';w,_,f=a.partition('.')
    if len(w)>3:w=re.sub(r'(?<=\d)(?=(\d\d)+$)',',',w[:-3])+','+w[-3:]
    return ('-' if v<0 and float(a) else '')+w+('.'+f if f else '')
def calc(title,rows,note):
    env={'min':min,'max':max};ins=outs='';q=lambda x:e(x,quote=True)
    for r in rows:
        if not r[0].startswith('='):
            k,l,v=r;env[k]=float(v);ins+=f'<label><span>{l}</span><input type="number" inputmode="decimal" min="0" step="any" name="{k}" value="{v}"></label>';continue
        k,l,x,f,*alt=[r[0][1:].strip()]+r[1:]
        try:v=eval(x,{'__builtins__':{}},env)
        except ZeroDivisionError:v=math.inf
        env[k]=v;alt=alt[0] if alt else ''
        s=re.sub(r'\{(\d)\}',lambda m:inr(v,int(m[1])),f) if math.isfinite(v) and not(alt and v<=0) else alt or 'not possible'
        outs+=f'<div><dt>{l}</dt><dd data-k="{k}" data-x="{q(x)}" data-f="{q(f)}" data-alt="{q(alt)}">{s}</dd></div>'
    return f'<figure class="fig sumf"><figcaption>{title}</figcaption><form class="sumi" autocomplete="off">{ins}</form><dl class="sumo" aria-live="polite">{outs}</dl>{note}</figure>'
# ---------- diagrams used inside articles
def fig(kind,title,body):
    q=lambda t:re.sub(r"(\w)'(\w)",r'\1’\2',re.sub(r'"([^"]*)"',r'“\1”',t))
    title,body=q(title),q(body)
    rows=[r.strip() for r in body.strip().splitlines() if r.strip()];note='';out=[]
    for r in rows:
        if r.startswith('note:'):note=f'<p class="note">{r[5:].strip()}</p>'
        else:out.append([c.strip() for c in r.split('|')])
    cap=f'<figcaption>{title}</figcaption>'
    if kind=='sum':return calc(title,out,note)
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
    for f in sorted((H/'posts').glob('*.md'),key=lambda f:int(f.stem.split('-')[0])):
        head,body=f.read_text().split('\n---\n',1);m=dict(l.split(': ',1) for l in re.sub(r'"([^"]*)"',r'“\1”',head).replace("'",'’').strip().splitlines())
        m['slug']=f.stem.split('-',1)[1];m['n']=int(f.stem.split('-')[0]);m['day']=datetime.date.fromisoformat(m['date']) if 'date' in m else DAY;m.setdefault('alt',art.alt(m['art']) if 'art' in m else '')
        body,src=body.split('\n## Sources\n') if '\n## Sources\n' in body else (body,'')
        figs=[]
        def keep(x):figs.append(fig(x[1],x[2].strip(),x[3]));return f'\n\nFIG{len(figs)-1}FIG\n\n'
        if 'short' not in m:raise SystemExit(f.name+': add a short: line')
        m['upd']=datetime.date.fromisoformat(m['updated']) if 'updated' in m else m['day']
        m['words']=len(re.sub(r':::|\|','',re.sub(r'^::: sum .*?^:::$','',body,flags=re.S|re.M)).split())
        body=re.sub(r'^::: (\w+) (.+?)\n(.*?)^:::$',keep,body,flags=re.S|re.M)
        h=markdown.markdown(body,extensions=['smarty','sane_lists']);h=re.sub(r'<p>FIG(\d+)FIG</p>',lambda x:figs[int(x[1])],h)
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
<html lang="en-IN"{f' data-ga="{GA}"' if GA else ''}>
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
<a href="{R}industries/"{at('industries')}>Industries</a>
<a href="{R}how-it-works/"{at('how')}>How it works</a>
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
<div><h2>Kaamplete</h2><ul class="two"><li><a href="{R}about/">About</a></li><li><a href="{R}how-it-works/">How it works</a></li><li><a href="{R}industries/">Industries</a></li><li><a href="{R}calculator/">Savings calculator</a></li><li><a href="{R}blog/">Blog</a></li><li><a href="{R}contact/">Contact</a></li><li><a href="{LI}" target="_blank" rel="noopener">LinkedIn</a></li></ul></div>
<p class="base">Mumbai, India <a href="{R}privacy/">Privacy</a>{'<button type="button" id="cookies">Cookies</button>' if GA else ''}</p>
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
def tile(p,lead=False,find=False):
    q=f' data-q="{e(p["seo"]+" "+p["desc"])}"' if find else ''
    img=f'<img src="{{R}}blog/{p["slug"]}/cover.svg" width="1200" height="675" alt="" loading="{"eager" if lead else "lazy"}">'
    return f'<li data-c="{p["cat"]}"{q}{" class=lead1 data-lead" if lead else ""}><a href="{{R}}blog/{p["slug"]}/">{img}<div><h3>{p["title"]}</h3>{"<p>"+p["desc"]+"</p>" if lead else ""}<small>{mins(p)} min read</small></div></a></li>'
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
CALC0='<p class="also-do">Curious what one task costs you? <a href="{R}calculator/">Work it out in a minute</a>.</p>'
CALC0='<p class="also-do">Made for '+', '.join(f'<a href="{{R}}industries/{g["slug"]}/">{g["name"].lower()}</a>' for g in IN[:-1])+f' and <a href="{{R}}industries/{IN[-1]["slug"]}/">{IN[-1]["name"].lower()}</a>.<br>'+CALC0[19:]
rest=[x for x in S if x[0] not in('process-automation','ai-assistants','learning-and-training')]
names=[f'<a href="{{R}}services/{x[0]}/">{x[1]}</a>' for x in rest]
serv='<section id="services"><div class="wrap"><div class="intro"><h2>What I can take off your plate.</h2></div>'+top+'</ul><p class="also-do">Also '+', '.join(names[:-1])+' and '+names[-1]+'.</p><p><a class="btn" href="{R}services/">See every service at work</a></p>'+CALC0+'</div></section>'
ab='<section class="about"><div class="wrap"><div class="panel"><img src="{R}jay-vora.jpg" width="720" height="900" alt="Dr Jay Vora, smiling, in a navy suit and light blue shirt" loading="lazy"><div><h2>AI pays off when people use it.</h2><p>I’m <strong>Dr Jay Vora</strong>. I have transformed how work gets done across multiple MNCs, with a strong impact on the top and bottom line.</p><a class="btn" href="{R}about/">About me</a></div></div></div></section>'
top3=[BYP[x] for x in('what-281-firms-taught-me-about-ai','which-process-to-automate-first','manuals-into-training-with-ai')]
latest='<section class="blog latest"><div class="wrap"><div class="intro"><h2>Read before you spend.</h2><p><a href="{R}blog/">All articles</a></p></div><ul class="posts">'+''.join(tile(p) for p in top3)+'</ul></div></section>'
page('','AI automation and digital transformation, Mumbai | Kaamplete',BIZ,hero+serv+ab+latest+band(),js='demo.js')
# ---------- services
def stage(s):return f'<div class="stage {s[7]}" aria-hidden="true">{s[8]}<button class="again" type="button" tabindex="-1">Play again</button></div>'
AREA={"@type":"Country","name":"India"};PROV={"@type":"ProfessionalService","@id":BASE+"#business","name":"Kaamplete","url":BASE}
sv='<div class="wrap ptop"><h1>AI automation services, shown at work.</h1><p>Eleven things I build for companies. Pick one to see how it runs.</p></div><section class="all10 five"><div class="wrap"><ul>'
for s in S:
    sv+=f'''<li class="play" data-n="4" id="{s[0]}">{stage(s)}<h2><a href="{{R}}services/{s[0]}/">{s[1]}</a></h2><p>{s[4]}</p></li>'''
sv+='<li class="other"><h2>Not sure which one?</h2><p>Describe the problem in a line or two. Picking the right place to start is my job.</p><a class="btn" href="{R}contact/">Tell me about it</a></li></ul></div></section>'
page('services/','AI automation, ERP, CRM and training services | Kaamplete','See how process automation, AI assistants, voice agents, e-learning, CRM, ERP, HR, support, dashboards, portals and custom apps work, step by step.',sv,cur='services',crumbs=[('Services','services/')],
 ld=[{"@type":"ItemList","itemListElement":[{"@type":"ListItem","position":i+1,"name":s[1],"url":BASE+"services/"+s[0]+"/"} for i,s in enumerate(S)]}])
def faqs(q):return ''.join(f'<details><summary>{a}<svg viewBox="0 0 12 8" aria-hidden="true"><path d="M1.500 1.500L6 6l4.500-4.500"/></svg></summary><p>{b}</p></details>' for a,b in q)
def faqld(q):return {"@type":"FAQPage","mainEntity":[{"@type":"Question","name":a,"acceptedAnswer":{"@type":"Answer","text":b}} for a,b in q]}
def further(k,have):
    l=[p for p in P if p['service']==k and p['slug'] not in have][:6]
    return '<ul class="tl3">'+''.join(f'<li><a href="{{R}}blog/{p["slug"]}/">{p["title"]}</a></li>' for p in l)+'</ul>'
def used(k):
    l=[f'<a href="{{R}}industries/{g["slug"]}/">{g["name"].lower()}</a>' for g in IN if k in [x[0] for x in g['ex']]]
    return '' if not l else ' Often a first step in '+(l[0] if len(l)==1 else ', '.join(l[:-1])+' and '+l[-1])+'.'
for s in S:
    g=PG[s[0]];path=f'services/{s[0]}/';low=s[1] if s[1][:2] in('AI','CR','ER','HR') else s[1][0].lower()+s[1][1:]
    b=f'''<section class="sp play" data-n="4"><div class="wrap"><div class="txt"><p class="crumb"><a href="{{R}}services/">Services</a></p><h1>{g['h1']}</h1><p>{s[5]}</p><a class="btn" href="{{R}}contact/">Talk to me</a></div>
{stage(s)}
{rail(s[9])}</div></section>
<section class="chg"><div class="wrap"><h2>What changes.</h2><div class="cmp"><div><h3>Today</h3><ul>{''.join(f'<li>{x}</li>' for x in g['today'])}</ul></div><div><h3>After</h3><ul>{''.join(f'<li>{T}{x}</li>' for x in g['after'])}</ul></div></div></div></section>
<section class="exs"><div class="wrap"><h2>Where it helps.</h2><ul>{''.join(f'<li><h3>{x}</h3><p>{y}</p></li>' for x,y in g['ex'])}</ul></div></section>
<section class="ask2"><div class="wrap"><h2>Before you ask.</h2><div class="faq">{faqs(g['faq'])}</div></div></section>
<section class="blog more2"><div class="wrap"><h2>Read more on {low}.</h2><ul class="posts">{''.join(tile(BYP[x]) for x in g['posts'])}</ul>{further(s[0],g['posts'])}<p class="also-do">Works well with {'{}, {} and {}'.format(*[f'<a href="{{R}}services/{x}/">{BYS[x][1]}</a>' for x in g['rel']])}.{used(s[0])}</p></div></section>'''
    page(path,g['seo']+' | Kaamplete',g['desc'],b+band(),cur='services',crumbs=[('Services','services/'),(s[1],path)],
     ld=[{"@type":"Service","name":s[1],"serviceType":g['seo'],"description":g['desc'],"url":BASE+path,"provider":PROV,"areaServed":AREA},faqld(g['faq'])])
# ---------- industries
idx='<div class="wrap ptop"><h1>Your industry, with less busywork.</h1><p>The tools are similar. The daily problems are not. Pick yours.</p></div><section class="all10 five"><div class="wrap"><ul>'
for g in IN:
    idx+=f"""<li class="play" data-n="4">{stage((0,)*7+(g['col'],g['scene']))}<h2><a href="{{R}}industries/{g['slug']}/">{g['name']}</a></h2><p>{g['line']}</p></li>"""
idx+='<li class="other"><h2>Something else?</h2><p>If people do the same task every week, it can probably be made lighter. Tell me what it is.</p><a class="btn" href="{R}contact/">Tell me about it</a></li></ul></div></section>'
page('industries/','Industries: automation for growing companies | Kaamplete','How automation, ERP and AI help manufacturers, distributors, service firms, education and marketing teams, with a worked example for each.',idx,cur='industries',crumbs=[('Industries','industries/')],
 ld=[{"@type":"ItemList","itemListElement":[{"@type":"ListItem","position":i+1,"name":g['name'],"url":BASE+"industries/"+g['slug']+"/"} for i,g in enumerate(IN)]}])
CALC='<p class="also-do">Curious what one task costs you? <a href="{R}calculator/">Work it out in a minute</a>.</p>'
for g in IN:
    path=f"industries/{g['slug']}/"
    b=f"""<section class="sp play" data-n="4"><div class="wrap"><div class="txt"><p class="crumb"><a href="{{R}}industries/">Industries</a></p><h1>{g['h1']}</h1><p>{g['lead']}</p><a class="btn" href="{{R}}contact/">Talk to me</a></div>
{stage((0,)*7+(g['col'],g['scene']))}
{rail(g['flow'])}</div></section>
<section class="chg"><div class="wrap"><h2>What changes.</h2><div class="cmp"><div><h3>Today</h3><ul>{''.join(f'<li>{x}</li>' for x in g['today'])}</ul></div><div><h3>After</h3><ul>{''.join(f'<li>{T}{x}</li>' for x in g['after'])}</ul></div></div></div></section>
<section class="exs"><div class="wrap"><h2>Where I would start.</h2><ul>{''.join(f'<li><h3>{x}</h3><p>{y}</p><a href="{{R}}services/{k}/">{BYS[k][1]}</a></li>' for k,x,y in g['ex'])}</ul></div></section>
<section class="ask2"><div class="wrap"><h2>Before you ask.</h2><div class="faq">{faqs(g['faq'])}</div></div></section>
<section class="blog more2"><div class="wrap"><h2>Worth reading.</h2><ul class="posts">{''.join(tile(BYP[x]) for x in g['posts'])}</ul>{CALC}</div></section>"""
    page(path,g['seo']+' | Kaamplete',g['desc'],b+band(),cur='industries',crumbs=[('Industries','industries/'),(g['name'],path)],
     ld=[{"@type":"Service","name":g['seo'],"description":g['desc'],"url":BASE+path,"provider":PROV,"areaServed":AREA,"audience":{"@type":"BusinessAudience","name":g['name']}},faqld(g['faq'])])
# ---------- how it works and pricing
HOW=[('Talk','You show me the task that hurts. I ask a few questions.','A straight yes or no on whether it is worth automating'),
('Look','We walk through how the work runs today, using real examples.','A one-page map of the process'),
('Plan','I write down what to automate, what to leave alone, the price and the dates.','A written plan with a fixed price'),
('Build','I build in small steps, and you see each one working.','A version to try on your own cases'),
('Teach','Your team learns on their own work, not on slides.','Short guides and lessons they can go back to'),
('Look after','I watch how it is used, fix what gets in the way, and we pick what comes next.','Monthly care, if you want it')]
HQ=[('Why is there no price list?','Two companies can ask for the same thing and need very different work. A number without a look at your process would be a guess, and you would pay for my mistake.'),
('Can we stop after the plan?','Yes. No work starts until you agree to it. If you decide to wait, the plan is yours to use.'),
('What if the work changes halfway?','Small changes are normal. If something new changes the price or the date, you hear about it first and decide.'),
('How long does a first project take?','It depends on the process, so the plan gives dates for each step. I keep the first project small on purpose, so your team sees a result early.')]
hw=f"""<section class="hw play" data-n="6"><div class="wrap"><div class="hs"><h1>From first call to daily use.</h1><p>Six steps. At each one, you know what you get and what comes next.</p><a class="btn" href="{{R}}contact/">Start with a talk</a></div>
<ol class="tl">{''.join(f'<li data-at="{i}"><i aria-hidden="true">{i}</i><div><h2>{a}</h2><p>{b}</p></div><p class="get"><small>You get</small>{c}</p></li>' for i,(a,b,c) in enumerate(HOW,1))}</ol></div></section>
<section class="chg" id="pricing"><div class="wrap"><h2>How pricing works.</h2><div class="cmp"><div><h3>The project: one fixed price</h3><ul><li>{T}Agreed in writing before work starts</li><li>{T}Covers building, moving data, testing and training</li><li>{T}Paid in stages, as parts are finished</li></ul></div><div><h3>After launch: monthly care</h3><ul><li>{T}Optional, and you can stop it</li><li>{T}Fixes, small changes and regular checks</li><li>{T}A look at what to improve next</li></ul></div></div>
<p class="note">Software subscriptions, AI usage and message charges come from other companies. The plan lists them separately, so you see the full cost before you decide.</p></div></section>
<section class="exs"><div class="wrap"><h2>What moves the price.</h2><ul><li><h3>Tools to connect</h3><p>Two are simpler than six.</p></li><li><h3>State of the data</h3><p>Clean lists move quickly. Messy ones need care.</p></li><li><h3>Exceptions</h3><p>Every “except when” is a rule to build and test.</p></li><li><h3>People to train</h3><p>Ten people in one office, or two hundred in five.</p></li></ul>{CALC}</div></section>
<section class="ask2"><div class="wrap"><h2>Before you ask.</h2><div class="faq">{faqs(HQ)}</div></div></section>"""
page('how-it-works/','How it works and pricing | Kaamplete AI automation','How a project with Kaamplete runs, from the first talk to daily use: six steps, what you get at each one, and how fixed pricing works.',hw+band(),cur='how',crumbs=[('How it works','how-it-works/')],ld=[faqld(HQ)])
# ---------- calculator
def sl(k,label,lo,hi,st,v,out):return f'<div class="sl"><label for="c-{k}">{label}</label><output for="c-{k}" data-o="{k}">{out}</output><input type="range" id="c-{k}" name="{k}" min="{lo}" max="{hi}" step="{st}" value="{v}"></div>'
cl=f"""<section class="talk calc"><div class="wrap"><form id="calc"><h1>What is that task costing you?</h1>
<div class="chips" role="group" aria-label="Start from an example"><button type="button" aria-pressed="false" data-v="8,2,60">Entering bills</button><button type="button" aria-pressed="false" data-v="5,3,70">Weekly reports</button><button type="button" aria-pressed="false" data-v="6,2,50">Chasing payments</button><button type="button" aria-pressed="false" data-v="10,2,40">Answering enquiries</button></div>
{sl('h','Hours a week, per person',1,40,1,6,'6 hours')}{sl('p','People who do it',1,50,1,3,'3 people')}{sl('c','Monthly cost of one person',10000,300000,5000,40000,'₹40,000')}{sl('s','Share that could run by itself',10,90,5,50,'50%')}
</form><aside class="res" aria-live="polite" aria-atomic="true"><p>This task costs you</p><p class="big" data-o="cost">₹1,96,364</p><p>a year. That is <b><span data-o="hrs">864</span> hours</b>, or <span data-o="mon">about 5 months</span> of one person’s work.</p>
<div class="cb" aria-hidden="true"><div><span>Today</span><u style="--v:100%"></u></div><div><span>After</span><u id="left" style="--v:50%"></u></div></div>
<p>You could free up <b data-o="save">₹98,182</b> and <b><span data-o="shrs">432</span> hours</b> a year.</p><a class="btn" id="sendit" data-to="{{R}}contact/" href="{{R}}contact/">Send me these numbers</a></aside></div></section>
<section class="ask2"><div class="wrap"><h2>How the sum works.</h2><div class="sum3"><div><h3>The formula</h3><p>Hours a week, times people, times 48 working weeks. Each hour costs one month’s pay divided by 176 hours, which is 22 days of 8 hours.</p></div><div><h3>What it leaves out</h3><p>The cost of building and running the automation. It also skips mistakes, late payments and lost customers, which can cost more than the hours.</p></div><div><h3>How to read it</h3><p>It is an estimate, not a quote. Saved hours are worth money only when people use them for something better.</p></div></div></div></section>"""
page('calculator/','Automation savings calculator in rupees | Kaamplete','Work out what a repeated task costs your company each year in hours and rupees, and how much you could free up by automating part of it.',cl+band('Is the number bigger than you expected?','Tell me about the task. I will say how much of it can really run by itself.'),crumbs=[('Savings calculator','calculator/')],js='calc.js',
 ld=[{"@type":"WebApplication","name":"Automation savings calculator","url":BASE+"calculator/","applicationCategory":"BusinessApplication","operatingSystem":"Any","offers":{"@type":"Offer","price":"0","priceCurrency":"INR"},"provider":PROV}])
# ---------- privacy
PDAY=datetime.date(2026,12,31)  # change when the privacy text changes
pv=f"""<div class="wrap ptop"><h1>Your details, in plain words.</h1><p>What this website collects, why, and how to have it removed. Updated {PDAY.day} {PDAY:%B %Y}.</p></div>
<section class="pv"><div class="wrap"><div class="prose">
<figure class="fig play" data-n="4"><figcaption>What happens when you send the form</figcaption>{rail([('You press send','Name, phone and anything you add.'),('Web3Forms','Passes it on and keeps a copy.'),('My inbox','Only I read it.'),('Your call','Ask, and I delete it.')])}</figure>
<h2>Who is responsible</h2><p>Kaamplete is the business name of Dr Jay Vora, based in Mumbai, India. For anything about your details, write to <a href="mailto:{MAIL}">{MAIL}</a>.</p>
<h2>What I collect</h2><p>Only what you choose to send: your name and phone number and, if you add them, your email address, a topic and a message. I use it to call or write back to you and to talk about possible work. I do not sell it, and I do not add you to a mailing list.</p><p>Please leave out private information about customers or staff, passwords and bank details.</p>
<h2>Who else handles it</h2><ul>
<li><strong>Web3Forms</strong> delivers the contact form. It keeps a copy of each message, and may record your IP address, browser and the time. It uses servers in the United States. Copies are kept for up to three years, or less if I shorten that. <a href="https://docs.web3forms.com/getting-started/faq">Web3Forms explains this here</a>.</li>
<li><strong>GitHub</strong> hosts this website and logs visitors’ IP addresses for security. <a href="https://docs.github.com/en/pages/getting-started-with-github-pages/what-is-github-pages">GitHub explains this here</a>.</li>
<li><strong>Google Analytics</strong> runs only if you press Allow. It tells me which pages are read, roughly where visitors are, what device they use and how they found the site. It sets cookies that last up to two years and may process this outside India. I never send it your name, phone number, email address or message. <a href="https://support.google.com/analytics/answer/6004245">Google explains this here</a>.</li>
<li><strong>Email providers.</strong> Your message reaches me through ordinary email services.</li>
<li><strong>WhatsApp and LinkedIn</strong> follow their own privacy rules if you contact me there.</li></ul>
<h2>Cookies and visitor counts</h2><p>No analytics or cookies run until you choose. If you press No thanks, nothing is counted, and the site works just the same. Your browser remembers your answer. To change it, use the Cookies button at the bottom of any page.</p>
<h2>What this site does not do</h2><p>It runs no advertising. The savings calculator works inside your browser. Your numbers reach me only if you choose to send them.</p>
<h2>How long I keep it</h2><p>For as long as we are talking or working together. After that I keep only what I need for business or legal records.</p>
<h2>Your choices</h2><p>You can ask what I hold about you, have it corrected, withdraw your consent or have it deleted. Write to me, and I will act on it as soon as I can and within 90 days at most. If my answer does not settle it, Indian law lets you take a complaint to the Data Protection Board of India.</p>
<h2>Changes</h2><p>If this page changes, the date at the top changes too.</p></div></div></section>"""
page('privacy/','Privacy: what happens to your details | Kaamplete','What the Kaamplete website collects, how the contact form and cookies work, who handles it, how long it is kept and how to have it deleted.',pv,crumbs=[('Privacy','privacy/')])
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
OPT='<small>(optional)</small>'
ct=f'''<section class="talk"><div class="wrap"><form id="write" data-key="{FORM_KEY}"><h1>Tell me what slows you down.</h1>
<div class="fld top"><label for="about">What is it about? {OPT}</label><select id="about" name="about"><option value="">Choose a topic</option>{''.join(f'<option>{c}</option>' for c in('Automation','AI assistant','Training','CRM or ERP','Something else'))}</select></div>
<div class="pair"><div><label for="name">Your name</label><input id="name" name="name" autocomplete="name" required></div><div><label for="phone">Phone number</label><input id="phone" name="phone" type="tel" autocomplete="tel" required></div></div>
<div class="fld"><label for="email">Your email {OPT}</label><input id="email" name="email" type="email" autocomplete="email"></div>
<label for="task">What takes too long? {OPT}</label><textarea id="task" name="message"></textarea>
<input class="trap" type="checkbox" name="botcheck" tabindex="-1" autocomplete="off" aria-hidden="true">
<div class="send"><button class="btn" type="submit">{'Send message' if FORM_KEY else 'Open the email'}</button><p id="sent" role="status">{'Goes straight to my inbox, delivered by Web3Forms. <a href="{R}privacy/">Privacy</a>' if FORM_KEY else 'This opens your own email app with the message written.'}</p></div></form>
<aside aria-label="Other ways to reach me"><div class="me"><img src="{{R}}jay-vora.jpg" alt="" width="64" height="64"><p><b>Dr Jay Vora</b><br>I read every message myself.</p></div>
{way(WA,IC_WA,'WhatsApp me','Opens a chat')}{way('mailto:'+MAIL,IC_EM,'Email me',MAIL,False)}{way(LI,IC_LI,'LinkedIn','in/jayhvora')}
<p class="at">Mumbai, India. We can meet, call or work online.</p></aside></div></section>
<section class="ask2"><div class="wrap"><h2>Before you ask.</h2><div class="faq">{''.join(f'<details><summary>{q}<svg viewBox="0 0 12 8" aria-hidden="true"><path d="M1.500 1.500L6 6l4.500-4.500"/></svg></summary><p>{a}</p></details>' for q,a in FAQ)}</div></div></section>'''
page('contact/','Contact Kaamplete | Talk to Dr Jay Vora about automation','Tell Dr Jay Vora which task slows your company down, and find out whether it is worth automating. WhatsApp, email or a call, from Mumbai, India.',ct,cur='contact',crumbs=[('Contact','contact/')],ld=[{"@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in FAQ]}])
# ---------- blog
cats=[];[cats.append(p['cat']) for p in P if p['cat'] not in cats]
lead=BYP['what-281-firms-taught-me-about-ai']
def mix(ps):  # one from each topic in turn, so neighbours on the page differ
    q={c:[p for p in ps if p['cat']==c] for c in cats};out=[]
    while any(q.values()):out+=[v.pop(0) for v in q.values() if v]
    return out
from topics import TOPICS
TP={t['cat']:t|{'path':f"blog/topics/{t['cat'].lower()}/"} for t in TOPICS};assert set(TP)==set(cats)
for c,t in TP.items():
    ps=[p for p in P if p['cat']==c];first=[BYP[x] for x in t['first']];assert all(p['cat']==c for p in first),c;more=[p for p in ps if p not in first]
    b=f'''<div class="wrap ptop"><p class="crumb"><a href="{{R}}blog/">Blog</a></p><h1>{t['h1']}</h1><p>{t['intro']}</p></div>
<section class="blog topic"><div class="wrap"><h2>Read these first.</h2><ol class="posts">{''.join(tile(p) for p in first)}</ol>
<h2>Everything on this topic.</h2><ul class="tl2">{''.join(f'<li><a href="{{R}}blog/{p["slug"]}/"><b>{p["title"]}</b><span>{p["short"]}</span></a></li>' for p in more)}</ul>
<p class="also-do">Other topics: {', '.join(f'<a href="{{R}}{TP[x]["path"]}">{x}</a>' for x in cats if x!=c)}.</p></div></section>'''
    page(t['path'],t['seo']+' | Kaamplete',t['desc'],b+band(),cur='blog',crumbs=[('Blog','blog/'),(c,t['path'])],ld=[{"@type":"CollectionPage","name":t['seo'],"url":BASE+t['path'],"mainEntity":{"@type":"ItemList","itemListElement":[{"@type":"ListItem","position":i+1,"url":BASE+"blog/"+p['slug']+"/","name":p['title']} for i,p in enumerate(first+more)]}}])
rest=[lead]+mix([p for p in P if p is not lead])
bl=f'<div class="wrap ptop"><h1>Plain answers about automation.</h1><p>What to fix first, what to leave alone, and how to get your team to use it.</p></div><section class="blog"><div class="wrap"><div class="find"><label class="vh" for="find">Search the articles</label><input type="search" id="find" placeholder="Search {len(P)} articles" autocomplete="off"></div><div class="filters" role="group" aria-label="Choose a topic"><button type="button" aria-pressed="true" data-c="">All</button>'+''.join(f'<button type="button" aria-pressed="false" data-c="{c}">{c}</button>' for c in cats)+'</div><h2 class="vh">All articles</h2><p class="none" role="status" hidden>Nothing found. Try a shorter word, or <a href="{R}contact/">ask me</a>.</p><ul class="posts" id="all">'+''.join(tile(p,p is lead,True) for p in rest)+'</ul><p class="moreb"><button type="button" class="btn" id="more" hidden>Show more</button></p><p class="also-do">Prefer to start with one topic? '+', '.join(f'<a href="{{R}}{TP[c]["path"]}">{c}</a>' for c in cats)+'.</p></div></section>'
page('blog/','Blog: AI automation, ERP, CRM and training guides | Kaamplete','Practical guides by Dr Jay Vora on AI automation, ERP, CRM, payroll, dashboards and staff training for growing companies in India.',bl+band(),cur='blog',crumbs=[('Blog','blog/')],ld=[{"@type":"Blog","name":"Kaamplete blog","url":BASE+"blog/","author":GRAPH[2]}])
for p in P:
    s=BYS[p['service']];rel=[BYP[x.strip()] for x in p['related'].split(',')];path=f'blog/{p["slug"]}/';day=p['day'];upd=p['upd'];nice=f'{day.day} {day:%B %Y}'
    b=f'''<article><div class="wrap"><p class="crumb"><a href="{{R}}blog/">Blog</a> <span aria-hidden="true">/</span> <a href="{{R}}{TP[p['cat']]['path']}">{p['cat']}</a></p><h1>{p['title']}</h1><p class="sum">{p['desc']}</p>
<div class="byl"><img src="{{R}}jay-vora.jpg" width="44" height="44" alt=""><div><a href="{{R}}about/">Dr Jay Vora</a><span>{f'Updated <time datetime="{upd}">{upd.day} {upd:%B %Y}</time>' if upd>day else f'<time datetime="{day}">{nice}</time>'}, {mins(p)} min read</span></div></div></div>
<div class="cover"><img src="cover.svg" width="1200" height="675" alt="{e(p['alt'])}"></div>
<div class="wrap"><div class="tldr"><h2>In short</h2><p>{p['short']}</p></div><div class="prose">{p['html']}</div>
{f'<div class="srcl"><h2>Sources</h2>{p["src"]}</div>' if p['src'] else ''}
<aside class="next"><h2>{p['ask']}</h2><p>{s[4]} That is what I build under {s[1]}.</p><a class="btn" href="{{R}}services/{s[0]}/">See how it works</a></aside></div></article>
<section class="more"><div class="wrap"><h2>Read next.</h2><ul class="posts">{''.join(tile(r) for r in rel)}</ul></div></section>'''
    page(path,p['seo']+' | Kaamplete',p['desc'],b,cur='blog',crumbs=[('Blog','blog/'),(p['cat'],TP[p['cat']]['path']),(p['title'],path)],img=path+'share.jpg',alt=p['title'],typ='article',
      ld=[{"@type":"BlogPosting","headline":p['title'],"description":p['desc'],"image":BASE+path+'share.jpg',"datePublished":str(day),"dateModified":str(upd),"articleSection":p["cat"],"inLanguage":"en-IN","mainEntityOfPage":BASE+path,"author":{"@type":"Person","name":"Dr Jay Vora","url":BASE+"about/"},"publisher":{"@type":"Organization","name":"Kaamplete","url":BASE,"logo":BASE+"apple-touch-icon.png"}}])
    (OUT/path/'cover.svg').write_text(art.draw(p['art'],p['n']) if 'art' in p else covers.cover(p['slug']))
page('404','Page not found | Kaamplete','This page does not exist.','<div class="wrap ptop"><h1>This page is not here.</h1><p>The link may be old. Try the <a href="{R}">home page</a>, the <a href="{R}services/">services</a> or the <a href="{R}blog/">blog</a>.</p></div>',noindex=True)
# ---------- files
a=OUT/'assets';a.mkdir(exist_ok=True)
(a/'site.css').write_text((H/'base.css').read_text()+(H/'extra.css').read_text())
for f in('site.js','demo.js','calc.js','inter.woff2'):shutil.copy(H/f,a/f)
urls=['','services/','industries/','how-it-works/','calculator/','privacy/']+[f"industries/{g['slug']}/" for g in IN]+[f'services/{x[0]}/' for x in S]+['about/','contact/','blog/']+[t['path'] for t in TP.values()]+[f'blog/{p["slug"]}/' for p in P]
MOD={f'blog/{p["slug"]}/':p['upd'] for p in P}|{t['path']:max(p['upd'] for p in P if p['cat']==c) for c,t in TP.items()}|{'privacy/':PDAY,'blog/':max(p['upd'] for p in P)}
(OUT/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'<url><loc>{BASE}{u}</loc><lastmod>{MOD.get(u,DAY)}</lastmod></url>\n' for u in urls)+'</urlset>\n')
(OUT/'feed.xml').write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<rss version="2.0"><channel><title>Kaamplete blog</title><link>{BASE}blog/</link><description>Plain answers about automation, by Dr Jay Vora.</description><language>en-in</language>'+''.join(f'<item><title>{e(p["title"])}</title><link>{BASE}blog/{p["slug"]}/</link><guid>{BASE}blog/{p["slug"]}/</guid><description>{e(p["desc"])}</description><pubDate>{p["day"]:%a, %d %b %Y} 00:00:00 +0530</pubDate></item>' for p in sorted(rest,key=lambda p:-p['n'])[:50])+'</channel></rss>\n')
(OUT/'robots.txt').write_text(f'User-agent: *\nAllow: /\n\nSitemap: {BASE}sitemap.xml\n')
(OUT/f'{INDEXNOW}.txt').write_text(INDEXNOW)
(OUT/'.nojekyll').touch()

print(len(P),'posts')
