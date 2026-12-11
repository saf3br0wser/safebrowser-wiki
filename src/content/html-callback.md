---
title: HTML callback
category: Under the hood
order: 3
summary: How an HTML page hands its result back to the Shortcut through a shortcuts:// link, step by step.
---
An [HTML page](html-pages.html) can't save anything by itself. When you tap **Save** (or Create, or Done), the page opens a special link that **starts SafeBrowser again and passes the result to it**. This hand-off is the callback.

## The link

```
shortcuts://run-shortcut?name=SafeBrowser&input=text&text=PAYLOAD
```

| Part | Meaning |
|---|---|
| `shortcuts://run-shortcut` | Apple's URL scheme to run a shortcut |
| `name=SafeBrowser` | Which shortcut to run |
| `input=text` | The input is plain text |
| `text=PAYLOAD` | The text itself, URL-encoded with `encodeURIComponent` |

`input=text&text=…` is Apple's documented form. Earlier pages put the data straight into `input=`, which is not an official input mode and could make a button seem to do nothing.

## The payload: PREFIX§DATA

The text always starts with a **four-letter prefix** that says what kind of data follows. The parts are separated by the `§` sign:

```
SQRO§[{"url":"wikipedia.org", …}, …]
```

| Prefix | Sent by | Carries |
|---|---|---|
| `SQRO` | SquareOpener editor | Your saved sites |
| `SBTD` | Trending scanner (6.0) | The Trending sites that load on your iPad, with their click counts |
| `SBLN` | Login / profile page (6.0) | The new or chosen profile |
| `SBIC` | Login page, first start (6.0) | A request to search iCloud Drive for profiles |
| `SBST` | Settings (planned) | Settings changes, once Settings becomes an HTML page |

If the data itself is JSON that might contain a `§`, the page writes it as `\u00a7` first. JSON still reads it as `§`, but the Shortcut only splits at the real separator.

## In the page (JavaScript)

```js
function save(rows) {
  const payload = "SQRO§" + JSON.stringify(rows).replace(/§/g, "\\u00a7");
  location.assign(
    "shortcuts://run-shortcut?name=SafeBrowser&input=text&text=" +
    encodeURIComponent(payload)
  );
}
```

The newer pages also show a small "Opening SafeBrowser…" screen with a **Try again** link, in case iOS doesn't switch over by itself.

## In the Shortcut

1. **Get the input** the Shortcut was started with.
2. **Split** it at `§`.
3. Take **item 1** as the prefix (for example `SQRO`).
4. An **If** block per prefix decides what happens: save the sites, store Trending results, create the profile, and so on.
5. Items 2, 3 … are the data for that branch.

## Limits and rules

- **Size.** Everything travels inside one URL. Very large data (many sites with icons) can hit length limits, so pages send only what is needed.
- **No secrets in the link.** A URL can show up in places like history or logs, so passwords must never be sent through it unprotected.
- **One format for all pages.** Every page should use `input=text&text=` and encode the whole payload the same way, so all hand-offs behave alike.

## See also

- [HTML pages](html-pages.html): how the page got on screen in the first place
- [How SafeBrowser works](architecture.html)
