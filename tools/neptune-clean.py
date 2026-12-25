#!/usr/bin/env python3
"""Neptune Launcher: takes Vulcan's name and publishing files out of the fork.

Run it from the repo root after merging changes from Vulcan. It is safe to run again: it only touches what is left.

Left alone on purpose:
- LICENSE, the Contributors page and the README credit: Vulcan's MIT License requires its notice to stay.
- The code's own names (the dev.vulcanlauncher package, class names, setting keys): renaming them would turn every
  merge from Vulcan into a conflict, and no user sees them.
- "Vulcan Designer", which is still Vulcan's own website.
- The "vulcan-backup" file format, so Vulcan backups restore here.
"""
import re
import shutil
from pathlib import Path

# ---- Vulcan's website, store listings and release robots ----
REMOVE = [
    ".github/FUNDING.yml",
    ".github/workflows/auto-release.yml",
    ".github/workflows/play-bundle.yml",
    "docs/_headers", "docs/_redirects", "docs/robots.txt", "docs/sitemap.xml", "docs/llms.txt", "docs/feed.xml",
    "docs/site.css", "docs/apple-touch-icon.png", "docs/favicon.ico", "docs/icon.png", "docs/icon.svg",
    "docs/7e4a9c2b8f1d4e6a903b5c7d2f8e1a4c.txt",
    "docs/design", "docs/fdroid", "docs/fonts", "docs/play-store", "docs/screenshots",
    "fastlane",
    "tools/check-seo.py", "tools/designer-test", "tools/export-logo.py", "tools/generate-changelog.py",
    "tools/prepare-play-assets.py",
]
REMOVE_GLOBS = ["docs/*.html", "docs/og-*.png", "docs/wallpaper-*.jpg"]

for path in [Path(p) for p in REMOVE] + [p for g in REMOVE_GLOBS for p in Path().glob(g)]:
    if path.is_dir():
        shutil.rmtree(path)
    elif path.exists():
        path.unlink()

# ---- The name people see, in every language ----
CREDITS = re.compile(r'<string name="(contrib_|persona_)')  # who made Vulcan: still true
for path in Path("app/src/main/res").glob("values*/strings.xml"):
    lines = path.read_text(encoding="utf-8").split("\n")
    path.write_text(
        "\n".join(
            line if CREDITS.search(line) else re.sub(r"Vulcana?\b(?! Designer)", "Neptune", line) for line in lines
        ),
        encoding="utf-8",
    )

# UI test scripts look for the same words on screen.
for path in Path("flows").rglob("*.yaml"):
    text = path.read_text(encoding="utf-8")
    path.write_text(re.sub(r"\bVulcan\b", "Neptune", text), encoding="utf-8")
