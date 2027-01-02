# Checkout guide: questions about the owner's own store, no score and no "do this" (Neil, Jan 1, 2027).
# Several ways to look at a checkout. Shopping it like a stranger is only one of them (Neil, Jan 2, 2027).
def asks(a): return '<div class="list asks">'+''.join(f'<div><h3>{q}</h3><p>{p}</p></div>' for q,p in a)+'</div>'
DATA=[('Are your checkout steps tagged to monitor abandonment?','It usually takes a custom event for each section of checkout.'),
('Are there any anomalies, or steps where a high portion of customers are leaving?','That may indicate potential issues or bugs in that step.'),
('Do people on phones finish as often as people on computers?','If not, what’s different about the two?'),
('Do new customers finish as often as returning ones?','What do returning customers already know?')]
# The payment methods to ask about are Neil's list (Jan 2, 2027).
PAY=[('Do you offer Apple Pay and Google Pay?','How many of your customers are buying on a phone?'),
('Do you offer PayPal?','Do customers ask you for it?'),
('Do you offer Shop Pay?','How many of your customers already use it at other stores?'),
('Do you offer installments, like Affirm or Klarna?','High-dollar items are an especially good fit for installment payments.'),
('Which one do people use most?','Is that the one they see first?'),
('What happens when a card is declined?','Do they get a clear message and another way to pay?')]
VOICE=[('Do you sell to an older demographic?','If so, that may shape the way both your checkout and website are formatted, as they tend to be less tech-savvy.'),
('Can your customers read and tap everything easily?','Have you watched one of them try?'),
('What do people ask you right before they order?','Could the page have answered it?'),
('What do they complain about right after?','Was it something they missed at checkout?')]
JOB=[('Who uses each answer you ask for?','Take the phone number. Who on your team needs it?'),
('What does an account do for the customer?','And what does it do for you?'),
('What is the coupon box doing?','Is it helping people buy, or sending them off to look for a code?'),
('What happens after they pay?','Does the last page tell them what comes next?')]
STRANGER=[('When did you first see the full total?','Was it what you expected, or a surprise?'),
('What made you stop and think?','Would someone new know what to do there?')]
CHANGE=[('Does it bother customers, or just you?','How do you know?'),
('How many people would notice?','Is this the biggest thing you could work on?'),
('What could it make worse?','Who likes it the way it is now?'),
('How will you know it worked?','See <a href="ab-testing.html">A/B Testing</a> before you call it a win.')]
# Baymard's numbers, read Jan 2, 2027. Shipping appears only in these two lines, with no advice about it.
WHY=[('Extra costs too high (shipping, tax, fees)',40),('Delivery was too slow',20),('Didn’t trust the site with their card',19),('Had to create an account',18),('Checkout too long or complicated',17)]
LEAVE='<section class="band black"><div class="in"><h2>Why do people leave?</h2><p class="lead">These are the top reasons US shoppers gave. Which of these could be true for your store?</p><div class="liftbars">'+''.join(f'<div class="liftrow"><span>{n}</span><i><b style="width:{v/40*100:.1f}%"></b></i><strong>{v}%</strong></div>' for n,v in WHY)+'</div><p class="src">Leaves out people who were just browsing. Source: <a href="https://baymard.com/blog/cart-abandonment-rate">Baymard on cart abandonment</a></p></div></section>'
def sec(h,p,a,c=''): return f'<section class="band{c}"><div class="in"><h2>{h}</h2><p class="lead">{p}</p>{asks(a)}</div></section>'
CHECKOUT=('Checkout audit: questions to ask about your own checkout','What can you do to make your checkout easier, faster and simpler? Questions about your data, payment methods, customers and what each part of the page is for.',
'<section class="band hero page"><div class="in"><h1>The Checkout Audit</h1><p>They already made their purchase decision. Now, your job is to collect payment with as little friction as possible. Ask yourself, what can I possibly do to make this checkout easier, faster and simpler to use and understand?</p></div></section>'
+sec('What does your data say?','There’s more than one way to look at a checkout. Your own numbers are a good place to begin.',DATA)
+LEAVE
+sec('How can people pay you?','They’re ready to pay. Can they do it the way they want to?',PAY)
+sec('What do you know about your customers?','Your numbers show where people leave. They don’t always show why.',VOICE,' black')
+sec('What is each part there to do?','Every part of your checkout was somebody’s decision. Is it still a good one?',JOB)
+sec('Try it like a stranger','This is one exercise, not the whole picture. Go through your own checkout as if you’d never seen it.',STRANGER,' black')
+sec('Does it need to change?','Your checkout can look different from everyone else’s and still work fine. Before you change something, ask these.',CHANGE))
