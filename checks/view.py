import os
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
import base64,sys,glob
from playwright.sync_api import sync_playwright as P
F=''+R+'/checks/node_modules/@fontsource/schibsted-grotesk/files/schibsted-grotesk-latin-%s-normal.woff2'
ff=''.join("@font-face{font-family:'Schibsted Grotesk';font-weight:%s;src:url(data:font/woff2;base64,%s)}"%(k,base64.b64encode(open(F%k,'rb').read()).decode()) for k in(400,500,600,700))
ff+="@font-face{font-family:Newsreader;font-weight:200 800;src:url(data:font/woff2;base64,"+base64.b64encode(open(''+R+'/checks/node_modules/@fontsource-variable/newsreader/files/newsreader-latin-standard-normal.woff2','rb').read()).decode()+")}"
ids=sys.argv[2:];w=int(sys.argv[1])
with P() as p:
    b=p.chromium.launch();g=b.new_page(viewport={'width':w,'height':860});e=[];g.on('pageerror',lambda x:e.append(str(x)));g.goto('file://'+R+'/preview.html');g.add_style_tag(content=ff)
    for i in ids:
        g.evaluate(f"location.hash='{i}'");g.wait_for_timeout(500);g.screenshot(path=f'/tmp/v-{i}-{w}.png',full_page=True)
    print(e)
