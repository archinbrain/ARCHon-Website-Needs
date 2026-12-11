# Technical check and verification playbook

Select the sections matching the problem. Date: 25 October 2026. Verify changing platform behavior before implementation.

## URL, crawl and index

- Establish the intended canonical origin/path from the business and existing deployment. Check HTTP/HTTPS, host, case, slash/query behavior, final status and HTML/header signals. Do not normalize away distinct product/filter/language URLs. Redirects, links, sitemap and canonical should agree where the same content is intended.
- Review robots.txt per exact origin and relevant token; a crawl block can prevent seeing a noindex. Authentication protects private content; robots/noindex/unlinked routes do not. A canonical is a signal, not a guaranteed selected URL. Some duplicates and exclusions are intentional.
- Reconcile XML entries to actual intended canonical public pages: valid XML, accessible response, redirect/noindex exclusions, truthful modification dates and split/index limits when relevant. Google documents up to 50,000 URLs or 50 MB uncompressed per sitemap. Do not churn lastmod for unchanged content. Compare submission, last read and discovered count with URL Inspection, not as synonyms for indexing.
- For pagination/infinite scroll, verify distinct crawlable URLs/links and content availability. For client rendering, compare response HTML, rendered DOM, link hrefs and error states; inspect critical CSS/JS/resource blocking. A browser success does not prove a search crawler rendered the same view.
- Inspect canonical/exclusion state in the actual authorized Google/Bing property. Retain native timestamps/timezones or mark unknown. Use `site:` only as a bounded search observation. A lookup failure or a stored stale crawl is not automatically a site outage.

## Performance and images

Capture URL, device, throttling/tool version, timestamp, source and viewport. Record before/after under comparable conditions; repeat only when variability affects the decision. Field CrUX is a rolling population window, URL or origin, and may be absent. Lab scores and TBT do not prove field INP.

Current field thresholds at the 75th percentile: good LCP <= 2.5 seconds, INP <= 200 ms, CLS <= 0.1; poor LCP > 4 seconds, INP > 500 ms, CLS > 0.25. Intermediate values need improvement. Passing needs all three within the good band with valid coverage. Recheck web.dev if thresholds change.

Investigate the actual bottleneck: response delay, LCP resource discovery/load/render time, blocking CSS/fonts, long tasks/third-party JS, dimensions and shifting UI. Size/compress responsive images, reserve dimensions, avoid lazy-loading the actual LCP image, and prioritize only justified critical assets. Preserve useful imagery, accessible descriptions and interactions. Validate visual quality, mobile behavior and transfer/bottleneck effect rather than chasing 100.

## Structured data

Choose types supported by truthful visible content and the platform's current feature docs. Parse syntax, validate vocabulary, then check feature eligibility; these are separate. Match prices, availability, entity identity, authorship, reviews and dates to visible verified facts. Stable entity IDs can connect real entities; they do not create authority. Do not invent ratings, founders, credentials or local offices.

As verified 25 October 2026, Google FAQ rich results have been retired; existing FAQPage is not a critical defect solely for that reason. Helpful question/answer content can remain. Do not remove working markup globally or promise AI citation benefit. Recheck current support before recommending a feature. Schema.org validity alone does not guarantee a Google rich result.

## International and commerce

- Keep PH/global and language/regional URLs distinct. Use hreflang only for real equivalent localized pages; verify valid language/region codes, reciprocal/self entries, optional appropriate x-default, canonical alignment and crawlability. Do not point all locales to English as canonical by default or invent translations/locations. Avoid forced geolocation redirects that hide alternates.
- Test product variants, facets, stock transitions, pagination and helpful category pages. Decide which filter combinations have real standalone value. Do not blanket-block parameters or canonicalize every distinct variant to one product without checking intent/content. Match Product/Offer markup and any authorized feed to real landing-page facts. Checkout success, merchant policy and search eligibility are separate.

## Drift and migration

Capture an accepted dated baseline: exact URLs, status/headers, title/description, canonical/robots, useful text, schema, links, sitemap and relevant measurements. Compare source and rendered behavior. A difference is a change; it becomes a regression only when it violates intended behavior.

Before an authorized migration, map old URLs to relevant new destinations, preserve content/assets, inspect redirect chains/loops and update internal references/sitemaps/hreflang. Stage and test routes, conversion/private boundaries and rollback. After release, verify actual responses and review engine/log data over time. Do not mass-delete old URLs, redirect everything to home or assume same-day ranking recovery.

## Primary references

- [Canonical signals](https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls)
- [Sitemap construction](https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap)
- [JavaScript SEO](https://developers.google.com/search/docs/crawling-indexing/javascript/javascript-seo-basics)
- [Core Web Vitals thresholds](https://web.dev/articles/defining-core-web-vitals-thresholds)
- [Structured data policy](https://developers.google.com/search/docs/appearance/structured-data/sd-policies)
- [Search documentation changes, including FAQ retirement](https://developers.google.com/search/updates)
- [Localized versions](https://developers.google.com/search/docs/specialty/international/localized-versions)
- [Site moves](https://developers.google.com/search/docs/crawling-indexing/site-move-with-url-changes)
- [Indexing API permitted pages](https://developers.google.com/search/apis/indexing-api/v3/using-api)
