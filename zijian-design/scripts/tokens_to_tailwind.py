#!/usr/bin/env python3
"""
tokens_to_tailwind.py — convert Figma MCP `get_variable_defs` output into
a Tailwind `theme.extend` block and a CSS `:root { --... }` block.

Usage:
    python3 tokens_to_tailwind.py <path/to/figma_vars.json>
    cat figma_vars.json | python3 tokens_to_tailwind.py -

Input shape (flexible — covers what `get_variable_defs` returns in practice):
- A dict of { "<variable/path>": <value> }, where value is either:
    - a color string ("#RRGGBB", "#RRGGBBAA", "rgba(...)", "hsl(...)")
    - a number (px, unitless)
    - a string like "16px", "1.5rem", "'Inter', sans-serif"
    - an object { "value": ..., "type": "color|spacing|radius|fontSize|fontFamily|shadow|blur" }

Output (stdout):
    /* ---- Tailwind theme.extend ---- */
    { colors: { ... }, spacing: { ... }, ... }
    /* ---- globals.css :root ---- */
    :root { --color-...: ...; ... }

Unknown variables land as `// TODO: map <name> = <raw value>` so nothing is
silently dropped.
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

COLOR_RE = re.compile(r"^(#[0-9a-fA-F]{3,8}|rgba?\(.+\)|hsla?\(.+\))$")
PX_RE = re.compile(r"^-?\d+(\.\d+)?px$")
REM_RE = re.compile(r"^-?\d+(\.\d+)?rem$")
NUM_RE = re.compile(r"^-?\d+(\.\d+)?$")


def load_input(arg: str) -> dict:
    if arg == "-":
        raw = sys.stdin.read()
    else:
        raw = Path(arg).read_text()
    data = json.loads(raw)
    if not isinstance(data, dict):
        raise SystemExit("Expected a JSON object at the top level.")
    return data


def classify(name: str, value) -> str:
    """Infer token category from path and value. Falls back to 'unknown'."""
    lower = name.lower()
    if isinstance(value, dict) and "type" in value:
        return value["type"].lower()
    if isinstance(value, str) and COLOR_RE.match(value.strip()):
        return "color"
    if any(k in lower for k in ("color", "/fg", "/bg", "surface", "text", "brand", "accent", "border")):
        return "color"
    if any(k in lower for k in ("radius", "rounded")):
        return "radius"
    if any(k in lower for k in ("shadow", "elevation")):
        return "shadow"
    if "blur" in lower:
        return "blur"
    if any(k in lower for k in ("font-family", "fontfamily", "typeface")):
        return "fontfamily"
    if any(k in lower for k in ("font-size", "fontsize", "text-size")):
        return "fontsize"
    if any(k in lower for k in ("spacing", "space", "gap", "padding", "margin", "size")):
        return "spacing"
    if isinstance(value, (int, float)) or (isinstance(value, str) and (PX_RE.match(value) or REM_RE.match(value) or NUM_RE.match(value))):
        return "spacing"
    return "unknown"


def unwrap(value):
    if isinstance(value, dict) and "value" in value:
        return value["value"]
    return value


def path_to_key(name: str) -> tuple[list[str], str]:
    """Split a Figma variable path like 'color/surface/glass/strong' into
    a nested key path (['surface', 'glass', 'strong']) under the category
    root. The leading category segment (color/radius/...) is dropped."""
    parts = re.split(r"[/\.]", name.strip())
    parts = [p for p in parts if p]
    head = parts[0].lower() if parts else ""
    if head in {"color", "colors", "radius", "rounded", "shadow", "elevation",
                "blur", "spacing", "space", "font", "fontsize", "font-size",
                "fontfamily", "font-family", "text", "typography"}:
        parts = parts[1:] or [head]
    # kebab → camel-friendly token names; keep dashes for Tailwind keys
    return parts[:-1], parts[-1] if parts else ""


def ensure(d: dict, path: list[str]) -> dict:
    for p in path:
        d = d.setdefault(p, {})
    return d


def px_to_rem(v: str) -> str:
    m = PX_RE.match(v)
    if not m:
        return v
    n = float(v[:-2])
    return f"{n / 16:g}rem"


def normalize_spacing(v) -> str:
    if isinstance(v, (int, float)):
        return f"{v / 16:g}rem"
    s = str(v).strip()
    if PX_RE.match(s):
        return px_to_rem(s)
    return s


def to_css_var_name(name: str) -> str:
    """color/surface/glass/strong → --color-surface-glass-strong"""
    parts = re.split(r"[/\.]", name.strip())
    parts = [re.sub(r"[^a-zA-Z0-9]+", "-", p).strip("-").lower() for p in parts if p]
    return "--" + "-".join(parts)


def render_tailwind(tree: dict, indent: int = 2) -> str:
    """Render a nested dict as a JS/TS object literal."""
    pad = " " * indent
    out = ["{"]
    items = list(tree.items())
    for i, (k, v) in enumerate(items):
        key = k if re.match(r"^[A-Za-z_][A-Za-z0-9_]*$", k) else json.dumps(k)
        if isinstance(v, dict):
            inner = render_tailwind(v, indent + 2)
            out.append(f"{pad}{key}: {inner},")
        else:
            out.append(f"{pad}{key}: {json.dumps(v)},")
    out.append(" " * (indent - 2) + "}")
    return "\n".join(out)


def main():
    if len(sys.argv) < 2:
        print("Usage: tokens_to_tailwind.py <vars.json | ->", file=sys.stderr)
        sys.exit(1)

    data = load_input(sys.argv[1])

    theme: dict = {
        "colors": {},
        "spacing": {},
        "borderRadius": {},
        "boxShadow": {},
        "blur": {},
        "fontFamily": {},
        "fontSize": {},
    }
    css_vars: list[str] = []
    unmapped: list[str] = []

    for name, raw in data.items():
        value = unwrap(raw)
        category = classify(name, raw)
        parent, leaf = path_to_key(name)
        css_name = to_css_var_name(name)

        if category == "color":
            ensure(theme["colors"], parent)[leaf] = f"var({css_name})"
            css_vars.append(f"  {css_name}: {value};")
        elif category == "spacing":
            normalized = normalize_spacing(value)
            ensure(theme["spacing"], parent)[leaf] = normalized
            css_vars.append(f"  {css_name}: {normalized};")
        elif category == "radius":
            normalized = normalize_spacing(value)
            ensure(theme["borderRadius"], parent)[leaf] = normalized
            css_vars.append(f"  {css_name}: {normalized};")
        elif category == "shadow":
            ensure(theme["boxShadow"], parent)[leaf] = str(value)
            css_vars.append(f"  {css_name}: {value};")
        elif category == "blur":
            normalized = normalize_spacing(value)
            ensure(theme["blur"], parent)[leaf] = normalized
            css_vars.append(f"  {css_name}: {normalized};")
        elif category == "fontfamily":
            fams = value if isinstance(value, list) else [str(value)]
            ensure(theme["fontFamily"], parent)[leaf] = fams
        elif category == "fontsize":
            normalized = normalize_spacing(value)
            ensure(theme["fontSize"], parent)[leaf] = normalized
            css_vars.append(f"  {css_name}: {normalized};")
        else:
            unmapped.append(f"// TODO: map {name} = {json.dumps(value)}")

    # Strip empty category buckets so the output stays clean.
    theme = {k: v for k, v in theme.items() if v}

    print("/* ---- Tailwind theme.extend ---- */")
    print(render_tailwind(theme))
    print()
    print("/* ---- globals.css :root ---- */")
    print(":root {")
    for line in css_vars:
        print(line)
    print("}")

    if unmapped:
        print()
        print("/* ---- Unmapped variables (review manually) ---- */")
        for line in unmapped:
            print(line)


if __name__ == "__main__":
    main()
