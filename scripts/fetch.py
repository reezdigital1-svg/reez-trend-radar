#!/usr/bin/env python3
"""Fetch public trend signals into one digest, no API keys needed.

  python fetch.py --out digest.json --geo US --subs motiongraphics,AfterEffects

Sources (all public):
  Reddit        r/<sub> hot listings, with velocity = score / age in hours
  Google News   RSS search per query
  Google Trends daily trending searches RSS for --geo

Writes digest.json and prints a markdown summary. Every item carries its
source, link and observed timestamp. If the network is unavailable, exit
code 0 with an "offline" note so the caller falls back to manual search.
"""
import argparse, json, time, urllib.parse, urllib.request
import xml.etree.ElementTree as ET

UA = {"User-Agent": "trend-radar/1.0 (creator research script)"}


def get(url, timeout=15):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read()


def reddit(sub, limit=25):
    url = f"https://www.reddit.com/r/{sub}/hot.json?limit={limit}&raw_json=1"
    data = json.loads(get(url))
    out = []
    now = time.time()
    for c in data.get("data", {}).get("children", []):
        d = c.get("data", {})
        age_h = max(0.1, (now - d.get("created_utc", now)) / 3600)
        out.append({
            "source": f"reddit:r/{sub}",
            "title": d.get("title", ""),
            "link": "https://www.reddit.com" + d.get("permalink", ""),
            "score": d.get("score", 0),
            "comments": d.get("num_comments", 0),
            "age_hours": round(age_h, 1),
            "velocity": round(d.get("score", 0) / age_h, 1),
        })
    return out


def news(query, limit=15):
    url = ("https://news.google.com/rss/search?q=" + urllib.parse.quote(query)
           + "&hl=en-US&gl=US&ceid=US:en")
    root = ET.fromstring(get(url))
    out = []
    for item in root.iter("item"):
        title = item.findtext("title") or ""
        link = item.findtext("link") or ""
        pub = item.findtext("pubDate") or ""
        src_el = item.find("source")
        src = src_el.text if src_el is not None else "google-news"
        out.append({"source": f"news:{src}", "title": title, "link": link,
                    "published": pub, "query": query})
        if len(out) >= limit:
            break
    return out


def trends_daily(geo, limit=20):
    url = f"https://trends.google.com/trending/rss?geo={geo}"
    root = ET.fromstring(get(url))
    out = []
    for item in root.iter("item"):
        title = item.findtext("title") or ""
        traffic = item.findtext("ht:approx_traffic") or ""
        out.append({"source": f"trends:{geo}", "title": title,
                    "approx_traffic": traffic, "link": item.findtext("ht:news_item_title") or ""})
        if len(out) >= limit:
            break
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--subs", default="motiongraphics,AfterEffects,aivideo,Cinema4D")
    ap.add_argument("--queries", default="motion graphics,AI video generator,after effects")
    ap.add_argument("--geo", default="US")
    ap.add_argument("--out", default="digest.json")
    a = ap.parse_args()

    digest = {"generated_at": time.strftime("%Y-%m-%d %H:%M:%S UTC", time.gmtime()),
              "geo": a.geo, "reddit": [], "news": [], "trends": [], "errors": []}

    for sub in [s.strip() for s in a.subs.split(",") if s.strip()]:
        try:
            digest["reddit"] += reddit(sub)
        except Exception as e:
            digest["errors"].append(f"reddit r/{sub}: {e}")
    for q in [q.strip() for q in a.queries.split(",") if q.strip()]:
        try:
            digest["news"] += news(q)
        except Exception as e:
            digest["errors"].append(f"news '{q}': {e}")
    try:
        digest["trends"] = trends_daily(a.geo)
    except Exception as e:
        digest["errors"].append(f"trends {a.geo}: {e}")

    with open(a.out, "w", encoding="utf-8") as f:
        json.dump(digest, f, indent=2, ensure_ascii=False)

    print(f"# Trend digest {digest['generated_at']} (geo {a.geo})\n")
    top = sorted(digest["reddit"], key=lambda r: -r["velocity"])[:10]
    if top:
        print("## Reddit — top by velocity (score per hour)\n")
        print("| Velocity | Score | Age h | Sub | Title |")
        print("|---|---|---|---|---|")
        for r in top:
            print(f"| {r['velocity']} | {r['score']} | {r['age_hours']} | {r['source'].split(':')[1]} | {r['title'][:90]} |")
    if digest["news"]:
        print("\n## News (freshest first)\n")
        for n in digest["news"][:10]:
            print(f"- [{n['title'][:100]}]({n['link']}) — {n['published']}")
    if digest["trends"]:
        print("\n## Google Trends daily\n")
        for t in digest["trends"][:10]:
            print(f"- {t['title']} ({t['approx_traffic']} searches)")
    if digest["errors"]:
        print("\n## Source errors (use manual search for these)\n")
        for e in digest["errors"]:
            print(f"- {e}")
    if not (digest["reddit"] or digest["news"] or digest["trends"]):
        print("OFFLINE: no sources reachable. Fall back to manual web search.")
    print(f"\nwrote {a.out}")


if __name__ == "__main__":
    main()
