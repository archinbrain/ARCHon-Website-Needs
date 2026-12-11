# The report on the client's own website: `/seogeoreport`

The same dashboard, opened at `https://<site>/seogeoreport` after a team sign-in, and refreshed by itself every day. Ask the owner before building it on a site: it needs a website release.

## How it works

1. Each morning GitHub checks the site and builds `reports/<site>/index.html`.
2. `.github/workflows/publish.yml` runs `tracker/publish.py`, which sends that file to the website.
3. GitHub signs a pass that lasts minutes. The website checks the pass, so no password or key is saved on either side.
4. A signed-in admin opens `/seogeoreport`. An open page looks for a newer report every five minutes.

Google, Bing and AI numbers change on the weekly reading. The clock runs live; the numbers do not.

## Add it to a website

In the hub, add to `sites/<site>/site.json`:

```json
"publish_url": "https://<site>/api/seo-report",
"publish_audience": "https://<site>/seogeoreport"
```

On the website, build:

| Part | Must do |
|---|---|
| `/seogeoreport` page | Use the site's own admin sign-in. Send `noindex`. Never put it in the sitemap or menu. Show the report in an iframe with `sandbox="allow-scripts allow-popups allow-popups-to-escape-sandbox"`, never `allow-same-origin`, so it cannot touch the sign-in |
| `GET /api/seo-report` | Admin only, checked on the server. Return the report inside JSON, as `{"html": "..."}`, never as a web page: opened directly, its script would run beside the sign-in. Send `Cache-Control: no-store`. Signed out gives 401 |
| `POST /api/seo-report` | Check GitHub's pass **before** reading the body. Limit the size (2 MB) and the number of tries. Save to a new private file, then rename it, so nobody sees half a report |
| First copy | Put one report in the release, so the page is never empty after a restart |

Accept a pass only when all of these match: RS256 signature from GitHub's published keys; issuer `https://token.actions.githubusercontent.com`; audience equal to `publish_audience`; not expired, not from the future, and under 15 minutes old; the numeric `repository_id`; `ref` equal to `refs/heads/main`; the exact `workflow_ref`. Any error means no.

**Renaming the repo changes `workflow_ref`.** Teach every receiving website the new name and release it first, then rename.

## Test before calling it done

Signed out sees only the sign-in, and the API gives 401. A wrong, old or other repository's pass is refused. The file has no public address. Phone and desktop, light and dark, sign-out, and a clear message when loading fails. After release, run the publish workflow once and confirm the new report appears.
