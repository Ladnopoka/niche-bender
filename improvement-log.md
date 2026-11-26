# niche-bender improvement log

Source of truth: github.com/Ladnopoka/niche-bender. Maintainer: edit the repo, push, then copy the files into
the personal skills folder so both stay identical.

- 2026-11-26: v1. Jev's own write-up of niche bending (learned from Tim Danilov); holds no Art of YouTube
  course material. Web search by default, optional
  YouTube API key exact mode (`scripts/yt_scan.py`, tested on @TheJapaneseMethod0). Made for AI Leveling Guild Quest 2.
- 2026-11-26: First end-to-end test as a new member (default mode, interests fishing/Minecraft/cooking, ~63
  searches/fetches; source McDoubleAA, best bend Terraria Hardcore). Fixes folded into SKILL.md: YouTube pages and
  Social Blade don't load in web fetch (consent redirect / 403); vidIQ youtube-stats pages, sponsorradar and noembed
  do. Added outlier search tactic, stakes slot, "no match found (web search)" wording instead of claiming greenfield,
  sibling-formula rule, refill when <3 bends pass, keep the user's interests in play, git check, name-check caveat.
- 2026-11-26: Second test from a fresh anonymous clone (`/niche-bender @MrBallen`, ~45 calls, ~15 min; best bend
  dark true stories behind old cars). Fixed: vidIQ needs lowercase handles (mixed case = 308 that web fetch won't
  follow); vidIQ /videos/ is recent uploads not top-by-views (channel page = all-time top 5); sponsorradar views
  lag; find handles via "<name> vidiq" search; famous-source caveat; bend the current formula when it drifted
  from the breakout era; an interest that is the source's own market isn't a bend; "same format" includes the same
  content engine. README: Windows path, no "lane is empty" promise, small-outlier hint.
