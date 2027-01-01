"""Capital letters, as Neil asked: names, buttons and short labels use Title Case. Full sentences and questions don't.
Runs on every page at build time, so new buttons and labels follow the rule by themselves."""
import re
# Longer labels that still need capitals, to match the ones beside them.
ALSO={'Everything in the intro class','Ads and channel mix audit','Analytics and attribution audit','What’s in the intro','How to build an ecommerce business review','Two ways to learn it','The why behind each one','Free search and AI answers','Three ways to measure it','What to do with it','The slide that holds the room','How to rank what’s next','What no model can see','What goes wrong in most reviews','How to explain it to your boss','What to say when you missed the goal','Five signs you have one','Four words to know first'}
SMALL=set('a an the and or of to for in on at by with as vs but from per'.split())
# Short headings that are really sentences, or sit in a list of sentences.
KEEP={'Growth is three numbers','It’s not about you','Skip the long shots','Psychology comes first','Keep the losers','Run full weeks','Count the boxes','Then do the math',
 'You already sell online','You want a shortcut','Don’t stop at the first row','Hi, I’m Neil','Test the fix','Start with these three','Both are dangerous oversimplifications','I’ll audit your store','It’s for you if','Skip it if','They’re for you if','Skip them if'}
def title(t):
    w=t.split(' ');last=len(w)-1
    def one(i,x):
        if 0<i<last and not w[i-1].endswith(':') and x.lower().strip(',') in SMALL: return x.lower()
        parts=x.split('-')
        return '-'.join(p if (n and p in SMALL) else re.sub(r'[a-z]',lambda m:m[0].upper(),p,count=1) if re.match(r'[^A-Za-z&]*[a-z]',p) else p for n,p in enumerate(parts))
    return ' '.join(one(i,x) for i,x in enumerate(w))
def sentence(t): return bool(re.search(r'[?.!:”]$',t) or re.match(r'\d|“',t) or t in KEEP)
def caps(h):
    always=lambda m:m[1]+title(m[2])
    h=re.sub(r'(<(?:a|button)[^>]*class="?(?:btn|cta|lock)[^>]*>)([^<]+)',always,h)          # buttons
    h=re.sub(r'(<b>)([^<?.:]+)(?=</b><(?:span|small)>|</b>[A-Z][^<]+</span></a>)',always,h)  # offer strip, topics, form choices
    h=re.sub(r'(<h[123][^>]*>)([^<]+)(?=</h[123]>)',lambda m:m[0] if sentence(m[2]) or (len(m[2].split())>4 and m[2] not in ALSO) else always(m),h)
    h=h.replace('>Store audit</span>','>Store Audit</span>').replace('Unlock with your email','Unlock with Your Email').replace('In my classes</a>','In My Classes</a>')
    h=re.sub(r'<div class="order"><ol>.*?</ol>|<div class="paths">.*?</ol></div></div>',lambda b:re.sub(r'(<li>)([^<]+)',always,b[0]),h,flags=re.S)  # paths only, never normal lists
    h=re.sub(r'(data-l=")([^"]+)',always,h).replace('<legend>Free store quiz','<legend>Free Store Quiz')
    h=re.sub(r'(<th[^>]*>)([^<]+)',always,h)
    h=re.sub(r'(<label(?: class="?field"?)?(?: for="[^"]*")?>)([^<]+)',lambda m:m[0] if sentence(m[2].strip()) or m[2].startswith('Leave') else always(m),h)
    h=re.sub(r'(<label class="opt"><input[^>]*><span>)([^<]+)(?=</span>)',lambda m:m[0] if re.match(r'I[ ’]|It’s|Yes|No,',m[2]) else always(m),h)
    return h
links=lambda h:re.sub(r'(<a href="[^"]*"[^>]*>)([^<]+)(?=</a>)',lambda m:m[1]+title(m[2]),h)  # menu and footer
