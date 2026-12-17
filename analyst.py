#!/usr/bin/env python3
"""Which Shorts got views and which did not: YouTube stats joined with our scripts.

  python analyst.py              # markdown report on stdout (Shorts at least 3 days old)
  python analyst.py --min-age 0  # include the newest ones too

Needs YT_CLIENT_ID, YT_CLIENT_SECRET, YT_REFRESH_TOKEN (same token as publisher.py, Data API
only: views, likes, comments; retention needs the Analytics scope, which we do not use).
"""
import argparse
import datetime as dt
import glob
import json
import os
import re
import statistics

import engager as E
import publisher as P

HERE = os.path.dirname(os.path.abspath(__file__))


def _key(title):
    return re.sub(r"[^a-z0-9]", "", title.lower().replace("#shorts", "").replace("#short", ""))[:40]


def _secs(iso):
    m = re.match(r"PT(?:(\d+)M)?(?:(\d+)S)?", iso)
    return int(m.group(1) or 0) * 60 + int(m.group(2) or 0)


def scripts_by_title():
    out = {}
    for p in glob.glob(os.path.join(HERE, "examples", "*.json")):
        try:
            s = json.load(open(p))
        except (ValueError, OSError):
            continue
        if "lines" in s and "title" in s:
            out[_key(s["title"])] = s
    return out


def fetch(token, n=50):
    _, uploads = E.my_channel(token)
    vids, page = [], None
    while len(vids) < n:
        params = {"part": "contentDetails", "playlistId": uploads, "maxResults": 50}
        if page:
            params["pageToken"] = page
        r = E.api("GET", "playlistItems", token, params=params)
        vids += [i["contentDetails"]["videoId"] for i in r["items"]]
        page = r.get("nextPageToken")
        if not page:
            break
    items = []
    for i in range(0, len(vids), 50):
        items += E.api("GET", "videos", token, params={
            "part": "snippet,statistics,status,contentDetails", "id": ",".join(vids[i:i + 50])})["items"]
    return items


def rows(items, min_age):
    scripts, now, out = scripts_by_title(), dt.datetime.now(dt.timezone.utc), []
    for v in items:
        sec = _secs(v["contentDetails"]["duration"])
        pub = dt.datetime.fromisoformat(v["snippet"]["publishedAt"].replace("Z", "+00:00"))
        age = (now - pub).total_seconds() / 86400
        if sec > 70 or v["status"]["privacyStatus"] != "public" or age < min_age:
            continue
        st, title = v["statistics"], v["snippet"]["title"]
        s = scripts.get(_key(title))
        lines = s["lines"] if s else []
        out.append({
            "id": v["id"], "date": pub.strftime("%m-%d"), "slot": pub.strftime("%H:%M") + "Z",
            "age": round(age, 1), "views": int(st.get("viewCount", 0)),
            "likes": int(st.get("likeCount", 0)), "comments": int(st.get("commentCount", 0)),
            "secs": sec, "title": title.replace(" #shorts", ""),
            "he_she": bool(re.match(r"(He|She) ", title)),
            "slug": s.get("slug", "?") if s else "?",
            "words": sum(len(x["text"].split()) for x in lines) if s else None,
            "hook": lines[0]["text"] if lines else "",
            "last": lines[-1]["text"] if lines else "",
        })
    return sorted(out, key=lambda r: -r["views"])


def _med(rs):
    return statistics.median(r["views"] for r in rs) if rs else None


def report(rs):
    p = [f"# Shorts report {dt.date.today()} ({len(rs)} public Shorts)\n",
         "| views | likes | date | slot | s | words | title | hook (line 1) |",
         "|---|---|---|---|---|---|---|---|"]
    for r in rs:
        p.append(f"| {r['views']} | {r['likes']} | {r['date']} | {r['slot']} | {r['secs']} | "
                 f"{r['words'] or '?'} | {r['title']} | {r['hook']} |")
    p.append("\n## Median views by group\n")
    groups = {
        "slot 19:00Z (14 NY)": [r for r in rs if r["slot"].startswith("19")],
        "slot 23:00Z (18 NY)": [r for r in rs if r["slot"].startswith("23")],
        "<= 35 s": [r for r in rs if r["secs"] <= 35],
        "> 35 s": [r for r in rs if r["secs"] > 35],
        "title He/She": [r for r in rs if r["he_she"]],
        "title other": [r for r in rs if not r["he_she"]],
    }
    for k, g in groups.items():
        p.append(f"- {k}: median {_med(g)} views (n={len(g)})")
    p.append(f"- all: median {_med(rs)} views")
    top, bottom = rs[:5], rs[-5:]
    p.append("\n## Top 5 vs bottom 5 (full first/last line)\n")
    for name, g in (("TOP", top), ("BOTTOM", bottom)):
        for r in g:
            p.append(f"- {name} {r['views']} v | {r['title']} | hook: {r['hook']} | end: {r['last']}")
    return "\n".join(p) + "\n"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--min-age", type=float, default=3, help="only Shorts at least N days old")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    rs = rows(fetch(P.access_token()), a.min_age)
    print(json.dumps(rs, indent=1) if a.json else report(rs))


if __name__ == "__main__":
    main()
