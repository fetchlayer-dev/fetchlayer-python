#!/usr/bin/env python3
"""Check the generated models against LIVE API responses.

Calls each endpoint once with the example request from its OpenAPI spec (billed:
about one credit per call), stores the raw JSON outside the repo, then validates
it against the models and reports:

* type mismatches (a field whose live value does not fit the declared type),
* undocumented fields (present live, absent from the model),

    FETCHLAYER_API_KEY=... python scripts/live_verify.py fetch [slug ...]
    python scripts/live_verify.py check     # no API calls; re-reads the stored JSON
    python scripts/live_verify.py patches   # write scripts/live_patches.py from the stored JSON

Responses go to $FETCHLAYER_LIVE_DIR (default /tmp/fetchlayer-live). They hold
public data from the platforms, so they are not committed.
"""

from __future__ import annotations

import concurrent.futures as cf
import importlib
import json
import os
import sys
import time
import warnings
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

from fetchlayer import APIError, FetchLayer, FetchLayerModel, FetchLayerSchemaWarning  # noqa: E402

OUT = Path(os.environ.get("FETCHLAYER_LIVE_DIR", "/tmp/fetchlayer-live"))
# Calls whose example would cost more than a credit or two: shrink them.
BODY_OVERRIDES: dict[tuple[str, str], dict[str, Any]] = {
    ("chatgpt", "/ai-rank"): {"runs": 1},
    ("chatgpt", "/visibility-report"): {"runs": 1},
    ("chatgpt", "/prompt-discovery"): {"includeSuggestedPrompts": False},
    ("weibo", "/search-posts"): {"type": "hot"},
}


def operations() -> list[dict[str, Any]]:
    ops = []
    for f in sorted((ROOT / "specs").glob("*.json")):
        spec = json.loads(f.read_text())
        for path, item in spec["paths"].items():
            for http, o in item.items():
                if http != "post":
                    continue
                c = o["requestBody"]["content"]["application/json"]
                ex = c.get("example") or next(iter((c.get("examples") or {}).values()), {}).get("value") or {}
                ops.append({"slug": f.stem, "path": path, "body": {**ex, **BODY_OVERRIDES.get((f.stem, path), {})}})
    return ops


def fname(op: dict[str, Any]) -> Path:
    return OUT / f"{op['slug']}{op['path'].replace('/', '__')}.json"


def fetch(slugs: list[str]) -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    client = FetchLayer(max_retries=2, timeout=200)
    todo = [o for o in operations() if (not slugs or o["slug"] in slugs) and not fname(o).exists()]
    print(f"{len(todo)} calls", flush=True)

    def one(op: dict[str, Any]) -> str:
        t = time.time()
        try:
            resp = client.request("POST", f"/{op['slug']}{op['path']}", body=op["body"])
            rec = {"status": resp.status_code, "request": op["body"], "body": resp.json()}
        except APIError as e:
            rec = {"status": e.status, "request": op["body"], "error": e.body}
        except Exception as e:  # noqa: BLE001
            rec = {"status": 0, "request": op["body"], "error": repr(e)}
        fname(op).write_text(json.dumps(rec, ensure_ascii=False, indent=1))
        return f"{op['slug']}{op['path']}: {rec['status']} ({time.time() - t:.0f}s)"

    with cf.ThreadPoolExecutor(3) as pool:
        for line in pool.map(one, todo):
            print(line, flush=True)


def undocumented(model: FetchLayerModel, path: str, out: set[str]) -> None:
    for key in model.model_extra or {}:
        out.add(f"{path}.{key}")
    for name in type(model).model_fields:
        val = getattr(model, name)
        vals = val if isinstance(val, list) else [val]
        for v in vals:
            if isinstance(v, FetchLayerModel):
                undocumented(v, f"{path}.{name}", out)


def check() -> int:
    registry = json.loads((ROOT / "src/fetchlayer/_data/operations.json").read_text())
    method_map = {(r["platform"], r["spec_path"]): (r["attr"], r["response"]) for r in registry}

    problems = 0
    summary = {"ok": 0, "error": 0}
    for op in operations():
        f = fname(op)
        if not f.exists():
            continue
        rec = json.loads(f.read_text())
        name = f"{op['slug']}{op['path']}"
        if "body" not in rec:
            summary["error"] += 1
            err = rec.get("error")
            code = err.get("code") if isinstance(err, dict) else err
            print(f"[{rec['status']}] {name}: {code}")
            continue
        summary["ok"] += 1
        mod_name, cls_name = method_map[(op["slug"], op["path"])]
        cls = getattr(importlib.import_module(f"fetchlayer.models.{mod_name}"), cls_name)
        with warnings.catch_warnings(record=True) as caught:
            warnings.simplefilter("always", FetchLayerSchemaWarning)
            import fetchlayer._models as fm

            fm._warned.clear()
            model = cls.model_validate(rec["body"])
        extra: set[str] = set()
        undocumented(model, cls_name, extra)
        for w in caught:
            problems += 1
            print(f"TYPE  {name}: {w.message}")
        for e in sorted(extra):
            print(f"EXTRA {name}: {e}")
    print(json.dumps(summary))
    return problems


# --------------------------------------------------------------------------- patches

NOTE = "Not in the API reference yet; seen in live responses."


def _jtype(v: Any) -> str:
    if v is None:
        return "null"
    if isinstance(v, bool):
        return "boolean"
    if isinstance(v, int):
        return "integer"
    if isinstance(v, float):
        return "number"
    if isinstance(v, str):
        return "string"
    if isinstance(v, list):
        return "array"
    return "object"


