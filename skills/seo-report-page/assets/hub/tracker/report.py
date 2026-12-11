"""Build the report page from saved data: python tracker/report.py my-site"""
import base64, html, re, sys
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
import json
from panels import panel
import common
from common import load_site, read, site_dir
H = html.escape
PHT = timezone(timedelta(hours=8))

def latest_by_key(rows):
    out = {}
    for r in rows: out[r["key"]] = r
    return list(out.values())
def day(s): return datetime.fromisoformat(s).astimezone(PHT).date() if "T" in s else date.fromisoformat(s)
def nice(s): d = day(s); return f"{d.day} {d:%b %Y}"
def newest(rows, field):
    rows = [r for r in rows if r.get(field) is not None]
    return max(rows, key=lambda r: (r["date"], r.get("end") or "", r["saved"])) if rows else None

def state(value, total=None):
    if value is None: return "unknown"
    if not value: return "none"
    return "done" if total is None or value >= total else "part"
WORD = {"done": "Working", "part": "Started", "none": "Not yet", "unknown": "Not measured yet"}

def facts(site):
    cfg = load_site(site); checks = read(site, "checks"); c = checks[-1] if checks else None
    search = latest_by_key(read(site, "search")); ai = latest_by_key(read(site, "ai")); out = latest_by_key(read(site, "outcome"))
    g = [r for r in search if r["engine"] == "google"]; types = {q["id"]: q["type"] for q in cfg["questions"]}
    all_ai = ai; have = {r["surface"] for r in ai}; main = cfg["main_ai"] if cfg["main_ai"] in have or not have else max(ai, key=lambda r: r["date"])["surface"]; ai = [r for r in ai if r["surface"] == main]
    runs = sorted({(r["surface"], r["date"]) for r in ai}, key=lambda x: x[1])
    last_ai = [r for r in ai if (r["surface"], r["date"]) == runs[-1]] if runs else []
    def rate(rows, field, kind=None):
        rows = [r for r in rows if r["status"] == "completed" and (kind is None or types.get(r["question"]) == kind)]
        return (sum(r[field] for r in rows), len(rows)) if rows else (None, 0)
    return dict(cfg=cfg, checks=checks, c=c, g=g, search=search, ai=ai, runs=runs, last_ai=last_ai, main=main, all_ai=all_ai, rate=rate, types=types,
                seen=newest(g, "pages_seen"), shown=newest(g, "impressions"), clicked=newest(g, "clicks"), out=max(out, key=lambda r: r["end"]) if out else None)

def lanes(f):
    n = len(f["cfg"]["pages"]); c = f["c"]
    opened = sum(p["checks"]["opens"] for p in c["pages"]) if c else None
    bots = sum(x["status"] == 200 and x["same_as_people"] for x in c["crawlers"].values()) if c else None
    nb = len(f["cfg"]["crawlers"]); R = f["rate"]
    known, kn = R(f["last_ai"], "known", "brand"); rec, rn = R(f["last_ai"], "recommended", "buyer"); link, ln = R(f["last_ai"], "linked")
    val = lambda r, k: r[k] if r else None
    def win(r): return "" if not r else (f"{nice(r['start'])}" if r["start"] == r["end"] else f"{nice(r['start'])} to {nice(r['end'])}")
    of = lambda a, b, w: "No reading" if a is None else f"{a} of {b} {w}"
    num = lambda v, w: "No reading" if v is None else f"{v:,} {w}"
    seen, shown, clicked = f["seen"], f["shown"], f["clicked"]; inq = val(f["out"], "inquiries")
    seo = [("Google can open our pages", "A robot visits each page and reads the words.", of(opened, n, "pages open"), state(opened, n)),
           ("Google saves them", "Only saved pages can appear in results.", "No reading" if not seen else f"{'At least ' if seen.get('pages_seen_at_least') else ''}{seen['pages_seen']} of {n} seen, {nice(seen['date'])}", state(val(seen, "pages_seen"), n)),
           ("Google shows us", "Someone searches and our page is on the list.", num(val(shown, "impressions"), "times shown") + (f", {win(shown)}" if shown else ""), state(val(shown, "impressions"))),
           ("A person clicks", "The title and short text earn the visit.", num(val(clicked, "clicks"), "clicks") + (f", {win(clicked)}" if clicked else ""), state(val(clicked, "clicks")))]
    geo = [("AI can open our pages", "ChatGPT, Google AI and others are let in.", of(bots, nb, "robots let in"), state(bots, nb)),
           ("AI knows who we are", "Asked by name, it describes the right company.", of(known, kn, "correct"), state(known, kn)),
           ("AI suggests us", "A buyer asks for a provider and we are named.", of(rec, rn, "buyer questions"), state(rec, rn)),
           ("AI links to us", "The answer points to our site.", of(link, ln, "answers"), state(link, ln))]
    return seo, geo, inq

