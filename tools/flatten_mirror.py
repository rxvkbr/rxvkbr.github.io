#!/usr/bin/env python3
"""Move a fresh webflow-mirror/ copy to the site root and tidy it.

- pages from webflow-mirror/andrew-amand.webflow.io/ go to the root,
  the old Webflow home becomes home-2025.html (index.html is the new hub);
- asset links become root-relative (/cdn.prod.website-files.com/...);
- links to the old home point to /home-2025.html;
- the Webflow badge is hidden and a small bar links back to the hub
  (2026 restoration style; tools/restore_2026.py updates existing pages).
Run from the repo root: python3 tools/flatten_mirror.py
"""
import os, re, shutil, subprocess, sys

ROOT = os.getcwd()
SRC = os.path.join(ROOT, "webflow-mirror")
SITE = os.path.join(SRC, "andrew-amand.webflow.io")
HOSTS = ["cdn.prod.website-files.com", "d3e54v103j8qbb.cloudfront.net"]
MARK = "<!-- aa-archive-bar -->"
BAR = MARK + """
<style>.w-webflow-badge{display:none!important}html{scroll-behavior:smooth}
.aa-bar{position:fixed;left:14px;bottom:14px;z-index:9999;display:flex;gap:6px;font:500 13px 'IBM Plex Mono',ui-monospace,monospace}
.aa-bar a{display:inline-block;padding:8px 14px;border-radius:999px;background:rgba(20,26,24,.86);border:1px solid #2e3934;color:#ede9dc!important;text-decoration:none!important;letter-spacing:.04em;-webkit-backdrop-filter:blur(6px);backdrop-filter:blur(6px);transition:color .5s ease,border-color .5s ease}
.aa-bar a:hover{color:#ff5fb0!important;border-color:#ff5fb0}
.aa-bar .aa-r{color:#a7afa8!important}
a{transition:color .5s ease}a:hover{color:#ff5fb0}
@media (prefers-reduced-motion:reduce){html{scroll-behavior:auto}}
@media print{.aa-bar{display:none}}</style>
<div class="aa-bar"><a href="/">← Andrew Amand&#948;</a><a class="aa-r" href="/arkhiv/#kolofon" title="Відреставровано у 2026">архів · 2026</a></div>
<script>document.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('.footer-14-back-to-top a');if(!a)return;e.preventDefault();scrollTo({top:0,behavior:matchMedia('(prefers-reduced-motion: reduce)').matches?'auto':'smooth'});});</script>
"""

def move(src, dst):
    if not os.path.exists(src):
        return
    if os.path.isdir(src):
        os.makedirs(dst, exist_ok=True)
        for name in os.listdir(src):
            move(os.path.join(src, name), os.path.join(dst, name))
        os.rmdir(src)
    else:
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        shutil.move(src, dst)

def main():
    if not os.path.isdir(SITE):
        sys.exit("webflow-mirror/andrew-amand.webflow.io not found")
    for h in HOSTS:
        move(os.path.join(SRC, h), os.path.join(ROOT, h))
    move(os.path.join(SITE, "index.html"), os.path.join(ROOT, "home-2025.html"))
    pages = []
    for dirpath, _, files in os.walk(SITE):
        for f in files:
            rel = os.path.relpath(os.path.join(dirpath, f), SITE)
            pages.append(rel)
    move(SITE, ROOT)
    shutil.rmtree(SRC, ignore_errors=True)
    pages.append("home-2025.html")
    for rel in pages:
        if not rel.endswith(".html"):
            continue
        p = os.path.join(ROOT, rel)
        t = open(p, encoding="utf-8").read()
        for h in HOSTS:
            t = re.sub(r'(?:\.\./)*' + re.escape(h) + '/', '/' + h + '/', t)
        t = re.sub(r'(["\'])(?:\.\./)*index\.html', r'\1/home-2025.html', t)
        if MARK not in t:
            t = re.sub(r'(<body[^>]*>)', lambda m: m.group(1) + BAR, t, count=1)
        open(p, "w", encoding="utf-8").write(t)
    print(f"flattened {len(pages)} files")

if __name__ == "__main__":
    main()
