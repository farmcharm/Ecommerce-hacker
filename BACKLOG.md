# Backlog

Work from the top. One real improvement a day beats ten small edits. Add what you find; move finished items to Done with the date.

## Next
0. FIRST: rework the free guides, one per day. Neil, Jan 1, 2027: "The guides still need work", and he called the Checkout Audit "weird" because it pushed stores to change things that are fine. Checkout Audit is done. Next: UX Audit, then Visitors Audit, Business Review, A/B Testing, TikTok Halo Effect. For each: question every tip the way a skeptical ecommerce director would, cut anything that is only an opinion or depends on the store, and turn instructions into questions that make owners look at their own store. Keep his own words.
   - UX Audit is also built on shopping like a stranger. Neil said on the Checkout Audit that this is just one exercise and not the only way to look, so consider other ways there too.
   - Broken on UX Audit and Visitors Audit: the "Send me the next audit" and "Send me the full audit" buttons do nothing, because the sign-up they jump to isn't on those pages. Take them out when each page is reworked, and don't promise an emailed audit that doesn't exist.
1. Check every page as a first-time visitor on a phone: what is this, what can I get, what do I do next? Fix what is unclear around the locked parts.
2. Store audit page: add "What happens after you ask" (you send the form, Neil replies with questions or a quote, he reviews, you get the ranked list). No times or prices until Neil gives them.
3. The old "audit" tools: check titles and text so nobody thinks Neil reviews stores for free.
4. Search: the technical base is done (see Done). Next: after Neil publishes, submit the sitemap in Google Search Console (Neil's account). Recheck that structured data types match Google's current docs, which could not be opened on Jan 2, 2027. When real photos are added, use `<img>` with alt, width and height.
5. Speed: picture sizes, font loading, no unused styles or scripts.
6. Accessibility: keyboard use, focus, labels, contrast, screen-reader names.
7. Forms: clear error and success messages, and what to do if sending fails.
8. Sharing previews: every page shares the same picture. Make one per main page.
9. Privacy page: matches what the forms collect.
10. Written guides, built as thought-provoking questions and not as instructions, each on something Neil has said: when to ask people to make an account, how more traffic and conversion rate pull against each other, and what to ask before you cut a channel.

11. SEO and AI Search page: recheck the linked facts every month, because they change fast.

12. Privacy Policy must match reality. Update it whenever analytics, an email service, ads or the class site is added.

## Waiting on Neil
- Price for the intro class
- The course format, and where Email and Text, The Tech Stack and Running It at Scale belong in his framework
- A photo or the 90-second video for the Training page
- Real reviews from people he has helped
- The sign-up alert problem in Netlify (the `audits` form arrives on the site but no email alert)

## Done
- 2027-01-02: Checkout Audit reworked into questions: their data, payment methods, customers, what each part is for, shopping it like a stranger, and whether a change is needed at all. Gone: the tick boxes, score, Baymard numbers and the dead "Send me the full audit" button. Page text is in `checkout.py`.
- 2027-01-02: Technical SEO. Structured data on every page in search, outside links in a new tab, page dates in the sitemap, heading order, clearer titles and descriptions, a page-not-found page, homepage photo and fonts requested sooner, and `checks/seo.py` to keep it that way.
- 2027-01-02: "Why do people leave?" on the Checkout Audit, and the lesson "Why people leave at checkout" in the User Experience module.
