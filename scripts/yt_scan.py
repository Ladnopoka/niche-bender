"""Exact-mode YouTube scanner for the niche-bender skill. Python 3.8+, standard library only.

    python yt_scan.py channel @handle [--uploads 300]      top 10 by views, recent uploads, title stats
    python yt_scan.py search "query" [--days 90] [--max 25]  top videos for a query (greenfield check)

Needs YOUTUBE_API_KEY in the environment or in a .env file in the current folder.
Quota: channel ~2 units per 50 uploads; search ~101 units. Free limit: 10,000 units/day.
"""
import argparse
import json
import os
import re
import statistics
import sys
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timedelta, timezone

API = "https://www.googleapis.com/youtube/v3/"


def load_key():
    key = os.environ.get("YOUTUBE_API_KEY")
    if not key and os.path.exists(".env"):
        for line in open(".env", encoding="utf-8"):
            m = re.match(r"\s*YOUTUBE_API_KEY\s*=\s*['\"]?([^'\"\s]+)", line)
            if m:
                key = m.group(1)
    if not key:
        sys.exit("No YOUTUBE_API_KEY found (environment or ./.env). Use web search mode instead.")
    return key


def get(endpoint, key, **params):
    params["key"] = key
    url = API + endpoint + "?" + urllib.parse.urlencode(params)
    try:
        with urllib.request.urlopen(url, timeout=30) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        msg = e.read().decode("utf-8", "replace")
        try:
            msg = json.loads(msg)["error"]["message"]
        except Exception:
            pass
        sys.exit(f"YouTube API error {e.code}: {msg}")


def video_stats(ids, key):
    out = []
    for i in range(0, len(ids), 50):
        data = get("videos", key, part="snippet,statistics,contentDetails", id=",".join(ids[i:i + 50]))
        out.extend(data.get("items", []))
    return out


def duration_min(iso):
    m = re.match(r"P(?:(\d+)D)?T?(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?", iso or "")
    if not m:
        return 0
    d, h, mi, s = (int(x or 0) for x in m.groups())
    return round(d * 1440 + h * 60 + mi + s / 60, 1)


def row(v):
    views = int(v.get("statistics", {}).get("viewCount", 0))
    sn = v["snippet"]
    return (f"{views:>12,}  {sn['publishedAt'][:10]}  {duration_min(v['contentDetails'].get('duration')):>6} min  "
            f"{sn['title']}\n{'':>14}https://www.youtube.com/watch?v={v['id']}")


def cmd_channel(args, key):
    handle = args.channel.strip()
    if handle.startswith("UC") and len(handle) == 24:
        data = get("channels", key, part="snippet,statistics,contentDetails", id=handle)
    else:
        handle = re.sub(r"^https?://(www\.)?youtube\.com/", "", handle).split("/")[0]
        if not handle.startswith("@"):
            handle = "@" + handle
        data = get("channels", key, part="snippet,statistics,contentDetails", forHandle=handle)
    if not data.get("items"):
        sys.exit(f"Channel not found: {args.channel}")
    ch = data["items"][0]
    st = ch["statistics"]
    print(f"# {ch['snippet']['title']}  https://www.youtube.com/channel/{ch['id']}")
    print(f"Subscribers: {int(st.get('subscriberCount', 0)):,}  Videos: {st.get('videoCount')}  "
          f"Created: {ch['snippet']['publishedAt'][:10]}\n")

    uploads = ch["contentDetails"]["relatedPlaylists"]["uploads"]
    ids, token = [], None
    while len(ids) < args.uploads:
        params = dict(part="contentDetails", playlistId=uploads, maxResults=50)
        if token:
            params["pageToken"] = token
        page = get("playlistItems", key, **params)
        ids += [it["contentDetails"]["videoId"] for it in page.get("items", [])]
        token = page.get("nextPageToken")
        if not token:
            break
    vids = video_stats(ids[:args.uploads], key)
    if not vids:
        sys.exit("No videos found.")
    by_views = sorted(vids, key=lambda v: int(v.get("statistics", {}).get("viewCount", 0)), reverse=True)

    print(f"## Top 10 by views (of the latest {len(vids)} uploads)")
    for v in by_views[:10]:
        print(row(v))
    print("\n## 5 most recent")
    for v in sorted(vids, key=lambda v: v["snippet"]["publishedAt"], reverse=True)[:5]:
        print(row(v))

    top_titles = [v["snippet"]["title"] for v in by_views[:10]]
    views = [int(v.get("statistics", {}).get("viewCount", 0)) for v in vids]
    print("\n## Stats")
    print(f"Median title length (top 10): {statistics.median(len(t) for t in top_titles):.0f} characters")
    print(f"Median views (all scanned): {statistics.median(views):,.0f}")
    print(f"Median length (top 10): {statistics.median(duration_min(v['contentDetails'].get('duration')) for v in by_views[:10])} min")


def cmd_search(args, key):
    after = (datetime.now(timezone.utc) - timedelta(days=args.days)).strftime("%Y-%m-%dT%H:%M:%SZ")
    data = get("search", key, part="id", q=args.query, type="video", order="viewCount",
               publishedAfter=after, maxResults=min(args.max, 50))
    ids = [it["id"]["videoId"] for it in data.get("items", [])]
    if not ids:
        print(f"No videos found for '{args.query}' in the last {args.days} days.")
        return
    vids = video_stats(ids, key)
    vids.sort(key=lambda v: int(v.get("statistics", {}).get("viewCount", 0)), reverse=True)
    print(f"# '{args.query}': top videos, last {args.days} days\n")
    for v in vids:
        print(row(v) + f"\n{'':>14}channel: {v['snippet']['channelTitle']}")


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    c = sub.add_parser("channel")
    c.add_argument("channel", help="@handle, channel URL or UC... id")
    c.add_argument("--uploads", type=int, default=300)
    s = sub.add_parser("search")
    s.add_argument("query")
    s.add_argument("--days", type=int, default=90)
    s.add_argument("--max", type=int, default=25)
    args = p.parse_args()
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    key = load_key()
    (cmd_channel if args.cmd == "channel" else cmd_search)(args, key)


if __name__ == "__main__":
    main()
