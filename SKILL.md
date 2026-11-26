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
- **Default (no setup):** web search + web fetch. YouTube pages and Social Blade do NOT load in web fetch (consent
  redirect / 403), so don't waste calls on them. These do (tested 2026-11-26):
  - **Always write the handle in lowercase** (`@mrballen`, not `@MrBallen`): mixed case returns a redirect that
    web fetch doesn't follow, which looks like a broken page. A 404 means a wrong handle.
  - `https://vidiq.com/youtube-stats/channel/@handle/`: subs, join date, total views, **all-time top 5** videos.
  - `https://vidiq.com/youtube-stats/channel/@handle/videos/`: the ~48 most recent uploads (long-form and Shorts)
    with exact views, length, date, newest first. Not sorted by views; for a small channel that's every video.
  - `https://sponsorradar.com/channels/<handle>`: confirms uploads continue. Its view counts lag; take numbers
    from vidIQ.
  - `https://noembed.com/embed?url=https://www.youtube.com/watch?v=<id>`: confirms a video's title and channel
    (use it to find a channel's real handle from one of its videos). Without a video, web-search
    `<channel name> vidiq` and take the handle from the vidiq.com result; don't guess handles.
  Cite the page you read each number from.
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
   How to find outliers: search long-form *video titles* in the user's genres (e.g. `minecraft hardcore survival
   long video`) and look for results that show channel subs next to video views; then open the channel's vidIQ page
   to check join date and views vs subs. Searches like "fastest growing channel" only return big Shorts channels.
   **Big or famous source given** (1M+ subs or 5+ years old): carry on, but tell the user part of its views come
   from the creator's name, so the format is proven but the numbers won't transfer. Offer to also find a smaller
   channel running the same format as a second source.

2. **Study the source.** Get its top 10 long-form videos by views (all of them if it has fewer), plus a few recent
   uploads to confirm it still works. In default mode a channel with ~50+ uploads only shows its all-time top 5
   (vidIQ channel page) plus recent uploads; use those and mark the rest "not visible".
   Write down:
   - the **title formula**: the skeleton with slots, e.g. `Why [THING] [DOES X] (It's Not [OBVIOUS])`, and how many
     of the 10 fit it; a second formula if there is one;
   - typical title length (characters), the hook emotion (curiosity, fear, nostalgia, "I'm smarter now"), the visual
     style (AI images, animation, gameplay, stock), video length;
   - the **authority slot** if there is one ("Japanese", "Doctors", "Engineers") and the **stakes slot** if there is
     one ("Hardcore", "Solo", "No Deaths"): both can be swapped. If the new market has no such mode, use the
     nearest real equivalent and say so; never invent a game mode.
   - the breakout video (biggest by far): its title style is the one to copy most closely. If no video is clearly
     biggest, copy the top title skeleton and note the runners-up. If today's titles use a different formula
     from the breakout era, note both and bend the **current** one (it's what works now).

3. **Split format from market.** One line each: what stays (format, hook, style, length) and what swaps (topic,
   maybe authority).

4. **Bend it.** Write 4-6 new markets. Mix close bends (neighbouring market: Elden Ring lore → Path of Exile lore)
   and far bends (different world: Japanese life lessons → computer lessons). Favour markets the user knows or
   loves; that knowledge is their edge. If one of their interests *is* the source's market, it's not a bend; say
   so and use their other interests. For each bend:
   - `Niche:` a short label
   - 3 titles in the source's formula, only the topic (and authority) swapped
   - `Why it carries:` one line on why this audience wants the same feeling
   - `100 videos?` yes/no plus 5 quick example topics (a channel needs a long runway)

5. **Check every bend with links.**
   - *Demand:* does the target market already get views? Name 1-2 big channels or videos in that market.
   - *Greenfield:* search the formula in that market (`search` in exact mode, or web search for the bent title).
     If a channel already runs this exact format there, move the bend to **Already taken** with its link.
     "Same format" means the same title skeleton **or** the same content engine (same kind of story, tone and
     length under different titles, e.g. another channel already telling dark true stories about cave diving).
     Foreign-language channels doing it count as taken too. A *sibling* formula (e.g. "100 Days in X" when the
     source is "I Built EVERY X") gets a note but doesn't count as taken. 3 clean bends beat 6 me-too ones.
   - *Default mode can't prove a lane is empty* (search engines ignore quotes and YouTube search won't load). Label
     passing bends "no match found (web search)", never "greenfield confirmed", and say so in the list. Taken is
     only when you can link a real video or channel using the same skeleton. Skip AI summary sites (recapio etc.)
     as evidence.
   - If fewer than 3 bends pass, write 2-3 more and check them before showing the list.
   - Keep at least one bend tied to the user's own interests if any can pass; if they all end up taken, say so and
     work those interests in as topics inside the passing bends.

6. **Show the list.** Intro (source, its formula, what stays and swaps), then the bends that passed, then
   "Already taken (skipped)". Save it all to `research/niche-bends-YYYY-MM-DD.md` (create the folder) and commit
   it if the folder is a git repo (`git rev-parse` fails? skip the commit and say so in one line). Ask which bend
   pulls them most. **Wait.**

7. **Go deeper on the pick.** 10 more titles, 3 channel-name ideas, 5 channels worth studying (with links and their
   best video), and what video #1 should be (the closest clone of the source's breakout title; it may break the 15%
   length rule). Name check: in default mode a vidIQ 404 plus an empty web search is weak evidence, so tell the user
   to search the name on YouTube before they register it. Add it to the research file and commit.

## When the user says...
- "more": 3 more bends. "deep": 5 titles per bend. "quick": skip step 7.
- "bend my channel": treat their own best video as the source and bend outward.
- No good source found: say so honestly and suggest 2-3 interests to try instead.

A full default-mode run takes 45-60 web searches/fetches, about 10-15 minutes (step 1 is the slowest). Giving a
channel up front skips most of step 1.

Improvement history: `improvement-log.md`.
