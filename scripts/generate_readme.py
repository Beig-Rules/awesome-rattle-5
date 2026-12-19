#!/usr/bin/env python3
"""Generate README.md from projects.json."""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA_PATH = ROOT / "projects.json"
README_PATH = ROOT / "README.md"


def github_anchor(heading: str) -> str:
    """Convert a Markdown heading to a GitHub-compatible anchor slug."""
    s = heading.strip().lower()
    s = re.sub(r"[^a-z0-9\s-]", "", s)
    return re.sub(r"\s", "-", s)


def render_readme(data: dict) -> str:
    title = data["title"]
    # Format `.rt` and `.antt` as inline code and link Rattle/AnTT cleanly in intro.
    description = (
        data["description"]
        .replace(
            "Rattle (.rt)",
            "[**Rattle**](https://github.com/anthropics/rattle) (`.rt`)",
            1,
        )
        .replace("AnTT (.antt)", "**AnTT** (`.antt`)", 1)
    )
    disclaimer = data["disclaimer"]
    categories = data["categories"]

    by_category: dict[str, list[dict]] = {c["id"]: [] for c in categories}
    for project in data["projects"]:
        cat = project["category"]
        if cat not in by_category:
            raise ValueError(f"Unknown category '{cat}' for project '{project['id']}'")
        by_category[cat].append(project)

    lines: list[str] = [
        f"# {title} [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)",
        "",
        description,
        "",
        f"> **Disclaimer:** {disclaimer}",
        "",
        "Machine-readable data for this list lives in [`projects.json`](projects.json) (source of truth for README and website).",
        "",
    ]
    if data.get("website"):
        lines.extend([f"Website: [{data['website']}]({data['website']})", ""])
    lines.extend([
        "## Contents",
        "",
    ])

    for cat in categories:
        lines.append(f"- [{cat['name']}](#{github_anchor(cat['name'])})")
    lines.append("- [Contributing](#contributing)")
    lines.append("")

    for cat in categories:
        lines.append(f"## {cat['name']}")
        lines.append("")
        if cat.get("description"):
            lines.append(cat["description"])
            lines.append("")
        items = sorted(by_category[cat["id"]], key=lambda p: p["name"].lower())
        for p in items:
            lines.append(f"- [{p['name']}]({p['url']}) - {p['description']}")
        lines.append("")

    lines.extend(
        [
            "## Contributing",
            "",
            "Contributions are welcome! Please read [CONTRIBUTING.md](CONTRIBUTING.md) before opening a pull request.",
            "",
        ]
    )

    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description="Generate README.md from projects.json.")
    parser.add_argument(
        "--check",
        action="store_true",
        help="Exit non-zero if README.md is out of date instead of writing it.",
    )
    args = parser.parse_args()

    data = json.loads(DATA_PATH.read_text(encoding="utf-8"))
    rendered = render_readme(data)

    if args.check:
        current = README_PATH.read_text(encoding="utf-8") if README_PATH.exists() else ""
        if current != rendered:
            print("README.md is out of sync with projects.json.", file=sys.stderr)
            return 1
        print("README.md is up to date.")
        return 0

    README_PATH.write_text(rendered, encoding="utf-8")
    print(f"Wrote {README_PATH.relative_to(ROOT)} ({len(data['projects'])} projects across {len(data['categories'])} categories).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
