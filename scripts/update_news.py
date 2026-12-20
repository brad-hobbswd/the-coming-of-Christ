import json
import hashlib
import re
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from datetime import datetime, timezone
from email.utils import parsedate_to_datetime
from pathlib import Path

QUERIES = [
    ("world", "World Developments", "major world events international relations conflict diplomacy humanitarian developments"),
    ("world", "World Developments", "Israel Middle East international developments diplomacy security"),
    ("research", "Biblical & Historical Research", "biblical archaeology discoveries ancient Near East archaeology"),
    ("research", "Biblical & Historical Research", "New Testament scholarship biblical studies historical Jesus academic research"),
    ("research", "Biblical & Historical Research", "early Christianity manuscript discovery biblical history scholarly publication"),
]
HEADERS = {"User-Agent": "TheComingOfChristNewsFeed/1.0 (GitHub Actions)"}

def clean(value):
    value = re.sub(r"<[^>]+>", " ", value or "")
    value = re.sub(r"\s+", " ", value)
    return value.strip()

def main():
    items, seen = [], set()
    for category, label, query in QUERIES:
        url = "https://news.google.com/rss/search?" + urllib.parse.urlencode({
            "q": query, "hl": "en-US", "gl": "US", "ceid": "US:en"
        })
        try:
            request = urllib.request.Request(url, headers=HEADERS)
            with urllib.request.urlopen(request, timeout=25) as response:
                root = ET.fromstring(response.read())
            for node in root.findall("./channel/item")[:12]:
                title = clean(node.findtext("title"))
                link = clean(node.findtext("link"))
                source_node = node.find("source")
                source = clean(source_node.text if source_node is not None else "News source")
                raw_date = clean(node.findtext("pubDate"))
                summary = clean(node.findtext("description"))
                if not title or not link or link in seen:
                    continue
                seen.add(link)
                try:
                    published = parsedate_to_datetime(raw_date).astimezone(timezone.utc)
                    date = published.strftime("%Y-%m-%d")
                    timestamp = published.timestamp()
                except Exception:
                    date, timestamp = "", 0
                items.append({
                    "category": category, "label": label, "title": title,
                    "reference": "NEWS-" + hashlib.sha256(link.encode("utf-8")).hexdigest()[:8].upper(),
                    "link": link, "source": source, "date": date,
                    "timestamp": timestamp, "summary": summary[:520]
                })
        except Exception as exc:
            print(f"Feed unavailable for {query!r}: {exc}")
    items.extend([{
        "category": "editorial", "label": "Book Updates",
        "reference": "BOOK-20261220-001",
        "title": "News & Updates page and daily research feed introduced",
        "link": "https://brad-hobbswd.github.io/the-coming-of-christ/",
        "source": "The Coming of Christ", "date": "2026-12-20",
        "timestamp": datetime(2026, 12, 20, tzinfo=timezone.utc).timestamp(),
        "summary": "A dedicated page now brings together dated world developments, biblical and historical research, and editorial updates. The news feed is scheduled to refresh daily; reporting is kept distinct from conclusions about prophetic fulfillment."
    }])
    items.sort(key=lambda item: item["timestamp"], reverse=True)
    payload = {
        "updated_utc": datetime.now(timezone.utc).isoformat(),
        "notice": "Automatically aggregated headlines. Consult linked original sources; reporting is not a determination of prophetic fulfillment.",
        "items": items[:60]
    }
    Path("news.json").write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Wrote {len(payload['items'])} news items.")

if __name__ == "__main__":
    main()
