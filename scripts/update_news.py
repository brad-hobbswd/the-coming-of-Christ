import json
import re
import subprocess
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from datetime import datetime, timezone
from email.utils import parsedate_to_datetime
from html import unescape
from pathlib import Path

SITE = "https://brad-hobswd.github.io/the-coming-of-Christ/"
FEEDS = [
    {
        "category": "research",
        "label": "Biblical & Historical Research",
        "query": "(biblical archaeology OR ancient biblical manuscripts OR biblical history research OR Dead Sea Scrolls discovery)",
    },
    {
        "category": "world",
        "label": "World Developments",
        "query": "(Israel OR Jerusalem OR Middle East) (diplomacy OR regional developments OR international relations)",
    },
]

def clean_text(value):
    value = unescape(re.sub(r"<[^>]+>", " ", value or ""))
    return re.sub(r"\\s+", " ", value).strip()

def project_updates():
    """Build first-party update cards from recent commits to this repository."""
    log = subprocess.run(
        ["git", "log", "-n", "40", "--format=%H%x1f%cs%x1f%s"],
        check=True, capture_output=True, text=True
    ).stdout
    updates = []
    seen = set()
    for line in log.splitlines():
        parts = line.split("\\x1f", 2)
        if len(parts) != 3:
            continue
        sha, date, subject = parts
        if sha in seen:
            continue
        files = subprocess.run(
            ["git", "diff-tree", "--no-commit-id", "--name-only", "-r", sha],
            check=True, capture_output=True, text=True
        ).stdout.splitlines()
        relevant = [
            p for p in files
            if p not in {"news.json", "search-index.json"}
            and not p.startswith(".github/")
            and p.lower().endswith((".html", ".css", ".js", ".png", ".jpg", ".jpeg", ".webp", ".svg"))
        ]
        if not relevant:
            continue
        seen.add(sha)
        page = next((p for p in relevant if p.endswith(".html")), None)
        if page:
            link = SITE + page
        else:
            link = SITE
        names = ", ".join(Path(p).name for p in relevant[:4])
        extra = f" and {len(relevant) - 4} more file(s)" if len(relevant) > 4 else ""
        updates.append({
            "category": "project",
            "label": "Website Update",
            "reference": "COMMIT-" + sha[:8],
            "title": subject[:140],
            "link": link,
            "date": date,
            "summary": f"An update was committed to The Coming of Christ website. Files changed: {names}{extra}.",
        })
        if len(updates) >= 12:
            break
    return updates

def fetch_feed(config):
    params = urllib.parse.urlencode({
        "q": config["query"],
        "hl": "en-US",
        "gl": "US",
        "ceid": "US:en",
    })
    url = "https://news.google.com/rss/search?" + params
    request = urllib.request.Request(
        url,
        headers={"User-Agent": "Mozilla/5.0 (compatible; ComingOfChristNews/1.0)"}
    )
    with urllib.request.urlopen(request, timeout=20) as response:
        xml_data = response.read()
    root = ET.fromstring(xml_data)
    items = []
    for node in root.findall("./channel/item"):
        title = clean_text(node.findtext("title"))
        link = (node.findtext("link") or "").strip()
        description = clean_text(node.findtext("description"))
        source_node = node.find("source")
        source = clean_text(source_node.text if source_node is not None else "")
        pub_date = node.findtext("pubDate") or ""
        if not title or not link:
            continue
        try:
            date = parsedate_to_datetime(pub_date).astimezone(timezone.utc).date().isoformat()
        except (TypeError, ValueError, OverflowError):
            date = datetime.now(timezone.utc).date().isoformat()
        summary = description or "Open the original report for the full story and supporting details."
        if len(summary) > 360:
            summary = summary[:357].rsplit(" ", 1)[0] + "…"
        items.append({
            "category": config["category"],
            "label": config["label"],
            "title": title,
            "link": link,
            "date": date,
            "source": source or "Google News source listing",
            "summary": summary,
        })
        if len(items) >= 8:
            break
    return items

def main():
    related = []
    feed_status = []
    for config in FEEDS:
        try:
            fetched = fetch_feed(config)
            related.extend(fetched)
            feed_status.append(f"{config['category']}: {len(fetched)}")
        except Exception as exc:
            print(f"Could not refresh {config['category']} feed: {exc}")
            feed_status.append(f"{config['category']}: unavailable")

    seen = set()
    unique_related = []
    for item in related:
        key = re.sub(r"[^a-z0-9]+", "", item["title"].lower())
        if key and key not in seen:
            seen.add(key)
            unique_related.append(item)

    updates = project_updates()
    payload = {
        "updated_utc": datetime.now(timezone.utc).isoformat(),
        "notice": (
            "Website updates are generated from commits to The Coming of Christ only. "
            "Related news is external reporting on biblical and historical research and "
            "relevant world developments. Headlines are not presented as proof of prophetic fulfillment."
        ),
        "feed_status": feed_status,
        "items": updates + unique_related,
    }
    Path("news.json").write_text(
        json.dumps(payload, ensure_ascii=False, indent=2) + "\\n",
        encoding="utf-8"
    )
    print(f"Wrote {len(updates)} automatic website updates and {len(unique_related)} related news items.")

if __name__ == "__main__":
    main()
