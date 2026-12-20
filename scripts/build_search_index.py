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

def section_for(filename):
    name = filename.lower()
    if name in {"index.html", "contents.html"}:
        return "Book Overview & Table of Contents"
    if name in {"preface.html", "dedication.html", "acknowledge.html", "author.html", "publication.html", "reader.html"}:
        return "Front Matter & Reading Guide"
    if name.startswith("chap"):
        try:
            number = int(re.search(r"chap(\\d+)", name).group(1))
        except (AttributeError, ValueError):
            return "Main Book"
        if number <= 3: return "Part One · The Promise of His Coming"
        if number <= 6: return "Part Two · The Gathering, Resurrection, and Appearing"
        if number <= 9: return "Part Three · Daniel, the Tribulation, and the Day of the Lord"
        if number <= 12: return "Part Four · Israel, the Witnesses, and the Kingdom"
        return "Part Five · The Return of the King and the Final Kingdom"
    if name.startswith("apex"):
        return "Appendices & Research References"
    if name in {"conclude.html"}:
        return "Final Conclusion"
    if name in {"news.html"}:
        return "News, Research & Editorial Updates"
    if name in {"part1.html"}:
        return "Book Structure & Parts"
    return "Book Content"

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
            "section": section_for(path.name),
            "text": text[:60000]
        })
    Path("search-index.json").write_text(json.dumps({"pages": pages}, ensure_ascii=False, separators=(",", ":")) + "\n", encoding="utf-8")
    print(f"Indexed {len(pages)} pages.")

if __name__ == "__main__":
    main()
