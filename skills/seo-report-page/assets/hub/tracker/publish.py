"""Send each finished report to the website page that shows it. Runs in GitHub Actions only.
site.json needs "publish_url" (where to send) and "publish_audience" (the page's address). GitHub signs a short-lived token
that says which repository sent it, so no password is stored. Sites without publish_url are skipped."""
import json, os, urllib.parse, urllib.request
import common

def call(url, data=None, **headers):
    with urllib.request.urlopen(urllib.request.Request(url, data=data, headers=headers), timeout=30) as r: return r.read()

def send(site):
    cfg = common.load_site(site); to = cfg.get("publish_url", ""); page = common.ROOT / "reports" / site / "index.html"
    if not to: return False
    if not to.startswith("https://"): raise SystemExit("publish_url must start with https://")
    ask = os.environ["ACTIONS_ID_TOKEN_REQUEST_URL"] + "&audience=" + urllib.parse.quote(cfg["publish_audience"], safe="")
    token = json.loads(call(ask, Authorization="Bearer " + os.environ["ACTIONS_ID_TOKEN_REQUEST_TOKEN"]))["value"]
    call(to, page.read_bytes(), Authorization="Bearer " + token, **{"Content-Type": "text/html", "User-Agent": "seo-geo-report"})
    return True

if __name__ == "__main__":
    for d in sorted((common.ROOT / "sites").iterdir()):
        if (d / "site.json").is_file(): print(d.name, "sent" if send(d.name) else "has no publish_url, skipped")
