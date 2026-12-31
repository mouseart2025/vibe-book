#!/usr/bin/env python3
"""Audit repository visual assets for size limits, broken Markdown links, and ASSETS.md coverage."""

import re
import sys
from pathlib import Path

MAX_RASTER_KB = 350
MAX_SVG_KB = 60


def audit(repo_root: Path) -> int:
    errors = []
    md_files = list(repo_root.rglob("*.md"))
    assets_md = (repo_root / "ASSETS.md").read_text(encoding="utf-8") if (repo_root / "ASSETS.md").exists() else ""

    # 1. Check all Markdown image references resolve
    img_re = re.compile(r"!\[[^\]]*\]\(([^)]+)\)")
    referenced = set()
    for md in md_files:
        text = md.read_text(encoding="utf-8")
        for match in img_re.findall(text):
            if match.startswith(("http://", "https://")):
                continue
            target = (md.parent / match).resolve()
            if not target.exists():
                errors.append(f"Broken image link in {md.relative_to(repo_root)}: {match}")
            else:
                referenced.add(target.relative_to(repo_root.resolve()).as_posix())

    # 2. Check asset sizes and ASSETS.md registration
    total_bytes = 0
    for ext in ("*.png", "*.jpg", "*.jpeg", "*.webp", "*.svg"):
        for f in sorted(repo_root.rglob(ext)):
            rel = f.relative_to(repo_root).as_posix()
            size_b = f.stat().st_size
            size_kb = size_b / 1024
            total_bytes += size_b
            limit = MAX_SVG_KB if f.suffix == ".svg" else MAX_RASTER_KB
            status = "OK" if size_kb <= limit else f"OVER ({size_kb:.1f} KB > {limit} KB)"
            print(f"  {rel:52s} {size_kb:6.1f} KB  [{status}]")
            if size_kb > limit:
                errors.append(f"Asset exceeds limit: {rel} ({size_kb:.1f} KB > {limit} KB)")
            if assets_md and rel not in assets_md:
                errors.append(f"Unregistered asset in ASSETS.md: {rel}")

    print(f"\nTotal visual assets: {total_bytes / 1024:.1f} KB ({total_bytes / (1024*1024):.2f} MB)")
    if errors:
        print("\nFAILURES:")
        for e in errors:
            print(f"  - {e}")
        return 1
    print("ALL ASSET GATES PASSED.")
    return 0


if __name__ == "__main__":
    root = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(".")
    sys.exit(audit(root.resolve()))
