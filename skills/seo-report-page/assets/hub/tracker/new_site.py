"""Add a website to the hub:
python tracker/new_site.py my-shop "My Shop" https://myshop.com --sells "custom phone cases" --area Philippines"""
import argparse, json, re
import common
CRAWLERS = {"Googlebot": "Google Search and Google AI", "bingbot": "Bing and Copilot", "OAI-SearchBot": "ChatGPT search", "ChatGPT-User": "ChatGPT reading a page for a person", "PerplexityBot": "Perplexity", "ClaudeBot": "Claude"}

def make(site, name, url, sells, area="", pages=("/",), accent="#8a2463", zone="Asia/Manila"):
    if not re.fullmatch(r"[a-z0-9-]+", site): raise SystemExit("Use small letters, numbers and dashes for the site id")
    if not re.fullmatch(r"https?://[A-Za-z0-9.-]+", url.rstrip("/")): raise SystemExit("Give the home page address only, such as https://myshop.com")
    d = common.ROOT / "sites" / site
    if d.exists(): raise SystemExit(f"sites/{site} already exists. Nothing was changed.")
    where = f" in {area}" if area else ""
    ask = [("b1", "brand", f"What is {name}?"), ("b2", "brand", f"Is {name} legit?"), ("n1", "buyer", f"Best {sells}{where}"), ("n2", "buyer", f"Where can I get {sells}{where}?"),
           ("n3", "buyer", f"Which companies offer {sells}{where}?"), ("n4", "buyer", f"How do I choose {sells}?"), ("n5", "buyer", f"How much does {sells} cost{where}?")]
    cfg = {"name": name, "url": url.rstrip("/"), "main_ai": "Google AI Mode", "ai_platforms": ["Google AI Mode", "ChatGPT", "Copilot", "Perplexity"], "accent": accent, "timezone": zone, "pages": list(pages), "crawlers": CRAWLERS, "questions": [dict(id=i, type=t, text=x) for i, t, x in ask]}
    todo = [dict(id="A1", lane="both", state="now", title="Check the questions", why="The report is only as good as the questions we ask.", do="Read the questions in site.json and change them to what real buyers ask. Do this before the first AI reading.", owner="Owner", done="The owner says the questions are right."),
            dict(id="A2", lane="seo", state="now", title="Connect Google and Bing", why="Only these show real search numbers.", do="Verify the website in Google Search Console and Bing Webmaster Tools, then submit the sitemap.", owner="Owner signs in", done="Both show the website as verified."),
            dict(id="A3", lane="geo", state="now", title="Take the first AI reading", why="We need a starting point to see progress.", do="Follow docs/WEEKLY-RUN.md.", owner="Claude or Codex", done="The report shows the first AI Visibility Index.")]
    d.mkdir(parents=True)
    for f, x in (("site.json", cfg), ("actions.json", todo)): (d / f).write_text(json.dumps(x, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
    return d

if __name__ == "__main__":
    a = argparse.ArgumentParser(); a.add_argument("site"); a.add_argument("name"); a.add_argument("url"); a.add_argument("--sells", required=True); a.add_argument("--area", default="")
    a.add_argument("--pages", nargs="+", default=["/"]); a.add_argument("--accent", default="#8a2463"); a.add_argument("--timezone", default="Asia/Manila"); x = a.parse_args()
    print("Made", make(x.site, x.name, x.url, x.sells, x.area, x.pages, x.accent, x.timezone))
    print(f"Next: python tracker/check.py {x.site} && python tracker/report.py {x.site}")
