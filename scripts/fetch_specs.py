#!/usr/bin/env python3
"""Download the per-platform OpenAPI specs into specs/ (input of generate.py).

With no arguments the platform list is discovered from the documentation index
(https://fetchlayer.dev/documentation): every /documentation/<slug> page that
serves an openapi.json is a platform.
"""

from __future__ import annotations

import json
import re
import sys
import urllib.error
import urllib.request
from pathlib import Path

SPECS = Path(__file__).resolve().parent.parent / "specs"
BASE = "https://fetchlayer.dev/documentation/{slug}/openapi.json"


def fetch(url: str) -> bytes:
    req = urllib.request.Request(url, headers={"User-Agent": "fetchlayer-python-codegen"})
    with urllib.request.urlopen(req, timeout=60) as r:  # noqa: S310 - fixed https URL
        return r.read()


def discover() -> list[str]:
    html = fetch("https://fetchlayer.dev/documentation").decode("utf-8", "replace")
    return sorted(set(re.findall(r'href="/documentation/([a-z0-9-]+)"', html)))


def main() -> None:
    slugs = sys.argv[1:] or discover()
    SPECS.mkdir(exist_ok=True)
    for slug in slugs:
        try:
            data = json.loads(fetch(BASE.format(slug=slug)))
        except (urllib.error.HTTPError, json.JSONDecodeError):
            print(f"{slug}: no OpenAPI spec, skipped")
            continue
        if not data.get("paths"):
            print(f"{slug}: no paths, skipped")
            continue
        (SPECS / f"{slug}.json").write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n")
        print(f"{slug}: {len(data.get('paths', {}))} paths")


if __name__ == "__main__":
    main()
