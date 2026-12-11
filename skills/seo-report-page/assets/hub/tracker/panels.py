"""The AI visibility panels of the report: index, radar, mentions, competitors and citations."""
import html
from collections import defaultdict
H = html.escape
TICK, CROSS, DASH = "M6.5 10.2l2.4 2.4 4.6-5", "M7 7l6 6M13 7l-6 6", "M6.5 10h7"

def info(text): return f'<details class="info"><summary aria-label="What this means">i</summary><p>{H(text)}</p></details>'

def group(pairs):
    """Join names that differ only by capital letters. Returns [(name, [items])], biggest first."""
    items, shown = defaultdict(list), {}
    for name, item in pairs:
        k = name.casefold(); shown.setdefault(k, name)
        if item not in items[k]: items[k].append(item)
    return sorted(((shown[k], v) for k, v in items.items()), key=lambda x: (-len(x[1]), x[0].casefold()))

def measure(types, rows):
    """The AI Visibility Index: the plain average of four numbers, each 0 to 100. types maps question id to buyer or brand."""
    done = [r for r in rows if r["status"] == "completed"]
    buyer = [r for r in done if types.get(r["question"]) == "buyer"]
    want = {q for q, t in types.items() if t == "buyer"}
    full = bool(want) and {r["question"] for r in done} >= set(types)  # every question, brand ones too
    named = [r for r in buyer if r["recommended"]]; links = sum(r["linked"] for r in done)
    toned = [r for r in done if r.get("tone")]; good = sum(r["tone"] == "positive" for r in toned)
    pct = lambda a, b: round(100 * a / b) if b else None
    def place(r):  # named first = 100, named last of N = 100/N
        n = max(len(r.get("others", [])) + 1, r["position"])
        return 100 * (n - r["position"] + 1) / n
    axes = {"Mentions": pct(len(named), len(buyer)), "Ranking": round(sum(map(place, named)) / len(buyer)) if buyer and all(type(r.get("position")) is int for r in named) else None, "Citations": pct(links, len(done)), "Sentiment": pct(good, len(toned))}
    got = [v for v in axes.values() if v is not None]
    brands = [(n, len(v)) for n, v in group((b, r["question"]) for r in buyer for b in r.get("others", []))]
    return dict(done=done, buyer=buyer, named=named, links=links, toned=toned, axes=axes, full=full, index=round(sum(got) / len(got)) if full and None not in (axes["Mentions"], axes["Ranking"], axes["Citations"]) else None, parts=len(got),
                rank=1 + sum(v > len(named) for _, v in brands) if named else None, brands=brands, sources=group((s, r["question"]) for r in done for s in r.get("sources", [])))

def radar(axes):
    dirs = {"Mentions": (0, -1), "Ranking": (1, 0), "Citations": (0, 1), "Sentiment": (-1, 0)}; r, cx, cy = 100, 180, 145
    at = lambda n, v: (round(cx + dirs[n][0] * r * v / 100), round(cy + dirs[n][1] * r * v / 100))
    poly = lambda vals, cls: f'<polygon class="{cls}" points="{" ".join("%d,%d" % at(n, vals[n]) for n in dirs)}"/>'
    rings = "".join(poly(dict.fromkeys(dirs, k), "ring") for k in (20, 40, 60, 80, 100))
    ticks = "".join(f'<text class="tick" x="{cx + 5}" y="{cy - k + 4}">{k}</text>' for k in (20, 40, 60, 80, 100))
    dots = "".join('<circle cx="%d" cy="%d" r="4.5"/>' % at(n, v) for n, v in axes.items() if v is not None)
    words = ", ".join(f"{n} {'not measured' if v is None else v}" for n, v in axes.items())
    label = lambda n, x, y, a: f'<text x="{x}" y="{y}" text-anchor="{a}">{n}</text>'
    labels = label("Mentions", cx, cy - r - 14, "middle") + label("Ranking", cx + r + 10, cy + 5, "start") + label("Citations", cx, cy + r + 24, "middle") + label("Sentiment", cx - r - 10, cy + 5, "end")
    return f'<svg class="radar" viewBox="0 0 360 280" role="img" aria-label="{H(words)}">{rings}<path class="ring" d="M{cx - r} {cy}H{cx + r}M{cx} {cy - r}V{cy + r}"/>{ticks}{poly({n: axes[n] or 0 for n in dirs}, "shape")}{dots}{labels}</svg>'

def ask(x, r):
    brand = x["type"] == "brand"
    if not r or r["status"] != "completed": state, word, mark = "wait", "No answer", DASH
    elif r["known"] if brand else r["recommended"]: state, word, mark = "yes", "Knows us" if brand else "Found", TICK
    else: state, word, mark = "no", "Does not know us" if brand else "Not found", CROSS
    note, other = (r or {}).get("note", ""), ", ".join((r or {}).get("others", []))
    more = f'<details class="more"><summary>See what it said</summary>{f"<p>{H(note)}</p>" if note else ""}{f"<p><b>It named:</b> {H(other)}</p>" if other else ""}</details>' if note or other else ""
    return f'<li class="{state}"><svg viewBox="0 0 20 20" aria-hidden="true"><circle cx="10" cy="10" r="8"/><path d="{mark}"/></svg><div><p>{H(x["text"])}</p>{more}</div><b class="pill">{word}</b></li>'

