#!/usr/bin/env python3
"""Generate the typed FetchLayer client from the OpenAPI specs in ``specs/``.

Reproducible: the output depends only on the spec files (refresh them with
``scripts/fetch_specs.py``) and on the override tables below, which record what
live responses showed where a spec was wrong or incomplete.

    python scripts/fetch_specs.py   # optional: refresh specs/*.json
    python scripts/generate.py      # rewrite src/fetchlayer/{models,resources}/ and _data/
    ruff format src/fetchlayer       # optional, CI checks the generated code is formatted
"""

from __future__ import annotations

import hashlib
import json
import keyword
import re
import shutil
import sys
import textwrap
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent.parent
SPECS = ROOT / "specs"
PKG = ROOT / "src" / "fetchlayer"

# Python attribute on the client for each platform slug (default: slug with "_").
ATTR_OVERRIDES = {"fetchlayer": "account"}
# Display titles where the spec's info.title is not the platform's name.
TITLE_OVERRIDES = {
    "fetchlayer": "Account",
    "amazon": "Amazon",
    "web-unblocker": "Web Unblocker",
    "twitter": "X (Twitter)",
    "shopify-stores": "Shopify stores",
    "woocommerce-stores": "WooCommerce stores",
    "trustpilot": "Trustpilot",
    "chatgpt": "ChatGPT (AI mentions)",
}
# Method name overrides: (slug, path) -> method name.
METHOD_OVERRIDES = {("fetchlayer", "/me/credits"): "credits", ("youtube", "/comments/replies"): "comment_replies"}
# Live route differs from the spec's path (verified live): (slug, spec path) -> live path.
LIVE_PATH_OVERRIDES = {("youtube", "/comments/replies"): "/replies"}
# Which list the *_items() iterator yields when a paginated response has several.
ITEM_KEY_OVERRIDES: dict[tuple[str, str], str | None] = {
    ("airbnb", "/listing-reviews"): "reviews",
    ("bing", "/search"): "results",
    ("booking", "/hotel-reviews"): "reviews",
    ("duckduckgo", "/search"): "results",
    ("google-ad-library", "/search-ads"): "ads",
    ("google-search", "/search"): "organicResults",
    ("goodreads", "/list"): "books",
    ("shopify-stores", "/collections"): None,
    ("twitter", "/search"): "tweets",
    ("twitter", "/tweet-quotes"): "tweets",
    ("web-unblocker", "/fetch"): None,
}
IGNORED_ITEM_KEYS = {"skippedRecords", "skippedAds", "missing"}
# Where the next cursor sits in a response, when not top-level nextCursor/cursor.
CURSOR_PATH_OVERRIDES: dict[tuple[str, str], list[str]] = {
    ("makerworld", "/collection-detail"): ["collection", "nextCursor"],
}

# Schema patches found by live verification (see LIVE_VERIFICATION.md):
# (slug, path, dotted property path in the 200 response) -> replacement schema.
# A path segment "[]" steps into array items.
RESPONSE_PATCHES: dict[tuple[str, str, str], dict[str, Any]] = {}
try:
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    from live_patches import RESPONSE_PATCHES as _P  # noqa: E402

    RESPONSE_PATCHES.update(_P)
except ImportError:
    pass

PY_RESERVED = set(keyword.kwlist) | {"self", "cls", "print", "type_", "async", "await"}
# Names that would shadow pydantic.BaseModel attributes.
MODEL_RESERVED = {
    "copy", "dict", "json", "schema", "schema_json", "construct", "validate", "fields",
    "parse_obj", "parse_raw", "parse_file", "from_orm", "update_forward_refs",
}  # fmt: skip


# --------------------------------------------------------------------------- names


def snake(name: str) -> str:
    s = re.sub(r"[^0-9a-zA-Z_]+", "_", name)
    s = re.sub(r"([a-z0-9])([A-Z])", r"\1_\2", s)
    s = re.sub(r"([A-Z]+)([A-Z][a-z])", r"\1_\2", s)
    s = re.sub(r"_+", "_", s).strip("_").lower()
    if not s:
        s = "field"
    if s[0].isdigit():
        s = "n_" + s
    return s


def pascal(name: str) -> str:
    parts = re.split(r"[^0-9a-zA-Z]+", re.sub(r"([a-z0-9])([A-Z])", r"\1 \2", name))
    out = "".join(p[:1].upper() + p[1:] for p in parts if p)
    if out and out[0].isdigit():
        out = "N" + out
    return out or "Item"


