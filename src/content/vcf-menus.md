---
title: VCF menus
category: Under the hood
order: 4
summary: Why SafeBrowser's home menu is made of contact cards, and how that works.
---
The SafeBrowser home menu and several sub-menus are built from **VCF contact cards**, the same format your Contacts app uses.

## How it works

1. For every menu entry, the Shortcut writes a small contact card (VCF) with three things: a **name** (the entry title, for example *Your URLs*), a short **description** (*12 saved sites*) and a **photo**, which is the icon embedded as Base64.
2. All cards together form one VCF text.
3. Shortcuts shows the cards as a list, the way contacts look: an icon, a title and a subtitle per row.
4. The entry you tap tells the Shortcut what to do next.

## Why contact cards?

- They are the only native Shortcuts list that shows **an icon plus two lines of text** per entry.
- They open **instantly**, faster than an [HTML page](html-pages.html).
- They look familiar, like a real iOS menu.

SafeBrowser uses HTML only where a menu isn't enough, for example for editors, progress bars and the 6.0 login page.

## See also

- [Icon menus and HTML pages](icon-menus.html): when these arrived (version 5)
- [How SafeBrowser works](architecture.html)
