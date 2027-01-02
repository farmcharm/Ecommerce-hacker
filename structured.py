"""Technical SEO, applied to every page at build time: structured data, outside links, and the date each page last changed.
Structured data may only say what the page itself shows. Never invent prices, dates, reviews or ratings here."""
import json,re,html,hashlib,datetime,os
GUIDES={'audit-ux','audit-checkout','audit-visitors','tiktok-halo-effect','customer-intent','seo-ai-search','marketing-attribution-models','d2c-business-review','ecommerce-marketing-channels','ab-testing','lesson'}
NOINDEX={'halo-rule','answers','audit-shipping','404'}   # kept out of search and the sitemap on purpose
# Links to other websites open in a new tab (Neil, Jan 2, 2027), and screen readers are told so.
def outside(h):
    return re.sub(r'<a (href="https?://[^"]*")>(.*?)</a>',r'<a \1 target="_blank" rel="noopener">\2<span class="sr"> (opens in a new tab)</span></a>',h,flags=re.S)
# A page's date moves only when its own content changes, not when the menu or footer does.
def dates(pages,f='lastmod.json'):
    old=json.load(open(f)) if os.path.exists(f) else {}
    today=datetime.date.today().isoformat();new={}
    for s,(t,d,b) in pages.items():
        k=hashlib.sha256((t+d+b).encode()).hexdigest()[:16]
        new[s]=old[s] if s in old and old[s][0]==k else [k,today]
    json.dump(new,open(f,'w'),indent=0,sort_keys=True);return {s:v[1] for s,v in new.items()}
# Short names for the trail in search results, the same words the menu and footer use.
NAMES={'course':'Take My Classes','lesson':'Start with These Questions','store-audit':'Store Audit','about':'About & Contact','ecommerce-questions':'Growth Questions','start':'Store Quiz','audit-ux':'UX Audit','audit-checkout':'Checkout Audit','audit-visitors':'Visitors Audit','tiktok-halo-effect':'TikTok Halo Effect','customer-intent':'Customer Intent','ecommerce-marketing-channels':'Digital Channel Overview','marketing-attribution-models':'Attribution Models','d2c-business-review':'Business Reviews','ab-testing':'A/B Testing'}
def schema(s,t,d,b,url,site,mod):
    t,d=html.unescape(t),html.unescape(d)
    h1=html.unescape(re.sub('<[^>]+>','',re.search(r'<h1[^>]*>(.*?)</h1>',b,re.S)[1]))
    org,neil,web={'@id':site+'/#org'},{'@id':site+'/about.html#neil'},{'@id':site+'/#website'}
    g=[{'@type':'Organization',**org,'name':'Ecommerce Hacker','url':site+'/','logo':site+'/logo-512.png','founder':neil},
       {'@type':'Person',**neil,'name':'Neil','url':site+'/about.html','description':'Neil has optimized ecommerce websites since 2007.'},
       {'@type':'WebSite',**web,'name':'Ecommerce Hacker','url':site+'/','inLanguage':'en','publisher':org}]
    page={'@type':{'about':'ProfilePage','audits':'CollectionPage'}.get(s,'WebPage'),'@id':url+'#page','url':url,'name':t,'description':d,'isPartOf':web,'inLanguage':'en','dateModified':mod}
    if s=='about': page['mainEntity']=neil
    g.append(page)
    if s!='index':
        trail=[('Home',site+'/')]+([('Free Guides',site+'/audits.html')] if s in GUIDES and s!='lesson' else [])+[(NAMES.get(s,h1),url)]
        g.append({'@type':'BreadcrumbList','@id':url+'#crumbs','itemListElement':[{'@type':'ListItem','position':i,'name':n,'item':u} for i,(n,u) in enumerate(trail,1)]});page['breadcrumb']={'@id':url+'#crumbs'}
    if s in GUIDES: g.append({'@type':'Article','headline':h1,'description':d,'image':site+'/share.jpg','author':neil,'publisher':org,'dateModified':mod,'mainEntityOfPage':{'@id':url+'#page'},'inLanguage':'en'})
    if s=='store-audit': g.append({'@type':'Service','name':'Ecommerce store audit','serviceType':'Ecommerce store audit','description':d,'url':url,'provider':org,'offers':{'@type':'Offer','url':url,'priceCurrency':'USD','priceSpecification':{'@type':'PriceSpecification','minPrice':750,'priceCurrency':'USD'}}})
    if s=='course': g.append({'@type':'Course','name':'Intro to Ecommerce','description':d,'url':url,'provider':org})
    return '<script type="application/ld+json">'+json.dumps({'@context':'https://schema.org','@graph':g},ensure_ascii=False,separators=(',',':')).replace('</','<\\/')+'</script>'
