{
const d=document,$$=(s,r=d)=>[...r.querySelectorAll(s)],still=matchMedia('(prefers-reduced-motion:reduce)').matches;
// Google Analytics: nothing loads and no cookie is set until the visitor presses Allow
const ga=d.documentElement.dataset.ga,mem={get:()=>{try{return localStorage.getItem('analytics')}catch{return null}},set:v=>{try{localStorage.setItem('analytics',v)}catch{}}};
let live=false;
const gtag=function(){window.dataLayer.push(arguments)},track=(n,p)=>{if(live)gtag('event',n,p)};
const count=()=>{if(!ga||live)return;live=true;window['ga-disable-'+ga]=false;window.dataLayer=window.dataLayer||[];
 gtag('consent','default',{ad_storage:'denied',ad_user_data:'denied',ad_personalization:'denied',analytics_storage:'granted'});
 gtag('js',new Date());
 // the part after # can hold a note the visitor is about to send, so it is never passed on
 gtag('config',ga,{page_location:location.origin+location.pathname+location.search,allow_google_signals:false,allow_ad_personalization_signals:false});
 const s=d.createElement('script');s.async=true;s.src='https://www.googletagmanager.com/gtag/js?id='+ga;d.head.append(s)};
const stop=()=>{live=false;window['ga-disable-'+ga]=true;d.cookie.split(';').map(c=>c.split('=')[0].trim()).filter(c=>/^_ga/.test(c)).forEach(c=>[location.hostname,'.'+location.hostname].forEach(h=>d.cookie=`${c}=;path=/;domain=${h};max-age=0`))};
const askGa=()=>{if(d.querySelector('.ck'))return;const b=d.createElement('section');b.className='ck';b.setAttribute('aria-label','Cookies');
 b.innerHTML='<p>May I use Google Analytics cookies to see which pages help people? <a>Privacy</a></p><div><button type="button" data-v="no">No thanks</button><button type="button" data-v="yes">Allow</button></div>';
 b.querySelector('a').href=d.querySelector('footer .base a').href;
 b.addEventListener('click',e=>{const v=e.target.dataset.v;if(!v)return;mem.set(v);b.remove();v==='yes'?count():stop()});d.body.append(b);return b};
if(ga){const v=mem.get();v==='yes'?count():v||askGa();
 d.getElementById('cookies')?.addEventListener('click',()=>{const b=askGa();b&&b.querySelector('button').focus()});
 d.addEventListener('click',e=>{const h=e.target.closest?.('a')?.href||'';if(/^https:\/\/wa\.me/.test(h))track('contact_click',{method:'whatsapp'});else if(h.startsWith('mailto:'))track('contact_click',{method:'email'})})}
// menu
const burger=d.querySelector('.burger'),has=d.querySelector('.has'),drop=has.querySelector('button'),wide=matchMedia('(min-width:821px)');
const menu=has.querySelector('.menu');
const open=v=>{if(v&&wide.matches)document.body.style.setProperty('--mh',menu.offsetHeight+'px');has.classList.toggle('open',v);drop.setAttribute('aria-expanded',v)};
let t;
burger.addEventListener('click',()=>{const v=burger.getAttribute('aria-expanded')!=='true';burger.setAttribute('aria-expanded',v);d.documentElement.style.overflow=v?'hidden':'';});
const shut=()=>{burger.setAttribute('aria-expanded',false);d.documentElement.style.overflow='';open(false)};
drop.addEventListener('click',()=>open(!has.classList.contains('open')));
has.addEventListener('pointerenter',e=>{if(wide.matches&&e.pointerType==='mouse'){clearTimeout(t);t=setTimeout(()=>open(true),140)}});
has.addEventListener('pointerleave',e=>{if(wide.matches&&e.pointerType==='mouse'){clearTimeout(t);t=setTimeout(()=>open(false),220)}});
has.addEventListener('focusout',e=>{if(wide.matches&&e.relatedTarget&&!has.contains(e.relatedTarget))open(false)});
d.addEventListener('keydown',e=>{if(e.key==='Escape'){if(has.contains(d.activeElement)&&has.classList.contains('open'))drop.focus();clearTimeout(t);shut()}});
d.addEventListener('click',e=>{if(!has.contains(e.target))open(false)});
$$('header nav a').forEach(a=>a.addEventListener('click',shut));
wide.addEventListener('change',shut);
// step-by-step flows
const step=(p,k)=>{const n=+p.dataset.n;p.dataset.step=k;$$('[data-at]',p).forEach(x=>{const a=+x.dataset.at;x.classList.toggle('on',a<=k);x.classList.toggle('now',a===k&&k<n)});
 $$('.rail4 li',p).forEach(x=>x.classList.toggle('past',+x.dataset.at<k));p.classList.toggle('fin',k>=n)};
// a flow never starts empty: step one is already lit when it comes into view
const first=p=>Math.min(1,+p.dataset.n-1);
const play=p=>{clearInterval(p.t);if(still)return step(p,+p.dataset.n);let k=first(p);step(p,k);p.t=setInterval(()=>{step(p,++k);if(k>=+p.dataset.n)clearInterval(p.t)},1000)};
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){io.unobserve(e.target);play(e.target.closest('.play'))}}),{threshold:.35});
$$('.play').forEach(p=>{if(still)return step(p,+p.dataset.n);step(p,first(p));io.observe(p.querySelector('.stage')||p.querySelector('.rail4,.hb,.tl li')||p);const b=p.querySelector('.again');b&&b.addEventListener('click',()=>play(p))});
// services sub menu
const jump=$$('.jump a');
if(jump.length){const so=new IntersectionObserver(es=>es.forEach(e=>{if(!e.isIntersecting)return;jump.forEach(a=>{const on=a.hash==='#'+e.target.id;a.classList.toggle('now',on);if(on){a.setAttribute('aria-current','true');const u=a.closest('ul');u.scrollTo({left:a.offsetLeft-u.clientWidth/2+a.offsetWidth/2,behavior:still?'auto':'smooth'})}else a.removeAttribute('aria-current')})}),{rootMargin:'-30% 0px -65% 0px'});$$('.svc').forEach(s=>so.observe(s))}
// blog: topic, search and show more (every link stays in the page)
const al=d.getElementById('all');
if(al){const fs=$$('.filters button'),li=[...al.children],inp=d.getElementById('find'),mo=d.getElementById('more'),no=d.querySelector('.none');let c='',n=25;
 li.forEach(l=>l.dataset.t=(l.textContent+' '+l.dataset.q+' '+l.dataset.c).toLowerCase());
 const show=()=>{const w=inp.value.toLowerCase().split(/\s+/).filter(Boolean),hit=li.filter(l=>(!c||l.dataset.c===c)&&w.every(x=>l.dataset.t.includes(x)));
  li.forEach(l=>{l.hidden=true;l.classList.toggle('lead1',!c&&!w.length&&l.hasAttribute('data-lead'))});hit.slice(0,n).forEach(l=>l.hidden=false);mo.hidden=hit.length<=n;no.hidden=hit.length>0;return hit};
 fs.forEach(b=>b.addEventListener('click',()=>{fs.forEach(x=>x.setAttribute('aria-pressed',x===b));c=b.dataset.c;n=c?24:25;show()}));
 inp.addEventListener('input',()=>{n=24+!c;show()});
 mo.addEventListener('click',()=>{const o=n;n+=24;const h=show()[o];h&&h.querySelector('a').focus({preventScroll:true})});show()}
