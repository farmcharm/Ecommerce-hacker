document.documentElement.classList.add('js');{const m=document.querySelector('.menu'),n=m.parentNode;m.addEventListener('click',()=>m.setAttribute('aria-expanded',n.classList.toggle('open')));n.addEventListener('click',e=>{if(e.target.closest('a')){n.classList.remove('open');m.setAttribute('aria-expanded','false')}})}
{
const Q=(s,r=document)=>[...r.querySelectorAll(s)],store={get(k){try{return JSON.parse(localStorage.getItem(k))||[]}catch{return[]}},set(k,v){try{localStorage.setItem(k,JSON.stringify(v))}catch{}}};
// Audits: tick boxes, live score, remembered in this browser
for(const a of Q('[data-audit]')){
  const key='eh-'+a.dataset.audit,boxes=Q('input[type=checkbox]',a),says=JSON.parse(a.dataset.says),out=a.querySelector('.score'),say=a.querySelector('.say'),saved=store.get(key);
  boxes.forEach(b=>b.checked=saved.includes(b.id));
  const draw=()=>{const n=boxes.filter(b=>b.checked).length;out.textContent=n+' of '+boxes.length;say.textContent=n?says.find(([min])=>n>=min)[1]:'Tick the first one that’s true to start.'};
  a.addEventListener('change',()=>{draw();store.set(key,boxes.filter(b=>b.checked).map(b=>b.id))});draw();
}
const num=i=>Math.max(0,parseFloat(document.getElementById(i).value)||0),put=(i,v)=>document.getElementById(i).textContent=v,f=n=>Number.isFinite(n)?Math.ceil(n-1e-9).toLocaleString('en-US'):'–',usd=n=>'$'+Math.round(n).toLocaleString('en-US');
// Growth goal calculator
if(document.getElementById('g-gap')){
  const go=()=>{const o=num('g-gap')/num('g-aov');put('o-orders',f(o));put('o-day',f(o/num('g-days')));put('o-visits',f(Math.ceil(o-1e-9)/(num('g-cr')/100)))};
  Q('#gapcalc input').forEach(e=>e.addEventListener('input',go));go();
}
// Small gains add up
if(document.getElementById('n-v')){
  const go=()=>{const g=['v','c','a'].map(k=>1+num('u-'+k)/100),s1=num('n-v')*num('n-c')/100*num('n-a'),s2=s1*g[0]*g[1]*g[2],m=Math.max(s2,1),row=(n,v,w)=>`<div class="row sales${w}"><span>${n}</span><span><i style="width:${v/m*100}%"></i></span><span>${usd(v)}</span></div>`;
    document.getElementById('bars').innerHTML=row('Today',s1,' w')+row('After',s2,'');
    put('verdict',s2>s1?`That’s ${+((s2/s1-1)*100).toFixed(1)}% more, or ${usd(s2-s1)} in extra sales a year.`:'Raise a number to see what happens.')};
  Q('#grow input').forEach(e=>e.addEventListener('input',go));go();
}
// TikTok halo calculator
if(document.getElementById('h-b')){
  const go=()=>{const base=num('h-b')*(1+(parseFloat(document.getElementById('h-s').value)||0)/100),h=num('h-t')-base,k=num('h-k');put('o-h',h>0?usd(h):'$0');put('o-r',h>0&&k?'$'+(h/k).toFixed(2):'–');put('o-rt',h>0?k?'sold elsewhere for every $1 on TikTok Shop':'add TikTok Shop sales to compare':'no halo in these weeks')};
  Q('#halocalc input').forEach(e=>e.addEventListener('input',go));go();
}
// How much of the claimed halo to count
if(document.getElementById('cut-k')){
  const go=()=>{const c=num('cut-k')*(num('cut-w')+num('cut-a'));put('cut-c',usd(c));put('cut-l',usd(c*.3));put('cut-o',usd(c*.4))};
  Q('#cut input').forEach(e=>e.addEventListener('input',go));go();
}
// Attribution model comparison: shares of one $100 order
const am=document.getElementById('am');
if(am){
  const steps=['Social Ad','Search Ad','Email','Organic'],decay=[1,2,4,8].map(x=>x/15*100),T=[['Last Touch',[0,0,0,100],'Organic looks like your only good channel. The social ad looks worthless.'],['First Touch',[100,0,0,0],'The social ad looks like the hero. The organic visit that closed the sale gets nothing.'],['Equal Weight',[25,25,25,25],'Everyone gets a share, so nobody stands out.'],['Time Decay',decay,'Organic still wins, but the earlier steps show up. Here each step gets twice as much as the one before.'],['Position Based',[40,10,10,40],'The social ad and organic share the win. The search ad and email get the rest.']];
  const go=i=>{document.getElementById('abars').innerHTML=steps.map((s,k)=>`<div class="row"><span>${s}</span><span><i style="width:${T[i][1][k]}%"></i></span><span>$${Math.round(T[i][1][k])}</span></div>`).join('');put('asay',T[i][2]);Q('button',am).forEach((b,k)=>b.setAttribute('aria-pressed',k==i))};
  am.innerHTML=T.map(t=>`<button type="button">${t[0]}</button>`).join('');Q('button',am).forEach((b,i)=>b.addEventListener('click',()=>go(i)));go(0);
}
// Topic boxes: show one topic at a time, and remember the one picked on another page
const panels=Q('[data-panel]');
if(panels.length){
  const pick=(k,go)=>{panels.forEach(p=>p.hidden=p.dataset.panel!=k);Q('.topic[data-topic]').forEach(t=>t.dataset.topic==k?t.setAttribute('aria-current','true'):t.removeAttribute('aria-current'));document.getElementById('q-topic').value=k;if(go)document.getElementById('panels').scrollIntoView()},
    saved=()=>{try{const k=sessionStorage.getItem('eh-topic');sessionStorage.removeItem('eh-topic');return k}catch{}};
  const here=()=>document.getElementById('panels').offsetParent;
  document.addEventListener('click',e=>{const t=e.target.closest('[data-topic]');if(t&&here()){e.preventDefault();pick(t.dataset.topic,true)}});
  const start=()=>{const k=saved();if(k&&here())pick(k,true)};pick(panels[0].dataset.panel);start();addEventListener('hashchange',()=>setTimeout(start,0));
}
document.addEventListener('click',e=>{const t=e.target.closest('[data-topic]');if(t&&!e.defaultPrevented)try{sessionStorage.setItem('eh-topic',t.dataset.topic)}catch{}});
for(const a of Q('[data-jump]'))a.addEventListener('click',e=>{e.preventDefault();document.getElementById(a.dataset.jump).scrollIntoView()});
// Forms. window.EH_FORM is where they post. Without it, nothing is sent.
for(const m of Q('form:not(#quiz)'))m.addEventListener('submit',async e=>{
  e.preventDefault();const msg=m.parentElement.querySelector('.msg'),url=window.EH_FORM;
  const next=()=>{if(m.dataset.next)setTimeout(()=>{location.href=window.EH_PREVIEW?'#'+m.dataset.next:m.dataset.next+'.html'},1200)};
  if(!url){next();msg.textContent='This is a preview. The form isn’t connected yet, so nothing was sent.';return}
  msg.textContent='Sending…';
  try{const r=await fetch(url,{method:'POST',body:new URLSearchParams(new FormData(m))});if(!r.ok)throw 0;m.reset();msg.textContent=m.dataset.ok;next()}
  catch{msg.textContent='That didn’t go through. Please try again.'}
});
// Start here: one question at a time. The email is sent at the first step, the answers at the end.
const quiz=document.getElementById('quiz');
if(quiz){
  const S=Q('fieldset',quiz),err=quiz.querySelector('.err'),next=document.getElementById('q-next'),back=document.getElementById('q-back');let at=0,sent='';
  const link=(id,t,p)=>{const a=document.getElementById(id);a.textContent=t;a.href=window.EH_PREVIEW?'#'+p:p+'.html'},
  send=async()=>{if(!window.EH_FORM)return false;try{return(await fetch(window.EH_FORM,{method:'POST',body:new URLSearchParams(new FormData(quiz))})).ok}catch{return false}},
  show=n=>{at=n;S.forEach((s,i)=>s.hidden=i!=n);err.textContent='';back.hidden=!n;next.textContent=n?n==S.length-1?'Show My Result':'Next':'Start';quiz.querySelector('.prog i').style.width=n/(S.length-1)*100+'%';quiz.querySelector('.count').textContent=n?`Question ${n} of ${S.length-1}`:'Takes about a minute'},
  // First match wins: heading, message, main button, second button
  pick=(d,ch,se)=>d.stage=='starting'||d.sales=='none'||se.includes('nowhere')?['Learn what each channel does first','My course is for stores that already sell, so don’t buy it yet. Start with the guide to every channel, so you know your options before you spend on ads.',['Digital Channel Overview','ecommerce-marketing-channels'],['Try the UX Audit','audit-ux']]
    :!se.includes('website')?['Know your numbers on every marketplace','A marketplace controls most of the page, so your own website audits can wait. Start with a growth goal. It works anywhere you sell.',['Set Your Growth Goal','audit-growth-goal'],['Digital Channel Overview','ecommerce-marketing-channels']]
    :d.analytics=='no'?['Start by seeing your visitors','Set up Google Analytics first. It’s free, and it shows you where to grow. While it collects data, run the UX audit, which doesn’t need any.',['Run the UX Audit','audit-ux'],['See the Visitors Audit','audit-visitors']]
    :d.analytics=='unsure'?['Find your real front door','You have the data, so let’s use it. This audit starts with one question: which page do most customers walk in on?',['Run the Visitors Audit','audit-visitors'],['Run the UX Audit','audit-ux']]
    :ch.filter(x=>x!='none').length<2?['Add a second source of visitors','A new channel can bring in people who’ve never heard of you. Set your goal first, so you know how many visits you need from it.',['Set Your Growth Goal','audit-growth-goal'],['Ecommerce Training','course']]
    :d.stage=='mature'?['Decide where the next dollar goes','You have the visitors and the data. Set your growth goal, then pick the three moves that get you there.',['Set Your Growth Goal','audit-growth-goal'],['Store Audit','store-audit']]
    :['Turn more of your visitors into buyers','You have several sources of visitors and you know your data. Your next gain is probably on the page itself.',['Run the UX Audit','audit-ux'],['Ecommerce Training','course']];
  // "None" and real choices can't both be ticked
  quiz.addEventListener('change',e=>{const t=e.target;if(t.type!='checkbox'||!t.checked)return;const no=v=>v=='none'||v=='nowhere';Q(`[name="${t.name}"]`,quiz).forEach(x=>{if(x!=t&&(no(t.value)||no(x.value)))x.checked=false})});
  back.addEventListener('click',()=>show(at-1));
  quiz.addEventListener('submit',async e=>{
    e.preventDefault();const email=document.getElementById('q-email'),choice=Q('input[type=radio],input[type=checkbox]',S[at]);
    if(!at&&(!email.value.trim()||!email.checkValidity())){err.textContent='Please enter a valid email.';email.focus();return}
    if(choice.length&&!choice.some(c=>c.checked)){err.textContent='Pick one to keep going.';return}
    if(!at&&sent!=email.value){sent=email.value;send()}
    if(at<S.length-1){show(at+1);S[at].querySelector('input,textarea').focus({preventScroll:true});return}
    const f=new FormData(quiz),[h,p,a,b]=pick(Object.fromEntries(f),f.getAll('channels'),f.getAll('sell')),big=['80k-800k','over-800k'].includes(f.get('sales')),r=document.getElementById('result'),m=r.querySelector('.msg');
    r.querySelector('h1').textContent=h;r.querySelector('.lead').textContent=p;link('r-a',...a);link('r-b',...(big?['Store Audit','store-audit']:b[1]=='store-audit'?['Ecommerce Training','course']:b));quiz.hidden=true;r.hidden=false;r.focus();
    if(!window.EH_FORM)m.textContent='This is a preview. The form isn’t connected yet, so nothing was sent.';
    else if(!await send())m.textContent='Your answers didn’t reach me, but your result above still works.';
  });show(0);
}
for(const a of Q('a[href="#join"]'))a.addEventListener('click',e=>{e.preventDefault();document.getElementById('join').scrollIntoView();document.getElementById('email').focus({preventScroll:true})});
}
// Is the A/B test result real? Two-proportion z-test, two-sided, 5% cutoff.
{const el=i=>document.getElementById(i);if(el('ab-va')){
  const v=i=>Math.max(0,parseFloat(el(i).value)||0),put=(i,t)=>el(i).textContent=t,
  erf=x=>{const t=1/(1+.3275911*x);return 1-((((1.061405429*t-1.453152027)*t+1.421413741)*t-.284496736)*t+.254829592)*t*Math.exp(-x*x)};
  const go=()=>{const va=v('ab-va'),vb=v('ab-vb'),oa=v('ab-oa'),ob=v('ab-ob'),blank=s=>{put('ab-l','–');put('ab-p','–');put('ab-n','–');put('ab-say',s)};
    if(!va||!vb)return blank('Add visitors for both pages.');
    if(oa>va||ob>vb)return blank('Orders can’t be higher than visitors. Check your numbers.');
    if(!oa)return blank('The current page needs at least one order to compare against.');
    const a=oa/va,b=ob/vb,q=(oa+ob)/(va+vb),se=Math.sqrt(q*(1-q)*(1/va+1/vb)),z=se?Math.abs(b-a)/se:0,p=1-erf(z/Math.SQRT2),lift=(b/a-1)*100;
    put('ab-l',(lift>0?'+':'')+lift.toFixed(Math.abs(lift)<10?1:0)+'%');put('ab-p',p<.001?'under 0.1%':(p*100).toFixed(p<.1?1:0)+'%');
    const n=a!==b?2.8016**2*(a*(1-a)+b*(1-b))/(b-a)**2:Infinity;put('ab-n',Number.isFinite(n)?(+Math.ceil(n).toPrecision(2)).toLocaleString('en-US'):'–');
    put('ab-say',Math.min(oa,ob)<25?'Too early to tell. Each page needs more orders before you can trust any result.':p<.05?(lift>0?'This looks like a real win. If you picked the finish line before you started, go with the new page.':'This looks like a real loss. Keep the current page and write down what you learned.'):a===b?'No difference so far.':'Too early to tell. This gap could easily be luck, so don’t call it yet.')};
  document.querySelectorAll('#abcalc input').forEach(e=>e.addEventListener('input',go));go();
}}

// "Pick at least one" for groups of checkboxes
for(const g of document.querySelectorAll('[data-need]')){const b=[...g.querySelectorAll('input')],f=()=>b[0].setCustomValidity(b.some(x=>x.checked)?'':g.dataset.need);b.forEach(x=>x.addEventListener('change',f));g.closest('form').addEventListener('reset',()=>setTimeout(f));f()}
