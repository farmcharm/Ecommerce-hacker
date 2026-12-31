L=lambda a:'<div class="list">'+''.join(f'<div><h3>{h}</h3>{"".join(f"<p>{p}</p>" for p in ps)}</div>' for h,*ps in a)+'</div>'
g=lambda t:'<b>Good at:</b> '+t
w=lambda t:'<b>Watch out:</b> '+t
WORDS=[('Digital marketing','Everything you do online to get people to know you, visit and buy. The channels below are all part of it.'),
('Acquisition channel','Any place that brings you new customers, such as a Google ad or a TikTok video.'),
('D2C website','Your own online store. D2C means direct to consumer: people buy from you, with no store in the middle.'),
('Marketplace','Someone else’s store that you sell in, such as Amazon or Etsy. They bring the shoppers and take a fee.')]
CH=[('Instagram and Facebook','One company, Meta, runs both. You can post for free or buy ads, and one ad account covers the two.',g('showing products to people who weren’t looking for them.'),w('ads wear out, so you need new ones often.')),
('TikTok','Short videos from you, from creators or as ads. People can buy on your website or inside the app, in TikTok Shop.',g('getting a new product noticed fast.'),w('many of the sales happen later, somewhere else.')),
('Paid search','Ads that show up when someone searches on Google, and now in AI search too.',g('reaching people who already want something like yours.'),w('some of those people would have found you for free.')),
('Free search and AI answers','Your pages showing up in Google or in tools like ChatGPT, without paying for a click. Also called SEO.',g('steady visitors at a low cost.'),w('it’s slow. Think months.')),
('Email and text','Messages to people who gave you permission. Emails can be promotional, transactional or a nudge to come back. Texts work well for product drops and restocks.',g('bringing people back to buy again.'),w('you need a list first, and too many messages shrink it.')),
('Affiliates and creators','Content sites, creators and loyalty networks that send you shoppers and earn a share of each sale.',g('borrowing trust you haven’t built yet.'),w('coupon sites can take credit for sales you already had.')),
('Video ads','Ads on streaming TV and YouTube, often bought through a network such as MNTN. You used to buy a whole TV audience. Now you can pick who sees it by place, interests and shopping habits.',g('making a brand feel big, and it’s growing.'),w('few people click a TV, so sales are harder to trace.')),
('Display ads','Picture ads on other websites, bought through an ad network. Criteo is one example, and Google has its own.',g('reminding shoppers to come back.'),w('they can take credit for people who were coming back anyway.')),
('Audio ads','Ads on Spotify and podcasts.','<b>My take: skip it.</b> I’ve never seen it work for an online store. The exception is a very specific offer for a very specific group of listeners.')]
MIX=[('Meta or Instagram?','Meta is the company. Instagram and Facebook are its apps. “Meta ads” means ads on either one.'),
('TikTok or TikTok Shop?','TikTok is the app. TikTok Shop is the store inside it, where people can check out without visiting your website.'),
('SEO or paid search?','Both show up on Google. You earn a spot with SEO. You pay for each click with paid search.'),
('Video ads or social videos?','A social video lives in a feed, and people can scroll past it. A streaming ad plays during a show.')]
CHANNELS=('Ecommerce marketing channels explained simply','What each ecommerce marketing channel does: Meta, TikTok, Google, email, affiliates, streaming video ads and display ads like Criteo.',
'<section class="band blue hero"><div class="in"><h1>Make sense of ecommerce marketing</h1><p>TikTok, Meta, Google, Criteo, streaming ads. Here’s what each one is, what it’s good at and what to watch out for.</p><a class="btn" href="start.html">Find your next growth move</a></div></section>'
+'<section class="band"><div class="in"><h2>Four words to know first</h2>'+L(WORDS)+'</div></section>'
+'<section class="band pale"><div class="in"><h2>What each channel does</h2>'+L(CH)+'</div></section>'
+'<section class="band"><div class="in"><h2>Easy to mix up</h2>'+L(MIX)+'</div></section>'
+'<section class="band black"><div class="in two"><div><h2>Which ones are right for your store?</h2><p class="lead">You don’t need all of them. The right mix depends on what you sell, who buys it and what you can spend.</p></div><div><a class="btn bl" href="ecommerce-questions.html" data-topic="budget">See the budget questions</a></div></div></section>')
