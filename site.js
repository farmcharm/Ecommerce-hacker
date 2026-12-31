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
// Revenue gap calculator
if(document.getElementById('g-gap')){
  const go=()=>{const o=num('g-gap')/num('g-aov');put('o-orders',f(o));put('o-day',f(o/num('g-days')));put('o-visits',f(Math.ceil(o-1e-9)/(num('g-cr')/100)))};
  Q('#gapcalc input').forEach(e=>e.addEventListener('input',go));go();
}
// Which number moved?
if(document.getElementById('v1')){
  const go=()=>{const p=[['Visits','v'],['Share who buy','c'],['Average order','a']].map(([n,k])=>[n,num(k+1)?(num(k+2)/num(k+1)-1)*100:0]),s1=num('v1')*num('c1')/100*num('a1'),s2=num('v2')*num('c2')/100*num('a2'),
    top=[...p].sort((x,y)=>Math.abs(y[1])-Math.abs(x[1]))[0],max=Math.max(1,...p.map(x=>Math.abs(x[1]))),pc=n=>(n>0?'+':'')+(+n.toFixed(1))+'%';
    document.getElementById('bars').innerHTML=p.map(([n,v])=>`<div class="row${v<0?' w':''}"><span>${n}</span><span><i style="width:${Math.abs(v)/max*100}%"></i></span><span>${pc(v)}</span></div>`).join('');
    const ch=s1?+((s2/s1-1)*100).toFixed(1):0;put('verdict',top[1]?`${top[0]} moved most. Sales went from ${usd(s1)} to ${usd(s2)}${ch?`, ${ch<0?'down':'up'} ${Math.abs(ch)}%`:''}.`:'Nothing moved yet. Change a number.')};
  Q('#moved input').forEach(e=>e.addEventListener('input',go));go();
}
// Forms. window.EH_FORM is where they post. Without it, nothing is sent.
for(const m of Q('form:not(#quiz)'))m.addEventListener('submit',async e=>{
  e.preventDefault();const msg=m.parentElement.querySelector('.msg'),url=window.EH_FORM;
  if(!url){msg.textContent='This is a preview. The form isn’t connected yet, so nothing was sent.';return}
  msg.textContent='Sending…';
  try{const r=await fetch(url,{method:'POST',body:new URLSearchParams(new FormData(m))});if(!r.ok)throw 0;m.reset();msg.textContent=m.dataset.ok}
  catch{msg.textContent='That didn’t go through. Please try again.'}
});
// Start here: one question at a time. The email is sent at the first step, the answers at the end.
const quiz=document.getElementById('quiz');
if(quiz){
  const S=Q('fieldset',quiz),err=quiz.querySelector('.err'),next=document.getElementById('q-next'),back=document.getElementById('q-back');let at=0,sent='';
  const link=(id,t,p)=>{const a=document.getElementById(id);a.textContent=t;a.href=window.EH_PREVIEW?'#'+p:p+'.html'},
  send=async()=>{if(!window.EH_FORM)return false;try{return(await fetch(window.EH_FORM,{method:'POST',body:new URLSearchParams(new FormData(quiz))})).ok}catch{return false}},
  show=n=>{at=n;S.forEach((s,i)=>s.hidden=i!=n);err.textContent='';back.hidden=!n;next.textContent=n?n==S.length-1?'Show my result':'Next':'Start';quiz.querySelector('.prog i').style.width=n/(S.length-1)*100+'%';quiz.querySelector('.count').textContent=n?`Question ${n} of ${S.length-1}`:'Takes about a minute'},
  // First match wins: heading, message, main button, second button
  pick=(d,ch,se)=>d.stage=='starting'||d.sales=='none'||se.includes('nowhere')?['Learn the three numbers first','My course is for stores that already sell, so don’t buy it yet. Start with the free lesson. It shows you what drives sales before you spend on ads.',['Read the free lesson','lesson'],['Try the UX audit','audit-ux']]
    :!se.includes('website')?['Know your numbers on every marketplace','A marketplace controls most of the page, so your own website audits can wait. Start with the three numbers behind your sales. They work anywhere you sell.',['Read the free lesson','lesson'],['Size your sales gap','audit-revenue-gap']]
    :d.analytics=='no'?['Start by seeing your visitors','Set up Google Analytics first. It’s free, and without it you’re guessing. While it collects data, run the UX audit, which doesn’t need any.',['Run the UX audit','audit-ux'],['See the visitors audit','audit-visitors']]
    :d.analytics=='unsure'?['Find your real front door','You have the data, so let’s use it. This audit starts with one question: which page do most customers walk in on?',['Run the visitors audit','audit-visitors'],['Run the UX audit','audit-ux']]
    :ch.filter(x=>x!='none').length<2?['You’re leaning on one source of visitors','If it gets expensive or stops working, sales go with it. Work out how many visits you’d need before you add another.',['Size your sales gap','audit-revenue-gap'],['See the course','course']]
    :d.stage=='mature'?['Look at your last dollar','You have the visitors and the data. Start with the revenue gap checklist to see where the money goes.',['Size your sales gap','audit-revenue-gap'],['Work with me','work-with-me']]
    :['Fix the store before you buy more visitors','You have several sources of visitors and you know your data. The next gain is probably on the page itself.',['Run the UX audit','audit-ux'],['See the course','course']];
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
    r.querySelector('h1').textContent=h;r.querySelector('.lead').textContent=p;link('r-a',...a);link('r-b',...(big?['Work with me','work-with-me']:b[1]=='work-with-me'?['See the course','course']:b));quiz.hidden=true;r.hidden=false;r.focus();
    if(!window.EH_FORM)m.textContent='This is a preview. The form isn’t connected yet, so nothing was sent.';
    else if(!await send())m.textContent='Your answers didn’t reach me, but your result above still works.';
  });show(0);
}
for(const a of Q('a[href="#join"]'))a.addEventListener('click',e=>{e.preventDefault();document.getElementById('join').scrollIntoView();document.getElementById('email').focus({preventScroll:true})});
}
