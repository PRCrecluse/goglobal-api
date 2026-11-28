#!/usr/bin/env python3
"""Browse the GoGlobal endpoint catalog or make a minimal live read."""

import argparse
from collections import Counter
import json
import os
from pathlib import Path
from urllib.parse import urlencode

from goglobal_http import APIError, request

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=("catalog", "recipes", "account", "orders"))
    parser.add_argument("--category", help="Only show a category when browsing the catalog.")
    parser.add_argument("--recipe", help="Only show a workflow with this ID.")
    args = parser.parse_args()
    if args.recipe and args.command != "recipes":
        parser.error("--recipe applies only to recipes")
    if args.category and args.command != "catalog":
        parser.error("--category applies only to catalog")
    if args.command == "catalog":
        with Path(__file__).with_name("endpoints.jsonl").open(encoding="utf-8") as stream:
            rows = [json.loads(line) for line in stream]
        filtered = [row for row in rows if not args.category
                    or args.category.casefold() == row["category"].casefold()]
        counts = Counter(row["category"] for row in filtered)
        print(json.dumps({"counts": dict(counts), "operations": filtered}, indent=2))
        return
    if args.command == "recipes":
        rows = json.loads(Path(__file__).with_name("recipes.json").read_text(encoding="utf-8"))
        if args.recipe:
            rows = [row for row in rows if row["id"] == args.recipe]
            if not rows:
                parser.error("Unknown recipe ID")
        print(json.dumps(rows, indent=2))
        return
    key = os.environ.get("GOGLOBAL_API_KEY")
    if not key:
        parser.error("Set GOGLOBAL_API_KEY for a live request")
    path = "/api/v1/me"
    if args.command == "orders":
        path = "/api/v1/orders?" + urlencode({"page": 1, "pageSize": 5})
    try:
        result = request(path, key)
        if args.command == "account" and isinstance(result, dict):
            result = {name: result.get(name) for name in ("plan", "credits")}
        print(json.dumps(result, indent=2))
    except APIError as error:
        parser.exit(1, f"{error}\n")

if __name__ == "__main__":
    main()
