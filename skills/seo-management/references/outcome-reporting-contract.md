# Outcome, reporting and operational evidence

Use when a website task needs attribution, a dashboard, comparisons or recurring collection. Keep the business's definitions and authorized scope; these are decision rules, not a requirement to build a CRM or collector for every audit.

## Business stages and source attribution

Count an accepted action only after confirmed backend acceptance; a contact click, validation failure or email attempt is separate. Test idempotent requests, failed saves and uncertain acknowledgements. A saved inquiry whose delivery fails remains accepted with failed delivery. Preserve first milestone dates and server-derived reviewer identity; use a revision check to prevent stale updates overwriting evidence.

Keep accepted, qualified, opportunity and revenue counts separate. A cohort qualification rate follows the same accepted cohort to a stated as-of date, showing unreviewed cases. Qualified-by-event-date counts answer a different question. Do not divide unmatched CRM outcomes by unrelated sessions or label every accepted form a qualified lead.

Keep consented/approved observed source context and optional self-reported discovery separate. Minimize and allowlist labels/path/domain where appropriate. Do not send names, email, phone, free text, credentials or arbitrary query strings to analytics. State attribution window, identity/cross-domain limitations, unknown coverage and conflict handling. Country-worded queries are not physical geolocation proof.

## Comparisons and clear language

Record source/property, complete start/end dates, source timezone, retrieval/as-of time, filters, units and coverage. Daily compares complete source days; weekly compares complete seven-day windows; monthly must say calendar months or rolling 30 days. Preserve revisions and previous snapshots. Do not replace unrelated current report sections with stale exports.

Absolute delta is current minus previous. Use relative percent only with compatible nonzero baseline; show a new absolute count/no percentage baseline when previous is zero. CTR changes use percentage points; recompute aggregate CTR from compatible totals. Sparse or partial data stays unavailable/incomplete, not zero or green. Segment where evidence supports it and state mix, seasonality, release and causation limits.

Use plain labels such as Test-run performance (Lighthouse) and Real visitor experience (CrUX). Separate lab and field, URL/origin and device coverage. Higher Lighthouse score is better; lower LCP/INP/CLS is better. Show before, after, difference, explicit Better/Worse/Unchanged, and present quality with text plus color. Improvement can remain poor. No field data is not a Core Web Vitals pass. Recheck current thresholds and score bands in [web.dev](https://web.dev/articles/defining-core-web-vitals-thresholds) and [Lighthouse scoring](https://developer.chrome.com/docs/lighthouse/performance/performance-scoring). Lab INP cannot be inferred from a Lighthouse score/TBT.

## Status means a next action

- Done: acceptance evidence exists; retain date, environment and limits.
- Pending-action: feasible work remains; name owner, next action and due date.
- Pending-waiting: name the maturing source/process, reason to wait, next check and escalation trigger.
- Blocked: identify the exact dependency, resolver and required input.
- Unavailable evidence: state missing coverage; do not present it as zero, passing or a completed task.
- Not applicable: state why it does not fit; do not count it as an improvement.

Use stable task IDs with effect, evidence/date, owner, next action, dependency, review/due date and observable done condition. Finish the review with act, wait or unblock. Metric health and work status are different dimensions.

## Conditional operations and retention

If collection must run without an open desktop app, use an authorized server/hosted executor. Check existing jobs before creating one. Verify API access separately from browser sign-in, use least scope/protected credentials, single-writer locking/CAS, bounded retries and exact receipt reconciliation. Verify the first real scheduled run before retiring a duplicate. Keep private run receipts; stay quiet on unchanged healthy data when requested, notify on meaningful change/failure/action needed. Do not alter running agents or working keys to test a report.

Choose website-specific, purpose-based retention with the accountable business/privacy owner. A 365-day promise is an example, not a universal default. If measured from submission, review/retry/restore must not renew it. Inventory CRM, notifications, exports, logs, replicas, history, provider backups and keys. Deleting current rows, encrypting a backup or filtering a restore alone does not prove all copies expire. Test synthetic old-copy restoration and idle expiry; preserve unrelated audit/financial/Brain history. Volatile test keys are not durable production recovery. Qualified key/backup behavior and actual restore acceptance are separate gates before enabling a collection design that promises them.

References: [Analytics personal-information policy](https://support.google.com/analytics/answer/6366371), [Google AI source timezone/coverage](https://support.google.com/webmasters/answer/16984139), [NIST media sanitization](https://csrc.nist.gov/pubs/sp/800/88/r2/final) (technical reference, not a legal retention schedule). Guidance reviewed 22 October 2026; changing platform and jurisdiction-specific requirements need fresh checks.