def singular(word: str) -> str:
    w = word
    for suf, rep in (("ies", "y"), ("sses", "ss"), ("xes", "x"), ("ches", "ch"), ("shes", "sh")):
        if w.lower().endswith(suf) and len(w) > len(suf) + 1:
            return w[: -len(suf)] + rep
    if w.endswith("s") and not w.endswith("ss") and len(w) > 3:
        return w[:-1]
    return w


def field_name(key: str, taken: set[str]) -> str:
    n = snake(key)
    if n in PY_RESERVED or n in MODEL_RESERVED or keyword.iskeyword(n):
        n += "_"
    base, i = n, 2
    while n in taken:
        n = f"{base}_{i}"
        i += 1
    taken.add(n)
    return n


def doc(text: str | None, indent: str, width: int = 88) -> str:
    """A triple-quoted docstring, safely escaped."""
    if not text:
        return ""
    t = text.replace("\\", "\\\\").replace('"""', '\\"\\"\\"').strip()
    lines: list[str] = []
    for para in t.split("\n"):
        lead = para[: len(para) - len(para.lstrip(" "))]
        wrapped = textwrap.wrap(
            para.strip(), width - len(indent), initial_indent=lead, subsequent_indent=lead + "    "
        ) or [""]
        lines.extend(wrapped)
    if lines[-1].endswith('"'):
        lines[-1] = lines[-1][:-1] + '\\"'
    if len(lines) == 1:
        return f'{indent}"""{lines[0]}"""\n'
    body = "\n".join((indent + ln) if ln else "" for ln in lines)
    return f'{indent}"""\n{body}\n{indent}"""\n'


# --------------------------------------------------------------------------- schemas


def resolve(spec: dict[str, Any], s: Any) -> dict[str, Any]:
    while isinstance(s, dict) and "$ref" in s:
        s = spec["components"]["schemas"][s["$ref"].split("/")[-1]]
    return s if isinstance(s, dict) else {}


def types_of(s: dict[str, Any]) -> list[str]:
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


def shape_hash(spec: dict[str, Any], s: dict[str, Any]) -> str:
    """Structure-only hash (property names and types, not descriptions)."""

    def norm(x: Any) -> Any:
        x = resolve(spec, x)
        out: dict[str, Any] = {"t": sorted(types_of(x))}
        if x.get("properties"):
            out["p"] = {k: norm(v) for k, v in sorted(x["properties"].items())}
        if "items" in x:
            out["i"] = norm(x["items"])
        return out

    return hashlib.sha1(json.dumps(norm(s), sort_keys=True).encode()).hexdigest()


@dataclass
class ModelDef:
    name: str
    schema: dict[str, Any]
    description: str | None
    fields: list[tuple[str, str, str, str | None]] = field(default_factory=list)  # (py, alias, ann, doc)


class ModelBuilder:
    def __init__(self, spec: dict[str, Any], prefix: str):
        self.spec = spec
        self.prefix = prefix
        self.by_hash: dict[str, ModelDef] = {}
        self.names: set[str] = set()
        self.order: list[ModelDef] = []

    def unique(self, name: str) -> str:
        n, i = name, 2
        while n in self.names:
            n = f"{name}{i}"
            i += 1
        self.names.add(n)
        return n

    def model_for(self, s: dict[str, Any], preferred: str, fallback: str) -> str:
        h = shape_hash(self.spec, s)
        if h in self.by_hash:
            return self.by_hash[h].name
        name = self.unique(preferred if preferred not in self.names else fallback)
        m = ModelDef(name, s, s.get("description"))
        self.by_hash[h] = m
        # Build fields before appending so nested models are declared first.
        taken: set[str] = set()
        for key, raw in (s.get("properties") or {}).items():
            sub = resolve(self.spec, raw)
            ann = self.annotation(sub, key, name)
            py = field_name(key, taken)
            m.fields.append((py, key, ann, sub.get("description") or raw.get("description")))
        self.order.append(m)
        return name

    def annotation(self, s: dict[str, Any], key: str, owner: str) -> str:
        if s.get("oneOf") or s.get("anyOf"):
            alts = [resolve(self.spec, a) for a in (s.get("oneOf") or s.get("anyOf"))]
            alt_types = {t for a in alts for t in types_of(a)} | set(types_of(s))
            if alt_types and alt_types <= {"string", "null"}:
                return "str"
            if alt_types and alt_types <= {"integer", "null"}:
                return "int"
            return "Any"
        ts = [t for t in types_of(s) if t != "null"]
        if not ts:
            return "Any"
        anns = []
        for t in ts:
            if t == "string":
                anns.append("str")
            elif t == "integer":
                anns.append("int")
            elif t == "number":
                # Keep whole numbers as int (counts are often typed "number").
                anns.append("Union[int, float]")
            elif t == "boolean":
                anns.append("bool")
            elif t == "array":
                item = resolve(self.spec, s.get("items") or {})
                inner = self.annotation(item, singular(key), owner) if item else "Any"
                anns.append(f"List[{inner}]")
            elif t == "object":
                if s.get("properties"):
                    base = pascal(key)
                    anns.append(self.model_for(s, f"{self.prefix}{base}", f"{owner}{base}"))
                else:
                    anns.append("Dict[str, Any]")
            else:
                anns.append("Any")
        anns = list(dict.fromkeys(anns))
        return anns[0] if len(anns) == 1 else f"Union[{', '.join(anns)}]"

    def render(self) -> str:
        out = []
        for m in self.order:
            out.append(f"\n\nclass {m.name}(FetchLayerModel):\n")
            out.append(doc(m.description, "    ") or "")
            if not m.fields:
                if not m.description:
                    out.append("    pass\n")
                continue
            for py, alias, ann, d in m.fields:
                alias_part = f'Field(default=None, alias="{alias}")' if py != alias else "None"
                out.append(f"    {py}: Optional[{ann}] = {alias_part}\n")
                if d:
                    out.append(doc(d, "    "))
        return "".join(out)


