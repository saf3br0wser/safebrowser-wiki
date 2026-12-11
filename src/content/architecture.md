---
title: How SafeBrowser works
category: Under the hood
order: 1
icon: plugins
summary: The building blocks behind SafeBrowser: Shortcuts, VCF menus, HTML pages and a few online services.
---
SafeBrowser is one Apple Shortcut, but it is built from several layers. Each layer does the job it is best at, so the whole thing feels like a single app.

## The layers

| Layer | What it does |
|---|---|
| **Apple Shortcuts** | The brain: flow control, files, navigation, native actions |
| **[VCF menus](vcf-menus.html)** | Fast menus with icons, for example the home menu |
| **[HTML pages](html-pages.html)** | Rich screens that menus can't do: editors, progress bars, login, settings |
| **Show web page** | Opens the websites you visit, in the [square view](square-view.html) |
| **Files / iCloud Drive** | Stores your sites, name and settings |
| **GitHub** | Version check, news, Ranked settings |
| **Supabase** | Shared [Trending URLs](trending-urls.html) data (6.0) |
| **PostHog** | Count of active devices (6.0) |

## How a typical action flows

1. You run SafeBrowser. The Shortcut reads your saved data from the Files app.
2. It shows the home menu as a [VCF menu](vcf-menus.html).
3. You pick an entry. Simple things happen right inside the Shortcut, for example opening a site.
4. Complex screens are shown as an [HTML page](html-pages.html). When you are done there, the page sends the result back with the [HTML callback](html-callback.html), and the Shortcut saves it.

## Why this design?

Shortcuts can't draw custom screens by itself, and an HTML page can't save files or run actions. Together they cover each other's gaps: **Shortcuts does the work, HTML does the interface**.
