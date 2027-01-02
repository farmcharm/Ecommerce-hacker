# Locked: do not rewrite, move, restyle or remove

Neil wrote, chose or approved everything below. Build around it. If something here looks wrong or could be better, leave it alone and suggest the change in the run report. Only Neil can unlock an item, by saying so himself.

The test for anything not listed: if Neil gave the wording or made the choice, it is locked. If unsure, treat it as locked.

## How the site teaches
Neil, Jan 1, 2027: "I'm not that interested in getting into prescriptions of what to do. It's more thought provoking questions to make them learn more and it'll lead them to ideas."
So ask questions that make an owner look at their own store. Don't hand out steps and instructions in new content. Explaining what a term means is fine.

## Words
- Homepage headline: "I'm not here to agree with you. But I can teach you what works in ecommerce."
- Homepage text under it, kept short on purpose: "Identify what works. Filter out the noise."
- In the homepage "Hi, I'm Neil" section: "I've delivered triple-digit growth for major brands by building their online stores one channel at a time." Neil moved it out of the top.
- Not under "Here's Where to Start" on the homepage: "Which pages make you money?" Neil called it bad.
- Line under Store Audit in the offer strip: "Expert store review with recommendations".
- Line under Ecommerce Training in the offer strip: "Learn the proven framework for success".
- "Hi, I'm Neil": "I've been optimizing ecommerce websites since the year of the first iPhone."
- Homepage training section: headline "Ecommerce Classes", then the framework line under it.
- Training section and coursework, in this order (Neil, Jan 1, 2027): 1 The Foundation (acquisition and website, "The yin and yang of ecommerce success"), 2 Acquisition Channels ("Which ones work, and for what?"), 3 User Experience, which is the website ("How does your product enhance your shopper's life?"), 4 Know Your Data ("Which KPIs matter and reveal opportunities?"), 5 Customer Behavior (heat maps, page depth, dollars per click, rage clicks, friction points). He has not decided what comes after that.
- Customer intent is about their activity (what they're doing) and their intent (what they came to do). It is not their mood. Never call it mood.
- Attribution page, "What about the first click?": "A $100 order probably gives all the attribution credit to the channel of the last click. But are you ignoring the importance of someone discovering your product on social?"
- Attribution page, "Do you know your attribution settings?": "A rep from a major social platform once told me they drove more sales to my site in a month than my whole store made in total. Understanding the attribution settings of all your acquisition and ad channels is paramount." Neil's true story. Never name the platform.
- A/B Testing link on the homepage: "Find out if your test really won, and which ideas not to test at all. Tests take time, and that can mean huge opportunity loss."
- Homepage button: "About Me", not "About Neil".
- "So where do I find this number?": "Google Analytics used to show it for you, as Page Value. The current version doesn't, so you have to build it yourself. I still do, because it's a valuable metric. How to build it is part of the ecommerce training."
- SEO and AI Search page: covers why it matters and what to ask, and says plainly that specialists go deeper.
- On the Privacy Policy page only, not in the footer (Neil asked for it, never remove): "The content on this website reflects my personal views and experience. It does not represent the views or positions of any employer or organization."
- Customer Intent headline: "What were they doing before they saw your ad?"
- Customer Intent page opens with "I rarely meet ecommerce professionals who think about customer intent. But doing so can make a massive difference in your effectiveness."
- Customer Intent page (Neil's idea and examples): people on Instagram are doom scrolling for entertainment, so buying is a significant shift in mentality, which is why social is usually upper funnel; someone searching for a product on Google is there to buy. It is the first lesson under Acquisition Channels.
- The class page sells Intro to Ecommerce first and shows every module and lesson (`INTRO` in build.py). Neil: "The intro is what I want them to take and cover the most... they will want to see all the modules in that class or they are not going to buy it off of 2 sentences." Never shorten it. After his five come Email and Text, The Tech Stack, Running It at Scale.
- Training: "The framework and strategies I used to grow major brands' online stores." and "Understand the structure, the how and the why, and apply it to your own business."
- About page: "I have a degree in psychology, and I'm always thinking of the customer's psychology first." Never on the homepage: Neil says a bachelor's degree is not that brag worthy.
- About page opening: "In 2007, two things happened in my life. The first iPhone was released, and I began my work optimizing ecommerce websites."
- Testing page: "Some ideas are bad. Stop testing them.", "Start where the most eyeballs are", the three steps, the good and bad ideas, and the "But how do I do that?" hook.
- Ask your customers: collect complaints, fix, then test the fix; survey 25% or 50% of visitors.
- Where to Start page (lesson.html) opens with "Ecommerce hacking is a way of thinking" and "Ask yourself the questions below. They'll give you a good idea of how well you know your own data. Don't know the answers? No problem!"
- Where to Start page (lesson.html): no made-up store table and no "This lesson is free." Neil took both out, and the "High on both. Protect it." tip.
- Where to Start page (lesson.html): the three questions (most visited, most valuable, highest converting), "Ask yourself how to get more traffic to them." under most valuable (never "where the dollars are": valuable means per visitor, not total sales), "Push traffic to your best converters." under the third one, revenue per visitor, and "Ignore your cart and checkout. Of course they're high. That's where people pay."
- Checkout Audit page: no "Buy something from your own store on your phone." Neil took it out.
- Store audit, anywhere: no "My time is limited, so I only take a few." Neil took it out: "it's unprofessional".
- Checkout Audit page, at the top (Neil, Jan 2, 2027): "They already made their purchase decision. Now, your job is to collect payment with as little friction as possible. Ask yourself, what can I possibly do to make this checkout easier, faster and simpler to use and understand?" The whole page serves that question.
- Checkout Audit page (Neil, Jan 2, 2027): "Do you sell to an older demographic? If so, that may shape the way both your checkout and website are formatted, as they tend to be less tech-savvy."
- Checkout Audit page, data questions (Neil, Jan 2, 2027): "Are your checkout steps tagged to monitor abandonment?" and "Are there any anomalies, or steps where a high portion of customers are leaving? That may indicate potential issues or bugs in that step." Not "Which step do most people leave from?": almost nobody checks it, it usually needs custom events, and the most abandonment is almost always at the start.
- Checkout Audit page asks about payment methods, Neil's list (Jan 2, 2027): Apple Pay and Google Pay, PayPal, Shop Pay, and an installments provider like Affirm or Klarna. Under installments: "High-dollar items are an especially good fit for installment payments." Nothing after it: Neil took out "Do you sell any?"
- Email module: "The confirmation email isn't the end of the relationship. It's the beginning."
- Tagline he loves, for later use: "Don't hire me to agree with you."

- Checkout Audit page, "Why do people leave?" (Neil's idea, Jan 2, 2027): Baymard's top five reasons, linked. Shipping cost and delivery speed appear only as those two lines, with no shipping advice.

## SEO (Neil, Jan 2, 2027)
- "Any links like that for SEO purposes should open in a new tab, not navigate away from my site." `structured.py` does this for every outside link.
- "Everything you build should consider SEO best practices so we don't have to come back and fix later." Run `python3 checks/seo.py` after every change. It must say 0 problems.

## Look
- The lobby photo at the top of the homepage, the charcoal, ivory, sage and gold colors, and the serif headlines.
- Concrete lobby at the top means home. Every other page opens with the green header.
- Logo: EcommerceHacker, big E, small c, "Hacker" in gold.
- The strip of three offers under the homepage photo.

## Choices
- The purpose of the whole site (Neil, Jan 1, 2027): "to sell classes people can take and I do virtually nothing. It's repeatable, scalable and doesn't eat into my very limited schedule." Judge every change by that.
- The store audit stays as an expensive side offer: starts at $750 for 3 to 5 hours of in-depth work, "if not more". Always show the price next to it. It sits below the classes, near the bottom of the homepage.
- Call them "classes" and the button "Take My Classes". Never "training" (Neil: "people don't really buy training", nobody knows what it means). Always say they are online and self-paced.
- The class ladder: Intro to Ecommerce (overview of all five parts), then focused ones for people who want more: Acquisition, User Experience. More may follow.
- Every guide ends with a sign-up for the matching class, with Store Audit second. Each sign-up records the page and class, which shows which class to build first.
- It is called "Here's Where to Start" on the homepage (Neil's words) and "Start with These Questions" in the menu, footer, Guides page and buttons, not "Free Lesson". It asks questions and teaches no lesson, so the old name misled people. "Free Lesson" can come back only when there is a real lesson.
- The contact form (name, email, message) is on the About page. Menu and footer call it "About & Contact".
- Menu: Start with These Questions, Free Guides, Store Audit, About & Contact, and Take My Classes as the gold button. Keep it this short. New pages go on the Guides page and in the footer (`GROUPS` in build.py), never in the menu.
- Take My Classes is the gold (main) button at the top of the homepage. Store Audit is second.
- Buttons and links name the thing ("Store audit"), never "See this" or "Go here". Buttons that do something say what they do.
- Homepage attribution section: headline "Have you thought about attribution?" and "Customers rarely convert on their first interaction with your brand. Are you looking at the most common click paths?" Then the winding path illustration, showing Neil's most common path: Social Ad, Search Ad, Organic Entry, bag (no note under it about the gold or the last click), the same one as on the attribution page. Neil prefers it to the arrow table and to the old first touch / last touch chart.
- Hidden from every list: Shipping and Returns Audit. The Growth Goal Calculator is deleted.
- Names: "How to Build an Ecommerce Business Review" (how to structure it, what to share, and how to prepare for questions) and "Digital Channel Overview".
- Capital letters: buttons, menu items, names and short labels use Title Case ("Store Audit", "Request a Quote"). Full sentences and questions don't. `caps.py` does this at build time, so add a new exception there.
- The quote form asks what kind of audit they want and makes them explain.
- "ecommerce" is lowercase in sentences. The name is Ecommerce Hacker.

## Never
- Tell stores to combine first and last name into one box. Separate boxes are fine.
- Say "free audits". The store audit costs money. The free pages are "Free Guides".
- Offer one-on-one sessions, coaching, calls or hourly time. Neil wants income that scales without his time.
- Call Neil an SEO expert or sell an SEO audit. His words: "I'm not an SEO expert, those experts have very deep knowledge. But I can cover it with tips and highlighting the importance of it."
- Calculators of any kind, anywhere. Neil has said this more than once. No number boxes, no pickers that work out results.
- Hero buttons that only jump further down the same page (except Request a Quote).
- Use TikTok as a step in an attribution or click path example. Neil: it doesn't get measured in analytics. Say "Social Ad". The TikTok halo page is the place for TikTok.
- Say "protect" about a web page. Nobody in ecommerce talks that way.
- Name Neil's employers, past employers, clients or vendors, or publish their numbers.
- Invent testimonials, clients, results, prices, dates or course features.
- Promise that someone's sales will grow.
- Offer workshops, on-site visits or consulting days.
- Cover falling sales or shipping.
- Say what the course includes (videos, quizzes, certificates) until Neil decides.
- Use blue, pink, cartoon drawings or stock-looking people.
- Push to `main`. That publishes the site and costs money. Only Neil says "publish".
