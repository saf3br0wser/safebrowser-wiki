"""One-time seed: writes the first wiki articles as Markdown into src/content/.
Edit the .md files afterwards; this script is kept only as a record of the first version."""
from pathlib import Path

OUT = Path(__file__).parent / "content"
OUT.mkdir(exist_ok=True)

A = {}

A["index"] = ("Main Page", "Overview", 0, "", "", "", "The free SafeBrowser wiki: everything about the browser built from Apple Shortcuts.", """
**SafeBrowser** is a free browser for iPad and iPhone, built entirely as one Apple Shortcut. It keeps your favourite sites one tap away, opens pages in a small square you close with a tap outside it, and takes you back to the app you were using.

This wiki explains every feature, every version and every setting, and helps when something doesn't work.

{{cards}}

## Current version

SafeBrowser **5.3.2** is the newest version. It runs on iOS and iPadOS 26 or later. Version **6.0** is in development and will run on iOS and iPadOS 15 or later. See [Version history](version-history.html) and the [Roadmap](roadmap.html).

## New here?

1. Read [What is SafeBrowser?](what-is-safebrowser.html)
2. Check the [System requirements](system-requirements.html)
3. Follow the [Installation](installation.html) guide
""")

A["what-is-safebrowser"] = ("What is SafeBrowser?", "Overview", 1, "", "", "", "SafeBrowser is a browser made from one Apple Shortcut, designed for quick visits on the iPad.", """
SafeBrowser is not an App Store app. It is one **Apple Shortcut** that behaves like an app. You add it from an iCloud link and it runs inside Apple's free Shortcuts app.

## The idea

Safari is made for long browsing sessions with many tabs. SafeBrowser is made for quick visits: open a site, use it, close it, and carry on with what you were doing.

- Your saved sites sit in one numbered list: [SquareOpener](squareopener.html).
- Pages open in a small [square](square-view.html) on top of your current screen. One tap outside closes it.
- [FastOpener](fastopener.html) takes you back to the app you were using.
- Quick one-off searches go through [Express URLs](express-urls.html).

## Facts

| | |
|---|---|
| Type | Apple Shortcut |
| Price | Free, no account, no ads |
| Newest version | 5.3.2 |
| Needs | iOS or iPadOS 26 (6.0: 15 or later) |
| Designed for | iPad first, works on iPhone |
| Created by | SlushHryha |
| Website | [safebrowser.website](https://safebrowser.website) |
""")

A["glossary"] = ("Glossary", "Overview", 2, "", "", "", "Short explanations of the words used in SafeBrowser and this wiki.", """
**Shortcut**
: A small program made in Apple's Shortcuts app. SafeBrowser is one large Shortcut.

**iCloud link**
: The link that adds a Shortcut to your library. SafeBrowser is shared through one.

**Square view**
: The small window in which SafeBrowser opens websites. See [Square view](square-view.html).

**Saved sites / Your URLs**
: Your personal list of websites in [SquareOpener](squareopener.html).

**Express URL**
: An address or search you open once without saving it. See [Express URLs](express-urls.html).

**FastOpener**
: The feature that remembers the app you came from. See [FastOpener](fastopener.html).

**Profile**
: From 6.0, a separate SafeBrowser for each person on a shared iPad. See [Profiles](profiles.html).

**Trending**
: From 6.0, the list of sites SafeBrowser users open most. See [Trending URLs](trending-urls.html).
""")

A["installation"] = ("Installation", "Getting started", 1, "addurl", "", "", "How to add SafeBrowser to your iPad or iPhone in about a minute.", """
You need nothing but the **Shortcuts** app, which is already on every iPhone and iPad.

## Steps

1. On your iPad or iPhone, open the [download page](https://safebrowser.website/download.html) and tap the download button.
2. The Shortcuts app opens and shows SafeBrowser. Tap **Add Shortcut**.
3. Run SafeBrowser by tapping its tile in Shortcuts. The first time, iOS asks whether SafeBrowser may use files and websites. Tap **Allow**, so it can save your sites.
4. SafeBrowser asks for your name. That is all it ever asks for. Then add your first site.

## From a computer

Open the [download page](https://safebrowser.website/download.html) on your Mac or PC. It shows a QR code: point your iPad's Camera at it and tap the link.

## Next

- [Home Screen and Siri](home-screen-and-siri.html)
- [SquareOpener](squareopener.html): save your first sites
""")

