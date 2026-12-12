# Website completeness decisions

Use this when planning a new website or substantial revision. Assess every row relevant to the project; do not automatically add every feature. Record the choice, reason and acceptance evidence in the project rather than duplicating this reference.

| Area | Decision and acceptance condition |
| --- | --- |
| Identity and content | Confirm the real business/product, audience, purpose, page titles and primary action. Unknown facts remain unresolved. No invented testimonials, counts, pricing or certifications. |
| Page structure and navigation | Choose sections/pages from the actual journey. Check logo/home, active navigation, mobile menu, deep links and back navigation. Use semantic landmarks, meaningful headings and accessible controls. |
| First-time setup | For sites with onboarding, state what the user can do immediately, what needs an account, invite or installation, and what confirms setup is complete. Distinguish required tools from optional extras. |
| Footer | Public multi-page/business sites normally need a useful footer with verified identity/contact, relevant navigation and applicable policy links. A focused embedded tool or distraction-free flow may omit/minimize it with a reason. Test every destination; no dead social icons, empty anchors, invented addresses or placeholder policies. |
| Light, dark and system theme | Decide whether one theme or multiple themes serve the audience and brand. Do not add a dummy toggle. If multiple modes are supported, verify the default/system preference, deliberate user choice, reload persistence when promised, readable text/controls/images, browser-native inputs and transitions without a distracting flash. A single accessible approved theme is a valid outcome. |
| Forms and identity | Include only necessary fields and clear labels, validation in the browser and again on the server, low-friction spam protection, pending/success/error states and actual recipient/storage behavior. Test double submission and recovery where relevant. Login-only sites need logged-out/expired-session/denied paths. No real external messages or customer submissions without existing authorization. |
| Loading and recovery | Initial or in-flight waits receive local feedback when users could otherwise mistake them for a broken action. Check fast, slow, empty, failed and completed states. |
| Privacy and policies | Identify actual collection, purposes, destinations, processors and business details before drafting applicable notices/terms/refund language. No form does not prove no collection: check relevant hosting logs, storage and requests too. Keep unknown retention periods and legal/business choices explicit. Create policy pages/links only after applicability and facts are established; otherwise record the gap and keep the preview's launch status unresolved. Verify policy links against actual behavior. A footer link or checkbox alone does not establish consent or compliance. |
| Cookies, storage and embeds | Inventory actual cookies/storage/scripts and third-party requests. Determine applicability from the real processing, audience and current primary guidance. Add controls only when needed, and test actual pre-choice/accept/reject/change-or-withdraw behavior as applicable. No decorative banner, invented legal promise or assumed safe embed. |
| Accessibility and mobile | Check keyboard/focus, labels/errors, meaningful alternative text, contrast, zoom/reflow, target usability and reduced motion. Inspect actual desktop/mobile rendering for clipping, collisions and obscured controls. Record the standard/criteria actually checked; no blanket certification. |
| UI hierarchy | On desktop and mobile, make the current task and next action clear at a glance. Check realistic content lengths, control consistency, disclosures and form layout with the on-screen keyboard where available. |
| Conditional utilities | Assess sticky navigation, search, back-to-top, scroll progress, FAQ, print styles, password visibility, clipboard feedback, newsletter/contact controls, loading feedback and confirmation dialogs. Include only useful working controls with real destinations. Consequential actions need recovery/confirmation appropriate to their impact. |
| Visitor goal and leaks | When people should buy, book, sign up or message, apply [the 7 leak rules](leak-rules.md). Acceptance: a new visitor can say what is offered from the first screen, find the price or main terms, and finish the goal without a needless account or a surprise cost. No dark patterns. |
| Search and sharing | For a public site, apply [the 20 SEO rules](seo-rules.md). Set accurate titles/descriptions, indexability/canonical behavior and preview assets for the agreed public launch. Keep private previews out of indexing where intended. Analytics/campaign parameters need a real approved measurement goal and must exclude personal data. |
| Recovery and release | A helpful 404 page that keeps a real 404 status, useful error recovery, no secret keys in browser code, a favicon, the [launch check](launch-check.md), controlled failure tests, appropriate backup/rollback for data changes, relevant tests/build, console/network/log review and safe screenshots. Preserve authorized Git workflow; separate commit/push, deploy and post-deploy acceptance. |

## Journey and account access

For distinct actions in a multi-step flow, capture only the cases that change the outcome.

| Starting state | Action | Expected destination and result | Evidence |
| --- | --- | --- | --- |
| Signed out or already signed in | Forgot password | The dedicated reset form opens in either state. Verified reset follows the site's intended session policy. | Actual click, destination and resulting session behavior tested with a dummy account. |
| Signed in with limited access | Open an available preview or request a restricted download | The entitled preview renders. The exact file request is denied according to the access policy. | Browser and direct request using the same test role. |

Replace the examples with the site's own states and policy. Sign-in eligibility and content entitlements are separate decisions. Verify the expected route, page state and access on direct URLs, reload and after an expired session when applicable. Avoid relying on hidden controls to enforce access. A public information site without accounts uses the same journey check only for relevant paths such as contact, booking or checkout.

## Loading and UI checks

- Match the indicator to the wait. Use a skeleton or reserved space for a predictable initial layout, a short in-place status for a submission, and a determinate progress indicator only if measurable progress exists. A slow refresh can keep the current content usable and show a small updating status.
- Keep status available to assistive tech. Use a concise status region and mark the affected section busy where appropriate. Hide decorative motion from assistive tech, support reduced motion, and keep focus and layout stable when the result arrives. Avoid forced delays and full-screen blockers for local work.
- Avoid duplicate actions while the same request is in flight. Use server-side duplicate protection when a repeat can trigger multiple saves, messages or charges. After a timeout, check whether a consequential action completed before offering a retry. Clear the pending state on success or failure, preserve safe input, and show the next action.
- Simplify the primary path with recognizable buttons, short action labels, consistent spacing, usable touch targets and sensible tab order. Use project icons or SVGs with accessible names where needed. Put optional detail behind clear disclosures. Keep important constraints and errors visible.
- Test using actual keyboard and touch-sized layouts, with a slow response and a simulated failure. Check time to usable content, feedback placement, disabled/re-enabled controls, duplicate clicks, stable layout and the right empty/error/success state after the wait.

## Source checks

These are references to consult when a concrete requirement applies, not permission to add features or a declaration of legal compliance.

- [MDN prefers-color-scheme](https://developer.mozilla.org/en-US/docs/Web/CSS/@media/prefers-color-scheme): system theme preference. Check related storage/browser behavior against the actual supported platforms.
- [W3C WCAG quick reference](https://www.w3.org/WAI/WCAG22/quickref/): choose the agreed criteria and report tested scope.
- [Philippine National Privacy Commission: right to be informed](https://privacy.gov.ph/the-right-to-be-informed/): starting point for applicable Philippine processing notices; verify current guidance and the actual processing basis. Access may be unavailable; do not substitute a remembered rule for a material legal decision.
