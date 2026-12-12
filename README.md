# Industry Radar

Daily items from the Adtech Radar and VR/AR digests.

- `data/YYYY-MM-DD.json`: one file per day, with `date` and a list of `items` (digest, category, headline, summary, url, source)
- `data/dates.json`: every date that has a file, newest first
- `index.html`: viewer with day-by-day navigation (`#YYYY-MM-DD` opens a given day)

Add a run's items with:

```
python3 scripts/add_items.py 2026-12-12 "Adtech Radar" items.json
```
