# Ecommerce Hacker website

The live pages are in `site/`. Netlify publishes that folder, so there is no build command.

To change text, edit `build.py` and run `python3 build.py`, which rewrites `site/`.

## Forms

The forms use Netlify Forms. Turn on form detection in Netlify before the first deploy. Submissions show up in Netlify under Forms: `start`, `audits` and `work-with-me`.

## When the domain is connected

Set `DOMAIN` at the top of `build.py` and run it again. That adds canonical links, `sitemap.xml` and `robots.txt`.

## At launch

Remove the `X-Robots-Tag` block from `netlify.toml`, or search engines will ignore the site.
