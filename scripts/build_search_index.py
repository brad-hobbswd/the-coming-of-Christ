from html.parser import HTMLParser
from pathlib import Path
import json
import re

SKIP = {"script", "style", "noscript", "svg"}
class TextExtractor(HTMLParser):
    def __init__(self):
        super().__init__()
        self.skip = 0
        self.parts = []
    def handle_starttag(self, tag, attrs):
        if tag in SKIP:
            self.skip += 1
    def handle_endtag(self, tag):
        if tag in SKIP and self.skip:
            self.skip -= 1
    def handle_data(self, data):
        if not self.skip:
            value = re.sub(r"\s+", " ", data).strip()
            if value:
                self.parts.append(value)

def main():
    pages = []
    for path in sorted(Path(".").glob("*.html")):
        if path.name == "search.html":
            continue
        parser = TextExtractor()
        parser.feed(path.read_text(encoding="utf-8"))
        text = " ".join(parser.parts)
        title = parser.parts[0] if parser.parts else path.stem
        match = re.search(r"<title[^>]*>(.*?)</title>", path.read_text(encoding="utf-8"), re.I | re.S)
        if match:
            title = re.sub(r"<[^>]+>", "", match.group(1)).strip()
        pages.append({
            "url": path.name,
            "title": title,
            "section": path.stem.replace("chap", "Chapter ").replace("apex", "Appendix ").replace("-", " ").title(),
            "text": text[:60000]
        })
    Path("search-index.json").write_text(json.dumps({"pages": pages}, ensure_ascii=False, separators=(",", ":")) + "\n", encoding="utf-8")
    print(f"Indexed {len(pages)} pages.")

if __name__ == "__main__":
    main()
