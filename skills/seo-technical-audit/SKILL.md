---
name: seo-technical-audit
description: Diagnose technical SEO for public websites including crawling, indexing, canonicals, sitemaps, JavaScript, mobile performance, structured data and release regressions. Use for technical search problems; buyer research and AI citation studies belong to their focused skills.
metadata:
  version: "2026.12.11"
---

# Technical SEO Audit

Find reproducible technical barriers without turning every warning into a site change. Start with intended public URLs, current source/runtime and the permitted crawl scope. For an overall acquisition review use seo-management; a technical audit alone does not establish demand or business results.

Start with [SEO rules: the 20 checks](references/seo-rules.md). Run all 20 before a release or in a full audit; for a narrow question use only the rules it touches. Report each as Pass, Fix, Not checked or Not needed.

## Collect and separate evidence

1. Inventory canonical public URLs and representative templates. Include important conversion pages, query/slash variants, deliberate exclusions and private boundaries. Report sampled coverage; do not claim the whole site was crawled from a few URLs.
2. Record HTTP status/redirect chain, response headers, HTML title/description/robots/canonical, internal discovery and sitemap membership. Compare original response with rendered DOM when JavaScript changes critical content. Existing private/report routes must remain protected.
3. Compare each engine separately: current live fetch, live inspection test, stored indexed HTML/crawl, selected canonical/exclusion and actual search appearance. Page metadata does not prove index adoption; query-dependent snippets may be rewritten. A successful sitemap is not proof every listed URL is indexed.
4. For large or dynamic sites, investigate server responses, crawl traps, filters, pagination, orphaned pages and meaningful parameter variants before prescribing crawl-budget changes. Use authorized logs when available; unknown logs remain unknown.

Read [Technical check and verification playbook](references/technical-playbook.md) for routing, schema, performance, international, commerce or migration work.

5. Confirm that the first HTML response, before JavaScript, carries the page's main words, and that search and AI robots receive the same page as people. The tracking hub's `tracker/check.py` does this for saved sites. A robot's name sent from our own computer tests our rules only, not a real visit.

## Optional offline extraction

`python -B scripts/snapshot_html.py page.html --url https://example.com/page --output snapshot.json`

Use an already approved local HTML capture. The stdlib-only helper performs no networking, scripts, submissions, browser execution or crawling. It extracts source metadata, headings, JSON-LD syntax and link/image counts with a byte hash. It does not inspect response headers, run JavaScript, verify schemas, resolve links or determine indexing. For a drift check, use `--compare previous.json`; changes need intent review before calling them regressions. Compare the same exact requested URL.

HTML can contain private data; keep captures/output in the approved project evidence location. The helper bounds inputs but is not a security parser or conformance checker.

## Deliver a fix that can be checked

For each issue, supply affected URL/template, expected behavior, actual evidence/time, probable mechanism, impact/confidence, owner/action and a test. Separate confirmed defects from hypotheses, intentional exclusions and missing access. Prioritize broken intended discovery and user actions over cosmetic scoring.

For an authorized fix, test an isolated candidate against representative URLs and desktop/mobile rendering. Verify redirects/query handling, discovery, metadata/schema parity and private boundaries; then use the project's release process. Capture a fresh post-release readback and retain rollback evidence. Do not perform broad deployments/restarts or clear data to repair SEO.

Use current official references. IndexNow acceptance is not crawl/index/rank proof. Google's Indexing API is restricted to supported job/live-stream content, not general website pages. This audit does not grant submission or credential access. One H1 per page is our house rule, never a ranking claim. No arbitrary minimum word count, perfect Lighthouse requirement or fabricated crawler identity.
