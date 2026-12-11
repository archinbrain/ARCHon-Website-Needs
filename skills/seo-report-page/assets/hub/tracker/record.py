"""Save one reviewed observation from JSON on stdin: python tracker/record.py my-site search|ai|outcome
Use --correct when replacing a row with the same key; the old row stays in the file."""
import json, sys
from datetime import date
from common import append, load_site, now, read

def need(row, *keys):
    for k in keys:
        if row.get(k) in (None, ""): raise SystemExit(f"Missing: {k}")
def count(row, *keys):
    for k in keys:
        v = row.get(k)
        if v is not None and (type(v) is not int or v < 0): raise SystemExit(f"{k} must be a whole number or null (null = not measured)")

FIELDS = {"search": "engine start end clicks impressions position pages_seen pages_seen_at_least", "ai": "question surface status known recommended linked position tone others sources", "outcome": "start end inquiries qualified"}

def validate(kind, row, cfg):
    if kind not in FIELDS: raise SystemExit("kind must be search, ai or outcome")
    extra = set(row) - set((FIELDS[kind] + " date source note").split())
    if extra: raise SystemExit(f"Not allowed here: {sorted(extra)}")
    for k in ("note", "source"):
        if len(str(row.get(k) or "")) > 300 or "@" in str(row.get(k) or ""): raise SystemExit(f"{k} must be a short line with no email address")
    need(row, "date", "source"); date.fromisoformat(row["date"])
    if kind == "search":
        need(row, "engine")
        if row["engine"] not in ("google", "bing"): raise SystemExit("engine must be google or bing")
        count(row, "clicks", "impressions", "pages_seen")
        if row.get("clicks") is not None or row.get("impressions") is not None:
            need(row, "start", "end")
            if date.fromisoformat(row["start"]) > date.fromisoformat(row["end"]): raise SystemExit("start is after end")
        if None not in (row.get("clicks"), row.get("impressions")) and row["clicks"] > row["impressions"]: raise SystemExit("clicks cannot exceed impressions")
        if row.get("impressions") == 0 and row.get("position") is not None: raise SystemExit("no position when nothing was shown")
        return f"{row['engine']}|{row['date']}|{row.get('start')}|{row.get('end')}|{row['source']}"
    if kind == "ai":
        need(row, "question", "surface", "status")
        if row["question"] not in {q["id"] for q in cfg["questions"]}: raise SystemExit("question id is not in site.json")
        if row["status"] not in ("completed", "failed", "refused"): raise SystemExit("status must be completed, failed or refused")
        if row["status"] == "completed":
            for k in ("known", "recommended", "linked"):
                if type(row.get(k)) is not bool: raise SystemExit(f"{k} must be true or false")
            if row["recommended"] and (type(row.get("position")) is not int or row["position"] < 1): raise SystemExit("position is needed when we are recommended (1 = named first)")
        if row.get("tone") not in (None, "positive", "neutral", "negative"): raise SystemExit("tone must be positive, neutral or negative; leave it out when the answer says nothing about us")
        for k in ("others", "sources"):
            if not isinstance(row.get(k, []), list) or not all(isinstance(x, str) and 0 < len(x) <= 120 and "@" not in x for x in row.get(k, [])): raise SystemExit(f"{k} must be a list of short names")
        return f"{row['question']}|{row['surface']}|{row['date']}"
    if kind == "outcome":
        need(row, "start", "end"); count(row, "inquiries", "qualified")
        return f"{row['start']}|{row['end']}"

if __name__ == "__main__":
    site, kind = sys.argv[1:3]; cfg = load_site(site); raw = json.load(sys.stdin); rows = raw if isinstance(raw, list) else [raw]
    keys = {r["key"] for r in read(site, kind)}
    ready = [(validate(kind, r, cfg), r) for r in rows]
    if "--correct" not in sys.argv:
        dup = [k for k, _ in ready if k in keys] or len({k for k, _ in ready}) != len(ready)
        if dup: raise SystemExit(f"Already saved: {dup}. Use --correct to replace.")
    for k, r in ready: append(site, kind, {**r, "key": k, "saved": now()})
    print(f"Saved {len(ready)} {kind} row(s)")