# --------------------------------------------------------------------------- operations


@dataclass
class Param:
    py: str
    key: str
    ann: str
    required: bool
    description: str | None
    schema: dict[str, Any]
    location: str = "body"  # body | query | header


@dataclass
class Operation:
    slug: str
    method: str
    http: str
    path: str
    summary: str
    description: str
    params: list[Param]
    response: str  # model name, or "bytes"
    cursor_param: str | None = None
    cursor_path: list[str] | None = None
    item_key: str | None = None
    item_ann: str | None = None
    request_schema: dict[str, Any] | None = None

    @property
    def live_path(self) -> str:
        return LIVE_PATH_OVERRIDES.get((self.slug, self.path), self.path)


def param_ann(spec: dict[str, Any], s: dict[str, Any]) -> str:
    s = resolve(spec, s)
    if s.get("oneOf") or s.get("anyOf"):
        alts = [resolve(spec, a) for a in (s.get("oneOf") or s.get("anyOf"))]
        ts = {t for a in alts for t in types_of(a)} | set(types_of(s))
    else:
        ts = set(types_of(s))
    ts.discard("null")
    m = {"string": "str", "integer": "int", "number": "float", "boolean": "bool"}
    anns = []
    for t in sorted(ts):
        if t in m:
            anns.append(m[t])
        elif t == "array":
            anns.append(f"Sequence[{param_ann(spec, s.get('items') or {})}]")
        elif t == "object":
            anns.append("Mapping[str, Any]")
    if not anns:
        return "Any"
    return anns[0] if len(anns) == 1 else f"Union[{', '.join(anns)}]"


def json_schema_for_tool(spec: dict[str, Any], s: Any, depth: int = 0) -> dict[str, Any]:
    """Inline $refs and trim to a JSON schema LLM tool APIs accept."""
    s = resolve(spec, s)
    out: dict[str, Any] = {}
    ts = [t for t in types_of(s) if t != "null"]
    if s.get("oneOf") or s.get("anyOf"):
        alts = [resolve(spec, a) for a in (s.get("oneOf") or s.get("anyOf"))]
        ts = sorted({t for a in alts for t in types_of(a) if t != "null"} | set(ts))
    if len(ts) == 1:
        out["type"] = ts[0]
    elif ts:
        out["type"] = ts
    if s.get("description"):
        d = s["description"]
        out["description"] = d if len(d) <= 600 else d[:597] + "..."
    if "enum" in s:
        out["enum"] = [e for e in s["enum"] if e is not None]
    if "array" in ts:
        out["items"] = json_schema_for_tool(spec, s.get("items") or {}, depth + 1) if s.get("items") else {}
    if "object" in ts and s.get("properties") and depth < 4:
        out["properties"] = {k: json_schema_for_tool(spec, v, depth + 1) for k, v in s["properties"].items()}
        if s.get("required"):
            out["required"] = list(s["required"])
    return out


