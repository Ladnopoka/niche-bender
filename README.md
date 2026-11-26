# Niche Bender

A Claude Code skill that finds you a YouTube niche by **niche bending**: take a format that's already winning in
one market and move it into a market where nobody runs it yet. You get a list of bends, 3 titles each, with
links proving the format works and showing who (if anyone) already does it in the new lane.

Built for the [AI Leveling Guild](https://www.skool.com/ai-leveling-guild-8253) (Quest 2), free for anyone.

## Install (one message to Claude)

Open Claude Code (desktop app, Code tab) in your channel folder and say:

> Clone https://github.com/Ladnopoka/niche-bender into my personal Claude skills folder, then tell me when it's ready.

(That folder is `C:\Users\<you>\.claude\skills\niche-bender` on Windows, `~/.claude/skills/niche-bender` on Mac. Claude knows where it is.)

That makes it work in every folder. Start a new chat afterwards so Claude picks it up.

Update later: *"Pull the latest niche-bender skill."*

## Use it

- `/niche-bender @SomeChannel`: bend a channel you know is blowing up. Small channels with huge views work best;
  big famous channels work too, but part of their views come from the creator's name.
- `/niche-bender`: no channel yet? It asks about your interests and finds source channels for you.
- Or just say *"niche bend this channel: ..."*.

Then keep pushing: "more", "go deeper on #2", "which one could I still love after 100 videos?"
Results are saved to `research/niche-bends-<date>.md` in your folder (and committed if it's a git repo).

## Optional: exact mode (free YouTube API key)

Out of the box the skill uses web search, which is good but sometimes can't see exact view counts. With a free
YouTube Data API key it reads real numbers:

1. Go to https://console.cloud.google.com/, create a project (any name).
2. Search "YouTube Data API v3" → **Enable**.
3. **Credentials** → **Create credentials** → **API key**. Restrict it to YouTube Data API v3.
4. In your channel folder, make a file called `.env` with one line: `YOUTUBE_API_KEY=your-key-here`.
   Make sure `.env` is in your `.gitignore` (ask Claude: *"add .env to .gitignore"*). Never commit or share the key.
5. Have Python installed (ask Claude to check: *"is Python installed?"*).

Free quota is 10,000 units a day: hundreds of channel scans, or about 90 searches.

## Credit

I learned niche bending from **Tim Danilov** ([YouTube](https://www.youtube.com/@timdanilov) ·
[Art of YouTube](https://whop.com/art-of-youtube/)). He teaches it far deeper than this skill does. If you want to go
pro, go learn from him. This skill is my own write-up of how I use it on my channels, not his course material.

## License

MIT. Use it, change it, share it.

⚔️ Jev
