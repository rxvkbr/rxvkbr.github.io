#!/usr/bin/env python3
"""2026 restoration of the mirrored 2025 pages (run from the repo root).
- swaps the old archive bar for the 2026 one (dark pill, pink hover,
  smooth back-to-top, restoration note);
- makes every "Back to top" an anchor to #top instead of reloading the home page."""
import os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
from flatten_mirror import MARK, BAR

OLD = re.compile(re.escape(MARK) + r'.*?<div class="aa-bar">.*?</div>\n?', re.S)
BTT = re.compile(r'(<div class="footer-14-back-to-top"><a href=")[^"]*(")')
n = 0
for dirpath, dirs, files in os.walk("."):
    dirs[:] = [d for d in dirs if not d.startswith(".") and d not in ("cdn.prod.website-files.com", "d3e54v103j8qbb.cloudfront.net", "tools", "assets", "embed")]
    for f in files:
        if not f.endswith(".html"):
            continue
        p = os.path.join(dirpath, f)
        t = open(p, encoding="utf-8").read()
        if MARK not in t:
            continue
        u = OLD.sub(lambda m: BAR, t, count=1)
        u = BTT.sub(r'\1#top\2', u)
        if u != t:
            open(p, "w", encoding="utf-8").write(u)
            n += 1
print(f"restored {n} pages")