def inline_refs(spec: dict[str, Any], s: Any, depth: int = 0) -> Any:
    if isinstance(s, dict):
        if "$ref" in s and depth < 12:
            return inline_refs(spec, resolve(spec, s), depth + 1)
        return {k: inline_refs(spec, v, depth) for k, v in s.items()}
    if isinstance(s, list):
        return [inline_refs(spec, v, depth) for v in s]
    return s


def apply_patches(spec: dict[str, Any], slug: str, path: str, schema: dict[str, Any]) -> dict[str, Any]:
    patches = {k[2]: v for k, v in RESPONSE_PATCHES.items() if k[0] == slug and k[1] == path}
    if not patches:
        return schema
    schema = inline_refs(spec, schema)
    for dotted, repl in patches.items():
        parts = dotted.split(".")
        node = schema
        for p in parts[:-1]:
            node = node["items"] if p == "[]" else node.setdefault("properties", {})[p]
        last = parts[-1]
        if last == "[]":
            node["items"] = {**node.get("items", {}), **repl}
        else:
            props = node.setdefault("properties", {})
            if last in props and "description" in props[last]:
                repl = {k: v for k, v in repl.items() if k != "description"}  # keep the documented text
            props[last] = {**props.get(last, {}), **repl}
    return schema


def build_platform(slug: str, spec: dict[str, Any]) -> tuple[str, list[Operation], ModelBuilder]:
    prefix = pascal(ATTR_OVERRIDES.get(slug, slug))
    mb = ModelBuilder(spec, prefix)
    ops: list[Operation] = []
    for path, item in spec["paths"].items():
        for http, o in item.items():
            if http not in ("get", "post", "put", "patch", "delete"):
                continue
            mname = METHOD_OVERRIDES.get((slug, path)) or snake(path.strip("/").replace("/", "_"))
            if mname in PY_RESERVED:
                mname += "_"
            op_pascal = pascal(mname)
            params: list[Param] = []
            taken = {"self", "extra_body", "timeout", "max_pages"}
            req_schema = None
            rb = o.get("requestBody", {}).get("content", {}).get("application/json")
            if rb:
                rs = resolve(spec, rb["schema"])
                req_schema = json_schema_for_tool(spec, rs)
                required = set(rs.get("required") or [])
                for key, raw in (rs.get("properties") or {}).items():
                    sub = resolve(spec, raw)
                    params.append(
                        Param(
                            field_name(key, taken), key, param_ann(spec, sub), key in required,
                            sub.get("description") or raw.get("description"), sub,
                        )
                    )  # fmt: skip
            else:
                props: dict[str, Any] = {}
                for prm in o.get("parameters", []):
                    loc = prm.get("in")
                    if loc not in ("query", "header"):
                        continue
                    sub = resolve(spec, prm.get("schema") or {})
                    params.append(
                        Param(
                            field_name(prm["name"], taken), prm["name"], param_ann(spec, sub),
                            bool(prm.get("required")), prm.get("description"), sub, loc,
                        )
                    )  # fmt: skip
                    if loc == "query":
                        props[prm["name"]] = {**sub, "description": prm.get("description", "")}
                req_schema = json_schema_for_tool(spec, {"type": "object", "properties": props})
            ok = o["responses"].get("200", {}).get("content", {})
            if "application/json" in ok:
                rschema = apply_patches(spec, slug, path, resolve(spec, ok["application/json"]["schema"]))
                rname = mb.model_for(rschema, f"{prefix}{op_pascal}Response", f"{prefix}{op_pascal}Response")
            else:
                rschema = {}
                rname = "bytes"
            op = Operation(
                slug, mname, http.upper(), path, o.get("summary") or "", o.get("description") or "",
                params, rname, request_schema=req_schema,
            )  # fmt: skip
            # Pagination.
            pkeys = {p.key for p in params}
            rprops = rschema.get("properties") or {}
            cparam = "cursor" if "cursor" in pkeys else ("after" if "after" in pkeys else None)
            if cparam and rname != "bytes":
                cpath = CURSOR_PATH_OVERRIDES.get((slug, path))
                if cpath is None:
                    if "nextCursor" in rprops:
                        cpath = ["nextCursor"]
                    elif "cursor" in rprops:
                        cpath = ["cursor"]
                    elif "nextPageUrl" in rprops:
                        cpath = ["nextPageUrl"]
                if cpath:
                    op.cursor_param, op.cursor_path = cparam, cpath
                    if (slug, path) in ITEM_KEY_OVERRIDES:
                        ik = ITEM_KEY_OVERRIDES[(slug, path)]
                    else:
                        cands = [
                            k for k, v in rprops.items()
                            if k not in IGNORED_ITEM_KEYS and "array" in types_of(resolve(spec, v))
                            and "object" in types_of(resolve(spec, resolve(spec, v).get("items") or {}))
                        ]  # fmt: skip
                        ik = cands[0] if len(cands) == 1 else None
                    if ik:
                        op.item_key = ik
                        sub = resolve(spec, rprops[ik])
                        op.item_ann = mb.annotation(resolve(spec, sub.get("items") or {}), singular(ik), rname)
            ops.append(op)
    return prefix, ops, mb


