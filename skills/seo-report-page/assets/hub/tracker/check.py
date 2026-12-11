"""Daily site check: can search engines and AI read our pages? python tracker/check.py my-site"""
import hashlib, json, re, sys, time, urllib.error, urllib.request, urllib.robotparser
from html.parser import HTMLParser
from common import append, load_site, now
BROWSER = "Mozilla/5.0 (compatible; seo-geo-site-check)"

def get(url, agent=BROWSER, tries=2):
    """Return (status, body text, milliseconds, X-Robots-Tag header). Status 0 means no answer."""
    for n in range(tries):
        start = time.monotonic()
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": agent}), timeout=20) as r:
                body = r.read(3_000_000).decode("utf-8", "replace")
                return r.status if r.geturl().rstrip("/") == url.rstrip("/") else 300, body, round((time.monotonic() - start) * 1000), " ".join(r.headers.get_all("X-Robots-Tag") or [])
        except urllib.error.HTTPError as e: return e.code, "", round((time.monotonic() - start) * 1000), ""
        except Exception:
            if n + 1 < tries: time.sleep(3)
    return 0, "", None, ""

class Page(HTMLParser):
    def __init__(self):
        super().__init__(); self.title = ""; self.desc = ""; self.canonical = ""; self.robots = ""; self.h1 = 0; self.words = 0; self.ld = []; self._in = []
    def handle_starttag(self, tag, attrs):
        a = {k: v or "" for k, v in attrs}
        if tag == "meta":
            if a.get("name", "").lower() == "description": self.desc = a.get("content", "")
            if a.get("name", "").lower() in ("robots", "googlebot"): self.robots += " " + a.get("content", "").lower()
        elif tag == "link" and "canonical" in a.get("rel", "").lower(): self.canonical = a.get("href", "")
        elif tag == "h1": self.h1 += 1
        if tag in ("script", "style", "title", "noscript"):
            self._in.append((tag, a.get("type", "")))
            if a.get("type") == "application/ld+json": self.ld.append("")
    def handle_endtag(self, tag):
        if self._in and self._in[-1][0] == tag: self._in.pop()
    def handle_data(self, text):
        if self._in:
            tag, kind = self._in[-1]
            if tag == "title": self.title += text
            elif kind == "application/ld+json": self.ld[-1] += text
        else: self.words += len(text.split())

def check_page(base, path, fetched, blocked=()):
    status, body, ms, header = fetched; p = Page(); p.feed(body); rules = (p.robots + " " + header).lower()
    try: ld_ok = bool(p.ld) and all(json.loads(x) is not None for x in p.ld)
    except ValueError: ld_ok = False
    checks = {
        "opens": status == 200,
        "title": bool(p.title.strip()),
        "description": bool(p.desc.strip()),
        "own address": p.canonical.rstrip("/") == (base + path).rstrip("/"),
        "allowed in search": status == 200 and "noindex" not in rules and "none" not in re.split(r"[\s,:]+", rules),
        "robots rules let them in": status == 200 and not blocked,
        "main heading": p.h1 >= 1,
        "text without JavaScript": p.words >= 80,
        "business facts for machines": ld_ok,
    }
    return {"path": path, "status": status, "ms": ms, "words": p.words, "title": p.title.strip(), "checks": checks}

def text_hash(body): return hashlib.sha256(re.sub(r'nonce="[^"]*"', "", body).encode()).hexdigest()

def run(site, fetch=get):
    cfg = load_site(site); base = cfg["url"].rstrip("/"); pages = []; home = ""
    st_robots, robots = fetch(base + "/robots.txt")[:2]; rules = urllib.robotparser.RobotFileParser(); rules.parse(robots.splitlines())
    for path in cfg["pages"]:
        got = fetch(base + path)
        if path == "/": home = got[1]
        pages.append(check_page(base, path, got, [a for a in cfg["crawlers"] if not rules.can_fetch(a, base + path)]))
    sitemap = fetch(base + "/sitemap.xml")[1]; st_llms = fetch(base + "/llms.txt")[0]
    listed = {u.strip().rstrip("/") for u in re.findall(r"<loc>([^<]+)</loc>", sitemap)}
    crawlers = {}
    for agent in cfg["crawlers"]:
        status, body = fetch(base + "/", agent)[:2]
        crawlers[agent] = {"status": status, "same_as_people": bool(body) and text_hash(body) == text_hash(home)}
    missing = [p for p in cfg["pages"] if (base + p).rstrip("/") not in listed]
    tests = [ok for p in pages for ok in p["checks"].values()] + [st_robots == 200, not missing] + [c["status"] == 200 and c["same_as_people"] for c in crawlers.values()]
    return {"at": now(), "pages": pages, "crawlers": crawlers, "robots": st_robots == 200, "sitemap_missing": missing, "llms_txt": st_llms == 200, "passed": sum(tests), "total": len(tests)}

def urgent(row):
    """Things worth an alert: a page is down, hidden from search, or robots see something else."""
    return [p["path"] for p in row["pages"] if not (p["checks"]["opens"] and p["checks"]["allowed in search"] and p["checks"]["robots rules let them in"])] + [k for k, c in row["crawlers"].items() if c["status"] != 200 or not c["same_as_people"]]

if __name__ == "__main__":
    site = sys.argv[1]; row = run(site); append(site, "checks", row)
    print(f"{site}: {row['passed']} of {row['total']} checks passed")
    for p in row["pages"]:
        bad = [k for k, v in p["checks"].items() if not v]
        if bad: print(" ", p["path"], "needs:", ", ".join(bad))
    for k, c in row["crawlers"].items():
        if c["status"] != 200 or not c["same_as_people"]: print(" ", k, c)
    if urgent(row): print("URGENT:", ", ".join(urgent(row))); sys.exit(2)
