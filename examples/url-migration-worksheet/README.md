# Website URL migration worksheet

Version 1.0 · 3 December 2026

A redesign can improve a website and still lose useful search traffic if old addresses quietly stop working. This worksheet gives a small team one place to decide what happens to each important URL, who checks it and what actually happened after launch. It is a working template, not an automatic redirect rule.

[Download the example URL map](url-map.csv). Replace every example.com address and sample decision with your own evidence before using it.

## 1. Find the URLs people already use

Start with the current XML sitemap, navigation, analytics landing pages, Search Console pages and queries, known backlinks, and a crawl of the old website. Add important URLs even when they are absent from the sitemap: a property listing may be linked from an email or another website long after it leaves the menu.

Record the purpose of each page and its likely visitor. A service page that explains an offer, a support form for existing customers and a short-lived listing should not all be treated alike. Capture the current page title, canonical URL and any enquiry or purchase action that the page supports.

## 2. Choose one explicit outcome per old URL

The CSV has three decisions:

- **keep** — retain the address and improve the page in place. It should return 200 and use its own canonical URL if it is the preferred version.
- **redirect** — use a permanent server-side redirect to the closest genuinely equivalent live page. Test the old URL and final page. Avoid chains and loops.
- **retire** — when content is gone and there is no useful replacement, return 404 or 410 intentionally. Remove stale internal links and sitemap entries. Do not send every retired page to the homepage.

If two pages are merged, check that the destination actually answers the old page's question. A redirect only preserves a route; it cannot make unrelated content useful.

## 3. Reconcile the new site before launch

Check that the destination pages exist and their main text, links and enquiry actions work without relying on a late-loading animation. Keep the canonical tag, internal links and XML sitemap aligned on the preferred 200 URL. On a staging site, keep accidental indexing out; before launch, check that the production site itself is crawlable. Save a baseline of relevant landing pages, clicks and enquiries so later changes have context.

For a local service business, verify that the area served is clear in the actual page content and that the contact route works. Do not create several near-identical area pages merely to repeat a place name.

## 4. Verify the release, then watch it

After launch, request a sample of old and new URLs yourself:

- A kept URL returns 200 and shows the intended content.
- A moved URL redirects once to the relevant live page, which returns 200.
- A retired URL returns the intended 404 or 410.
- No destination is accidentally blocked or marked noindex.
- Navigation, forms, structured data, canonical URLs and sitemap entries refer to current addresses.

Check Search Console over the following weeks for crawl errors, indexing changes and search terms. A new canonical or a submitted sitemap is a signal to search engines, not a promise of immediate indexing or a particular ranking. Keep the map: it helps the team trace a problem months later.

## How this applies in practice

On [Ware Commercial's property website](https://stormystudios.com/work/ware-commercial/), older property links need to lead to the right current information while listings change. For [Longstone IT](https://stormystudios.com/work/longstone-it/), prospective clients assessing services and existing customers needing support have different destinations. Those distinctions are why we map URLs around real tasks before deciding what redirects to write.

This worksheet is one part of [our SEO work in Cornwall and Devon](https://stormystudios.com/seo-cornwall-devon/): technical checks, useful content, accessible journeys and ongoing review are handled together. Prepared by [Stormy Studios](https://stormystudios.com/), based in Cornwall and working with clients across Devon and the UK.

## Further reading

- [Google Search Central: Site moves with URL changes](https://developers.google.com/search/docs/crawling-indexing/site-move-with-url-changes)
- [Google Search Central: Specify a canonical URL](https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls)