def chart(points, label, unit):
    """points: list of (iso day, number). A line needs two readings."""
    if not points: return f'<div class="chart"><h3>{H(label)}</h3><p class="big">No reading</p><p class="soft">Not measured yet. It starts after the first full run.</p></div>'
    last = points[-1][1]; head = f'<h3>{H(label)}</h3><p class="big">{last:g}{H(unit)}</p>'
    if len(points) < 2: return f'<div class="chart">{head}<p class="soft">First reading, {nice(points[0][0])}. The line starts at the next one.</p></div>'
    pts = points[-60:]; top = max(v for _, v in pts) or 1; x0, span = day(pts[0][0]), max((day(pts[-1][0]) - day(pts[0][0])).days, 1)
    xy = [(6 + 288 * ((day(d) - x0).days / span), 84 - 74 * v / top) for d, v in pts]
    diff = last - points[-2][1]; word = "same as" if not diff else f"{'up' if diff > 0 else 'down'} {abs(diff):g}{unit} from"
    return (f'<div class="chart">{head}<svg viewBox="0 0 300 90" role="img" aria-label="{H(label)}: {len(pts)} readings, latest {last:g}{H(unit)}"><path d="M6 84H294" class="base"/>'
            f'<polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in xy)}"/><circle cx="{xy[-1][0]:.1f}" cy="{xy[-1][1]:.1f}" r="4"/></svg>'
            f'<p class="soft">{nice(pts[0][0])} to {nice(pts[-1][0])}. Now {word} the last reading.</p></div>')

def stats(f):
    """The number strip at the top. Every tile carries its own date, because not all numbers move at the same speed."""
    n = len(f["cfg"]["pages"]); c = f["c"]; R = f["rate"]; day_ai = nice(f["runs"][-1][1]) if f["runs"] else ""
    tiles = []
    def add(label, big, small, st): tiles.append(f'<div class="{st}"><dt>{H(label)}</dt><dd><strong>{H(str(big))}</strong><small>{H(small)}</small></dd></div>')
    def google(key, label):
        r = f[{"impressions": "shown", "clicks": "clicked"}[key]]
        add(label, "N/A" if not r else f"{r[key]:,}", "Not measured yet" if not r else nice(r["start"]) if r["start"] == r["end"] else f"{nice(r['start'])} to {nice(r['end'])}", state(r[key] if r else None))
    s = f["seen"]
    add("Pages seen on Google", "N/A" if not s else f"{s['pages_seen']}{'+' if s.get('pages_seen_at_least') else ''} / {n}", nice(s["date"]) if s else "Not measured yet", state(s["pages_seen"] if s else None, n))
    google("impressions", "Times shown on Google"); google("clicks", "Clicks from Google")
    for label, field, kind in ((f"{f['main']} knows us", "known", "brand"), (f"{f['main']} suggests us", "recommended", "buyer")):
        a, k = R(f["last_ai"], field, kind); add(label, "N/A" if a is None else f"{a} / {k}", day_ai if a is not None else "Not measured yet", state(a, k))
    add("Site checks passed", f"{c['passed']} / {c['total']}" if c else "N/A", nice(c["at"]) if c else "Not measured yet", state(c["passed"], c["total"]) if c else "unknown")
    return f'<dl class="stats">{"".join(tiles)}</dl>'

MIME = {".woff2": "font/woff2", ".webp": "image/webp", ".png": "image/png", ".svg": "image/svg+xml"}
def embed(p): return f"data:{MIME[p.suffix]};base64,{base64.b64encode(p.read_bytes()).decode()}"