A["system-requirements"] = ("System requirements", "Getting started", 2, "", "", "", "Which iPads, iPhones and iOS versions can run SafeBrowser.", """
| SafeBrowser | iOS / iPadOS |
|---|---|
| 5.3.2 (now) | 26 or later |
| 6.0 (in development) | 15 or later |

Apple jumped from version 18 straight to 26 in 2025, so there are no versions 19 to 25.

## Find your version

Open **Settings › General › About**. The number next to iOS Version (or iPadOS Version) is what you need.

## iPad or iPhone?

SafeBrowser is designed for the iPad screen first. It also works on iPhone, but some screens are laid out for the bigger display.

## Not supported

Android, Windows and Mac can't run SafeBrowser, because Apple Shortcuts only exists on Apple devices. On a computer, the [download page](https://safebrowser.website/download.html) shows a QR code for your iPad instead.
""")

A["home-screen-and-siri"] = ("Home Screen and Siri", "Getting started", 3, "", "", "", "Start SafeBrowser like a normal app.", """
## Add to Home Screen

1. Open the **Shortcuts** app.
2. Touch and hold **SafeBrowser**.
3. Tap **Share**, then **Add to Home Screen**.

SafeBrowser now has its own icon and opens like any other app.

## Siri

Say **"Hey Siri, SafeBrowser"** to start it hands-free.
""")

A["updating"] = ("Updating", "Getting started", 4, "update", "1.x", "Available", "How SafeBrowser tells you about new versions.", """
SafeBrowser checks for a new version every time it starts. When there is one, it tells you and gives you the download link.

## How the check works

SafeBrowser downloads the newest version number from GitHub and compares it with your own. Nothing about you is sent. See [Connections](connections.html).

## Two SafeBrowser shortcuts?

After an update, Shortcuts sometimes keeps the old copy next to the new one. Delete the older one. Your saved sites stay in the SafeBrowser folder in the Files app.
""")

A["squareopener"] = ("SquareOpener", "Features", 1, "pages", "2.x", "Available", "Your favourite sites in one numbered list, opened with one tap.", """
SquareOpener is the heart of SafeBrowser: your favourite websites in one numbered list, called **Your URLs** in the menu. Open any of them with one tap.

## What it does

- Add, edit and delete sites in a simple list.
- Every site is checked before you save it, so typos are caught.
- Sites that can't be reached are marked **red** with a clear message.
- Sites open in the [square view](square-view.html).

## How many sites?

| Version | Saved sites |
|---|---|
| 2.x, 3.x | 2 |
| 4.x | 5 |
| 5.3.2 and later | Unlimited |

## See also

- [Express URLs](express-urls.html) for sites you only need once
- [Trending URLs](trending-urls.html) to discover popular sites (6.0)
""")

A["square-view"] = ("Square view", "Features", 2, "", "2.x", "Available", "The small window in which every site opens, closed with one tap outside it.", """
Every site opens in a small square on top of what you were doing. Done with it? Tap anywhere outside the square and it is gone.

- Opens over your current screen, no app switch.
- One tap outside the square closes it.
- Nothing stays open in Safari afterwards.
- Not saved to your browser history.

## Privacy note

The square keeps your **browser history** clean. Your school, work or internet provider can still see which sites you visit, as with any browser. See [Data storage](data-storage.html).

## Sites that don't open

Some websites refuse to be shown inside other apps. Those can't open in the square.
""")

A["express-urls"] = ("Express URLs", "Features", 3, "expresspage", "2.x", "Available", "Open an address or a Google search once, without saving it.", """
Need something just once? Choose **Express URLs** in the menu, type an address or a search, and SafeBrowser opens it straight away.

- Direct addresses (for example wikipedia.org) and Google searches.
- Nothing is added to your saved sites.
- Pages open in SafeBrowser's own viewer.

## See also

- [SquareOpener](squareopener.html) to save sites you use often
""")

