"""Builds the SafeBrowser wiki (wiki.safebrowser.website) from src/content/*.md into the repo root.

    uv run --with markdown python src/build.py

Each article is a Markdown file with a small front matter block:
    title, category, order, summary, and optionally icon, since (first version), status (Available/Planned/Future).
"""
import datetime
import html
import json
import re
from pathlib import Path

import markdown

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "src"
CATS = ["Overview", "Getting started", "Features", "Versions", "Privacy and data", "Under the hood", "Help"]
CAT_ICON = {"Getting started": "addurl", "Features": "pages", "Versions": "update", "Privacy and data": "password", "Help": "settings", "Overview": "true", "Under the hood": "plugins"}
REPO = "https://github.com/saf3br0wser/safebrowser-wiki"
TODAY = datetime.date.today().strftime("%-d %B %Y")
MARK = '<svg class="mark" viewBox="0 0 64 64" aria-hidden="true"><rect width="64" height="64" rx="16" fill="#30C963"/><circle cx="27" cy="27" r="13" fill="none" stroke="#fff" stroke-width="5.5"/><path d="M36.5 36.5 48 50" stroke="#fff" stroke-width="5.5" stroke-linecap="round"/></svg>'

# version data (kept in step with safebrowser.website/versions.html)
VCOLS = ["1.x", "2.x", "3.x", "4.x", "5.3.2", "6.0", "7.0"]
Y, N = True, False
VROWS = [
    ("Browse any website", [Y, Y, Y, Y, Y, Y, Y]),
    ("Automatic update check", [Y, Y, Y, Y, Y, Y, Y]),
    ("SquareOpener", [N, Y, Y, Y, Y, Y, Y]),
    ("Saved sites", ["", "2", "2", "5", "Unlimited", "Unlimited", "Unlimited"]),
    ("Express URLs and Google search", [N, Y, Y, Y, Y, Y, Y]),
    ("English and German", [N, N, Y, Y, N, N, Y]),
    ("SafeBrowser News", [N, N, N, Y, Y, Y, Y]),
    ("FastOpener built in", [N, N, N, N, Y, Y, Y]),
    ("Icon menus and HTML pages", [N, N, N, N, Y, Y, Y]),
    ("Ranked points and levels", [N, N, N, N, Y, Y, Y]),
    ("Start time", ["", "", "", "8.1 s", "2.2 s", "", ""]),
    ("Minimum iOS / iPadOS", ["", "", "", "", "26", "15", ""]),
    ("Profiles with their own storage", [N, N, N, N, N, Y, Y]),
    ("iCloud Drive storage", [N, N, N, N, N, Y, Y]),
    ("Trending URLs", [N, N, N, N, N, Y, Y]),
    ("New start screen and Settings page", [N, N, N, N, N, Y, Y]),
    ("Plugins", [N, N, N, N, N, N, Y]),
    ("SafeBrowser Chat", [N, N, N, N, N, N, Y]),
]
VERS = [
    ("1.x", "", "The beginning", "One shortcut that opens any website, and checks for updates by itself."),
    ("2.x", "", "The square", "SquareOpener arrives: sites open in a small square that closes with a tap outside. Express URLs for quick searches."),
    ("3.x", "", "Two languages", "A friendlier SquareOpener menu, and SafeBrowser speaks English and German."),
    ("4.x", "", "A new face", "The green magnifier logo, SafeBrowser News and room for 5 saved sites."),
    ("5.3.2", "cur", "Fast and complete", "FastOpener built in, icon menus and HTML pages, Ranked levels, unlimited sites, and it starts almost four times faster."),
    ("6.0", "plan", "Everyone gets a profile", "Profiles with their own storage, iCloud Drive, Trending URLs tested on your iPad, a new start screen and Settings page. Runs on iOS 15 and later."),
    ("7.0", "future", "Open up", "Plugins, SafeBrowser Chat to share sites with friends, and more languages."),
]
ROAD = [("now", "6.0 Alpha · now", ["Profiles with their own storage", "New start screen", "Trending sites tested on your iPad"]),
        ("", "6.0 Beta", ["A new look for every screen", "Settings on one page", "All profile data in one file"]),
        ("", "6.0 Release", ["Save sites from the Share Sheet", "A clearer update screen", "New icons"]),
        ("", "7.0", ["Plugins", "SafeBrowser Chat to share sites", "More languages", "A switch that turns off all online features"])]


def icon(name, cls="ic"):
    if not name:
        return ""
    return (f'<picture><source srcset="assets/icons/{name}-dark.png" media="(prefers-color-scheme: dark)">'
            f'<img class="{cls}" src="assets/icons/{name}.png" alt="" loading="lazy"></picture>')


