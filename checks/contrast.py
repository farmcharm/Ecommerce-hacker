import os
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# contrast check of all visible text on every page
from playwright.sync_api import sync_playwright as P
JS='''()=>{const L=c=>{const a=c.map(v=>{v/=255;return v<=.03928?v/12.92:((v+.055)/1.055)**2.4});return .2126*a[0]+.7152*a[1]+.0722*a[2]},R=s=>(s.match(/[\\d.]+/g)||[]).map(Number);const o=new Set();
const w=document.createTreeWalker(document.body,4);let n;while(n=w.nextNode()){if(!n.data.trim())continue;const e=n.parentElement;if(!e.getClientRects().length||e.closest('script,style,svg'))continue;let b=e,bg;while(b){const c=R(getComputedStyle(b).backgroundColor);if(c.length==3||c[3]>.5){bg=c;break}b=b.parentElement}bg=bg||[255,255,255];const f=R(getComputedStyle(e).color);const x=L(f.slice(0,3)),y=L(bg.slice(0,3)),r=(Math.max(x,y)+.05)/(Math.min(x,y)+.05);if(r<4.5)o.add(r.toFixed(1)+' '+e.tagName+'.'+e.className+' '+n.data.trim().slice(0,40))}return[...o]}'''
with P() as p:
    g=p.chromium.launch().new_page(viewport={'width':390,'height':800});g.goto('file://'+R+'/preview.html')
    ids=g.evaluate("[...document.querySelectorAll('[id^=p-]')].map(x=>x.id.slice(2))")
    for i in ids:
        g.evaluate(f"location.hash='{i}'");g.wait_for_timeout(150);r=g.evaluate(JS)
        if r:print(i,r[:6])
    g.evaluate("location.hash='home'");g.wait_for_timeout(200);g.click('.menu:visible');g.wait_for_timeout(200);g.screenshot(path='/tmp/menu.png')
