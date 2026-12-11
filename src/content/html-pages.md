---
title: HTML pages
category: Under the hood
order: 2
summary: How the Shortcut builds and shows its own HTML screens, for example the SquareOpener editor.
---
Some SafeBrowser screens are real web pages that the Shortcut **writes itself**, every time it shows them. Examples: the SquareOpener editor, the login and profile page in 6.0, and progress screens.

## How a page is put on screen

1. **Template.** The Shortcut holds the full HTML, CSS and JavaScript of the page in a *Text* action.
2. **Data goes in.** Shortcut variables are placed directly into that text. The SquareOpener editor, for example, contains a line like
   ``let squareopener_income_data = String.raw`…your saved sites…`;``
   Shortcuts fills in your saved sites where the variable sits, so the page starts with your current list.
3. **Encode.** The finished text is Base64-encoded. That way characters like quotes, `#`, `%` or `§` can't break anything.
4. **Turn it into a URL.** The Shortcut puts `data:text/html;base64,` in front of it. The whole page now lives inside one URL; there is no server and no file.
5. **Open.** The Shortcut opens that URL and the page appears.

## Getting data back

A web page can't save files or talk to the Shortcut directly. It sends its result back by opening a special `shortcuts://` link. That is the **[HTML callback](html-callback.html)**.

## Good to know

- Because the page is built fresh each time, it always shows the newest data.
- Very large pages make the Base64 URL long, which can feel slow. Not encoding every page in Base64 is on the [roadmap](roadmap.html).
- The page has no internet access to private data and no access to your files; everything it knows came from the Shortcut in step 2.
