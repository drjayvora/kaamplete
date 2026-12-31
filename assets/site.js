{
const d=document,$$=(s,r=d)=>[...r.querySelectorAll(s)],still=matchMedia('(prefers-reduced-motion:reduce)').matches;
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
// blog filter
const fs=$$('.filters button');
fs.forEach(b=>b.addEventListener('click',()=>{fs.forEach(x=>x.setAttribute('aria-pressed',x===b));const c=b.dataset.c;$$('.posts li').forEach(l=>{l.hidden=!!c&&l.dataset.c!==c;l.classList.toggle('lead1',!c&&l.hasAttribute('data-lead'))})}));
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
   const j=await r.json();if(!r.ok||!j.success)throw 0;f.reset();say('Message sent. I will get back to you.')}
  catch{say('That did not go through, and your message is still here. Try again, or write to jayhvora@hotmail.com.')}
  btn.disabled=false})}
const cp=d.getElementById('copy');
cp&&cp.addEventListener('click',async()=>{try{await navigator.clipboard.writeText('jayhvora@hotmail.com');cp.textContent='Copied'}catch{cp.textContent='Select the address above to copy it'}});
}
