{
const d=document,$$=(s,r=d)=>[...r.querySelectorAll(s)],still=matchMedia('(prefers-reduced-motion:reduce)').matches;
// menu
const burger=d.querySelector('.burger'),has=d.querySelector('.has'),drop=has.querySelector('button'),wide=matchMedia('(min-width:821px)');
const open=v=>{has.classList.toggle('open',v);drop.setAttribute('aria-expanded',v)};
let t;
burger.addEventListener('click',()=>{const v=burger.getAttribute('aria-expanded')!=='true';burger.setAttribute('aria-expanded',v);d.documentElement.style.overflow=v?'hidden':'';});
const shut=()=>{burger.setAttribute('aria-expanded',false);d.documentElement.style.overflow='';open(false)};
drop.addEventListener('click',()=>open(!has.classList.contains('open')));
has.addEventListener('pointerenter',e=>{if(wide.matches&&e.pointerType==='mouse'){clearTimeout(t);t=setTimeout(()=>open(true),90)}});
has.addEventListener('pointerleave',e=>{if(wide.matches&&e.pointerType==='mouse'){clearTimeout(t);t=setTimeout(()=>open(false),220)}});
has.addEventListener('focusout',e=>{if(wide.matches&&e.relatedTarget&&!has.contains(e.relatedTarget))open(false)});
d.addEventListener('keydown',e=>{if(e.key==='Escape'){if(has.contains(d.activeElement)&&has.classList.contains('open'))drop.focus();clearTimeout(t);shut()}});
d.addEventListener('click',e=>{if(!has.contains(e.target))open(false)});
$$('header nav a').forEach(a=>a.addEventListener('click',shut));
wide.addEventListener('change',shut);
// step-by-step flows
const step=(p,k)=>{const n=+p.dataset.n;p.dataset.step=k;$$('[data-at]',p).forEach(x=>x.classList.toggle('on',+x.dataset.at<=k));
 $$('.rail4 li',p).forEach(x=>x.classList.toggle('past',+x.dataset.at<k));p.classList.toggle('fin',k>=n)};
const play=p=>{clearInterval(p.t);if(still)return step(p,+p.dataset.n);step(p,0);let k=0;p.t=setInterval(()=>{step(p,++k);if(k>=+p.dataset.n)clearInterval(p.t)},950)};
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){io.unobserve(e.target);play(e.target.closest('.play'))}}),{threshold:.35});
$$('.play').forEach(p=>{if(still)return step(p,+p.dataset.n);step(p,0);io.observe(p.querySelector('.stage')||p.querySelector('.rail4,.hb')||p);const b=p.querySelector('.again');b&&b.addEventListener('click',()=>play(p))});
// services sub menu
const jump=$$('.jump a');
if(jump.length){const so=new IntersectionObserver(es=>es.forEach(e=>{if(!e.isIntersecting)return;jump.forEach(a=>{const on=a.hash==='#'+e.target.id;a.classList.toggle('now',on);if(on){a.setAttribute('aria-current','true');const u=a.closest('ul');u.scrollTo({left:a.offsetLeft-u.clientWidth/2+a.offsetWidth/2,behavior:still?'auto':'smooth'})}else a.removeAttribute('aria-current')})}),{rootMargin:'-30% 0px -65% 0px'});$$('.svc').forEach(s=>so.observe(s))}
// blog filter
const fs=$$('.filters button');
fs.forEach(b=>b.addEventListener('click',()=>{fs.forEach(x=>x.setAttribute('aria-pressed',x===b));const c=b.dataset.c;$$('.posts li').forEach(l=>{l.hidden=!!c&&l.dataset.c!==c;l.classList.toggle('lead1',!c&&l.hasAttribute('data-lead'))})}));
// contact form: writes the email, the visitor sends it
const f=d.getElementById('write');
if(f){const cs=$$('.chips button',f);cs.forEach(c=>c.addEventListener('click',()=>{const v=c.getAttribute('aria-pressed')!=='true';cs.forEach(x=>x.setAttribute('aria-pressed',v&&x===c))}));
 f.addEventListener('submit',e=>{e.preventDefault();const v=Object.fromEntries(new FormData(f)),c=cs.find(x=>x.getAttribute('aria-pressed')==='true');
  const body=['Hello Dr Vora,','',v.task||'',v.now?'\nHow it works today: '+v.now:'','','Regards,',v.name||''].join('\n');
  location.href='mailto:jayhvora@hotmail.com?subject='+encodeURIComponent(c?c.textContent+': can this be automated?':'A task we want to automate')+'&body='+encodeURIComponent(body);
  d.getElementById('sent').textContent='Your email app should now be open with the message written. If it is not, copy the address and write to me directly.'})}
const cp=d.getElementById('copy');
cp&&cp.addEventListener('click',async()=>{try{await navigator.clipboard.writeText('jayhvora@hotmail.com');cp.textContent='Copied'}catch{cp.textContent='Select the address above to copy it'}});
}
