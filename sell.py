# What each page sells, in one place. pick = the box that gets ticked on the quote form.
AUDITS=[('Website and checkout','Where do people get stuck before they buy?','Website and checkout'),
('Analytics and attribution','Which of your numbers can you trust?','Analytics and attribution'),
('Ads and channel mix','Which channels have room to grow, and which are mostly noise?','Ads and channel mix'),
('Email and text','What should you be sending that you’re not?','Email and text')]
def picks(): return '<div class="list picks">'+''.join(f'<a class="go" href="store-audit.html" data-pick="{v}"><h3>{t} audit</h3><p>{q}</p></a>' for t,q,v in AUDITS)+'</div>'
HOME='<section class="band black" id="audit"><div class="in"><h2>Get an expert audit of your store</h2><p class="lead">I look at your store the way a shopper does and the way an ecommerce director does. You get a ranked list of what to work on first, and why.</p><p class="price">Starts at $750</p><p class="lead">That covers 3 to 5 hours of in-depth work on your store. My time is limited, so I only take a few.</p>'+picks()+'<a class="btn" href="store-audit.html" data-pick="Whole store">Request a quote</a></div></section>'
# Classes, in the order people take them (Neil, Jan 1, 2027): the intro first, then focused ones for people who want more.
CLASSES=[('Intro to Ecommerce','Start here. The big picture of how bringing people in and your website work together.'),
('Acquisition','Go deeper on bringing people in. Which channels work, what people came there to do, and where the next dollar goes.'),
('User Experience','Go deeper on your website. How it shows what your product does for a shopper, and where people get stuck.')]
HELP=lambda pick:f'<p class="help">Need help figuring these out? <a href="store-audit.html" data-pick="{pick}">Store Audit</a>, from $750</p>'
def signup(k,body,ok='You’re on the list. You’ll hear first.'): return f'<form class="mail" name="classes" method="post" data-netlify="true" netlify-honeypot="company-fax" data-ok="{ok}"><input type="hidden" name="form-name" value="classes"><input type="hidden" name="page" value="{k}"><p hidden><label>Leave this empty<input name="company-fax" tabindex="-1" autocomplete="off"></label></p>{body}<label for="ce-{k}">Your email</label><input id="ce-{k}" name="email" type="email" autocomplete="email" placeholder="you@yourstore.com" required><button class="btn">Tell me when it opens</button></form><p class="msg" role="status"></p><p class="small">You’ll also get ecommerce growth tips. Unsubscribe whenever you want.</p>'
def offer(k,h,p,cl,pick): return f'<section class="band blue sell"><div class="in"><h2>{h}</h2><p class="lead">{p} It’s in my <a href="course.html">{cl} class</a>. It’s online and self-paced, and it isn’t open yet.</p>'+signup(k,f'<input type="hidden" name="class" value="{cl}">')+HELP(pick)+'</div></section>'
A,W,C,ALL='Analytics and attribution','Website and checkout','Ads and channel mix','Whole store'
I,Q,U='Intro to Ecommerce','Acquisition','User Experience'
OFFERS={
'lesson':('Want to find this number yourself?','Learn how to build revenue per visitor for your own pages.',I,A),
'customer-intent':('Want to think like this in every channel?','Learn what people came to each channel to do, and what that means for your ads.',Q,C),
'seo-ai-search':('Want to know where search fits?','Learn how free search works with your ads, social and email.',Q,ALL),
'marketing-attribution-models':('Which number do you believe?','Learn how to read attribution without getting fooled by it.',Q,A),
'ecommerce-marketing-channels':('Which channel should get your next dollar?','Learn which channels work, and for what.',Q,C),
'tiktok-halo-effect':('How much is TikTok really selling for you?','Learn how social fits with everything else you run.',Q,C),
'ab-testing':('Want to know how I pick what to test?','Learn how to find your top pages, see what people click and score your ideas.',U,W),
'audit-ux':('Want to see your store the way I do?','Learn the thinking behind these checks.',U,W),
'audit-checkout':('Want to see your store the way I do?','Learn the thinking behind these questions.',U,W),
'audit-visitors':('Want to know who’s really coming?','Learn what your own data says about your visitors.',I,A),
'ecommerce-questions':('Want the thinking behind the answers?','Learn how the pieces fit together.',I,ALL),
'd2c-business-review':('Want to walk in ready?','Learn which KPIs matter and how to talk about them.',I,ALL),
}
NEXT='<section class="band"><div class="in"><h2>What happens next</h2><div class="list"><div><h3>1. You ask</h3><p>Tell me about your store and what you want to find out.</p></div><div><h3>2. I reply</h3><p>You hear from me by email, with questions or a quote.</p></div><div><h3>3. I review</h3><p>I go through your store myself. You can share view-only access to your analytics if you want me to go deeper.</p></div><div><h3>4. You get the list</h3><p>What to work on first, in order, and the why behind each one.</p></div></div></div></section>'