# --------------------------------------------------------------------------- rendering

HEADER = "# File generated by scripts/generate.py from specs/{slug}.json. Do not edit by hand.\n"


def render_models(slug: str, mb: ModelBuilder) -> str:
    return (
        HEADER.format(slug=slug)
        + '"""Response models for the FetchLayer '
        + slug
        + ' API."""\n\nfrom __future__ import annotations\n\n'
        + "from typing import Any, Dict, List, Optional, Union\n\nfrom pydantic import Field\n\n"
        + "from .._models import FetchLayerModel\n\n__all__ = [\n"
        + "".join(f'    "{m.name}",\n' for m in mb.order)
        + "]\n"
        + mb.render()
        + "\n\nfor _m in list(globals().values()):\n"
        + "    if isinstance(_m, type) and issubclass(_m, FetchLayerModel) and _m is not FetchLayerModel:\n"
        + "        _m.model_rebuild()\n"
    )


def method_doc(op: Operation, extra: str = "") -> str:
    parts = [op.summary.rstrip(".") + "." if op.summary else ""]
    if op.description and op.description != op.summary:
        parts.append(op.description)
    if extra:
        parts.append(extra)
    parts.append(f"``{op.http} https://api.fetchlayer.dev/{op.slug}{op.live_path}``")
    return "\n\n".join(p for p in parts if p)


def args_doc(op: Operation, skip: set[str] = frozenset()) -> str:  # type: ignore[assignment]
    lines = ["Args:"]
    for p in op.params:
        if p.key in skip:
            continue
        d = (p.description or "").replace("\n", " ").strip()
        lines.append(f"    {p.py}: {d}" if d else f"    {p.py}: ``{p.key}``.")
    lines.append("    extra_body: Extra JSON fields to send, for parameters newer than this SDK.")
    lines.append("    timeout: HTTP timeout for this call, in seconds (default: the client's).")
    return "\n".join(lines)


def signature(op: Operation, skip: set[str] = frozenset(), extra: str = "") -> str:  # type: ignore[assignment]
    lines = ["        self,", "        *,"]
    for p in sorted([p for p in op.params if p.key not in skip], key=lambda p: not p.required):
        default = "" if p.required else " = None"
        ann = p.ann if p.required else f"Optional[{p.ann}]"
        lines.append(f"        {p.py}: {ann}{default},")
    if op.location_body():
        lines.append("        extra_body: Optional[Mapping[str, Any]] = None,")
    lines.append("        timeout: Optional[float] = None,")
    if extra:
        lines.append(extra)
    return "\n".join(lines)


def _loc_body(self: Operation) -> bool:
    return self.http != "GET"


Operation.location_body = _loc_body  # type: ignore[attr-defined]


def body_expr(op: Operation, cursor_var: str | None = None) -> str:
    items = []
    for p in op.params:
        if p.location != "body":
            continue
        val = cursor_var if (cursor_var and p.key == op.cursor_param) else p.py
        items.append(f'"{p.key}": {val}')
    return "{" + ", ".join(items) + "}"


