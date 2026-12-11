---
name: seo-report-page
description: Build or update a readable SEO/GEO report page with source-backed comparisons, graphs, work status and next steps. Use for a website reporting dashboard or reusable template; this does not run an audit, connect accounts or activate collection.
metadata:
  version: "2026.12.11.2"
---

# SEO and GEO Report Page

Create the same clear report pattern across general websites: the plain answer and the two roads first, then actions, graphs, and evidence below. Reuse current reports and stable task IDs before creating another dashboard. No particular business, Brain instance, hosting vendor or paid tool is required.

## Start here: which report

**Use the hub dashboard**, so every website gets the same clear page. If the site already has a tracking hub, build there with `python tracker/report.py <site>`. Otherwise use the copy bundled here: copy `assets/hub/` into a new project folder (outside this skill), then from that folder run:

```sh
python tracker/new_site.py my-shop "My Shop" https://example.com --sells "phone cases" --area "London"
python tracker/check.py my-shop
python tracker/report.py my-shop
```

Then follow `docs/WEEKLY-RUN.md` for the Google and AI readings. Keep the same layout for every client; change only `sites/<id>/` (name, look, pages, questions, tasks).

**Make it look like the client's own website.** Add `sites/<id>/theme/`: `theme.css` (colours, fonts, corners; it is added after `tracker/report.css`), `logo-dark` and `logo-light` (webp, png or svg) and font files. Write `url(file.woff2)` for a file in that folder and it is built into the page. Take the values from the website's own CSS. Set `"theme_mode": "dark"` or `"light"` in `site.json` for the first view; the round button lets a reader switch. Keep green, yellow and red for status only. Without this folder the report uses the plain look with the accent colour. The older navy template under Build is for reports that already use it.

The dashboard always has: LIVE badge with a running clock and the last check time; the number strip; **AI Visibility Index** with its four-point chart, mentions, competitor ranking, citations and sentiment; found / not found questions; progress; who AI names; citation sources; Google numbers; how people find us; next steps; site health; sources. The index is our own average with its formula in view. Never present it as a Google or ChatGPT score, and never compute it from missing answers.

**Put it on the client's website.** To open the report at `https://<site>/seogeoreport` with a team sign-in and a daily refresh, follow [the report on the website](references/report-on-the-website.md).

Every owner report opens with three things, in this order:

1. One plain sentence: can people find us, and where does it stop?
2. **How people find us**: the search road and the AI road, each step marked Working, Started, Not yet or Not measured yet, with its number and date. Use seo-management's how-people-find-us reference for the words.
3. What to do next, with who does it and how we know it is finished.

Trends need two comparable readings; with one, say so. Write for a reader who has never heard of SEO: short sentences, no unexplained terms.

## Establish what is actually known

Read the project report, approved receipts and audience. Separate source HTML/crawl/index/native analytics, lab/field performance, manual AI observations, customer outcomes and infrastructure cost. Missing data is unavailable, never zero or a green result. Use SEO specialists when an audit is requested; reporting alone does not authorize more research, API/model calls or account access.

Read [the data contract](references/data-contract.md) when mapping evidence; read [release and access](references/release-and-access.md) before publishing or updating.

## Build

The self-contained assets/report template supplies the dark navy layout, custom SVG controls, daily/weekly/rolling-30-day comparisons, search graph, lab speed comparison, AI panel, priorities, filterable checklist and collapsible evidence. English is default; adapt to the requested audience.

```sh
python scripts/build_report.py --out /absolute/path/to/new-preview
python scripts/serve_preview.py /absolute/path/to/new-preview
```

Default data is unavailable. Add --demo only for labelled synthetic layout testing. For approved real evidence use --data /absolute/path/report.json; validation does not certify truth. Existing output directories are refused. Adapt branding/relevant sections, not another owner's report. Raw queries, identifiable inquiries, tokens, credentials and private exports do not belong in client JSON.

## Interpretation rules

- Show previous/current/difference with text plus color: green better/verified, yellow work/waiting, red actual blocked dependency, gray unavailable. Lower position/LCP is better; higher clicks/impressions/score is better. Improvement can still have poor current quality.
- Compare complete adjacent equal source windows, with source dates/timezone distinct from publication time. Zero baseline has no valid percentage increase. Derive CTR from compatible counts; differences use percentage points. Known current values stay visible when previous data is unavailable.
- Two period totals are not a daily trend. Lab tests are not field Core Web Vitals. AI citation percentages need eligible-completed denominators and conditions; missing coverage is not platform-wide absence.
- Keep payload/rows separate from wire bytes and provider-billed egress in separate confirmed/pending cards. A release/test pass does not prove billing, traffic or ranking uplift.
- Each open item needs owner, act/wait/unblock next action, review trigger and completion condition. Do not add schedules or repeat approvals already given.

## Verify and finish

Run scripts/validate_report.py on the exact data. Check desktop and about390px mobile: no overflow, readable badges, keyboard disclosures, filters and periods. Test calculations with synthetic fixtures; keep SVG rather than text-symbol/default triangle controls.

For existing reports change the smallest fields, preserve unrelated values/history/IDs, use fresh revision/hash comparison, protected backup, atomic update and independent readback under current authorization. Render the actual destination before completion. The included scripts do not change sign-ins or install a collector. When `publish_url` is set, GitHub sends the report there, so confirm that address first.

Finish with verified result, source date/scope, unknowns, next action/owner and saved location. Hidden URLs and noindex are not access control; private publishing needs actual hosting authentication.
