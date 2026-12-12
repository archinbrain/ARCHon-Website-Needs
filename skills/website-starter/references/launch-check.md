# Launch check: one list before going live

Use this on the finished candidate, right before a public site goes live, and again after each fix round. It is one pass over everything a new site most often forgets. Most items point to the detailed rule elsewhere in this skill. Items marked **new here** are explained in full below.

The idea comes from a short video by Christian Jerald Jutba ("Ano'ng ipapa-check mo kay Claude bago mo i-launch ang website mo?", Facebook, 2 Dec 2026). The list is our own wording, mapped to our rules.

## How to run it

1. Go through every item on the real candidate. Mark each **Pass**, **Fix**, **Not checked** or **Not needed**, the same words the SEO and leak rules use, and give the reason for Not needed.
2. For each Fix, name the file and line, or the page and element, that causes it.
3. Repair them one at a time, and check each again after its repair.
4. Ask the owner before any fix that changes the look, the wording people see, prices, policies or the main action. Fix technical items directly.
5. The candidate is ready to release when every item that can be checked before release is Pass or Not needed with a reason. Items that only the live site can prove, such as HTTPS redirects, real load speed or analytics data, stay **Not checked** with a named follow-up, and are checked on the live site right after release. The launch is accepted only after that live pass. For load speed, the launch-day pass uses a lab test on the live site; real-visitor speed data stays Not checked with its own follow-up until Google has enough visits, and does not hold up the launch.

## The list

| # | Item | Where the rule is |
| --- | --- | --- |
| 1 | Privacy page that matches what the site really collects | Completeness matrix: Privacy and policies |
| 2 | Terms page, when the site sells, books or takes accounts | Completeness matrix: Privacy and policies |
| 3 | No secret keys in code sent to the browser | **New here**, A |
| 4 | HTTPS everywhere | SEO rule 14 |
| 5 | Cookie and tracking choices, when the real inventory of cookies, storage, pixels and embeds needs them | Completeness matrix: Cookies, storage and embeds |
| 6 | A title and description on every page | SEO rules 5 and 6 |
| 7 | Share picture for links in chats and Facebook | SEO rule 18 |
| 8 | Favicon | **New here**, B |
| 9 | Sitemap and `robots.txt` | SEO rules 1 and 2 |
| 10 | Alt text on images | SEO rule 9 |
| 11 | Compressed images | SEO rule 15 |
| 12 | Load speed: main content within 2.5 seconds | SEO rule 16 (the LCP part) |
| 13 | Readable color contrast | Completeness matrix: Accessibility and mobile |
| 14 | Tested on a phone | SEO rule 17; completeness matrix: Accessibility and mobile |
| 15 | A helpful 404 page | **New here**, C |
| 16 | No broken links | SEO rule 12 |
| 17 | Forms checked in the browser **and** on the server | **New here**, D |
| 18 | Spam protection on forms | **New here**, E |
| 19 | Analytics that shows visits and where people leave, when the owner has approved a measurement goal (otherwise Not needed) | Completeness matrix: Search and sharing; `website-leak-check` |
| 20 | One clear main action on each page that has a goal | Leak rule 1 |

## New here

### A. No secret keys in code sent to the browser

Anything sent to the browser can be read by anyone with View Source or developer tools. A copied key lets someone else use the service while the owner pays.

- Keep secret keys (payment, SMS, email, AI and database keys) on the server, read from server settings, never in front-end files or build output.
- Only keys that the provider says are safe to publish may appear in the browser, and only with the provider's limits on, such as allowed domains.
- Check: search the built files and the page source for key patterns such as `sk_`, `secret`, `api_key` and `token`. Check that `.env` files are not served and not committed.
- If a real secret was ever exposed, removing it is not enough. It blocks release until the owner confirms the exposed key is revoked or disabled at the provider, not only that a new one exists. Never paste the key into a report.

### B. Favicon

The small icon in the browser tab, bookmarks and home screen. Google can also show it beside the site in search results.

- Provide a square icon that still reads at 16 px, linked from every page with `<link rel="icon">`, plus an Apple touch icon for phones.
- Keep it at a stable public address that search robots may fetch.
- Check: the tab shows the icon on the home page and an inner page, and the icon address opens.

### C. A helpful 404 page

A visitor who mistypes an address or opens an old link should not land on a bare server error.

- Show the site's own page with its header, a short plain message and a clear button back to the home page or the main action.
- The page must still answer with status 404, or 410 for a page removed for good. A friendly page that answers 200 confuses search engines.
- Check: open a made-up address on the candidate; see the page, use its button, and confirm the status.

### D. Forms checked in the browser and on the server

Browser checks help people fix mistakes quickly, but anyone can skip them. The server must check again.

- In the browser: required fields, the right format (an email needs a full address), a clear message beside the field, and the typed values kept after an error.
- On the server: the same rules again, plus length limits and allowed values, before anything is saved or sent. Never trust hidden fields or prices sent from the browser.
- Check, on a test copy with made-up data: for each important rule, send a request that is valid except for that one field, both through the form and straight to the server. Confirm each is refused and that nothing was saved or sent.

### E. Spam protection on forms

Bots find a public form before customers do.

- Start with low-friction protection: a hidden honeypot field, a limit per address and per time, and server-side checks.
- Add a challenge such as a CAPTCHA only if spam continues. It adds friction, may send visitor data to another company, and needs a mention in the privacy page.
- Check, on a test copy: a bot-like submission is refused or held, a normal one still goes through, and repeated sends are limited. Never test by flooding the live site.

## Sources

- Favicon: [Google: favicon in search results](https://developers.google.com/search/docs/appearance/favicon-in-search)
- 404 status: [Google: HTTP status codes](https://developers.google.com/search/docs/crawling-indexing/http-network-errors)
- Secrets and form checks: [OWASP Secrets Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html), [OWASP Input Validation Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Input_Validation_Cheat_Sheet.html)
- Privacy notice: [Philippine National Privacy Commission: right to be informed](https://privacy.gov.ph/the-right-to-be-informed/)
