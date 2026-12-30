{
const demos={
 enquiry:{paper:'<div class="mail"><dl><dt>From</dt><dd>A new customer</dd><dt>Subject</dt><dd>Price for 120 units</dd></dl><p>Hello,</p><p>Can you quote for <mark>120 units</mark>, delivered to <mark>Pune</mark> by <mark>the 14th</mark>?</p><p>We would like to confirm this week.</p></div>',steps:['Read the quantity, city and date','Checked stock and the price list','Drafted the quote and a reply','Added the enquiry to your CRM'],go:'Send quote',note:'Nothing goes out until you say so.',done:'Quote sent. A follow-up is set for Thursday.'},
 invoice:{paper:'<h4>Packaging invoice, due in 15 days</h4><table><tr><th>Item</th><th>Amount</th></tr><tr><td>Boxes, 600</td><td>₹42,000</td></tr><tr><td>Tape, 40 rolls</td><td>₹3,600</td></tr><tr class="odd"><td>Delivery</td><td>₹3,000</td></tr><tr class="sum"><td>Total</td><td>₹48,600</td></tr></table>',steps:['Read the invoice, line by line','Matched it to the purchase order','Flagged a delivery charge you never agreed','Prepared the entry for your books'],go:'Query the charge',note:'The odd charge is yours to judge.',done:'Entry saved. The charge is queried with the supplier.'},
 report:{paper:'<h4>Sales this week, best on Friday</h4><div class="week"><span style="height:46%"></span><span style="height:58%"></span><span style="height:52%"></span><span style="height:74%"></span><span style="height:100%"></span></div><div class="days"><span>Mon</span><span>Tue</span><span>Wed</span><span>Thu</span><span>Fri</span></div>',steps:['Pulled figures from the CRM and sheets','Removed duplicate entries','Compared the week with the last one','Wrote a five-line summary'],go:'Share report',note:'Read it first, then share it.',done:'Shared with the sales team, before the meeting.'}
};
const $=i=>document.getElementById(i),still=matchMedia('(prefers-reduced-motion:reduce)').matches,tick='<svg class="tick" viewBox="10 4 50 48" aria-hidden="true"><path d="M18 32L29 43L52 13"/></svg>',finished=new Set();
const tabs=[...document.querySelectorAll('.pick button')];
let cur,timers=[];
const show=k=>{
 cur=k;const d=demos[k],over=finished.has(k),now=still||over;timers.forEach(clearTimeout);timers=[];
 tabs.forEach(b=>b.setAttribute('aria-pressed',b.dataset.k===k));
 $('paper').innerHTML=d.paper;$('note').textContent=over?d.done:d.note;$('go').textContent=over?'Kaamplete':d.go;$('go').disabled=over||!still;
 $('steps').innerHTML=d.steps.map(s=>`<li class="${now?'done':''}">${tick}${s}</li>`).join('');
 if(!now){[...$('steps').children].forEach((li,i)=>timers.push(setTimeout(()=>li.className='done',400+i*420)));timers.push(setTimeout(()=>$('go').disabled=false,400+d.steps.length*420))}
};
tabs.forEach(b=>b.addEventListener('click',()=>show(b.dataset.k)));
$('go').addEventListener('click',()=>{finished.add(cur);$('note').textContent=demos[cur].done;$('go').textContent='Kaamplete';$('go').disabled=true;tabs.find(b=>b.dataset.k===cur).classList.add('ok')});
show('enquiry');
}