def render_resource(slug: str, prefix: str, ops: list[Operation], title: str) -> str:
    models = sorted({o.response for o in ops if o.response != "bytes"})
    item_models = {
        m for o in ops if o.item_ann for m in re.findall(r"[A-Z][A-Za-z0-9]+", o.item_ann)
        if m not in ("List", "Dict", "Any", "Union", "Optional")
    }  # fmt: skip
    models = sorted(set(models) | item_models)
    mod = snake(ATTR_OVERRIDES.get(slug, slug))
    out = [HEADER.format(slug=slug)]
    out.append(f'"""{title} endpoints (``https://api.fetchlayer.dev/{slug}``)."""\n\n')
    out.append("from __future__ import annotations\n\n")
    out.append("from typing import Any, AsyncIterator, Dict, Iterator, List, Mapping, Optional, Sequence, Union\n\n")
    out.append("from .._resource import AsyncResource, SyncResource\n")
    if models:
        out.append(f"from ..models.{mod} import (\n" + "".join(f"    {m},\n" for m in models) + ")\n")
    out.append("\n__all__ = [" + f'"{prefix}", "Async{prefix}"' + "]\n\n")

    for is_async in (False, True):
        cls = f"Async{prefix}" if is_async else prefix
        base = "AsyncResource" if is_async else "SyncResource"
        out.append(f"\n\nclass {cls}({base}):\n")
        out.append(doc(f"{title} endpoints. Reached as ``client.{snake(ATTR_OVERRIDES.get(slug, slug))}``.", "    "))
        aw = "await " if is_async else ""
        adef = "async def" if is_async else "def"
        for op in ops:
            url = f"/{slug}{op.live_path}"
            ret = op.response
            out.append(f"\n    {adef} {op.method}(\n{signature(op)}\n    ) -> {ret}:\n")
            out.append(doc(method_doc(op) + "\n\n" + args_doc(op), "        "))
            if op.http == "GET":
                q = ", ".join(f'"{p.key}": {p.py}' for p in op.params if p.location == "query")
                h = ", ".join(f'"{p.key}": {p.py}' for p in op.params if p.location == "header")
                if ret == "bytes":
                    out.append(
                        f'        return {aw}self._get_bytes("{url}", params={{{q}}}, headers={{{h}}}, timeout=timeout)\n'
                    )
                else:
                    out.append(
                        f'        return {aw}self._get("{url}", params={{{q}}}, cast_to={ret}, timeout=timeout)\n'
                    )
                continue
            out.append(
                f'        return {aw}self._post(\n            "{url}",\n            body={body_expr(op)},\n'
                f"            extra_body=extra_body,\n            cast_to={ret},\n            timeout=timeout,\n        )\n"
            )
            if not op.cursor_param:
                continue
            cp = op.cursor_param
            cpy = next(p.py for p in op.params if p.key == cp)
            it = "AsyncIterator" if is_async else "Iterator"
            mp = "        max_pages: Optional[int] = None,"
            paging_doc = (
                f"Iterate over every page, following ``{'.'.join(op.cursor_path or [])}`` into ``{cp}`` "
                f"until the list ends (or ``max_pages`` pages). Each page is billed like a single call."
            )
            for kind in ("pages", "items"):
                if kind == "items" and not op.item_key:
                    continue
                yt = ret if kind == "pages" else op.item_ann
                name = f"{op.method}_{kind}"
                out.append(f"\n    {adef} {name}(\n{signature(op, extra=mp)}\n    ) -> {it}[{yt}]:\n")
                kdoc = (
                    paging_doc
                    if kind == "pages"
                    else f"Iterate over ``{op.item_key}`` across all pages (see :meth:`{op.method}_pages`)."
                )
                out.append(
                    doc(
                        f"{op.summary.rstrip('.')}: {kind}.\n\n{kdoc}\n\n"
                        f"Takes the same arguments as :meth:`{op.method}`, plus ``max_pages`` "
                        f"(stop after this many pages); ``{cpy}`` is where to start.",
                        "        ",
                    )
                )
                call = (
                    f'self._paginate("{url}", body={body_expr(op)}, extra_body=extra_body, cast_to={ret}, '
                    f'cursor_param="{cp}", cursor_path={op.cursor_path!r}, start_cursor={cpy}, '
                    f"max_pages=max_pages, timeout=timeout)"
                )
                if kind == "pages":
                    if is_async:
                        out.append(f"        async for _page in {call}:\n            yield _page\n")
                    else:
                        out.append(f"        yield from {call}\n")
                else:
                    if is_async:
                        out.append(
                            f"        async for _page in {call}:\n"
                            f"            for item in _page.{snake_field(op, ret)} or []:\n                yield item\n"
                        )
                    else:
                        out.append(
                            f"        for _page in {call}:\n            yield from _page.{snake_field(op, ret)} or []\n"
                        )
    return "".join(out)


_FIELD_LOOKUP: dict[tuple[str, str], str] = {}


def snake_field(op: Operation, model: str) -> str:
    return _FIELD_LOOKUP[(model, op.item_key or "")]