// small calculators in articles: the formula sits on each result
$$('.sumf').forEach(f=>{const inp=[...f.querySelectorAll('input')],o=[...f.querySelectorAll('dd')].map(x=>({x,k:x.dataset.k})),ks=inp.map(i=>i.name).concat(o.map(r=>r.k),'min','max');
 o.forEach(r=>r.go=new Function(...ks,'return '+r.x.dataset.x));
 f.addEventListener('submit',e=>e.preventDefault());
 f.addEventListener('input',()=>{const v={min:Math.min,max:Math.max};inp.forEach(i=>v[i.name]=Math.max(0,+i.value||0));
  o.forEach(({x,k,go})=>{const n=v[k]=go(...ks.map(z=>v[z])),{f:t,alt}=x.dataset;
   x.textContent=isFinite(n)&&!(alt&&n<=0)?t.replace(/\{(\d)\}/,(_,d)=>(Math.abs(n)<1e-9?0:n).toLocaleString('en-IN',{minimumFractionDigits:+d,maximumFractionDigits:+d})):alt||'not possible'})})});
// contact form: writes the email, the visitor sends it
const f=d.getElementById('write');
if(f){const ph=f.elements.phone,nm=f.elements.name;
 // a name of only spaces, or a phone number that cannot be one, is caught before sending
 const check=()=>{const n=ph.value.replace(/\D/g,'').length;ph.setCustomValidity(ph.value&&(n<8||n>15||/[^\d\s+().-]/.test(ph.value))?'Please enter a phone number with 8 to 15 digits.':'');nm.setCustomValidity(nm.value&&!nm.value.trim()?'Please enter your name.':'')};
 f.addEventListener('input',check);
 const nt=location.hash.match(/^#note=(.+)/);if(nt)try{f.elements.message.value=decodeURIComponent(nt[1]).slice(0,600)}catch{}
 const say=t=>d.getElementById('sent').textContent=t,btn=f.querySelector('.btn');check();
 f.addEventListener('submit',async e=>{e.preventDefault();const v=Object.fromEntries([...new FormData(f)].map(([k,x])=>[k,x.trim()]).filter(([,x])=>x)),about=v.about||'General';
  if(!f.dataset.key){location.href='mailto:jayhvora@hotmail.com?subject='+encodeURIComponent('Website enquiry: '+about)+'&body='+encodeURIComponent([v.message&&v.message+'\n',v.name,v.phone,v.email].filter(Boolean).join('\n'));
   return say('Your email app should now be open with the message written. If it is not, write to me directly at jayhvora@hotmail.com.')}
  btn.disabled=true;say('Sending');
  try{const r=await fetch('https://api.web3forms.com/submit',{method:'POST',headers:{'Content-Type':'application/json',Accept:'application/json'},body:JSON.stringify({access_key:f.dataset.key,subject:'Website enquiry: '+about,from_name:'Kaamplete website',...v,about,botcheck:!!v.botcheck})});
   const j=await r.json();if(!r.ok||!j.success)throw 0;f.reset();say('Message sent. I will get back to you.');track('generate_lead',{method:'form',topic:about})}
  catch{say('That did not go through, and your message is still here. Try again, or write to jayhvora@hotmail.com.')}
  btn.disabled=false})}
const cp=d.getElementById('copy');
cp&&cp.addEventListener('click',async()=>{try{await navigator.clipboard.writeText('jayhvora@hotmail.com');cp.textContent='Copied'}catch{cp.textContent='Select the address above to copy it'}});
}
