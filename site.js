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
  pick=(d,ch,se)=>d.stage=='starting'||d.sales=='none'||se.includes('nowhere')?['Learn what each channel does first','My classes are for stores that already sell, so wait on those. Start with the guide to every channel, so you know your options before you spend on ads.',['Digital Channel Overview','ecommerce-marketing-channels'],['Try the UX Audit','audit-ux']]
    :!se.includes('website')?['Know your numbers on every marketplace','A marketplace controls most of the page, so your own website audits can wait. Start with what people come to each channel to do.',['Customer Intent','customer-intent'],['Digital Channel Overview','ecommerce-marketing-channels']]
    :d.analytics=='no'?['Start by seeing your visitors','Set up Google Analytics first. It’s free, and it shows you where to grow. While it collects data, run the UX audit, which doesn’t need any.',['Run the UX Audit','audit-ux'],['See the Visitors Audit','audit-visitors']]
    :d.analytics=='unsure'?['Find your real front door','You have the data, so let’s use it. This audit starts with one question: which page do most customers walk in on?',['Run the Visitors Audit','audit-visitors'],['Run the UX Audit','audit-ux']]
    :ch.filter(x=>x!='none').length<2?['Add a second source of visitors','A new channel can bring in people who’ve never heard of you. But what did they come there to do?',['Customer Intent','customer-intent'],['Take My Classes','course']]
    :d.stage=='mature'?['Decide where the next dollar goes','You have the visitors and the data. Which of your pages are worth the most per visitor?',['Start with These Questions','lesson'],['Store Audit','store-audit']]
    :['Turn more of your visitors into buyers','You have several sources of visitors and you know your data. Your next gain is probably on the page itself.',['Run the UX Audit','audit-ux'],['Take My Classes','course']];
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
    r.querySelector('h1').textContent=h;r.querySelector('.lead').textContent=p;link('r-a',...a);link('r-b',...(big?['Store Audit','store-audit']:b[1]=='store-audit'?['Take My Classes','course']:b));quiz.hidden=true;r.hidden=false;r.focus();
    if(!window.EH_FORM)m.textContent='This is a preview. The form isn’t connected yet, so nothing was sent.';
    else if(!await send())m.textContent='Your answers didn’t reach me, but your result above still works.';
  });show(0);
}
for(const a of Q('a[href="#join"]'))a.addEventListener('click',e=>{e.preventDefault();document.getElementById('join').scrollIntoView();document.getElementById('email').focus({preventScroll:true})});
}
// "I want this one" ticks that class on the sign-up form.
document.addEventListener('click',e=>{const a=e.target.closest('[data-class]');if(!a)return;e.preventDefault();const f=document.getElementById('classlist');f.querySelectorAll('input[name=class]').forEach(x=>{if(x.value==a.dataset.class)x.checked=true});f.scrollIntoView()});
// An audit picked on any page is ticked on the quote form. In the preview all pages are one document.
{const tick=v=>{const b=[...document.querySelectorAll('input[name=audit]')];if(b.length){b.forEach(x=>x.checked=x.value==v);b[0].dispatchEvent(new Event('change',{bubbles:true}))}return b.length},form=()=>document.getElementById('apply');
document.addEventListener('click',e=>{const a=e.target.closest('[data-pick]');if(!a)return;if(tick(a.dataset.pick)){if(form().offsetParent){e.preventDefault();form().scrollIntoView()}}else try{sessionStorage.setItem('eh-pick',a.dataset.pick)}catch{}});
if(form()&&!window.EH_PREVIEW)try{const v=sessionStorage.getItem('eh-pick');if(v){tick(v);sessionStorage.removeItem('eh-pick')}}catch{}}
// "Pick at least one" for groups of checkboxes
for(const g of document.querySelectorAll('[data-need]')){const b=[...g.querySelectorAll('input')],f=()=>b[0].setCustomValidity(b.some(x=>x.checked)?'':g.dataset.need);b.forEach(x=>x.addEventListener('change',f));g.closest('form').addEventListener('reset',()=>setTimeout(f));f()}