def _types(s: dict[str, Any]) -> list[str]:
    t = s.get("type")
    if isinstance(t, list):
        return list(t)
    if t:
        return [t]
    if "properties" in s:
        return ["object"]
    if "items" in s:
        return ["array"]
    return []


def infer(v: Any) -> dict[str, Any]:
    t = _jtype(v)
    if t == "object":
        return {"type": "object", "properties": {k: infer(x) for k, x in v.items()}}
    if t == "array":
        items: dict[str, Any] = {}
        for x in v:
            items = merge(items, infer(x)) if items else infer(x)
        return {"type": "array", "items": items} if items else {"type": "array"}
    return {"type": t}


def merge(a: dict[str, Any], b: dict[str, Any]) -> dict[str, Any]:
    out = dict(a)
    ts = sorted(set(_types(a)) | set(_types(b)))
    if "number" in ts and "integer" in ts:
        ts.remove("integer")
    if ts:
        out["type"] = ts[0] if len(ts) == 1 else ts
    if "properties" in a or "properties" in b:
        props = dict(a.get("properties") or {})
        for k, v in (b.get("properties") or {}).items():
            props[k] = merge(props[k], v) if k in props else v
        out["properties"] = props
    if "items" in a or "items" in b:
        ia, ib = a.get("items") or {}, b.get("items") or {}
        out["items"] = merge(ia, ib) if ia and ib else (ia or ib)
    return out


def _compatible(v: Any, s: dict[str, Any]) -> bool:
    if s.get("oneOf") or s.get("anyOf"):
        return True
    ts = _types(s)
    if not ts or v is None:
        return True
    t = _jtype(v)
    return t in ts or (t == "integer" and "number" in ts)


def compute_patches() -> dict[tuple[str, str, str], dict[str, Any]]:
    patches: dict[tuple[str, str, str], dict[str, Any]] = {}
    specs: dict[str, Any] = {}

    def resolve(spec: dict[str, Any], s: Any) -> dict[str, Any]:
        while isinstance(s, dict) and "$ref" in s:
            s = spec["components"]["schemas"][s["$ref"].split("/")[-1]]
        return s if isinstance(s, dict) else {}

    def add(key: tuple[str, str, str], schema: dict[str, Any], declared: dict[str, Any] | None) -> None:
        if declared is not None:  # a type mismatch: widen the declared type
            schema = merge({"type": _types(declared)} if _types(declared) else {}, schema)
        prev = patches.get(key)
        patches[key] = merge(prev, schema) if prev else schema

    def walk(spec: dict[str, Any], slug: str, op: str, v: Any, s: Any, path: list[str]) -> None:
        s = resolve(spec, s)
        if v is None:
            return
        if not _compatible(v, s):
            add((slug, op, ".".join(path)), infer(v), s)
            return
        if isinstance(v, dict):
            props = s.get("properties")
            if props is None:
                return
            for k, x in v.items():
                if k in props:
                    walk(spec, slug, op, x, props[k], [*path, k])
                else:
                    add((slug, op, ".".join([*path, k])), infer(x), None)
        elif isinstance(v, list) and s.get("items"):
            for x in v:
                walk(spec, slug, op, x, s["items"], [*path, "[]"])

    for op in operations():
        f = fname(op)
        if not f.exists():
            continue
        rec = json.loads(f.read_text())
        if "body" not in rec:
            continue
        slug = op["slug"]
        if slug not in specs:
            specs[slug] = json.loads((ROOT / "specs" / f"{slug}.json").read_text())
        spec = specs[slug]
        o = spec["paths"][op["path"]]["post"]
        schema = o["responses"]["200"]["content"]["application/json"]["schema"]
        walk(spec, slug, op["path"], rec["body"], schema, [])
    # Keep only the outermost patch of a chain (a new object's children come with it).
    keys = sorted(patches)
    out = {}
    for k in keys:
        parents = [k[2].rsplit(".", n)[0] for n in range(1, k[2].count(".") + 1)]
        if any((k[0], k[1], p) in patches and (k[0], k[1], p) != k for p in parents):
            continue
        out[k] = {**patches[k], "description": NOTE}
    return out


def write_patches() -> None:
    patches = compute_patches()
    lines = [
        '"""Response schema patches found by scripts/live_verify.py (generated: do not edit by hand).',
        "",
        "Keys are (platform slug, endpoint path, dotted property path; [] steps into array items).",
        "Each value is the JSON schema seen in live responses, for fields the OpenAPI spec omits",
        "or types the spec gets wrong. scripts/generate.py merges them into the models.",
        '"""',
        "",
        "from typing import Any, Dict, Tuple",
        "",
        "RESPONSE_PATCHES: Dict[Tuple[str, str, str], Dict[str, Any]] = {",
    ]
    for k, v in sorted(patches.items()):
        lines.append(f"    {k!r}: {json.dumps(v, ensure_ascii=False, sort_keys=True)},")
    lines.append("}")
    text = "\n".join(lines) + "\n"
    text = text.replace(": true", ": True").replace(": false", ": False").replace(": null", ": None")
    (ROOT / "scripts" / "live_patches.py").write_text(text)
    print(f"{len(patches)} patches written to scripts/live_patches.py")


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "check"
    if cmd == "fetch":
        fetch(sys.argv[2:])
    elif cmd == "patches":
        write_patches()
    else:
        sys.exit(1 if check() else 0)