def theme(site):
    """sites/<site>/theme/ makes the report look like the client's own website: theme.css, fonts, logo-dark and logo-light. All optional."""
    d = site_dir(site) / "theme"; css = (d / "theme.css").read_text(encoding="utf-8") if (d / "theme.css").is_file() else ""
    if "</" in css: raise SystemExit("theme.css may not contain </")
    css = re.sub(r"url\(([A-Za-z0-9._-]+)\)", lambda m: f"url({embed(d / m[1])})", css)
    logos = {k: next((p for p in (d / f"logo-{k}{x}" for x in (".webp", ".png", ".svg")) if p.is_file()), None) for k in ("dark", "light")}
    return css, {k: embed(p) for k, p in logos.items() if p}

def headline(f, seo, geo):
    s = {"done": "can find", "part": "is starting to find", "none": "cannot find", "unknown": "has no reading for"}[seo[1][3]]
    g = "AI names us for some buyer questions." if geo[2][3] in ("done", "part") else "AI does not suggest us yet." if geo[2][3] == "none" else "We have not asked AI yet."
    return f"Google {s} us. <span>{g}</span>"

def render(site):
    f = facts(site); cfg = f["cfg"]; seo, geo, inq = lanes(f); c = f["c"]
    actions = json.loads((site_dir(site) / "actions.json").read_text(encoding="utf-8"))
    final = f"{inq} inquiries" if inq is not None else "Not measured yet"
    step = lambda s, i: f'<li class="{s[3]}"><span class="dot" aria-hidden="true">{i}</span><div><h4>{H(s[0])}</h4><p>{H(s[1])}</p></div><p class="now"><b>{WORD[s[3]]}</b><span>{H(s[2])}</span></p></li>'
    road = lambda title, sub, steps, cls: f'<div class="road {cls}"><h3>{title}</h3><p class="soft">{sub}</p><ol>{"".join(step(s, i) for i, s in enumerate(steps, 1))}</ol></div>'
    week = lambda k: [(r["end"], r[k]) for r in sorted((r for r in f["g"] if r.get(k) is not None and (day(r["end"]) - day(r["start"])).days == 6), key=lambda r: r["end"])]
    charts = chart(week("impressions"), "Times shown on Google in 7 days", "") + chart(week("clicks"), "Clicks from Google in 7 days", "") + chart(sorted({day(x["at"]).isoformat(): round(100 * x["passed"] / x["total"]) for x in f["checks"]}.items()), "Site checks passed", "%")
    tag = {"now": "Do now", "wait": "Wait", "later": "Later", "done": "Done"}; road_name = {"seo": "Search", "geo": "AI", "both": "Both"}
    acts = "".join(f'<li class="{a["state"]}"><p class="tag">{tag[a["state"]]}, {road_name[a["lane"]]}</p><div><h3>{H(a["title"])}</h3><p>{H(a["why"])}</p></div><div><p><b>What to do:</b> {H(a["do"])}</p><p class="soft">{H(a["owner"])}. Finished when: {H(a["done"])}</p></div></li>' for a in sorted(actions, key=lambda a: ["now", "wait", "later", "done"].index(a["state"])))
    pages = "" if not c else "".join(f'<tr><td>{H(p["path"] if p["path"] != "/" else "Home")}</td><td><b>{"All good" if all(p["checks"].values()) else "Needs " + H(", ".join(k for k, v in p["checks"].items() if not v))}</b></td><td class="num">{p["words"]:,}</td><td class="num">{p["ms"] if p["ms"] is not None else "No answer"}{" ms" if p["ms"] is not None else ""}</td></tr>' for p in c["pages"])
    srcs = "".join(f'<li>{H(r["source"])}, {nice(r["date"])}: {H(r.get("note", ""))}</li>' for r in sorted(f["search"], key=lambda r: (r["date"], r["source"])))
    stamp = nice(c["at"]) if c else "no site check yet"
    here = Path(__file__).parent; css = (here / "report.css").read_text(encoding="utf-8"); js = (here / "report.js").read_text(encoding="utf-8")
    runs = {}
    for r in f["all_ai"]: runs.setdefault(r["surface"], set()).add(r["date"])
    runs = {p: sorted(d, reverse=True)[:12] for p, d in runs.items()}
    platforms = list(dict.fromkeys(cfg.get("ai_platforms", []) + [cfg["main_ai"]] + list(runs))); main = f["main"]
    panels = "".join(panel(cfg, f["all_ai"], p, d, not (p == main and d == runs[p][0]), chart) for p in runs for d in runs[p])
    panels += f'<article class="card" id="no-run"{" hidden" if runs else ""}><h3>Not measured yet</h3><p>Nobody has asked this AI our questions yet. No reading does not mean zero.</p></article>'
    opts = "".join(f'<option value="{H(p)}"{" selected" if p == main else ""}>{H(p)}{"" if p in runs else " (not measured yet)"}</option>' for p in platforms)
    days = "".join(f'<option value="{H(d)}" data-surface="{H(p)}">{nice(d)}{" (latest)" if d == runs[p][0] else ""}</option>' for p in runs for d in runs[p])
    today = datetime.now(PHT).date(); monday = today + timedelta(days=(7 - today.weekday()) % 7 or 7)
    icon = lambda d: f'<svg viewBox="0 0 20 20" aria-hidden="true"><path d="{d}"/></svg>'; star = "M10 2l2 6 6 2-6 2-2 6-2-6-6-2 6-2z"
    menu = "".join(f'<a href="#{k}">{icon(d)}{t}</a>' for k, t, d in (
        ("top", "Overview", "M3 3h6v6H3zM11 3h6v4h-6zM11 9h6v8h-6zM3 11h6v6H3z"), ("ai", "AI visibility (GEO)", star), ("search", "Google search (SEO)", "M9 3a6 6 0 100 12A6 6 0 009 3zM13.5 13.5L18 18"),
        ("how", "How people find us", "M4 4h5v5H4zM11 11h5v5h-5zM9 6.5h4.5V11"), ("next", "What to do next", "M4 10l4 4 8-9"), ("site", "Site health", "M2 10h4l2-5 4 10 2-5h4"), ("proof", "Where numbers come from", "M5 2h7l4 4v12H5zM8 10h5M8 13h5")))
    accent = cfg.get("accent", ""); accent = accent if re.fullmatch("#[0-9a-fA-F]{6}", accent) else "#8a2463"; zone = cfg.get("timezone", "Asia/Manila"); zone = zone if re.fullmatch(r"[A-Za-z]+(/[A-Za-z_+-]+[0-9]*)*", zone) else "UTC"
    look, logos = theme(site); css = css.split("\n", 2)[0] + "\n" + css.split("\n", 2)[2] if look else css
    alt = H(cfg["name"]); mark = "".join(f'<img class="logo {"on-" + k if len(logos) == 2 else ""}" src="{u}" alt="{alt}">' for k, u in logos.items()) or f'<div class="mark">{icon(star)}<b>Search and AI insights</b></div>'
    mode = cfg.get("theme_mode"); mode = f' data-theme="{mode}"' if mode in ("dark", "light") else ""
    table = f'<table class="stack"><thead><tr><th>Page</th><th>Result</th><th class="num">Words robots read</th><th class="num">Answer time</th></tr></thead><tbody>{pages}</tbody></table>' if c else ""
    return f'''<!DOCTYPE html>
<html lang="en"{mode}><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex,nofollow"><title>{H(cfg["name"])} search and AI report</title>
<meta name="claude:search" content="Search and AI visibility dashboard for {H(cfg["name"])}. AI Visibility Index with mentions, competitor ranking, citations and sentiment, Google search numbers, how people find the website through SEO and GEO, and next steps.">
<style>{css}:root{{--brand:{accent}}}{look}</style></head><body>
<div class="app"><aside class="side">{mark}<p class="who"><b>{H(cfg["name"])}</b><span>{H(cfg["url"].split("//")[-1])}</span></p><nav aria-label="Report sections">{menu}</nav></aside>
<main id="top"><header class="card head"><div class="livebar"><p class="live"><b id="live"><i aria-hidden="true"></i><span>SAVED</span></b> <time id="clock"></time></p><p class="soft" id="fresh" data-zone="{H(zone)}" data-at="{H(c["at"]) if c else ""}">Site checked {stamp}.</p><button id="mode" type="button" aria-label="Switch between light and dark">{icon("M10 3a7 7 0 100 14V3z M10 3a7 7 0 110 14")}</button></div>
<p class="eyebrow">Search and AI report</p><h1>{headline(f, seo, geo)}</h1>
<div class="picks"><p><span>Website</span><b>{H(cfg["name"])}</b></p><label><span>AI platform</span><select id="surface">{opts}</select></label><label><span>AI reading date</span><select id="day">{days}</select></label></div>
<p class="plan"><i aria-hidden="true"></i><span>The site is checked every day. Google, Bing and AI are checked every Monday. Next: {monday.day} {monday:%b %Y}.</span></p></header>
<section aria-labelledby="t-now"><h2 id="t-now">At a glance, latest numbers</h2>{stats(f)}</section>
<section id="ai" aria-labelledby="t-ai"><h2 id="t-ai">Your AI visibility (GEO)</h2>{panels}</section>
<section id="search" aria-labelledby="t-se"><h2 id="t-se">Google search (SEO)</h2><article class="card charts">{charts}</article></section>
<section id="how" aria-labelledby="t-how"><h2 id="t-how">How people find us</h2><div class="roads">{road("Search road (SEO)", "Someone types into Google or Bing.", seo, "a")}{road("AI road (GEO)", "Someone asks ChatGPT, Google AI or Copilot.", geo, "b")}</div><p class="end"><b>Both roads end here: the person sends an inquiry.</b> <span>{final}</span></p>
<article class="card two"><div><h3>SEO: being on the list</h3><p>SEO means search engine optimization. Google keeps a huge library of web pages. When someone searches, it picks the pages that answer best and lists them.</p><p>Our chances grow when a page answers the question well, works well on a phone, and trusted sites mention us. A new site often needs weeks or months.</p></div>
<div><h3>GEO: being in the answer</h3><p>GEO means generative engine optimization. People now ask AI instead of reading a list. The AI often searches the web, reads a few sources, then writes one answer naming a few companies.</p><p>Our chances grow when the facts about us are clear and other places confirm them: directories, reviews and news.</p></div>
<div><h3>Why they need each other</h3><p>AI tools lean on search. If Google or Bing cannot find a page, AI is less likely to use it. So good SEO comes first, and clear facts about the company help both.</p></div>
<div><h3>What we will not do</h3><p>We will not make a hidden page only for AI, or mass-produce articles just to rank. Google can treat those as <a href="https://developers.google.com/search/docs/essentials/spam-policies" target="_blank" rel="noopener">cloaking or spam</a>. Nobody can promise a top rank or an AI mention.</p></div></article></section>
<section id="next" aria-labelledby="t-nx"><h2 id="t-nx">What to do next</h2><article class="card">{f'<ul class="acts">{acts}</ul>' if acts else "<p>No tasks yet.</p>"}</article></section>
<section id="site" aria-labelledby="t-si"><h2 id="t-si">Site health</h2><article class="card"><p>{site_line(c)}</p>{table}</article></section>
<section id="proof" aria-labelledby="t-pr"><h2 id="t-pr">Where the numbers come from</h2><article class="card"><details class="more"><summary>Show sources and limits</summary><ul>{srcs}<li>Site checks: our own daily check, {stamp}. Answer time is from the checking computer, not from visitors.</li><li>AI answers: asked one time each. One answer can change from day to day, so watch the trend.</li><li>The AI Visibility Index is our own average of mentions, ranking, citations and sentiment. No search or AI company publishes it.</li><li>"Not measured yet" and "N/A" mean no data. They do not mean zero.</li></ul></details></article></section>
</main></div><script>{js}</script></body></html>
'''

def site_line(c):
    if not c: return "The site has not been checked yet."
    odd = [k for k, x in c["crawlers"].items() if x["status"] != 200 or not x["same_as_people"]]
    robots = f'These robots got an error or a different page: {H(", ".join(odd))}.' if odd else "Search and AI robots get the same page that people see."
    return f'{c["passed"]} of {c["total"]} checks passed. {robots} We send each robot&#x27;s name from our own computer, so this shows that our rules let them in, not that they came.'

if __name__ == "__main__":
    site = sys.argv[1]; out = common.ROOT / "reports" / site; out.mkdir(parents=True, exist_ok=True)
    (out / "index.html").write_text(render(site), encoding="utf-8", newline="\n"); print(out / "index.html")
