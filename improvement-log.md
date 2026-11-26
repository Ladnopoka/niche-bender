# niche-bender improvement log

Source of truth: the public repo `E:\YOUTUBE_WORK\PROJECTS\niche-bender` (github.com/Ladnopoka/niche-bender).
Edit there, push, then copy SKILL.md/examples.md/scripts here (or the reverse) so both stay identical.

- 2026-11-26: v1. Owner's own write-up of niche bending (learned from Tim Danilov), split from the private
  `aoy-niche-bend` skill (Art-Of-Youtube) so it holds no AOY course material. Web search by default, optional
  YouTube API key exact mode (`scripts/yt_scan.py`, tested on @TheJapaneseMethod0). Made for AI Leveling Guild Quest 2.
- 2026-11-26: First end-to-end test as a new member (default mode, interests fishing/Minecraft/cooking, ~63
  searches/fetches; source McDoubleAA, best bend Terraria Hardcore). Fixes folded into SKILL.md: YouTube pages and
  Social Blade don't load in web fetch (consent redirect / 403); vidIQ youtube-stats pages, sponsorradar and noembed
  do. Added outlier search tactic, stakes slot, "no match found (web search)" wording instead of claiming greenfield,
  sibling-formula rule, refill when <3 bends pass, keep the user's interests in play, git check, name-check caveat.
