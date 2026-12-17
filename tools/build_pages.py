#!/usr/bin/env python3
"""Build the hub (index.html) and the archive (arkhiv/index.html)
from projects.json and the archived Webflow pages. Run from the repo root.
2026 redesign: the hub matches the new home page; the archive keeps the
2025 structure and title, restored in the new style."""
import html, json, os, re

ROOT = os.getcwd()
HOME = "https://andrew-amand.webflow.io/"
CV = "https://andrew-amand.webflow.io/cv-reziume"
# Puzzle levels stay unlisted, as they were on Webflow.
HIDDEN = re.compile(r"whimsy|^404\.html$")
SOCIAL = [
    ("SoundCloud", "https://soundcloud.com/andrew-amand-763655141"),
    ("Instagram", "https://www.instagram.com/xvrbrk"),
    ("LinkedIn", "https://www.linkedin.com/in/andrew-amand/"),
    ("X", "https://x.com/xvrbrk"),
    ("GitHub", "https://github.com/rxvkbr"),
]
HEAD = """<!DOCTYPE html>
<html lang="uk">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="#141a18">
<link rel="icon" href="/cdn.prod.website-files.com/68601bde9180f520beaa654a/686459ee2c19930200289d3c_intro%20for%20Beginners%20with%20a%20hint%20of%20pink%200.125x.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Aboreto&family=Gotu&family=Cormorant+Garamond:ital,wght@0,500;0,600;1,500&family=IBM+Plex+Sans:wght@400;600&family=IBM+Plex+Mono:wght@400;500&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/site.css">
<script src="/assets/site.js" defer></script>
</head>
<body class="{cls}" id="top">
<header class="top"><a class="logo" href="{home}" aria-label="Andrew Amand"><img src="/assets/logo-v3.png" alt="Andrew Amand"></a>
<nav class="lang"><a href="#" data-lang="uk">УКР</a><a href="#" data-lang="en">ENG</a></nav></header>
"""
FOOT = """<footer class="foot"><div class="row">
<nav>{social}</nav>
<a class="sig" href="#top" aria-label="Нагору"><img src="/assets/signature-v3.png" alt="Підпис"></a>
</div>
<small data-en="Written together with Claude. December 2026.">Написано разом із Claude. Грудень 2026.</small>
</footer>
<a class="up" href="#top" data-en="Back to top">Нагору</a>
</body>
</html>
"""

def esc(s):
    return html.escape(s or "", quote=True)

def social():
    return "".join(f'<a href="{u}" rel="me noopener">{n}</a>' for n, u in SOCIAL)

def page_title(path):
    t = open(path, encoding="utf-8").read()
    m = re.search(r"<title>(.*?)</title>", t, re.S)
    return html.unescape(m.group(1).strip()) if m else os.path.basename(path)

def card(p):
    code = f'<a class="code" href="{esc(p["code"])}">GitHub ↗</a>' if p.get("code") else ""
    cls = "card okop" if p.get("okop") else "card"
    return f"""<article class="{cls}">
<div class="kind">{esc(p["kind"])}</div>
<h3><a class="stretch" href="{esc(p["url"])}">{esc(p["title"])}</a></h3>
<p>{esc(p["text"])}</p>
<p class="en" lang="en">{esc(p.get("en"))}</p>
<div class="more" data-en="Open →">Відкрити →</div>
{code}
</article>"""

def hub():
    data = json.load(open("projects.json", encoding="utf-8"))
    cards = "\n".join(card(p) for p in data["projects"])
    articles = "\n".join(card(p) for p in data.get("articles", []))
    body = f"""<main class="wrap">
<section class="hero">
<div class="motto">temet nosce</div>
<h1 class="name"><span class="n">Андрій Аман</span><span class="delta">δ</span></h1>
<p class="lead" data-en="A psycholinguistics researcher's workshop: every project here is part of one study, a psychiatry of code and technology. Sources, live builds and the 2025 archive.">Майстерня дослідника-психолінгвіста: кожен проєкт тут є частиною одного дослідження, психіатрії коду і технологій. Коди, живі збірки і архів 2025 року.</p>
<nav class="actions"><a class="btn" href="{HOME}" data-en="Home page">Головна сторінка</a><a class="ghost" href="{CV}">CV</a><a class="ghost" href="#statti" data-en="Articles">Статті</a><a class="ghost" href="/arkhiv/" data-en="Archive">Архів</a></nav>
</section>
<div class="label" data-en="Projects · December 2026">Проєкти · грудень 2026</div>
<h2 class="h2" data-en="What I'm working on">Над чим я працюю</h2>
<section class="grid">
{cards}
</section>
<div class="label" id="statti" data-en="Articles">Статті</div>
<h2 class="h2" data-en="Research and essays">Дослідження й статті</h2>
<section class="grid">
{articles}
</section>
</main>
"""
    out = HEAD.format(title="Andrew Amandδ · проєкти", desc="Андрій Аманд: проєкти дослідника-психолінгвіста, код на GitHub і архів сайту 2025 року.", cls="hub", home=HOME) + body + FOOT.format(social=social())
    open("index.html", "w", encoding="utf-8").write(out)

def archive():
    groups = [
        ("Психолінгвістика українською", "Psycholinguistics in Ukrainian", "psyholingvistyka"),
        ("Psycholinguistics in English", "Psycholinguistics in English", "psycholinguistics"),
        ("Інші сторінки", "Other pages", ""),
    ]
    parts = []
    for name, name_en, folder in groups:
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
        parts.append(f'<section><h2><span data-en="{esc(name_en)}">{esc(name)}</span><span class="count">{len(items)}</span></h2>\n<ul class="list">\n{lis}\n</ul></section>')
    body = """<main class="wrap">
<section class="hero">
<a class="stamp" href="#kolofon" data-en="restored · 2026">відреставровано · 2026</a>
<h1 data-en="Archive">Архів</h1>
<p class="lead" data-en="Texts, articles and photos from the first version of the site (2025), unchanged. Only the frame is new.">Тексти, статті й фото з першої версії сайту (2025), без змін. Нова лише рамка.</p>
</section>
""" + "\n".join(parts) + """
<aside class="colophon" id="kolofon"><span data-en="Restoration: пан Клоденко, class of 2026. The 2025 structure and texts are kept as they were.">Реставрація: пан Клоденко, випуск 2026 року. Структуру і тексти 2025 року збережено як були.</span><a href="/"><img src="/assets/signature-v3.png" alt="Підпис"></a></aside>
</main>
"""
    os.makedirs("arkhiv", exist_ok=True)
    out = HEAD.format(title="Архів · Andrew Amandδ", desc="Тексти та статті з першої версії сайту Андрія Аманда, 2025.", cls="archive", home="/") + body + FOOT.format(social=social())
    open("arkhiv/index.html", "w", encoding="utf-8").write(out)

if __name__ == "__main__":
    hub()
    archive()
    print("built index.html and arkhiv/index.html")
