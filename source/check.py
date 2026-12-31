"""Checks every article: duplicates, lengths, links, wording, overlap. Lines that start with FIX must be solved.
BLOCK=word1,word2 adds words that must not appear."""
import re,glob,pathlib,collections,itertools,sys
R=pathlib.Path(__file__).resolve().parent.parent;P=R/'source/posts';O=pathlib.Path(sys.argv[1]) if len(sys.argv)>1 else R
import builtins,os
fails=[]
def say(*a):fails.append(a);builtins.print('FIX',*a)
M={}
for f in sorted(P.glob('*.md')):
    h,b=f.read_text().split('\n---\n',1);m=dict(l.split(': ',1) for l in h.splitlines());m['b']=b;m['n']=int(f.name.split('-')[0]);k=f.stem.split('-',1)[1];assert k not in M,k;M[k]=m
new=[k for k in M if M[k]['n']>16];print(len(M),len(new))
for f in('title','seo','desc','ask','art'):
    for v,c in collections.Counter(M[k].get(f) for k in M).items():
        if c>1 and v:say('dup',f,c,v)
for k in M:
    m=M[k]
    if m['n']>16:
        if len(m['seo'])>52:say('seo',len(m['seo']),k)
        if not 90<=len(m['desc'])<=165:say('desc',len(m['desc']),k)
        w=len(m['b'].split())
        if w<380:say('short',w,k)
        if ':::' not in m['b']:say('nofig',k)
    for x in re.findall(r'\]\(b:([\w-]+)\)',m['b'])+[x.strip() for x in m['related'].split(',')]:
        if x not in M:say('missing',k,x)
    if k in m['related'].split(', '):say('self',k)
    if len(set(m['related'].split(', ')))!=3:say('rel',k)
    for x in re.findall('—|–|\\bseamless|\\bdelve|game.chang|unlock'+''.join('|'+re.escape(w) for w in os.environ.get('BLOCK','').split(',') if w),str(m),re.I):say('word',k,x)
sh=lambda t:(lambda w:set(zip(*[w[i:] for i in range(8)])))(re.findall(r'\w+',t.lower()))
S={k:sh(M[k]['b']) for k in M};c=collections.Counter(x for s in S.values() for x in s)
print('most shared',[(' '.join(a),n) for a,n in c.most_common(8)])
T=sorted(((len(S[a]&S[b])/min(len(S[a]),len(S[b])),a,b) for a,b in itertools.combinations(S,2)),reverse=True)[:5];print(T)
if T[0][0]>.06:say('too similar',T[0])
bad=set()
for f in O.rglob('*.html'):
    if 'source' in f.relative_to(O).parts:continue
    for u in re.findall(r'(?:href|src)="([^"#?]+)',f.read_text()):
        if re.match(r'https?:|mailto:|tel:',u):continue
        q=(O/u[1:]) if u[0]=='/' else f.parent/u
        q=q.resolve()
        if not (q.exists() or (R/q.relative_to(O)).exists()):bad.add((str(f.relative_to(O)),u))
[say('broken link',x) for x in sorted(bad)]
inb=collections.Counter(x for k in M for x in set(re.findall(r'\]\(b:([\w-]+)\)',M[k]['b'])+M[k]['related'].split(', ')))
[say('no other article links to',k) for k in M if not inb[k]]
for f in (O/'blog').rglob('*.html'):
    t=re.sub(r' data-x="[^"]*"','',f.read_text())
    if ':::' in t or '**' in t or re.search(r'FIG\d',t):say('leftover markup',f)
for k in new:
    if not (R/'blog'/k/'share.jpg').exists():say('no share.jpg, run share.py',k)
print('all good' if not fails else f'{len(fails)} to fix');sys.exit(bool(fails))
