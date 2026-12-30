# kyrefa.com — "My Big ABC Coloring Adventure"

A static site with no build step and no framework. It is served from Cloudflare Workers as static assets, which are free and unlimited.

```
wrangler.jsonc   Cloudflare Workers config (serves ./public, uses 404.html for missing pages)
public/          the website itself
```

## Settings (top of `public/assets/js/main.js`)
- `amazonUrl`: the book's Amazon link (https://www.amazon.com/dp/B0HXL9PG4D). The buy buttons in `index.html` already point to it. If this setting is ever emptied, the buy buttons hide and the page falls back to the free pages and online coloring.
- `newsletterEndpoint`: while empty, the email sign-up form stays hidden. To turn it on for free, create a form in Kit (kit.com; the free plan covers up to 10,000 subscribers) and paste `https://app.kit.com/forms/<FORM_ID>/subscriptions`.

Optional: add the book's `isbn` and an `offers` block (price) to the Book JSON-LD in `public/index.html`.

## Deploy to Cloudflare Workers
Install Node.js, then, in this folder:
```bash
npx wrangler login
npx wrangler deploy
```
Then, in the Cloudflare dashboard, go to Workers & Pages, select **kyrefa**, open Settings, then Domains & Routes, and add the custom domains `kyrefa.com` and `www.kyrefa.com` (the domain must be on Cloudflare DNS).
To send www to the bare domain, go to Rules, then Redirect Rules, and redirect `www.kyrefa.com/*` to `https://kyrefa.com/${1}` (301).

To update the site later, edit the files and run `npx wrangler deploy` again. You can also connect a GitHub repo (Settings, then Build) so every push deploys automatically.

## After launch
- Add the site to Google Search Console and submit `https://kyrefa.com/sitemap.xml`.
- Check the structured data with Google's Rich Results Test.
- For free analytics without cookies, turn on Cloudflare Web Analytics in the dashboard.
- Email `hello@kyrefa.com` can be set up for free with Cloudflare Email Routing, which forwards it to your Gmail.

## Pages (generated)

The home page and the three book pages are built by `tools/build_pages.py` from the book data at the top of that file
and the shared sections in `tools/partials/`. After editing either, run:

```bash
python3 tools/build_pages.py
```

and commit the updated files in `public/`. Book pages live at `/books/<slug>/`.
Only preview images (watermarked at full size) and the 5-page free sample are published — never the full book PDFs.
