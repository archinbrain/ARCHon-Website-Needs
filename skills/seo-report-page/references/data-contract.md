# Data contract

Use assets/report/blank.json and the explicitly synthetic demo as full examples. Client JSON is a minimized saved view, not a raw export.

- site.name/title/updatedAt/notice identify the report; mode is unavailable/real/demo. Demo stays labelled. Publication time never refreshes source measurement time.
- Visibility has source/property, timezone, observedAt and daily/weekly/monthly periods. Current/previous have ISO start/end, unique covered days and metrics. Complete adjacent windows are1/7/30days. Never invent missing days. Clicks/impressions are nonnegative integer counts; position is nullable and at least1. CTR derives from compatible counts. Known current values can exist without a comparison.
- Performance before/after have nullable mobileScore/lcpSeconds and recordedAt; field is a separate actual visitor result or unavailable. Verify current primary thresholds before fresh audits; example bands do not prove field experience.
- AI counts obey citedAnswers <= eligibleCompleted <= attempted <= planned. Unknown counts are null. Source and conditions must identify the observation protocol. No model calls happen in the template.
- Actions: title,state,tone good/warn/bad/unknown,detail,next. Separate confirmed scope from pending billing/conversion outcomes. Do not zero-fill missing values.
- Checklist: unique stable id,title,area,status Done/Pending/Blocked,evidence,next,owner,doneWhen. Counts derive from rows and are not an SEO score. Empty means no recorded audit, not a pass.
- Evidence/changes/limitations contain dated text and safe HTTPS source links. Render as text. No tokens,cookies,personal inquiries or deployment credentials.

Currency, qualification, retention and business targets come from the actual owner. Keep raw private receipts/revisions outside rendered JSON. Calendar-month reports need an explicit adapted contract; bundled monthly is rolling30days.
