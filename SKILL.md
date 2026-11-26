---
name: niche-bender
description: Niche-bend a YouTube channel. Takes a proven channel (or your interests), finds its winning format and title formula, moves that format into 4-6 new markets nobody is running it in, checks each one with real links, and gives you a list of bends with titles. Use for "niche bend", "bend this channel", "find me a niche", "what channel should I make", "/niche-bender <channel>".
---

# Niche Bender

A niche is **format × market**. The format is *how* a video is told (its title skeleton, hook, style,
length). The market is *who* it's for (gaming, history, fitness, cooking...). Bending means taking a format that
is already working in one market and moving it into a market where nobody uses it yet. The audience's
hunger for the format comes with it; the topic is the only thing you swap.

Method by Jev (AI Leveling Guild), learned from Tim Danilov. Worked examples: `examples.md`.

## Ground rules (never break these)
- **No invented data.** Every channel, video and number you mention needs a link you actually found. If you can't
  see a view count, write "not visible". If you can't find something, say so.
- **Copy the format, never the content.** Same skeleton, new topic. Never reuse someone's script, footage,
  thumbnail art or channel name.
- Titles: keep the source's formula, length within about 15% of the source's typical title, no `**`, no em dashes.
- No income predictions, RPM guesses or "this will get X views". Show what exists; let the user judge.

## Data: two modes
- **Default (no setup):** use web search and web fetch. Search `"@handle" site:youtube.com`, the channel's
  `/videos` page, and third-party stat pages (Social Blade, Playboard) to find top videos and view counts. Cite each.
- **Exact mode (optional):** if a `YOUTUBE_API_KEY` is set (environment variable, or a `.env` file in the current
  folder) and Python is installed, use the bundled scanner. It reads real view counts:
  ```
  python <this skill folder>/scripts/yt_scan.py channel @handle         # top videos + title stats
  python <this skill folder>/scripts/yt_scan.py search "title idea" --days 90   # who already does this?
  ```
  Costs: `channel` ~15 quota units, `search` ~101 (free daily limit is 10,000). Setup guide: `README.md`.
  Check for the key quietly; never ask the user to paste it into chat.

## Steps

1. **Start point.** If the user gave a channel, use it. Otherwise ask in one message: what they could talk
   about for years, which channels they binge, long form or Shorts. Then find 3 source candidates: channels with
   videos clearly beating their subscriber count, ideally small or under 2 years old (an outlier means the
   *format* is pulling, not the creator's fame). Show them with links and let the user pick one. **Wait.**

2. **Study the source.** Get its top 10 videos by views (plus a few recent uploads to confirm it still works).
   Write down:
   - the **title formula**: the skeleton with slots, e.g. `Why [THING] [DOES X] (It's Not [OBVIOUS])`, and how many
     of the 10 fit it; a second formula if there is one;
   - typical title length (characters), the hook emotion (curiosity, fear, nostalgia, "I'm smarter now"), the visual
     style (AI images, animation, gameplay, stock), video length;
   - the **authority slot** if there is one ("Japanese", "Doctors", "Engineers"): it can be swapped too.
   - the breakout video (biggest by far): its title style is the one to copy most closely.

3. **Split format from market.** One line each: what stays (format, hook, style, length) and what swaps (topic,
   maybe authority).

4. **Bend it.** Write 4-6 new markets. Mix close bends (neighbouring market: Elden Ring lore → Path of Exile lore)
   and far bends (different world: Japanese life lessons → computer lessons). Favour markets the user knows or
   loves; that knowledge is their edge. For each bend:
   - `Niche:` a short label
   - 3 titles in the source's formula, only the topic (and authority) swapped
   - `Why it carries:` one line on why this audience wants the same feeling
   - `100 videos?` yes/no plus 5 quick example topics (a channel needs a long runway)

5. **Check every bend with links.**
   - *Demand:* does the target market already get views? Name 1-2 big channels or videos in that market.
   - *Greenfield:* search the formula in that market (`search` in exact mode, or web search for the bent title).
     If a channel already runs this exact format there, move the bend to **Already taken** with its link.
     Foreign-language channels doing it count as taken too. 3 clean bends beat 6 me-too ones.

6. **Show the list.** Intro (source, its formula, what stays and swaps), then the bends that passed, then
   "Already taken (skipped)". Save it all to `research/niche-bends-YYYY-MM-DD.md` (create the folder) and, if
   the folder is a git repo, commit it. Ask which bend pulls them most. **Wait.**

7. **Go deeper on the pick.** 10 more titles, 3 channel-name ideas (check each name isn't taken on YouTube), 5
   channels worth studying (with links and their best video), and what video #1 should be (the closest clone of
   the source's breakout title). Add it to the research file and commit.

## When the user says...
- "more": 3 more bends. "deep": 5 titles per bend. "quick": skip step 7.
- "bend my channel": treat their own best video as the source and bend outward.
- No good source found: say so honestly and suggest 2-3 interests to try instead.
Improvement history: `improvement-log.md`.
