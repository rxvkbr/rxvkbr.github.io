#!/usr/bin/env python3
"""Build the hub (index.html) and the archive (arkhiv/index.html)
from projects.json and the archived Webflow pages. Run from the repo root."""
import html, json, os, re

ROOT = os.getcwd()
# Puzzle levels stay unlisted, as they were on Webflow.
HIDDEN = re.compile(r"whimsy|^404\.html$")
SOCIAL = [
    ("SoundCloud", "https://soundcloud.com/andrew-amand-763655141"),
    ("Instagram", "https://www.instagram.com/xvrbrk"),
    ("LinkedIn", "https://www.linkedin.com/in/andrew-amand/"),
    ("X", "https://x.com/xvrbrk"),
]
HEAD = """<!DOCTYPE html>
<html lang="uk">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="icon" href="/cdn.prod.website-files.com/68601bde9180f520beaa654a/686459ee2c19930200289d3c_intro%20for%20Beginners%20with%20a%20hint%20of%20pink%200.125x.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Aboreto&family=Gotu&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/site.css">
</head>
<body>
"""
FOOT = """<footer class="foot">
<nav>{social}</nav>
<p>Сторінки першої версії сайту перенесено з Webflow у грудні 2026.</p>
</footer>
</body>
</html>
"""

def esc(s):
    return html.escape(s or "", quote=True)

def social():
    return " · ".join(f'<a href="{u}" rel="me noopener">{n}</a>' for n, u in SOCIAL)

def page_title(path):
    t = open(path, encoding="utf-8").read()
    m = re.search(r"<title>(.*?)</title>", t, re.S)
    return html.unescape(m.group(1).strip()) if m else os.path.basename(path)

def card(p):
    code = f'<a class="code" href="{esc(p["code"])}">код на GitHub →</a>' if p.get("code") else ""
    return f"""<article class="card">
<span class="kind">{esc(p["kind"])}</span>
<h3><a href="{esc(p["url"])}">{esc(p["title"])}</a></h3>
<p>{esc(p["text"])}</p>
<p class="en" lang="en">{esc(p.get("en"))}</p>
{code}
</article>"""

def hub():
    data = json.load(open("projects.json", encoding="utf-8"))
    cards = "\n".join(card(p) for p in data["projects"])
    body = f"""<header class="hero">
<img class="logo" src="/cdn.prod.website-files.com/68601bde9180f520beaa654a/6860327e40683d4996fc8d5b_andrew-amand-logo.png" alt="">
<h1>Andrew Amand</h1>
<p class="motto">temet nosce</p>
<p class="lead">Психолінгвістика, тексти, музика і застосунки. Усе, над чим я зараз працюю, зібрано тут.</p>
<nav class="quick"><a href="/arkhiv/">Архів текстів</a> <a href="/cv-reziume">CV / Резюме</a> <a href="/home-2025">Сайт 2025</a></nav>
</header>
<main>
<h2>Проєкти</h2>
<section class="grid">
{cards}
</section>
</main>
"""
    out = HEAD.format(title="Andrew Amand", desc="Andrew Amand: проєкти, тексти і архів сайту.") + body + FOOT.format(social=social())
    open("index.html", "w", encoding="utf-8").write(out)

def archive():
    groups = [
        ("Психолінгвістика українською", "psyholingvistyka"),
        ("Psycholinguistics in English", "psycholinguistics"),
        ("Інші сторінки", ""),
    ]
    parts = []
    for name, folder in groups:
        d = os.path.join(ROOT, folder)
        files = sorted(f for f in os.listdir(d) if f.endswith(".html") and not HIDDEN.search(f))
        if not folder:
            files = [f for f in files if f not in ("index.html",)]
        items = []
        for f in files:
            href = "/" + (folder + "/" if folder else "") + f[:-5]
            items.append((page_title(os.path.join(d, f)), href))
        items.sort(key=lambda x: x[0].lower())
        lis = "\n".join(f'<li><a href="{esc(h)}">{esc(t)}</a></li>' for t, h in items)
        parts.append(f"<section><h2>{esc(name)}</h2>\n<ul class=\"list\">\n{lis}\n</ul></section>")
    body = """<header class="hero small">
<p><a href="/">← Andrew Amand</a></p>
<h1>Архів</h1>
<p class="lead">Тексти, статті й фото з першої версії сайту (2025), без змін.</p>
</header>
<main>
""" + "\n".join(parts) + "\n</main>\n"
    os.makedirs("arkhiv", exist_ok=True)
    out = HEAD.format(title="Архів · Andrew Amand", desc="Тексти та статті з першої версії сайту Andrew Amand.") + body + FOOT.format(social=social())
    open("arkhiv/index.html", "w", encoding="utf-8").write(out)

if __name__ == "__main__":
    hub()
    archive()
    print("built index.html and arkhiv/index.html")
