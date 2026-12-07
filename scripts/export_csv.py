"""Build a Pinterest bulk-create CSV from the master pin sheet.

Input: a JSON file of the master sheet's rows, as read from the Claude Sheet
"Master" (header row first). Only rows with Status == "Ready" are exported.

Usage: python3 -I scripts/export_csv.py rows.json out.csv [--time 18:00]

Publish time is in UTC (Pinterest requires UTC). 18:00 UTC = 19:00 Berlin in winter.
"""
import csv
import json
import sys

PINTEREST_COLUMNS = ["Title", "Media URL", "Pinterest board", "Thumbnail",
                     "Description", "Link", "Publish date", "Keywords"]
SHEET_TO_CSV = {"Title": "Title", "Media URL": "Media URL", "Board": "Pinterest board",
                "Description": "Description", "Link": "Link",
                "Publish date": "Publish date", "Keywords": "Keywords"}


def cell(v):
    if isinstance(v, dict):
        if "value" in v:
            return cell(v["value"])
        if "date" in v:
            return v["date"]
        if "markdown" in v:
            return v["markdown"]
    return "" if v is None else str(v)


def main(src, dst, time="18:00"):
    rows = json.load(open(src, encoding="utf-8"))
    header = [cell(h) for h in rows[0]]
    idx = {h: i for i, h in enumerate(header)}
    out, problems = [], []
    for r in rows[1:]:
        r = list(r) + [None] * (len(header) - len(r))
        if cell(r[idx["Status"]]) != "Ready":
            continue
        rec = {c: "" for c in PINTEREST_COLUMNS}
        for sheet_col, csv_col in SHEET_TO_CSV.items():
            rec[csv_col] = cell(r[idx[sheet_col]]).strip()
        if rec["Publish date"]:
            rec["Publish date"] = f'{rec["Publish date"][:10]}T{time}:00'
        n = cell(r[idx["#"]])
        if len(rec["Title"]) > 100:
            problems.append(f"#{n}: title over 100 characters")
        if len(rec["Description"]) > 500:
            problems.append(f"#{n}: description over 500 characters")
        for req in ("Title", "Media URL", "Pinterest board", "Link"):
            if not rec[req]:
                problems.append(f"#{n}: {req} missing")
        out.append(rec)
    if len(out) > 200:
        problems.append(f"{len(out)} pins: Pinterest takes at most 200 per file")
    with open(dst, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=PINTEREST_COLUMNS, quoting=csv.QUOTE_MINIMAL)
        w.writeheader()
        w.writerows(out)
    print(f"{len(out)} pins written to {dst}")
    for p in problems:
        print("CHECK:", p)


if __name__ == "__main__":
    args = sys.argv[1:]
    t = "18:00"
    if "--time" in args:
        i = args.index("--time")
        t = args[i + 1]
        del args[i:i + 2]
    main(args[0], args[1], t)
