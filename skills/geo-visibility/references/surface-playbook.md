# Surface and experiment playbook

Reviewed 25 October 2026; bots, Google AI eligibility and agent guidance rechecked 11 December 2026. Provider features/controls change: recheck official docs before actions. Scope applies to general websites.

## Controls are capability-specific

| Surface | Check | Evidence limit |
| --- | --- | --- |
| Google Search generative features | Index/snippet eligibility, actual Search AI control and parent inheritance where present, Googlebot/CDN access | Ordinary indexing is not a citation; current HTML is not stored indexed HTML |
| ChatGPT search | OAI-SearchBot, current official IP guidance, actual retrieval/answer evidence | GPTBot training preference is separate; UA spoofing does not prove real access |
| ChatGPT user-triggered retrieval | ChatGPT-User behavior and authorization | Not an automatic search crawler or training-policy guarantee |
| Perplexity | Current PerplexityBot versus user-fetcher roles, official identity guidance | Search crawling, user retrieval and training policy are separate |
| Bing/Copilot | Exact property, sitemap/index state, actual Search and AI Performance coverage | Accepted submission and beta access do not establish a crawled page, citation or usable baseline |

Check exact origin/URL, robots response, relevant token/directive, WAF status and authenticated/private boundaries. Genuine request identity needs the provider's current method/log evidence. Never disable authentication, challenge all visitors differently, or expose owner reports to satisfy an AI checker.

## Research record and calculations

Keep one observation per prompt/run/surface with stable ID and status. Example fields: panel ID, query, market/language, context, attempted_at, product/model, search_activation, completion state, answer evidence, mention, recommendation, accuracy assessment and cited URLs. Unknown activation/model remains unknown.

Report denominator explicitly: for example, site-citing eligible completed answers / all eligible completed answers in the declared panel. Show attempted/failed/unrun and search-activated counts beside it; if eligibility excludes search-inactive answers, explain why and report those separately. Different provider panels/conditions must not be pooled silently. A repeat sample supports a bounded observation, not a platform-wide probability.

For native analytics, store source/property/date bounds/source timezone/filters/retrieval time/coverage and units. A selected three-month range with one empty day is not three months of zero traffic. Citation count, citation share, cited pages and referrals use different denominators. Do not label Web Search clicks as AI clicks merely because the query is conversational.

## Optional agent interoperability

Browser agents read screenshots, HTML and the accessibility tree, so follow [web.dev agent guidance](https://web.dev/articles/ai-agent-site-ux): real buttons and links, no invisible overlays. Start with semantic accessible controls, correct names/roles/states, visible confirmation, stable layout and usable mobile actions. When transaction automation is actually requested, keep authorization, existing-handler validation, idempotency and clear outcomes. Browser/agent access does not bypass consent or permissions.

llms.txt, Markdown views, WebMCP, commerce/agent protocols and Lighthouse Agentic Browsing are conditional interoperability experiments. Record consumer/version, user benefit, hypothesis, tested task, security boundary, cost and stop condition. Do not install/generate these automatically. A lab diagnostic may be useful without being a Google ranking signal or citation predictor. Do not promise that no provider uses a feature merely because Google ignores it.

Training policy is an owner decision; it is not a mandatory trade for search visibility. Keep current Google generative Search controls separate from Google-Extended and non-Google search/training distinctions.

## Primary sources

- [Google AI search eligibility](https://developers.google.com/search/docs/appearance/ai-features)
- [Google AI optimization guide](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide)
- [Google Search AI control](https://support.google.com/webmasters/answer/16908024)
- [Google AI reporting](https://support.google.com/webmasters/answer/16984139)
- [OpenAI bots](https://developers.openai.com/api/docs/bots)
- [Perplexity crawlers](https://docs.perplexity.ai/docs/resources/perplexity-crawlers)
- [Bing AI coverage and comparison](https://blogs.bing.com/search/2026/6/New-AI-Visibility-Insights-in-Bing-Webmaster-Tools-Intents-Topics-Citation-Share-Compare/)

The reviewed upstream repo's GEO and agentic modules supplied useful task separation. Fixed citation scores/block sizes, mandatory optional protocols, vendor-derived ranking certainty and automatic provider setup were not adopted. See the management capability map and the pinned upstream license notice for provenance.
