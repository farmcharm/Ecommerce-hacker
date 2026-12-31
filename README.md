# Ecommerce Hacker website

The live pages are in `site/`. Netlify publishes that folder, so there is no build command.

To change text, edit `build.py` and run `python3 build.py`, which rewrites `site/`.

## Forms

The forms use Netlify Forms. Turn on form detection in Netlify before the first deploy. Submissions show up in Netlify under Forms: `start`, `audits`, `work-with-me`, `halo` and `answers`.

## Domain and search

The site lives at https://ecommercehacker.com (`DOMAIN` in `build.py`), which sets canonical links, `sitemap.xml` and `robots.txt`. `halo-rule.html` and `answers.html` are kept out of search on purpose.
