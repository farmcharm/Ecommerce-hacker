import os
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
from playwright.sync_api import sync_playwright as P
import re
with P() as p:
    b=p.chromium.launch();g=b.new_page(viewport={'width':390,'height':844});e=[];g.on('pageerror',lambda x:e.append(str(x)))
    g.goto('file://'+R+'/preview.html')
    ids=g.evaluate("[...document.querySelectorAll('.view')].map(v=>v.id.slice(2))")
    hs=set(g.evaluate("[...document.querySelectorAll('a[href^=\"#\"]')].map(a=>a.getAttribute('href').slice(1))"))
    print('unknown',[h for h in hs if h not in ids and not g.evaluate(f"!!document.getElementById('{h}')")])
    print('dups',g.evaluate("(a=>a.filter((x,i)=>a.indexOf(x)!=i))([...document.querySelectorAll('[id]')].map(x=>x.id))"))
    for i in ids:
        g.evaluate(f"location.hash='{i}'");g.wait_for_timeout(60)
        if g.evaluate('document.documentElement.scrollWidth')>390:print('wide',i)
    print(e)
