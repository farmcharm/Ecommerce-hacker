# Checkout guide: questions about the owner's own store, no score and no "do this" (Neil, Jan 1, 2027).
def asks(a): return '<div class="list asks">'+''.join(f'<div><h3>{q}</h3><p>{p}</p></div>' for q,p in a)+'</div>'
BUY=[('When did you first see the full total?','Was it what you expected, or a surprise?'),
('Which box made you stop and think?','Would a stranger know what to type, and why you’re asking?'),
('Did you have to make an account?','If so, what did you get for it?'),
('What happened when you made a mistake?','Did the page tell you what to fix? Was everything else still filled in?'),
('How did you pay?','Did you have to get up and find your wallet?'),
('Did anything make you want to leave?','Maybe a coupon box, when you didn’t have a code.')]
DATA=[('Which step do most people leave from?','Is it the same step that bothered you?'),
('Do people on phones finish as often as people on computers?','If not, what’s different about the two?'),
('Do new customers finish as often as returning ones?','What do returning customers already know?'),
('What do people ask you right before they order?','Could the page have answered it?')]
CHANGE=[('Does anyone use the answer?','Take one box, like the phone number. Who on your team needs it?'),
('Does it bother customers, or just you?','How do you know?'),
('How many people would notice?','Is this the biggest thing you could work on?'),
('How will you know it worked?','See <a href="ab-testing.html">A/B Testing</a> before you call it a win.')]
CHECKOUT=('Checkout audit: questions to ask about your own checkout','Buy something from your own store on your phone, then answer these questions. Find out where people who were ready to pay get stuck.',
'<section class="band hero page"><div class="in"><h1>The Checkout Audit</h1><p>They already said yes. Make the rest quick. Buy something from your own store on your phone.</p></div></section>'
+'<section class="band"><div class="in"><h2>Ask yourself while you buy</h2><p class="lead">You know your store too well. Try to see it like someone who has never been there.</p>'+asks(BUY)+'</div></section>'
+'<section class="band black"><div class="in"><h2>Now look at your data</h2><p class="lead">You’re one person on one phone. Your customers may be getting stuck somewhere else.</p>'+asks(DATA)+'</div></section>'
+'<section class="band"><div class="in"><h2>Does it need to change?</h2><p class="lead">Your checkout can look different from everyone else’s and still work fine. Before you change something, ask these.</p>'+asks(CHANGE)+'</div></section>')
