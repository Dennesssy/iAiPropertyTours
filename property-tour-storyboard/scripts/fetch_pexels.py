#!/usr/bin/env python3
"""Prefetch Pexels house photos into images/pexels/ (requires PEXELS_API_KEY)."""

import json
import os
import sys
import urllib.parse
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "images", "pexels")
QUERY = "modern luxury house interior exterior"
PER_PAGE = 8


def main() -> None:
    key = os.environ.get("PEXELS_API_KEY", "").strip()
    if not key:
        print("Set PEXELS_API_KEY, then re-run.", file=sys.stderr)
        sys.exit(1)

    os.makedirs(OUT, exist_ok=True)
    url = (
        "https://api.pexels.com/v1/search?"
        f"query={urllib.parse.quote(QUERY)}&per_page={PER_PAGE}&orientation=portrait"
    )
    req = urllib.request.Request(url, headers={"Authorization": key})
    with urllib.request.urlopen(req, timeout=30) as resp:
        data = json.load(resp)

    manifest = []
    for i, photo in enumerate(data.get("photos", []), 1):
        src = photo.get("src", {})
        img_url = src.get("portrait") or src.get("large") or src.get("original")
        if not img_url:
            continue
        out_path = os.path.join(OUT, f"pexels_{i:02d}.jpg")
        urllib.request.urlretrieve(img_url, out_path)
        manifest.append(
            {
                "file": f"images/pexels/pexels_{i:02d}.jpg",
                "alt": photo.get("alt") or "House photo",
                "photographer": photo.get("photographer"),
                "url": photo.get("url"),
            }
        )
        print(f"Saved {out_path}")

    with open(os.path.join(OUT, "manifest.json"), "w", encoding="utf-8") as f:
        json.dump(manifest, f, indent=2)
    print(f"Wrote {len(manifest)} images + manifest.json")


if __name__ == "__main__":
    main()
