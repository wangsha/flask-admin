#!/usr/bin/env python3
"""Build minified CSS and tail JS bundles from assets/ into flask_admin/static/."""

from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
STATIC = ROOT / "flask_admin" / "static" / "admin"

CSS_SOURCES: list[tuple[Path, bool]] = [
    (ASSETS / "css" / "bootstrap-4.6.2.min.css", False),
    (ASSETS / "css" / "admin.css", True),
    (ASSETS / "css" / "theme.css", True),
]

JS_SOURCES: list[Path] = [
    ASSETS / "js" / "jquery-3.7.1.min.js",
    ASSETS / "js" / "popper-1.16.1.min.js",
    ASSETS / "js" / "bootstrap-4.6.2.min.js",
    ASSETS / "js" / "moment-2.29.4.min.js",
    ASSETS / "js" / "select2-4.0.13.full.min.js",
    ASSETS / "js" / "bootstrap4-dropdown-ml-hack.js",
    ASSETS / "js" / "helpers.js",
    ASSETS / "js" / "view_search.js",
]

_STRING_OR_COMMENT_RE = re.compile(
    r'("[^"\\]*(?:\\.[^"\\]*)*"|\'[^\'\\]*(?:\\.[^\'\\]*)*\')|/\*[\s\S]*?\*/'
)
_STRING_SPLIT_RE = re.compile(
    r'("[^"\\]*(?:\\.[^"\\]*)*"|\'[^\'\\]*(?:\\.[^\'\\]*)*\')'
)


def minify_css(text: str) -> str:
    text = _STRING_OR_COMMENT_RE.sub(lambda m: m.group(1) or "", text)
    parts = _STRING_SPLIT_RE.split(text)
    out: list[str] = []
    for i, part in enumerate(parts):
        if i % 2 == 1:
            out.append(part)
        else:
            p = re.sub(r"\s+", " ", part)
            p = re.sub(r"\s*([{}:;,>~])\s*", r"\1", p)
            p = p.replace(";}", "}")
            out.append(p)
    return "".join(out).strip()


def build_css() -> Path:
    chunks: list[str] = []
    for path, should_minify in CSS_SOURCES:
        content = path.read_text(encoding="utf-8")
        content = re.sub(r"/\*#\s*sourceMappingURL=.*?\*/", "", content).strip()
        if should_minify:
            content = minify_css(content)
        chunks.append(content)

    out_path = STATIC / "css" / "admin.bundle.min.css"
    out_path.write_text("\n".join(chunks) + "\n", encoding="utf-8")
    return out_path


def build_js() -> Path:
    chunks: list[str] = []
    for path in JS_SOURCES:
        content = path.read_text(encoding="utf-8")
        content = re.sub(
            r"^\s*//#\s*sourceMappingURL=.*$", "", content, flags=re.MULTILINE
        ).strip()
        chunks.append(content)

    out_path = STATIC / "js" / "admin.bundle.min.js"
    out_path.write_text(";\n".join(chunks) + "\n", encoding="utf-8")
    return out_path


def main() -> int:
    css_out = build_css()
    js_out = build_js()
    print(f"Built {css_out.relative_to(ROOT)} ({css_out.stat().st_size:,} bytes)")
    print(f"Built {js_out.relative_to(ROOT)} ({js_out.stat().st_size:,} bytes)")

    try:
        subprocess.run(["node", "--check", str(js_out)], check=True)
        print("JS syntax check passed (node --check)")
    except FileNotFoundError:
        pass
    return 0


if __name__ == "__main__":
    sys.exit(main())