LLMS_HEADER = """# FetchLayer Python SDK

> The official Python SDK (`pip install fetchlayer`) for [FetchLayer](https://fetchlayer.dev/), the public-data API for 41 platforms: Reddit, X/Twitter, TikTok, Instagram, YouTube, Threads, Bluesky, Google Search and Maps, app stores, review sites, ad libraries and marketplaces. Typed sync (`FetchLayer`) and async (`AsyncFetchLayer`) clients cover every endpoint, with typed errors, automatic retries on 429/503, cursor pagination helpers and ready-made LLM tools (OpenAI, Anthropic, LangChain). No code needed for agents: `npx fetchlayer` adds the FetchLayer MCP server (https://mcp.fetchlayer.dev) to Claude Code, Codex, Cursor, VS Code and more.

## Install and auth

- Install: `pip install fetchlayer` (Python 3.10+)
- Key: free at https://fetchlayer.dev/signin (30 free requests, no card); set `FETCHLAYER_API_KEY`
- Use: `from fetchlayer import FetchLayer; client = FetchLayer(); page = client.reddit.search(query="htmx", limit=10)`
- Pattern: `client.<platform>.<endpoint_in_snake_case>(**snake_case_params)` returns a typed model; `.to_dict()` gives the API's JSON
- Pagination: `<method>_pages(..., max_pages=N)` / `<method>_items(...)` follow `nextCursor` -> `cursor`
- Errors: `fetchlayer.APIError` subclasses with `.code`, `.retryable`, `.retry_after`, `.request_id`
- Cost: one request credit per successful page; failed requests are not billed (https://fetchlayer.dev/pricing)

## Guides

- [README](https://github.com/fetchlayer-dev/fetchlayer-python/blob/main/README.md): full guide
- [AGENTS.md](https://github.com/fetchlayer-dev/fetchlayer-python/blob/main/AGENTS.md): rules and recipes for AI coding agents
- [API documentation](https://fetchlayer.dev/documentation)
- [MCP server](https://fetchlayer.dev/mcp)

## Platforms and methods
"""


def write_llms_txt(rows: list[tuple[str, str, str, list[tuple[str, str, Operation]]]]) -> None:
    out = [LLMS_HEADER]
    for title, slug, mod, ops in sorted(rows, key=lambda r: (r[1] == "fetchlayer", r[0].lower())):
        out.append(f"\n### {title} (`client.{mod}`, https://fetchlayer.dev/documentation/{slug})\n\n")
        for method, opid, op in ops:
            summary = op.summary.rstrip(".")
            paging = f" (also `{method}_pages`)" if op.cursor_param else ""
            out.append(
                f"- [`client.{mod}.{method}()`](https://fetchlayer.dev/documentation/{slug}/endpoints/{opid}): "
                f"{summary}{paging}\n"
            )
    (ROOT / "llms.txt").write_text("".join(out))


def write_readme_table(rows: list[tuple[str, str, str, list[tuple[str, str, Operation]]]]) -> None:
    """Rewrite the platform table between the markers in README.md and the endpoint list in docs/."""
    readme = ROOT / "README.md"
    start, end = "<!-- platforms:start -->", "<!-- platforms:end -->"
    n = sum(len(r[3]) for r in rows)
    lines = [
        start,
        f"{len(rows)} API groups, {n} endpoints. Each name links to its reference page on fetchlayer.dev.",
        "",
        "| Platform | Client attribute | Methods |",
        "| --- | --- | --- |",
    ]
    for title, slug, mod, ops in sorted(rows, key=lambda r: (r[1] == "fetchlayer", r[0].lower())):
        links = []
        for method, opid, op in ops:
            url = f"https://fetchlayer.dev/documentation/{slug}/endpoints/{opid}"
            extra = ""
            if op.cursor_param:
                extra = " ⟳"
            links.append(f"[`{method}`]({url}){extra}")
        lines.append(
            f"| [{title}](https://fetchlayer.dev/documentation/{slug}) | `client.{mod}` | " + " · ".join(links) + " |"
        )
    lines += ["", "⟳ = also has `*_pages()` (and usually `*_items()`) iterators that follow the cursor for you.", end]
    write_llms_txt(rows)
    if readme.exists():
        text = readme.read_text()
        if start in text and end in text:
            pre, rest = text.split(start, 1)
            post = rest.split(end, 1)[1]
            readme.write_text(pre + "\n".join(lines) + post)


