"""SEO checks on the built pages. Prints problems only, then a count. Run after build.py."""
import re,glob,os,json,html,sys
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/site/';bad=[];T={};D={}
files={os.path.basename(f) for f in glob.glob(R+'*')}
smap=set(re.findall(r'<loc>https://ecommercehacker\.com/(.*?)</loc>',open(R+'sitemap.xml').read()));inlinks={}
for f in sorted(x for x in files if x.endswith('.html')):
    s=open(R+f).read();say=lambda m:bad.append(f'{f}: {m}');body=re.sub(r'<(script|style|svg)\b.*?</\1>','',s,flags=re.S);hidden='noindex' in s
    t=html.unescape(re.search('<title>(.*?)</title>',s)[1]);d=html.unescape(re.search('name="description" content="(.*?)"',s)[1])
    h=[int(x) for x in re.findall(r'<h([1-6])\b',body)]
    if h.count(1)!=1 or h[0]!=1: say('needs exactly one h1, first')
    if any(b>a+1 for a,b in zip(h,h[1:])): say('heading level skipped')
    for i in re.findall(r'<img\b[^>]*>',s):
        if 'alt=' not in i: say('image without alt')
        if 'width=' not in i or 'height=' not in i: say('image without width and height')
    for v in re.findall(r'<svg\b[^>]*>',s):
        if 'aria-hidden' not in v and 'aria-label' not in v: say('drawing without a label or aria-hidden')
    for a in re.findall(r'<a\b[^>]*href="https?://[^>]*>',body):
        if 'target="_blank"' not in a or 'noopener' not in a: say('outside link not opening in a new tab')
    for l in re.findall(r'(?:href|src)="/?([\w.-]+\.\w+)(?:#[\w-]+)?"',s):
        if l not in files: say('broken link '+l)
        if l!=f: inlinks.setdefault(l,set()).add(f)
    for j in re.findall(r'<script type="application/ld\+json">(.*?)</script>',s,re.S):
        g=json.loads(j)['@graph'];ids={x.get('@id') for x in g}
        for ref in re.findall(r'\{"@id":"([^"]+)"\}',j):
            if ref not in ids: say('structured data points to nothing: '+ref)
    loc='' if f=='index.html' else f
    if hidden:
        if loc in smap: say('hidden page is in the sitemap')
        continue
    if 'ld+json' not in s: say('no structured data')
    if loc not in smap: say('not in the sitemap')
    if f'rel=canonical href="https://ecommercehacker.com/{loc}"' not in s: say('canonical missing or wrong')
    if not 20<=len(t)<=62: say(f'title is {len(t)} characters')
    if not 70<=len(d)<=160: say(f'description is {len(d)} characters')
    for k,M,n in((t,T,'title'),(d,D,'description')):
        if k in M: say(f'same {n} as {M[k]}')
        M[k]=f
for x in smap:
    if x and not inlinks.get(x): bad.append(x+': no page links here')
print('\n'.join(bad));print(len(bad),'problems');sys.exit(bool(bad))
