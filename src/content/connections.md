---
title: Connections
category: Privacy and data
order: 2
summary: Every server SafeBrowser talks to, and what it sends.
---
| Server | Used for | Since | What is sent |
|---|---|---|---|
| raw.githubusercontent.com (GitHub) | [Update check](updating.html) | 1.x | Nothing about you |
| Supabase | [Trending URLs](trending-urls.html) | 6.0 | The domain of a site you open, never the full address |
| PostHog | Usage count | 6.0 | A random device ID and that SafeBrowser was opened. No sites, no names |

Like every request on the internet, each connection also reveals your IP address and the time to that server.

In 5.3.2, the update check is the only connection. Apple asks you before SafeBrowser contacts a server for the first time; tap **Always Allow** once and it won't ask again.
