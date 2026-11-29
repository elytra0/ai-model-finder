#!/usr/bin/env python3
"""Search public Hugging Face model metadata (no token required for public results)."""
import argparse
import json
import sys
import urllib.parse
import urllib.request

API = "https://huggingface.co/api/models"

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--query", default="", help="Search text")
    p.add_argument("--task", default="", help="Pipeline tag, e.g. text-generation or text-to-image")
    p.add_argument("--limit", type=int, default=20)
    p.add_argument("--json", action="store_true")
    args = p.parse_args()

    params = {"limit": max(1, min(args.limit, 100)), "sort": "downloads", "direction": "-1"}
    if args.query:
        params["search"] = args.query
    if args.task:
        params["pipeline_tag"] = args.task
    url = API + "?" + urllib.parse.urlencode(params)
    req = urllib.request.Request(url, headers={"User-Agent": "ai-model-finder-skill/1.0"})
    try:
        with urllib.request.urlopen(req, timeout=25) as response:
            payload = json.loads(response.read().decode("utf-8"))
    except Exception as exc:
        print(f"Could not fetch Hugging Face results: {exc}", file=sys.stderr)
        sys.exit(1)

    results = []
    for m in payload:
        results.append({
            "id": m.get("id"),
            "downloads": m.get("downloads"),
            "likes": m.get("likes"),
            "pipeline_tag": m.get("pipeline_tag"),
            "library_name": m.get("library_name"),
            "last_modified": m.get("lastModified"),
            "model_card": "https://huggingface.co/" + str(m.get("id", "")),
        })
    if args.json:
        print(json.dumps(results, indent=2, ensure_ascii=False))
    else:
        if not results:
            print("No matching public models found.")
        for i, m in enumerate(results, 1):
            print(f"{i}. {m['id']} | task: {m['pipeline_tag']} | downloads: {m['downloads']} | likes: {m['likes']}")
            print(f"   {m['model_card']}")

if __name__ == "__main__":
    main()