A["fastopener"] = ("FastOpener", "Features", 4, "fastopener", "5.x", "Available", "Remembers the app you came from and takes you back with one tap.", """
Run SafeBrowser while you are still in another app, for example Notes, and tap **FastOpener**. SafeBrowser saves that app and shows a small banner. Use your iPad freely; one tap on the banner takes you back.

- Remembers the app you were using.
- A small banner offers the way back.
- Use your iPad freely in between.

## History

FastOpener existed as a separate helper before it was **built into SafeBrowser in version 5**.
""")

A["safebrowser-news"] = ("SafeBrowser News", "Features", 5, "news", "4.x", "Available", "News about SafeBrowser shown inside the Shortcut.", """
Since version 4.x, SafeBrowser can show **SafeBrowser News**: short announcements about the project, for example new versions.

*This article is a stub. You can help by adding more details.*
""")

A["ranked"] = ("Ranked", "Features", 6, "true", "5.x", "Available", "One point per site you open, twelve levels from Noob to Legend.", """
Version 5 added **Ranked**: one point for every site you open, and twelve levels from **Noob** to **Legend**.

*This article is a stub. You can help by adding more details.*
""")

A["icon-menus"] = ("Icon menus and HTML pages", "Features", 7, "", "5.x", "Available", "The icon-based menus and built-in HTML pages introduced in version 5.", """
Version 5 replaced plain text menus with **icon menus** and added **HTML pages** inside SafeBrowser, which made it look and feel more like an app.

*This article is a stub. You can help by adding more details.*
""")

A["settings"] = ("Settings", "Features", 8, "settings", "", "Available", "Where you change your name and storage.", """
Open **Settings** in the SafeBrowser menu to change your **name** and the **storage** options.

Version 6.0 brings a new Settings page that collects name, password, storage and statistics on one screen.
""")

A["trending-urls"] = ("Trending URLs", "Features", 9, "trending", "6.0", "Planned", "See which sites SafeBrowser users open most.", """
Coming in **6.0**: see which sites SafeBrowser users open most, and add the ones you like to your list.

- Ranked by how many people use each site.
- Tested on your own iPad, so you only see sites that load.
- Only site names (domains) are counted, never full addresses.

## Privacy

Trending uses Supabase to count domains, for example wikipedia.org. See [Connections](connections.html).
""")

A["profiles"] = ("Profiles", "Features", 10, "user", "6.0", "Planned", "Everyone on a shared iPad gets their own SafeBrowser.", """
Coming in **6.0**: brothers, sisters, parents, guests, everyone gets their own SafeBrowser on the same iPad.

- Separate sites, statistics and settings per profile.
- Store a profile on the iPad or in [iCloud Drive](icloud-drive.html).
- Optional password so others stay out of your profile.

In 5.3.2, everyone on one iPad shares the same saved sites.
""")

A["icloud-drive"] = ("iCloud Drive storage", "Features", 11, "", "6.0", "Planned", "Keep a profile in iCloud Drive instead of only on one device.", """
From **6.0**, a [profile](profiles.html) can be stored in iCloud Drive instead of only on the device. Until then, SafeBrowser keeps everything in its folder in the Files app on your device.
""")

A["plugins"] = ("Plugins", "Features", 12, "plugins", "7.0", "Future", "Add-ons that extend SafeBrowser.", """
Planned for **7.0**: plugins that add new abilities to SafeBrowser.

*Details will follow once 7.0 is designed.*
""")

A["safebrowser-chat"] = ("SafeBrowser Chat", "Features", 13, "", "7.0", "Future", "Share sites with friends.", """
Planned for **7.0**: SafeBrowser Chat, to share sites with friends.

*Details will follow once 7.0 is designed.*
""")

A["version-history"] = ("Version history", "Versions", 1, "", "", "", "Every SafeBrowser version from 1.x to 7.0 at a glance.", """
{{versions}}

## Feature comparison

{{vtable}}
""")

A["roadmap"] = ("Roadmap", "Versions", 2, "", "", "", "What is coming in 6.0 and 7.0.", """
{{roadmap}}

The full plan is public on [GitHub](https://github.com/saf3br0wser/SafeBrowser).
""")

