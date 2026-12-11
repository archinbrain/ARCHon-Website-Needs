# SEO rules: the 20 checks

Use this list for every website you build or look after: while building, before a release, and in every full technical audit. For a narrow question, use only the rules it touches. The 20 items come from a [short video by Josh Hoeg](https://www.facebook.com/share/r/1FQWLyd1zS/). The "do it right" notes come from Google's documents, linked below, and from our own house rules.

Mark each item **Pass**, **Fix**, **Not checked** or **Not needed**, with the page and the date. "Not checked" is never a pass. Passing all 20 lets search engines read the site well. It does not promise a ranking.

**"Public page" below means the main address of a page you want people to find in search.** It leaves out duplicates, private, admin, test and thank-you pages, and anything the owner chose to keep out. Leave those as they are.

Lines marked **House rule** are our own standard, not a Google requirement.

## A. Can search engines find the pages?

| # | Rule | Do it right | How to check |
|---|---|---|---|
| 1 | Build a `sitemap.xml` | List only public pages that open normally and may appear in search. Being listed does not guarantee that Google shows the page. | The file opens, has every public page, and Search Console reads it |
| 2 | Add a `robots.txt` | Let search robots in and name the sitemap. It controls crawling. It does not hide a page. Protect private pages with a sign-in. | The file opens and blocks no public page |
| 3 | Remove `noindex` tags | Only from pages people should find. **Keep it** on private, admin, test and thank-you pages. A page that needs `noindex` must not also be blocked in `robots.txt`, or Google cannot see the tag. | No public page has `noindex` in its HTML or response headers |
| 4 | Add canonical tags | Each normal page names its own full `https` address. A duplicate names the main copy. Google treats this as a strong signal, not an order. | One canonical tag per page, with the right address |

## B. Does each page explain itself?

| # | Rule | Do it right | How to check |
|---|---|---|---|
| 5 | Add a title to every page | Short, true and different on every page. Google may show other words. | No empty or repeated titles |
| 6 | Add a description to every page | One or two true sentences, different on every page. Google has no length limit but cuts long ones. **House rule:** about 120 to 155 characters. It helps people choose the result. | No empty or repeated descriptions |
| 7 | One H1 on each page | **House rule.** The H1 is the main heading and the clearest text on the page. Google does not require exactly one. | Count the H1s after the page loads |
| 8 | Keep headings in order | H1, then H2, then H3, with no skipped level. **House rule**, for readers and screen readers. Google says the order does not matter for Search. | Read the heading levels from top to bottom |
| 9 | Add alt text to images | Say what a useful image shows. Use an empty `alt=""` for decoration. Never stuff it with keywords. | Every image has an `alt`; useful images have words in it |
| 10 | Add schema markup | Only facts the reader can see on the page. No fake reviews, ratings, prices, licences or offices. It does not guarantee a special result, and AI search does not require it. | The code has no errors and matches the page |

## C. Do the links and addresses work?

| # | Rule | Do it right | How to check |
|---|---|---|---|
| 11 | Add internal links | Real `<a href>` links with words that say where they go. Every public page needs at least one link from another page. | Each sitemap page can be reached by links |
| 12 | Fix broken links | Check links inside the site and links to other sites. Fix or remove a dead link. A missing page with no replacement must answer 404 or 410. | Every link opens |
| 13 | Clean page addresses | Short, lower-case words with hyphens. **Do not rename a live page only for looks.** If a move is needed, use a permanent redirect and update the links and sitemap. | Read the sitemap addresses |
| 14 | Use HTTPS everywhere | `http` and the `www` or non-`www` copy redirect to one main address. Nothing loads over plain `http`. | Open each version of the address |

## D. Is it fast and easy on a phone?

| # | Rule | Do it right | How to check |
|---|---|---|---|
| 15 | Compress images | Right size for the screen, modern format where useful, and still sharp. Save the space so the page does not jump. Do not lazy-load the main image at the top. | Look for large files, then look at the picture |
| 16 | Improve Core Web Vitals | Main content shows within 2.5 seconds (LCP), a tap answers within 200 milliseconds (INP), and layout shift is 0.1 or less (CLS). Use real-visitor data when Google has it. Google counts the 75th percentile: three of four visits must be this good, on phone and desktop separately. A lab test cannot give a real INP. No visitor data means Not checked. | Search Console or PageSpeed Insights |
| 17 | Work well on mobile | Same content as desktop, no sideways scroll, and text and buttons that are easy to use. | Open every page type at 320 and 375 pixels wide |
| 18 | Add a share picture (`og:image`) | A clear picture that opens publicly and fits the page. It is for shared links and previews. | The picture's address opens; share preview looks right |

## E. Can you measure it and earn trust?

| # | Rule | Do it right | How to check |
|---|---|---|---|
| 19 | Verify Search Console | The site is verified in the owner's account and the sitemap is sent. Do the same in Bing Webmaster Tools. Look first; ask the owner before verifying or sending anything. Never put sign-in details in this repo. | The site and its sitemap show in both tools |
| 20 | Build a backlink plan | Earn links: useful pages, true directory profiles, partners, and people who already mention you. **Never buy or trade links to raise ranking.** Paid or sponsored links need `rel="sponsored"` or `rel="nofollow"`. Ask the owner before any listing, message or payment. | Each planned link has a real reason, an owner and a status |

## Before you say it is done

1. Check the **live** website after a release, on the pages people use most.
2. Fix what blocks people or search engines first (1 to 4, 12, 14, 17). Polish comes after.
3. Do not add a false claim to pass a check. The site's own rules about claims, prices and private pages come first.
4. Ask the owner before a release, a new account, a listing, a payment or a deleted page.
5. Read the official pages again if a rule looks old.

## Official pages, read 11 December 2026

- 1: [Sitemaps](https://developers.google.com/search/docs/crawling-indexing/sitemaps/overview)
- 2, 3: [robots.txt](https://developers.google.com/search/docs/crawling-indexing/robots/intro), [noindex](https://developers.google.com/search/docs/crawling-indexing/block-indexing)
- 4: [Canonical addresses](https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls)
- 5, 6, 7: [Titles](https://developers.google.com/search/docs/appearance/title-link), [descriptions](https://developers.google.com/search/docs/appearance/snippet)
- 8: [SEO starter guide](https://developers.google.com/search/docs/fundamentals/seo-starter-guide)
- 9, 15, 18: [Images](https://developers.google.com/search/docs/appearance/google-images)
- 10: [Structured data rules](https://developers.google.com/search/docs/appearance/structured-data/sd-policies), [AI features](https://developers.google.com/search/docs/appearance/ai-features)
- 11: [Links Google can follow](https://developers.google.com/search/docs/crawling-indexing/links-crawlable)
- 16: [Core Web Vitals](https://developers.google.com/search/docs/appearance/core-web-vitals)
- 20: [Spam policies](https://developers.google.com/search/docs/essentials/spam-policies)
