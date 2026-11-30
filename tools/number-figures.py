#!/usr/bin/env python3
"""Number figures sequentially across the site and keep all references in sync.

Walks docs/*.md in zensical.toml nav order (followed by any unlisted docs/*.md
in sorted order), assigns sequential integers Figure 1, Figure 2, ... to every
figure host (`<div ... data-anim="...">` or `<figure ... data-fig-num="...">`),
and checks or rewrites:

  1. `data-fig-num="Figure N"` on every figure host (and static figure title).
  2. Every markdown link referencing `#fig-...`, e.g.:
       [**Figure 15**](#fig-harmonics)
       [Figure 15](07-multi-band-excitation.md#fig-harmonics)
       [Figure 15: Harmonic comb spacing and pitch](07-multi-band-excitation.md#fig-harmonics)

Usage:
  uv run python tools/number-figures.py --check
  uv run python tools/number-figures.py --write
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
ZENSICAL_TOML = ROOT / "zensical.toml"

HOST_RE = re.compile(
    r"<(?P<tag>div|figure)\b(?P<attrs>[^>]*?)>",
    re.DOTALL,
)
ID_ATTR_RE = re.compile(r'\bid="(?P<id>fig-[^"]+)"')
ANIM_ATTR_RE = re.compile(r'\bdata-anim="[^"]+"')
FIG_NUM_ATTR_RE = re.compile(r'\bdata-fig-num="[^"]*"')
STATIC_TITLE_RE = re.compile(
    r'(<(?:div|figure)\b[^>]*\bid="(?P<id>fig-[^"]+)"[^>]*>\s*<div\b[^>]*\bclass="anim-figure__head"[^>]*>\s*<p\b[^>]*\bclass="anim-figure__title"[^>]*\bdata-fig-num=")([^"]*)(")',
    re.DOTALL,
)
LINK_RE = re.compile(
    r"\[(?P<bold>\*\*)?Figure\s+\d+(?:\.\d+)?(?P<suffix>(?::[^\]]*)?)(?P=bold)?\]"
    r"\((?P<target>(?:[^)#\s]+\.md)?)#(?P<anchor>fig-[^)\s]+)\)"
)


def nav_order() -> list[Path]:
    """Return docs/*.md paths in zensical.toml nav order, then any remaining pages."""
    toml_text = ZENSICAL_TOML.read_text(encoding="utf-8")
    m = re.search(r"(?m)^nav\s*=\s*\[(.*?)\n\]", toml_text, re.DOTALL)
    nav_block = m.group(1) if m else ""

    ordered: list[Path] = []
    seen: set[Path] = set()

    for rel in re.findall(r'=\s*"([^"]+\.md)"', nav_block):
        p = (DOCS / rel).resolve()
        if p.exists() and p not in seen:
            seen.add(p)
            ordered.append(p)

    for p in sorted(DOCS.glob("*.md")):
        rp = p.resolve()
        if rp not in seen:
            seen.add(rp)
            ordered.append(rp)

    return ordered


def is_figure_host(tag: str, attrs: str) -> bool:
    if tag == "div":
        return bool(ANIM_ATTR_RE.search(attrs) or FIG_NUM_ATTR_RE.search(attrs))
    if tag == "figure":
        return bool(FIG_NUM_ATTR_RE.search(attrs))
    return False


def collect_figures(pages: list[Path]) -> tuple[dict[str, tuple[str, int]], list[str]]:
    """Return (anchor -> (filename, number)) and any errors."""
    figures: dict[str, tuple[str, int]] = {}
    errors: list[str] = []
    num = 0

    for page in pages:
        text = page.read_text(encoding="utf-8")
        for m in HOST_RE.finditer(text):
            tag, attrs = m.group("tag"), m.group("attrs")
            if not is_figure_host(tag, attrs):
                continue
            num += 1
            id_m = ID_ATTR_RE.search(attrs)
            if not id_m:
                errors.append(f"{page.name}: figure #{num} (<{tag}>) is missing id=\"fig-...\"")
                continue
            anchor = id_m.group("id")
            if anchor in figures:
                prev_file, prev_num = figures[anchor]
                errors.append(
                    f"{page.name}: duplicate figure id '{anchor}' "
                    f"(already Figure {prev_num} in {prev_file})"
                )
                continue
            figures[anchor] = (page.name, num)

    return figures, errors


def rewrite_page(
    page: Path,
    figures: dict[str, tuple[str, int]],
) -> tuple[str, list[str]]:
    """Return updated markdown text and any broken-reference errors."""
    text = page.read_text(encoding="utf-8")
    errors: list[str] = []

    def replace_host(m: re.Match[str]) -> str:
        tag, attrs = m.group("tag"), m.group("attrs")
        if not is_figure_host(tag, attrs):
            return m.group(0)
        id_m = ID_ATTR_RE.search(attrs)
        if not id_m:
            return m.group(0)
        anchor = id_m.group("id")
        if anchor not in figures:
            return m.group(0)
        _, num = figures[anchor]
        label = f"Figure {num}"
        if FIG_NUM_ATTR_RE.search(attrs):
            new_attrs = FIG_NUM_ATTR_RE.sub(f'data-fig-num="{label}"', attrs, count=1)
        else:
            new_attrs = f' data-fig-num="{label}"' + attrs
        return f"<{tag}{new_attrs}>"

    updated = HOST_RE.sub(replace_host, text)

    def replace_static_title(m: re.Match[str]) -> str:
        anchor = m.group("id")
        if anchor not in figures:
            return m.group(0)
        _, num = figures[anchor]
        return f"{m.group(1)}Figure {num}{m.group(4)}"

    updated = STATIC_TITLE_RE.sub(replace_static_title, updated)

    def replace_link(m: re.Match[str]) -> str:
        bold = m.group("bold") or ""
        suffix = m.group("suffix") or ""
        target = m.group("target") or ""
        anchor = m.group("anchor")
        if anchor not in figures:
            errors.append(f"{page.name}: unknown figure anchor '#{anchor}' in {m.group(0)}")
            return m.group(0)
        owner_file, num = figures[anchor]
        if target and target != owner_file:
            errors.append(
                f"{page.name}: link target '{target}#{anchor}' points to wrong file "
                f"(defined in {owner_file})"
            )
            return m.group(0)
        if not target and owner_file != page.name:
            errors.append(
                f"{page.name}: local anchor '#{anchor}' is defined in {owner_file}"
            )
            return m.group(0)
        return f"[{bold}Figure {num}{suffix}{bold}]({target}#{anchor})"

    updated = LINK_RE.sub(replace_link, updated)
    return updated, errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--check", action="store_true", help="Verify numbering and references")
    mode.add_argument("--write", action="store_true", help="Rewrite figure numbers and references")
    args = parser.parse_args()

    pages = nav_order()
    figures, errors = collect_figures(pages)
    if errors:
        for err in errors:
            print(f"number-figures: {err}", file=sys.stderr)
        return 1

    changed: list[str] = []
    ref_errors: list[str] = []

    for page in pages:
        original = page.read_text(encoding="utf-8")
        updated, errs = rewrite_page(page, figures)
        ref_errors.extend(errs)
        if updated != original:
            changed.append(page.name)
            if args.write:
                page.write_text(updated, encoding="utf-8")

    if ref_errors:
        for err in ref_errors:
            print(f"number-figures: {err}", file=sys.stderr)
        return 1

    if args.check:
        if changed:
            print(
                f"number-figures: out of date in {', '.join(changed)}; "
                "run `just figures-write`",
                file=sys.stderr,
            )
            return 1
        print(f"number-figures: ok ({len(figures)} figures across {len(pages)} pages)")
        return 0

    print(
        f"number-figures: updated {len(changed)} file(s) "
        f"({len(figures)} figures across {len(pages)} pages)"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
