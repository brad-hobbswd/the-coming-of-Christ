import json
import re
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from datetime import datetime, timezone
from email.utils import parsedate_to_datetime
from html import unescape
from pathlib import Path

SITE = "https://brad-hobswd.github.io/the-coming-of-christ/"

# First-party entries are limited to this book and its own website.
PROJECT_UPDATES = [
    {
        "category": "project",
        "label": "Website & Search",
        "reference": "BOOK-20261220-002",
        "title": "The complete book search index is available",
        "link": SITE + "search.html",
        "date": "2026-12-20",
        "summary": "The search index was successfully rebuilt and deployed with 35 book and website pages indexed. Readers can search the project’s chapters, appendices, reading guide, and supporting pages."
    },
    {
        "category": "project",
        "label": "Website Design",
        "reference": "BOOK-20261220-003",
        "title": "News & Updates redesigned with two distinct sections",
        "link": SITE + "news.html",
        "date": "2026-12-20",
        "summary": "The page now places updates to this website first, followed by separate cards for related biblical and historical research and relevant world developments. Updates from other personal websites are excluded."
    },
    {
        "category": "project",
        "label": "Book & Publication",
        "reference": "BOOK-20261220-001",
        "title": "A dedicated project update record introduced",
        "link": SITE,
        "date": "2026-12-20",
        "summary": "A dated record tracks developments connected to The Coming of Christ. Project updates remain separate from outside reporting so readers can distinguish work on the book from current news."
    }
]

FEEDS = [
    {
        "category": "research",
        "label": "Biblical & Historical Research",
        "query": '(biblical archaeology OR ancient biblical manuscripts OR biblical history research OR Dead Sea Scrolls discovery)',
    },
    {
        "category": "world",
        "label": "World Developments",
        "query": '(Israel OR Jerusalem OR Middle East) (diplomacy OR regional developments OR international relations)',
    },
]

def clean_text(value):
    value = unescape(re.sub(r"<[^>]+>", " ", value or ""))
    return re.sub(r"\s+", " ", value).strip()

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

    # Avoid duplicate headlines across the research and world sections.
    seen = set()
    unique_related = []
    for item in related:
        key = re.sub(r"[^a-z0-9]+", "", item["title"].lower())
        if key and key not in seen:
            seen.add(key)
            unique_related.append(item)

    payload = {
        "updated_utc": datetime.now(timezone.utc).isoformat(),
        "notice": (
            "Website updates concern only The Coming of Christ. Related news is "
            "external reporting on biblical and historical research and relevant "
            "world developments. Headlines are not presented as proof of prophetic fulfillment."
        ),
        "feed_status": feed_status,
        "items": PROJECT_UPDATES + unique_related
    }
    Path("news.json").write_text(
        json.dumps(payload, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8"
    )
    print(f"Wrote {len(PROJECT_UPDATES)} website updates and {len(unique_related)} related news items.")

if __name__ == "__main__":
    main()