def parse(path):
    text = path.read_text(encoding="utf-8")
    m = re.match(r"---\n(.*?)\n---\n(.*)", text, re.S)
    meta = dict(line.split(": ", 1) for line in m.group(1).splitlines() if ": " in line)
    meta["order"] = int(meta.get("order", 99))
    meta["slug"] = path.stem
    meta["md"] = m.group(2)
    return meta


arts = sorted((parse(p) for p in (SRC / "content").glob("*.md")), key=lambda a: (CATS.index(a["category"]), a["order"]))
by_slug = {a["slug"]: a for a in arts}


def status_tag(a):
    s = a.get("status", "")
    if not s:
        return ""
    cls = {"Available": "ok", "Planned": "plan", "Future": "fut"}.get(s, "")
    label = {"Available": "Available", "Planned": "Coming in " + a.get("since", ""), "Future": "Planned for " + a.get("since", "")}.get(s, s)
    return f'<span class="tag {cls}">{label}</span>'


def cards():
    out = []
    for c in CATS[1:]:
        items = [a for a in arts if a["category"] == c][:6]
        links = "".join(f'<li><a href="{a["slug"]}.html">{html.escape(a["title"])}</a></li>' for a in items)
        out.append(f'<div class="card">{icon(CAT_ICON[c])}<h3>{c}</h3><ul>{links}</ul></div>')
    return '<div class="cards">' + "".join(out) + "</div>"


def versions():
    TAG = {"cur": ' <span class="tag ok">Newest</span>', "plan": ' <span class="tag plan">In development</span>', "future": ' <span class="tag fut">Future</span>'}
    rows = "".join(f'<li class="{c}"><span class="vnum">{v}</span><div><b>{n}</b>{TAG.get(c, "")}<p>{d}</p></div></li>'
                   for v, c, n, d in VERS)
    return f'<ol class="vlist">{rows}</ol>'


def vtable():
    head = "".join(f"<th>{c}</th>" for c in VCOLS)
    def cell(v):
        if v is True: return '<td class="y" aria-label="yes">✓</td>'
        if v is False: return '<td class="n" aria-label="no">–</td>'
        return f"<td>{v}</td>"
    body = "".join(f'<tr><th scope="row">{n}</th>' + "".join(cell(v) for v in vals) + "</tr>" for n, vals in VROWS)
    return f'<div class="tscroll"><table class="vt"><thead><tr><th></th>{head}</tr></thead><tbody>{body}</tbody></table></div>'


def roadmap():
    return '<ol class="road">' + "".join(f'<li class="{c}"><b>{t}</b><ul>' + "".join(f"<li>{x}</li>" for x in items) + "</ul></li>" for c, t, items in ROAD) + "</ol>"


BLOCKS = {"cards": cards, "versions": versions, "vtable": vtable, "roadmap": roadmap}


def render(a):
    md = markdown.Markdown(extensions=["tables", "def_list", "toc", "sane_lists", "fenced_code"], extension_configs={"toc": {"toc_depth": "2-2"}})
    body = md.convert(re.sub(r"\{\{(\w+)\}\}", lambda m: f"<div>BLOCK_{m.group(1)}</div>", a["md"]))
    body = re.sub(r"<div>BLOCK_(\w+)</div>", lambda m: BLOCKS[m.group(1)](), body)
    body = re.sub(r"<p><em>(This article is a stub[^<]*|Details will follow[^<]*)</em></p>", r'<p class="stub">\1</p>', body)
    return body, md.toc_tokens


def sidebar(cur):
    out = []
    for c in CATS:
        items = "".join(f'<li><a href="{a["slug"]}.html"{" aria-current=page" if a["slug"] == cur else ""}>{html.escape(a["title"])}</a></li>'
                        for a in arts if a["category"] == c)
        out.append(f'<div class="sgrp"><h4>{c}</h4><ul>{items}</ul></div>')
    return "".join(out)


def infobox(a):
    if not (a.get("since") or a.get("icon")):
        return ""
    rows = []
    if a.get("status"): rows.append(("Status", status_tag(a)))
    if a.get("since"): rows.append(("Since" if a.get("status") == "Available" else "Version", f'<a href="version-history.html">{a["since"]}</a>'))
    rows.append(("Category", a["category"]))
    trs = "".join(f"<tr><th>{k}</th><td>{v}</td></tr>" for k, v in rows)
    return f'<aside class="infobox">{icon(a.get("icon"), "ibic")}<b>{html.escape(a["title"])}</b><table>{trs}</table></aside>'


