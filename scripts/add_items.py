#!/usr/bin/env python3
"""Add one digest run's items to data/<date>.json and update data/dates.json.

Usage: python3 scripts/add_items.py <date YYYY-MM-DD> <digest name> <items.json>

items.json is a JSON list of objects with keys:
  category, headline, summary, url, source
Items already in that date's file (same digest, url and headline) are skipped, so re-running is safe.
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
FIELDS = ("category", "headline", "summary", "url", "source")


def key(item):
    return (item.get("digest"), item.get("url"), item.get("headline", "").lower())


def main():
    if len(sys.argv) != 4:
        sys.exit(__doc__)
    date, digest, items_path = sys.argv[1], sys.argv[2].strip(), Path(sys.argv[3])
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", date):
        sys.exit(f"bad date: {date}")
    if not digest:
        sys.exit("digest name is empty")

    new_items = json.loads(items_path.read_text(encoding="utf-8"))
    if not isinstance(new_items, list):
        sys.exit("items file must hold a JSON list")

    DATA.mkdir(exist_ok=True)
    day_file = DATA / f"{date}.json"
    day = json.loads(day_file.read_text(encoding="utf-8")) if day_file.exists() else {"date": date, "items": []}
    seen = {key(i) for i in day["items"]}

    added = 0
    for raw in new_items:
        item = {"digest": digest}
        for field in FIELDS:
            item[field] = str(raw.get(field, "")).strip()
        if not item["headline"]:
            continue
        if item["url"] and not item["url"].startswith("https://"):
            item["url"] = ""
        if key(item) in seen:
            continue
        seen.add(key(item))
        day["items"].append(item)
        added += 1

    day_file.write_text(json.dumps(day, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    dates_file = DATA / "dates.json"
    dates = json.loads(dates_file.read_text(encoding="utf-8")) if dates_file.exists() else []
    if date not in dates:
        dates.append(date)
    dates.sort(reverse=True)
    dates_file.write_text(json.dumps(dates, indent=2) + "\n", encoding="utf-8")

    print(f"{added} item(s) added to data/{date}.json")


if __name__ == "__main__":
    main()
