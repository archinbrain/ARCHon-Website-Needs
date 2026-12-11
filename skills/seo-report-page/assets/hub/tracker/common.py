"""Shared paths and append-only storage. Standard library only."""
import json, re
from datetime import datetime, timezone
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]

def site_dir(site):
    if not re.fullmatch(r"[a-z0-9-]+", site): raise SystemExit("Bad site name")
    d = ROOT / "sites" / site
    if not (d / "site.json").is_file(): raise SystemExit(f"No such site: {site}")
    return d

def load_site(site): return json.loads((site_dir(site) / "site.json").read_text(encoding="utf-8"))

def read(site, name):
    f = site_dir(site) / "data" / f"{name}.jsonl"
    return [json.loads(x) for x in f.read_text(encoding="utf-8").splitlines() if x.strip()] if f.is_file() else []

def append(site, name, row):
    f = site_dir(site) / "data" / f"{name}.jsonl"
    f.parent.mkdir(parents=True, exist_ok=True)
    with f.open("a", encoding="utf-8", newline="\n") as out: out.write(json.dumps(row, ensure_ascii=False, sort_keys=True) + "\n")

def now(): return datetime.now(timezone.utc).isoformat(timespec="seconds")