def page(a, body, toc, prev, nxt):
    t = html.escape(a["title"])
    full = "SafeBrowser Wiki" if a["slug"] == "index" else f"{t} · SafeBrowser Wiki"
    toc_html = ""
    if len(toc) >= 2:
        toc_html = '<nav class="toc" aria-label="On this page"><b>On this page</b>' + "".join(f'<a href="#{x["id"]}">{html.escape(x["name"])}</a>' for x in toc) + "</nav>"
    pn = ""
    if prev or nxt:
        pn = '<nav class="pn">' + (f'<a class="prev" href="{prev["slug"]}.html"><small>Previous</small>{html.escape(prev["title"])}</a>' if prev else "<span></span>") + \
             (f'<a class="next" href="{nxt["slug"]}.html"><small>Next</small>{html.escape(nxt["title"])}</a>' if nxt else "") + "</nav>"
    crumb = "" if a["slug"] == "index" else f'<p class="crumb"><a href="index.html">Wiki</a> › {a["category"]}</p>'
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{full}</title>
<meta name="description" content="{html.escape(a['summary'])}">
<meta property="og:title" content="{full}">
<meta property="og:description" content="{html.escape(a['summary'])}">
<meta name="theme-color" content="#F2F7F3" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#0E1118" media="(prefers-color-scheme: dark)">
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Lexend:wght@300;400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="wiki.css?v={VER_CSS}">
</head>
<body>
<header class="top">
  <button class="sbtn" aria-label="Show all articles" aria-expanded="false"><svg viewBox="0 0 24 24"><path d="M4 7h16M4 12h16M4 17h16"/></svg></button>
  <a class="brand" href="index.html">{MARK}<span>SafeBrowser <em>Wiki</em></span></a>
  <div class="search"><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="10.5" cy="10.5" r="6.5"/><path d="M15.5 15.5l5 5"/></svg><input id="q" type="search" placeholder="Search the wiki" autocomplete="off" aria-label="Search the wiki"><div class="res" id="res" role="listbox" hidden></div></div>
  <a class="site" href="https://safebrowser.website">safebrowser.website ↗</a>
</header>
<div class="layout">
  <aside class="side" id="side">{sidebar(a["slug"])}</aside>
  <main class="art">
    {crumb}
    <h1>{icon(a.get("icon"), "hic")}{t}</h1>
    <p class="lead">{html.escape(a["summary"])}</p>
    {infobox(a)}
    {toc_html}
    <div class="body">{body}</div>
    {pn}
    <footer class="afoot"><span>Last updated {TODAY}</span><a href="{REPO}/blob/main/src/content/{a["slug"]}.md">Suggest an edit on GitHub</a></footer>
  </main>
</div>
<footer class="foot"><p>SafeBrowser Wiki · Created by SlushHryha · <a href="https://safebrowser.website">safebrowser.website</a> · <a href="mailto:info@safebrowser.website">info@safebrowser.website</a></p><p class="legal">Not affiliated with, endorsed by or connected to Apple Inc. Apple, iPhone, iPad, iOS, iPadOS, iCloud and Shortcuts are trademarks of Apple Inc.</p></footer>
<script src="wiki.js?v={VER_JS}"></script>
</body>
</html>
"""


def ver(name):
    import hashlib
    return hashlib.sha1((SRC / name).read_bytes()).hexdigest()[:8]


VER_CSS, VER_JS = ver("wiki.css"), ver("wiki.js")
(ROOT / "wiki.css").write_bytes((SRC / "wiki.css").read_bytes())
(ROOT / "wiki.js").write_bytes((SRC / "wiki.js").read_bytes())
index = []
for i, a in enumerate(arts):
    body, toc = render(a)
    prev = arts[i - 1] if i > 0 else None
    nxt = arts[i + 1] if i + 1 < len(arts) else None
    (ROOT / f"{a['slug']}.html").write_text(page(a, body, toc, prev, nxt), encoding="utf-8")
    text = re.sub(r"<[^>]+>", " ", body)
    index.append({"s": a["slug"], "t": a["title"], "c": a["category"], "d": a["summary"], "x": re.sub(r"\s+", " ", html.unescape(text)).strip()[:1500]})
(ROOT / "search.json").write_text(json.dumps(index, ensure_ascii=False), encoding="utf-8")
(ROOT / "404.html").write_text(page({"slug": "404", "title": "Page not found", "category": "Help", "summary": "This page doesn't exist (yet).", "md": ""},
                                    '<p>Try the search above, or go back to the <a href="index.html">Main Page</a>.</p>', [], None, None).replace('href="', 'href="/').replace('href="/http', 'href="http').replace('href="/#', 'href="#').replace('href="/mailto', 'href="mailto').replace('src="', 'src="/').replace('srcset="', 'srcset="/'), encoding="utf-8")
print("built", len(arts), "articles")
