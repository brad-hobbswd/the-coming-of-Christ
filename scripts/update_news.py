import json
from datetime import datetime, timezone
from pathlib import Path

SITE = "https://brad-hobbswd.github.io/the-coming-of-christ/"

# This file is intentionally limited to updates about this book and its website.
# No external news feeds or unrelated websites are collected.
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
        "title": "News & Updates redesigned as project cards",
        "link": SITE + "news.html",
        "date": "2026-12-20",
        "summary": "The News & Updates page now uses a responsive card layout and is reserved exclusively for developments concerning The Coming of Christ, including manuscript work, research, editorial changes, and website improvements."
    },
    {
        "category": "project",
        "label": "Book & Publication",
        "reference": "BOOK-20261220-001",
        "title": "A dedicated project update record introduced",
        "link": SITE,
        "date": "2026-12-20",
        "summary": "A dedicated page records developments connected to The Coming of Christ. Updates are kept distinct from general headlines so readers can follow the progress of this book and its website."
    }
]

def main():
    payload = {
        "updated_utc": datetime.now(timezone.utc).isoformat(),
        "notice": "Project updates concerning The Coming of Christ by Bradley Hobbs and its official website. No unrelated news feeds are included.",
        "items": PROJECT_UPDATES
    }
    Path("news.json").write_text(
        json.dumps(payload, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8"
    )
    print(f"Wrote {len(PROJECT_UPDATES)} project updates.")

if __name__ == "__main__":
    main()