A["data-storage"] = ("Data storage", "Privacy and data", 1, "", "", "", "Where SafeBrowser keeps your sites and your name.", """
SafeBrowser keeps your data **on your device**, in a SafeBrowser folder in the Files app: your saved sites, your name and your settings.

- No account, no email address, no phone number.
- From 6.0, a [profile](profiles.html) can also live in [iCloud Drive](icloud-drive.html).

## History

Sites opened in the [square view](square-view.html) are not saved to your browser history.
""")

A["connections"] = ("Connections", "Privacy and data", 2, "", "", "", "Every server SafeBrowser talks to, and what it sends.", """
| Server | Used for | Since | What is sent |
|---|---|---|---|
| raw.githubusercontent.com (GitHub) | [Update check](updating.html) | 1.x | Nothing about you |
| Supabase | [Trending URLs](trending-urls.html) | 6.0 | The domain of a site you open, never the full address |
| PostHog | Usage count | 6.0 | A random device ID and that SafeBrowser was opened. No sites, no names |

Like every request on the internet, each connection also reveals your IP address and the time to that server.

In 5.3.2, the update check is the only connection. Apple asks you before SafeBrowser contacts a server for the first time; tap **Always Allow** once and it won't ask again.
""")

A["deleting-safebrowser"] = ("Deleting SafeBrowser", "Privacy and data", 3, "", "", "", "How to remove SafeBrowser and everything it stored.", """
1. In the **Shortcuts** app, delete the SafeBrowser shortcut.
2. In the **Files** app, delete the SafeBrowser folder.
3. From 6.0: if you used iCloud Drive for a profile, delete that folder too.

That removes everything SafeBrowser stored.
""")

A["troubleshooting"] = ("Troubleshooting", "Help", 1, "", "", "", "Fixes for the most common problems.", """
## Nothing happens when I tap the download link

Open the link on an iPad or iPhone, not on a computer. Make sure the Shortcuts app is installed; if you deleted it, get it again for free from the App Store.

## SafeBrowser says my iOS is too old

Version 5.3.2 needs iOS or iPadOS 26. Update in **Settings › General › Software Update** if your device offers it. If your device stops at iOS 15 to 18, version 6.0 will support it. See [System requirements](system-requirements.html).

## I tapped "Don't Allow" by mistake

Run SafeBrowser again; Shortcuts asks once more. You can also open the Shortcuts app, tap **…** on SafeBrowser, then the **ⓘ** details, and reset its permissions under **Privacy**.

## A site is marked red or doesn't load

Red means SafeBrowser couldn't reach the site. Check the address for typos and that you're online. Some sites refuse to be shown inside other apps.

## I have two SafeBrowser shortcuts

Delete the older one. Your saved sites stay in the SafeBrowser folder in the Files app.

## My saved sites are gone

Check that the SafeBrowser folder in the **Files** app still exists and wasn't renamed or moved.
""")

A["contact"] = ("Contact and links", "Help", 2, "", "", "", "Where to get help and follow SafeBrowser.", """
- Website: [safebrowser.website](https://safebrowser.website)
- Help page: [safebrowser.website/help](https://safebrowser.website/help.html)
- Email: [info@safebrowser.website](mailto:info@safebrowser.website)
- Video tutorials: [YouTube](https://www.youtube.com/@saf3br0wser)
- Source and releases: [GitHub](https://github.com/saf3br0wser/SafeBrowser)
- This wiki on GitHub: [safebrowser-wiki](https://github.com/saf3br0wser/safebrowser-wiki)
""")

for slug, (title, cat, order, icon, since, status, summary, body) in A.items():
    fm = [f"title: {title}", f"category: {cat}", f"order: {order}", f"summary: {summary}"]
    if icon: fm.append(f"icon: {icon}")
    if since: fm.append(f"since: {since}")
    if status: fm.append(f"status: {status}")
    (OUT / f"{slug}.md").write_text("---\n" + "\n".join(fm) + "\n---\n" + body.strip() + "\n", encoding="utf-8")
print(len(A), "articles")
