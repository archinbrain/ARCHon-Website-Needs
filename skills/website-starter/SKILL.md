---
name: website-starter
description: Plan and build a new website or substantial site revision with a purpose-based completeness checklist for user journeys, responsive UI, SEO basics, loading states, visitor drop-off, privacy and verified delivery. Use for website starter requests, where the scope extends beyond an isolated cosmetic or backend change.
---

# Website Starter

Turn the approved site brief into a reviewable working website. Assess completeness early so basic navigation, footer links, theme decisions and data handling are designed with the site rather than added as decoration at the end.

## Establish the brief and working boundary

Resolve the audience, primary action, real content, required pages, brand references, target devices, existing stack and intended release environment from available project context. Preserve existing source and unrelated changes. Ask only about missing facts that materially affect the result; use reversible documented assumptions for routine choices.

Inspect the repository, current handoff, tests, build commands and existing design system. Reuse the current stack unless a demonstrated requirement justifies a change. For a small site, keep the plan short; do not turn the checklist into a new approval ceremony.

## Make completeness decisions before building

Read [the completeness matrix](references/completeness-matrix.md). For each relevant area, record **include**, **omit with reason**, or **unresolved**. A business or data-handling unknown is not a completed feature. Keep this compact and tied to the actual site.

Define the sitemap, page sections, conversion path, component and content needs, and observable acceptance conditions. Use real supplied identity, offers, claims and destinations. Keep synthetic examples visibly labeled in prototypes and tests; never present them as real customers, reviews, statistics or production evidence.

