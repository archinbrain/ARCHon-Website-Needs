# ARCHon Website Needs

Skills for Claude Code and Codex that help you build a complete website, and help people find it in Google and in AI answers.

## What is inside

| Skill | What it does |
|---|---|
| [website-starter](skills/website-starter/README.md) | Plans, builds and tests a complete website |
| [website-leak-check](skills/website-leak-check/SKILL.md) | Finds where visitors leave before they buy, book or message |
| [seo-management](skills/seo-management/SKILL.md) | Leads a full SEO and AI search review |
| [seo-technical-audit](skills/seo-technical-audit/SKILL.md) | Finds problems that stop search engines from reading a site |
| [seo-content-strategy](skills/seo-content-strategy/SKILL.md) | Finds what buyers ask and plans pages that answer it |
| [geo-visibility](skills/geo-visibility/SKILL.md) | Checks if ChatGPT, Gemini and others know and suggest you |
| [seo-report-page](skills/seo-report-page/SKILL.md) | Makes a report page with daily checks |

Good places to start:

- [SEO and GEO in simple words](skills/website-starter/references/explain-seo-and-geo.md)
- [The 20 SEO rules](skills/seo-technical-audit/references/seo-rules.md)
- [Launch check before going live](skills/website-starter/references/launch-check.md)
- [Put a private report at /seogeoreport on your website](skills/seo-report-page/references/report-on-the-website.md)

## Install

Copy the folders inside `skills/` into your skills folder, then start a new chat. Use all seven together, or only the starter. If you already have a folder with the same name, keep a copy of it first.

| App | Mac or Linux | Windows |
|---|---|---|
| Claude Code | `~/.claude/skills/` | `%USERPROFILE%\.claude\skills\` |
| Codex | `~/.agents/skills/` | `%USERPROFILE%\.agents\skills\` |

The report page needs Python 3.13. The other skills are instructions only, plus one small optional script.

## Use

- "Use website-starter to build a website for my business."
- "Use website-leak-check to find why visitors do not buy."
- "Use seo-management to check how people find my website."
- "Use seo-report-page to make a report for my website."

## Good to know

- Your AI should ask you before it publishes, pays, or sends anything.
- These skills do not promise a place in Google or in AI answers.
- Keep your own reports and readings in a private repo. Never save passwords or keys in it.

## Credits

Some SEO ideas were adapted from [claude-seo](https://github.com/AgriciDaniel/claude-seo) by agricidaniel (MIT). Its notice is in the skills that use it.
