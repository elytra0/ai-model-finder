#!/usr/bin/env python3
"""Fetch and filter the public OpenRouter model catalogue (no API key required)."""
import argparse
import json
import sys
import urllib.parse
import urllib.request

API = "https://openrouter.ai/api/v1/models"

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--query", default="", help="Search model name, slug, or description")
    p.add_argument("--modality", default="", choices=["", "text", "image", "audio", "video", "embeddings"])
    p.add_argument("--free-only", action="store_true", help="Only show models with zero input and output token prices")
    p.add_argument("--sort", default="pricing-low-to-high",
                   choices=["pricing-low-to-high", "pricing-high-to-low", "context-high-to-low",
                            "throughput-high-to-low", "latency-low-to-high", "most-popular",
                            "top-weekly", "newest", "intelligence-high-to-low"])
    p.add_argument("--limit", type=int, default=20)
    p.add_argument("--json", action="store_true", help="Print machine-readable JSON")
    args = p.parse_args()

    params = {"sort": args.sort, "output_modalities": "all"}
    if args.query:
        params["q"] = args.query
    if args.modality:
        params["output_modalities"] = args.modality

    url = API + "?" + urllib.parse.urlencode(params)
    req = urllib.request.Request(url, headers={"User-Agent": "ai-model-finder-skill/1.0"})
    try:
        with urllib.request.urlopen(req, timeout=25) as response:
            payload = json.loads(response.read().decode("utf-8"))
    except Exception as exc:
        print(f"Could not fetch OpenRouter catalogue: {exc}", file=sys.stderr)
        sys.exit(1)

    models = payload.get("data", [])
    if args.free_only:
        models = [m for m in models
                  if float((m.get("pricing") or {}).get("prompt") or 0) == 0
                  and float((m.get("pricing") or {}).get("completion") or 0) == 0]

    results = []
    for m in models[:max(1, args.limit)]:
        arch = m.get("architecture") or {}
        pricing = m.get("pricing") or {}
        def per_million(key):
            try:
                return round(float(pricing.get(key, 0)) * 1_000_000, 6)
            except (TypeError, ValueError):
                return None
        results.append({
            "id": m.get("id"),
            "name": m.get("name"),
            "description": m.get("description"),
            "context_length": m.get("context_length"),
            "input_modalities": arch.get("input_modalities"),
            "output_modalities": arch.get("output_modalities"),
            "prompt_usd_per_million_tokens": per_million("prompt"),
            "completion_usd_per_million_tokens": per_million("completion"),
            "model_page": "https://openrouter.ai/" + str(m.get("id", "")),
            "supported_parameters": m.get("supported_parameters"),
        })

    if args.json:
        print(json.dumps(results, indent=2, ensure_ascii=False))
        return
    if not results:
        print("No matching models found.")
        return
    for i, m in enumerate(results, 1):
        print(f"{i}. {m['name']} [{m['id']}]")
        print(f"   Context: {m['context_length']} | Input: {m['input_modalities']} | Output: {m['output_modalities']}")
        print(f"   USD / 1M tokens — input: {m['prompt_usd_per_million_tokens']}; output: {m['completion_usd_per_million_tokens']}")
        print(f"   {m['model_page']}")
        if m["description"]:
            print("   " + m["description"].replace("\\n", " ")[:240])
        print()

if __name__ == "__main__":
    main()