def main() -> None:
    specs = sorted(SPECS.glob("*.json"))
    if not specs:
        sys.exit("no specs: run scripts/fetch_specs.py first")
    for d in ("models", "resources"):
        shutil.rmtree(PKG / d, ignore_errors=True)
        (PKG / d).mkdir(parents=True)
    (PKG / "_data").mkdir(exist_ok=True)

    platforms = []
    registry = []
    table_rows: list[tuple[str, str, str, list[tuple[str, str, Operation]]]] = []
    for path in specs:
        slug = path.stem
        spec = json.loads(path.read_text())
        title = re.sub(r"\s*(API|REST API)\s*$", "", spec.get("info", {}).get("title", slug)).strip()
        title = TITLE_OVERRIDES.get(slug) or re.sub(r"^FetchLayer\s+", "", title) or slug
        prefix, ops, mb = build_platform(slug, spec)
        op_ids = {(p, h.upper()): o.get("operationId", "") for p, it in spec["paths"].items() for h, o in it.items()}
        for m in mb.order:
            for py, alias, _, _ in m.fields:
                _FIELD_LOOKUP[(m.name, alias)] = py
        mod = snake(ATTR_OVERRIDES.get(slug, slug))
        (PKG / "models" / f"{mod}.py").write_text(render_models(slug, mb))
        (PKG / "resources" / f"{mod}.py").write_text(render_resource(slug, prefix, ops, title))
        platforms.append((mod, slug, prefix, title, len(ops)))
        table_rows.append((title, slug, mod, [(o.method, op_ids[(o.path, o.http)], o) for o in ops]))
        for op in ops:
            if op.response == "bytes":
                continue  # binary downloads are not useful as LLM tools
            registry.append(
                {
                    "name": f"{mod}_{op.method}",
                    "platform": slug,
                    "attr": mod,
                    "method": op.method,
                    "http": op.http,
                    "path": f"/{slug}{op.live_path}",
                    "spec_path": op.path,
                    "response": op.response,
                    "summary": op.summary,
                    "description": (op.description[:900] + "...") if len(op.description) > 900 else op.description,
                    "parameters": op.request_schema or {"type": "object", "properties": {}},
                }
            )

    (PKG / "models" / "__init__.py").write_text(
        '"""Typed response models, one module per platform: ``from fetchlayer.models.twitter import ...``."""\n'
    )
    (PKG / "resources" / "__init__.py").write_text('"""Generated platform resources."""\n')
    lines = [
        "# File generated by scripts/generate.py. Do not edit by hand.\n",
        '"""The platforms this SDK covers: (client attribute, API slug, class name, title, endpoint count)."""\n\n',
        "from typing import List, Tuple\n\n",
        "PLATFORMS: List[Tuple[str, str, str, str, int]] = [\n",
    ]
    lines += [f"    ({m!r}, {s!r}, {c!r}, {t!r}, {n}),\n" for m, s, c, t, n in platforms]
    lines.append("]\n")
    (PKG / "_platforms.py").write_text("".join(lines))
    (PKG / "_data" / "operations.json").write_text(json.dumps(registry, indent=0, ensure_ascii=False) + "\n")

    # Client attribute stubs, so type checkers and IDEs see every platform.
    stub = ["# File generated by scripts/generate.py. Do not edit by hand.\n", "from __future__ import annotations\n\n"]
    stub.append("from typing import TYPE_CHECKING\n\nif TYPE_CHECKING:\n")
    for m, _, c, _, _ in platforms:
        stub.append(f"    from .resources.{m} import Async{c}, {c}\n")
    stub.append("\n\nclass _SyncPlatforms:\n")
    for m, _, c, t, _ in platforms:
        stub.append(f"    {m}: {c}\n" + doc(t, "    "))
    stub.append("\n\nclass _AsyncPlatforms:\n")
    for m, _, c, t, _ in platforms:
        stub.append(f"    {m}: Async{c}\n" + doc(t, "    "))
    (PKG / "_platform_attrs.py").write_text("".join(stub))
    write_readme_table(table_rows)

    # Tidy the output (unused imports, formatting) so it passes CI's ruff checks.
    import subprocess

    targets = [str(PKG / "models"), str(PKG / "resources"), str(PKG / "_platforms.py"), str(PKG / "_platform_attrs.py")]
    try:
        subprocess.run([sys.executable, "-m", "ruff", "check", "-q", "--fix", *targets], check=False)
        subprocess.run([sys.executable, "-m", "ruff", "format", "-q", *targets], check=True)
    except (OSError, subprocess.CalledProcessError) as e:
        print(f"warning: ruff not run ({e}); install it to format the output", file=sys.stderr)
    n_ops = sum(p[4] for p in platforms)
    print(f"generated {len(platforms)} platforms, {n_ops} endpoints, {len(registry)} tools")


if __name__ == "__main__":
    main()
