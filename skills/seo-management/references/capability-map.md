# Capability map and source policy

Reviewed 16 November 2026; tracking hub and owner explanation added 11 December 2026. For general websites. Load the relevant specialist and its conditional reference, not this entire suite on every request. For broad topic coverage, use the [coverage checklist](coverage-checklist.md); it is a scope aid, not a backlog.

## Coverage and selection

| Workstream | Where to use it | Result to produce |
| --- | --- | --- |
| Site/page audit, drift and release regression | Technical audit | Dated URL/template inventory, exact changed signals, reproducible defect |
| Robots, canonicals, sitemaps, crawl/index evidence | Technical audit | Source-versus-stored-index comparison and reconciled URL states |
| Mobile speed, images, JavaScript and accessibility | Technical audit | Matched lab/field scope, bottleneck, tested candidate |
| Schema, commerce, hreflang, migrations | Technical conditional playbook | Truthful eligible markup, localized parity, mapping/rollback checks |
| Buyer intent, SERPs, keyword clusters and content briefs | Content strategy | Market-specific evidence map, improve/new decision and credible brief |
| Local service, SaaS, commerce, publisher, programmatic pages | Content conditional playbook | Business-appropriate checks and unique buyer value |
| Links, PR, citations and reputation | Content conditional playbook | Genuine evidence opportunities, no automatic outreach/disavow |
| AI answers, crawler controls and citations | GEO visibility | Surface-specific eligibility, accurate evidence and scoped measurement |
| Accessible agent interactions, llms.txt or WebMCP | GEO experiments reference | Optional experiment with benefit/hypothesis, risk and stop condition |
| Search Console, Bing, analytics and CRM reporting | Management reporting contract | Real coverage, comparable periods and separate business stages |

## Reviewed external source

Source: [AgriciDaniel/claude-seo](https://github.com/AgriciDaniel/claude-seo), commit `6be93f45064ffbadced572b5d5c95f55fd263af0`, inspected 25 October 2026. Root skill metadata says 2.5.0. Counts vary between hub/README and extensions; do not use skill counts, stars or the social-post rating as accuracy evidence.

Useful decomposition was adapted into original Codex guidance: focused audits, schema/content parity, preserve-versus-add briefs, intent/URL mapping, user task review and drift evidence. This is not the Claude plugin, an installed Claude runtime or a verified replacement for its APIs. No upstream installer, hooks, scripts, browser dependencies or provider extensions were executed/imported.

Adaptation decisions:

- SERP overlap can support page grouping, but intent, page purpose, market, locale and stable URL semantics decide. Fetch each query once and compare sets locally: N queries need N observations, not N(N-1)/2 network requests. Skipped comparisons are unknown, never invented overlap values. Generic web search must not be labelled a location-controlled Google top-ten export.
- Review the whole visible result landscape. Forums, videos, directories and marketplaces can reveal intent; keep them separate from commercial competitor pages rather than discarding them silently. Missing ads or missing AI citations do not establish absent demand or a content defect.
- Who/How/Why, firsthand evidence and usable actions matter more than fixed word counts, keyword placements, readability targets or exact internal-link quotas. Do not rewrite useful content to meet a tool threshold.
- Freshness monitoring requires a known accepted baseline. A title change is an observed change, not automatically a regression; confirm intent and current source. Do not collapse trailing slash or meaningful query parameters before verifying equivalence.
- No universal SEO/GEO health score or citation probability. Findings need scope, evidence and actual business effect. Avoid mandatory agent fan-out or promotional footers; follow the task and available tools.

## Licensing and changes

Repository root is MIT. The preserved upstream notice is in `LICENSE-UPSTREAM.txt` in this compilation. This notice credits upstream inspiration; original helpers have no copied upstream implementation. FLOW prompts/framework carry separate CC BY 4.0 notices and were not imported. Paid/private course materials and extension code were not acquired. Inspect file-level notices before future copying.

For future revisions, pin source/version, inspect actual changed files and license, compare to official current docs, reconcile existing skill behavior, test realistic tasks, and preserve a rollback copy. Update only the affected module; do not auto-update from upstream or install an extension because it appears in a README.