def panel(cfg, all_ai, surface, when, hidden, chart):
    types = {q["id"]: q["type"] for q in cfg["questions"]}; text = {q["id"]: q["text"] for q in cfg["questions"]}
    pick = lambda d: [r for r in all_ai if r["surface"] == surface and r["date"] == d]
    rows = pick(when); m = measure(types, rows); by = {r["question"]: r for r in rows}
    n, k = len(m["named"]), len(m["buyer"]); done = len(m["done"])
    tile = lambda big, label, tip: f'<div>{info(tip)}<strong>{H(str(big))}</strong><span>{label}</span></div>'
    tiles = (tile(n if k else "N/A", "Mentions", f"Buyer questions where AI named us as a choice, out of {k}.")
             + tile(f"#{m['rank']}" if m["rank"] else "None" if k else "N/A", "Competitor ranking", "Our place among the companies AI named for the buyer questions. None means AI did not name us.")
             + tile(m["links"] if done else "N/A", "Citations", f"Answers that link to our website, out of {done}.")
             + tile(f"{m['axes']['Sentiment']}%" if m["toned"] else "N/A", "Positive sentiment", f"Answers that spoke well of us, out of {len(m['toned'])} that judged us."))
    score = f'{m["index"]}<small> / 100{"" if m["parts"] == 4 else ", from 3 of 4 parts"}</small>' if m["index"] is not None else 'N/A<small> until every question has a full answer</small>'
    listing = lambda kind: "".join(ask(q, by.get(q["id"])) for q in cfg["questions"] if q["type"] == kind)
    history = [(d, len(x["named"])) for d in sorted({r["date"] for r in all_ai if r["surface"] == surface and r["date"] <= when}) for x in [measure(types, pick(d))] if x["full"]]
    progress = chart(history, "Buyer questions that named us", "") if len(history) > 1 else '<p class="note"><b aria-hidden="true">i</b><span>One more full reading is needed to show progress.</span></p>'
    name = cfg["name"]; table = sorted(m["brands"][:8] + [(name, n)], key=lambda x: (-x[1], x[0] != name)); top = max(v for _, v in table) or 1
    bars = "".join(f'<li{" class=us" if b == name else ""}><span>{H(b)}</span><i style="--w:{100 * v / top:.0f}%"></i><b>{v}</b></li>' for b, v in table)
    lines = [f'<tr><td>#{i}</td><td><b>{H(s)}</b></td><td>{len(qs)} of {done}</td><td>{"<br>".join(H(text.get(q, q)) for q in qs)}</td></tr>' for i, (s, qs) in enumerate(m["sources"], 1)]
    grid = lambda body: f'<table class="stack"><thead><tr><th>No.</th><th>Source</th><th>Answers</th><th>Questions</th></tr></thead><tbody>{"".join(body)}</tbody></table>'
    rest = f'<details class="more"><summary>Show {len(lines) - 10} more</summary>{grid(lines[10:])}</details>' if len(lines) > 10 else ""
    count = f'<p class="index">{n if k else "N/A"}<small>{f" / {k} buyer questions" if k else " no answers yet"}</small></p>'
    return f'''<div class="run" data-surface="{H(surface)}" data-date="{H(when)}"{" hidden" if hidden else ""}>
<article class="card score"><div><h3>AI Visibility Index</h3><p class="index">{score}</p>{info("The plain average of the four points on this chart, each from 0 to 100. It is our own measure from the questions below. Google and ChatGPT do not publish it. Use it to see if we go up or down.")}{radar(m["axes"])}</div><div class="tiles">{tiles}</div></article>
<div class="pair"><article class="card"><h3>Mentions</h3>{count}{info("We ask AI the same questions each time. Found means it named us as a choice.")}<ul class="asks">{listing("buyer")}</ul></article>
<div class="col"><article class="card"><h3>Mentions progress</h3>{count}{progress}</article><article class="card"><h3>Who AI names</h3>{info("How many buyer questions named each company.")}<ul class="bars">{bars}</ul></article></div></div>
<article class="card"><h3>Does AI know who we are?</h3>{info("Questions that use our name. Fix these first: AI rarely suggests a company it does not know.")}<ul class="asks">{listing("brand")}</ul></article>
<article class="card"><h3>Citations ({len(lines)})</h3><p class="soft">Where AI got its answers. These are the places we want to be in.</p>{grid(lines[:10]) if lines else "<p>No sources were recorded for this reading.</p>"}{rest}</article></div>'''