For multi-step journeys, note the starting state, action, destination and observable result before building. For account sites, use the [journey and account access checks](references/completeness-matrix.md#journey-and-account-access) to define sign-in, recovery, role-based access and first-time setup.

Build the smallest coherent slice first. Prefer intentional typography, clear hierarchy, consistent real icons and suitable licensed/original assets. A light/dark toggle, cookie banner, sticky header, animation library or chat widget is not a universal starter requirement.

## Build search readiness in from the start

For a website people should find in search, read [SEO rules: the 20 checks](references/seo-rules.md) before building. Plan addresses, titles, main headings, links and share pictures together with the pages, so they are not repairs at the end. For a private tool or an internal site, mark the search rules **Not needed** and keep it out of search. A preview of a public site stays out of search too, but still gets every check that can run there.

Run all 20 rules on the finished candidate, then check the live site again after release. Report each as Pass, Fix, Not checked or Not needed. A rule that needs the live site or the owner's account stays **Not checked** until then. Rules 1 to 4, 12, 14 and 17 block release of a public site when they fail. For rules 19 and 20, ask the owner before verifying, submitting, listing, messaging or paying.

When the owner asks what SEO, GEO or a change means, use [the plain explanation](references/explain-seo-and-geo.md).

Offer a **search report page** on the finished site, such as `/seogeoreport`: private, behind the site's own team sign-in, and out of search and the sitemap. Build it only when the owner wants it. Use `seo-report-page` if it is available. Show real, dated numbers; anything not checked says "Not measured yet".

## Seal the leaks before asking for more visitors

When the site wants people to buy, book, sign up or message, read [the 7 leak rules](references/leak-rules.md) while planning the first screen, menu, key facts and checkout. Getting found does not help if visitors leave at the next step. For a site with no such goal, mark them **Not needed**.

Walk the goal as a new visitor on the finished candidate, phone first, and report each leak as Pass, Fix, Not checked or Not needed. A goal that cannot be finished, or a cost or term that misleads, blocks release. Use `website-leak-check` for a full visitor-path review, or to repair where an existing site loses visitors. Never use a made-up conversion number or promise more sales.

## Run the launch check before going live

Before a public site goes live, run [the launch check](references/launch-check.md): one list of 20 items that new sites most often forget, from privacy and terms pages to secret keys, favicon, a helpful 404 page, form checks on the server and spam protection. Mark each Pass, Fix, Not checked or Not needed, and name the file or element behind each Fix. Repair them one at a time and recheck each. Items only the live site can prove are checked there right after release. Ask the owner before a fix that changes the look, visible wording, prices, policies or the main action. A secret key in browser code blocks release.

## Make waits clear and simplify the interface

Provide visible loading feedback whenever a meaningful wait can leave the user unsure whether an action started. Place it where the work is happening. A submitting form can change its button to “Sending…” and a loading results panel can reserve space for its content. Keep fast navigation immediate. Follow the [loading and UI checks](references/completeness-matrix.md#loading-and-ui-checks) to handle slow requests, errors and retries.

Keep the main task, primary action, and useful status easy to spot. Shorten repetitive copy, reuse consistent controls, and move secondary details behind accessible disclosures where useful. Keep validation, access limits, and consequences visible before users act.

## Use the existing specialist skills when useful

- `web-development` or `full-stack-application-development`: implementation according to the actual stack and behavior.
- `web-ui-design`: substantial layout and interaction design when the brief needs it.
- `ui-simplification`: reduce crowded controls or repetitive copy while keeping relevant context, actions and states visible.
- `website-ui-review`: post-implementation UI/copy and conditional finish-pass checks.
- `secure-account-authentication`: when the journey includes sign-in, recovery, sessions or role-based access.
- `website-launch-review`: privacy, tracking, embeds, commercial claims and rights review when a pre-launch review is requested or is part of the agreed release plan.
- `website-leak-check`: where visitors leave before the goal, and which repair comes first.
- SEO specialists: for search work beyond the 20 rules, such as buyer research, an indexing problem or AI visibility; do not assume paid accounts or analytics access.

These are optional routing targets, not installation requirements. If a skill is unavailable, use the bundled matrix and available tools, state the gap, and perform the applicable checks directly. Do not duplicate specialist checklists into project rules or load every skill by default.

## Verify the actual candidate

Open the running candidate in a browser. Exercise visible links, buttons, menus, dialogs and form paths; group truly equivalent repeated controls but cover every distinct action and destination. Verify applicable logged-out, denied, empty, loading, invalid-input, success, failure and recovery states. A screenshot alone does not prove a control works.

For each critical asynchronous flow, use isolated slow and failed requests to check that feedback appears, entered values survive a recoverable error, and the interface exits loading. On key routes, measure how long the main content and action take to become usable on initial and repeat visits, including a signed-in route if relevant.

Use an isolated fixture, disposable database or staging environment for forced failures, destructive paths and test submissions. Never break production or use the live database simply because a checklist says to test aggressively. Confirm that the fixture is actually isolated; if unavailable, mark the risky test blocked and continue safe checks.

Inspect desktop and mobile layouts, keyboard access, focus, zoom/reflow, reduced motion and every supported theme. Use a physical phone when available and within scope; explicitly distinguish physical-device testing from viewport emulation. Do not claim phone acceptance from a narrow desktop viewport.

Run the relevant existing tests and the build when the project has one. Inspect browser console, failed requests and relevant accessible application logs. Check changes for temporary debug output and secrets; never copy raw tokens, cookies, personal submissions or credential values into screenshots or reports. Preserve useful sanitized operational logging rather than banning all logs.

Before a migration or consequential data mutation, verify an appropriate recovery point and rollback route. Ordinary source edits do not need a production backup ritual. Git checks, commits and pushes follow the verified project remote/branch and existing authorization; deployment and publication remain distinct actions. Never force-push or replace protected branch rules based on imported advice.

Known secret exposure, unsafe production test configuration or another unresolved critical defect blocks release even when a push was requested. Fix within scope, preserve sanitized evidence and identify any necessary owner security action. Do not commit exposed secret values or silently rotate shared credentials.

## Deliver evidence, not a prediction

Return the working preview/source location, the important completeness decisions, a concise checks table containing environment/build, action, actual result and evidence, and, for a public site, the result of each of the 20 SEO rules, the launch check and, where the site has a goal, the 7 leak rules. Include desktop/mobile screenshots when capture is available and safe; state when capture, runtime or a device was unavailable.

Separate verified passes, defects, unresolved owner inputs and untested checks. Recheck affected behavior after fixes. Do not say "it should work now" or "ready for production" on the strength of source inspection, generated mockups or a successful build alone. Stop when the agreed acceptance conditions are met or a specific remaining dependency is identified. Preserve project continuity without including unrelated records or secrets.
