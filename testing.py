from channels import L
STEPS=[('1. Identify your top pages','Which pages get the most visitors? Which bring in the most dollars per visitor? Start with those.'),
('2. See what people actually use','Look at how far they scroll, and which buttons, sections and content they interact with.'),
('3. Prioritize your ideas','Score each one on how big the impact on your conversion rate could be, and how likely it is to happen. It’s a judgment call, not an exact science.')]
BAD=[('Moving a content section up a little','It goes from the bottom of the page to two-thirds of the way down. Few people see it, and it doesn’t help anyone buy. You’re not likely to get results.'),
('Anything on a page in your bottom 25% for visits','You could wait months for an answer, and even a win would barely show.')]
GOOD=[('A buy button that’s easier to find','Try a new spot, or a floating button that stays on screen as people scroll on their phone. Everyone sees it, and it ties directly to conversion rate.'),
('The main button at the top of your homepage','Lots of people see it, and it’s the next step you want them to take.'),
('Your cart and checkout','Fewer people get here, but they’re the ones about to pay.'),
('The color of your buy button','Worth optimizing too. But first test where it sits and how easy it is to find.')]
ASK=[('1. Collect the complaints','Read your support emails, chats, reviews and return reasons. Count which problem comes up most.'),
('2. Fix the biggest one','Say shoppers can’t find the specs on your product page. Move them up and make them easy to spot.'),
('3. Test the fix','Show the new page to half your visitors. Did more of them buy? Now you know the fix did what you meant it to do.')]
SURVEY=[('“What are you looking for today?”','Ask on your homepage and category pages.'),
('“What’s missing or hard to find on this page?”','Ask on your product pages.'),
('“What almost stopped you from buying?”','Ask right after the order.')]
BARS=[('Low-stock messages',2.9),('Showing what other shoppers buy',2.3),('Deadlines and countdowns',1.5),('Product recommendations',.4),('New colors',0),('Button changes',-.2)]
def bar(n,v):
    t=('+' if v>0 else '−' if v<0 else '')+f'{abs(v):.1f}%'
    return f'<div class="liftrow"><span>{n}</span><i><b class="{"dn" if v<0 else ""}" style="width:{max(abs(v)/2.9*100,.8):.1f}%"></b></i><strong>{t}</strong></div>'
KINDS=[('A/B test','Half your visitors see the current page. The other half see a new one. You change one idea and compare.','<b>Use it when:</b> you have one strong idea. That’s most stores, most of the time.'),
('Multivariate test','You test several parts of a page at once, in every combination. Three headlines, two photos and two buttons make 12 versions.','<b>Use it when:</b> you have a huge amount of traffic. At 21,000 visitors for each version, those 12 need about 252,000.')]
RULES=[('Pick the finish line first','Decide how many visitors you need before you start. Then don’t call it early.'),
('Run full weeks','Monday shoppers aren’t Saturday shoppers. Two full weeks is a good minimum.'),
('Choose one number to win on','Usually that’s orders or sales per visitor. If you track 20 numbers, one will look like a winner by luck.'),
('Keep the losers','A clear loss tells you what your shoppers don’t want. Write it down so nobody tests it again.')]
TESTING=('A/B testing and statistical significance, explained simply','Some ideas are bad, and testing them costs you. Learn A/B and multivariate testing in plain words, and what statistical significance really tells you.',
'<section class="band hero page"><div class="in"><h1>Some ideas are bad. Stop testing them.</h1><p>“There are no bad ideas” sounds nice in a meeting. It’s also expensive. Your team has only so many hours and your store has only so many visitors. Every weak idea you test takes the place of one that could have paid off.</p></div></section>'
+'<section class="band"><div class="in" id="ideas"><h2>Start where the most eyeballs are</h2><p class="lead">A bad idea is one that can’t make much difference, even if it’s technically an improvement.</p>'+L(STEPS)+'<h3 style="margin-top:38px">“But how do I do that?”</h3><p style="margin:8px 0 20px">How to find your top pages, see what people click, and score your ideas is all part of the course.</p><a class="btn bl" href="course.html">Ecommerce training</a></div></section>'
+'<section class="band black"><div class="in two" style="align-items:start"><div><h2>Bad idea</h2>'+L(BAD)+'</div><div><h2>Worth testing</h2>'+L(GOOD)+'</div></div><div class="in"><p class="lead" style="margin-top:22px">An unpopular idea can still rank first. A bad one can’t, even when the boss loves&nbsp;it.</p></div></section>'
+'<section class="band"><div class="in"><h2>Out of ideas? Ask your customers.</h2><p class="lead">The best test ideas are often sitting in your complaints. Fix what people struggle with, then measure whether the fix worked.</p>'+L(ASK)+'<p class="lead" style="margin-top:22px">If something is plainly broken, don’t test it. Fix it for everyone today.</p></div></section>'
+'<section class="band black"><div class="in two" style="align-items:start"><div><h2>Don’t know what they struggle with?</h2><p class="lead">Pop up a one-question survey to 25% or 50% of your visitors while they shop. Let them answer in their own words, then count what repeats.</p></div><div>'+L(SURVEY)+'</div></div></section>'
+'<section class="band"><div class="in"><h2>Big tests first</h2><p class="lead">One study looked at more than 6,700 online store tests. Changes that gave shoppers a reason to buy beat changes to how the page looked.</p><div class="liftbars">'+''.join(bar(*b) for b in BARS)+'</div><p class="src">Average change in sales per visitor in the test. Source: Browne and Swarbrick Jones, Qubit, 2017. These are averages, so your store may differ. A buy button people can’t find is worth far more to fix than one they already see. Only show low stock or a deadline when it’s true.</p><p class="lead" style="margin-top:26px">And nobody guesses right every time. When Microsoft tested its own ideas, about a third helped, a third did nothing and a third made things worse.</p><p class="src">Source: Ron Kohavi, Microsoft, 2009.</p></div></section>'
+'<section class="band pale"><div class="in"><h2>Did your test really win?</h2><p class="lead">Two identical pages will almost never get the same number of orders. Statistical significance tells you whether the gap is bigger than luck would explain. Before you call a winner, could this just be luck?</p></div></section>'
+'<section class="band"><div class="in"><h2>A/B or multivariate?</h2>'+L(KINDS)+'</div></section>'
+'<section class="band black"><div class="in"><h2>Test, test, test. But test right.</h2><p class="lead">The most common mistake is stopping the day it looks good. Check every day, stop at the first win, and luck will fool you far more often than 5% of the time.</p>'+L(RULES)+'<a class="btn bl" href="course.html">Ecommerce training</a></div></section>')
