"""Check the public supplement before packaging it and before deploying Pages."""
from collections import Counter
from html.parser import HTMLParser
from pathlib import Path
import re
import sys
from urllib.parse import unquote, urlsplit


class Page(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.ids = Counter()
        self.links = []
        self.contents = []
        self.in_contents = False
        self.text = path.read_text(encoding="utf-8")
        self.feed(self.text)

    def handle_starttag(self, tag, attrs):
        values = dict(attrs)
        if values.get("id"):
            self.ids[values["id"]] += 1
        if tag == "nav" and values.get("aria-labelledby") == "appendices":
            self.in_contents = True
        if self.in_contents and tag == "a":
            self.contents.append(values["href"])
        for key in ("href", "src"):
            if values.get(key):
                self.links.append(values[key])

    def handle_endtag(self, tag):
        if tag == "nav":
            self.in_contents = False


def check(directory):
    root = Path(directory).resolve()
    pages = {}
    problems = []
    for path in root.rglob("*"):
        name = path.relative_to(root).as_posix()
        if path.is_symlink():
            problems.append(f"Symlink: {name}")
        if not path.is_file():
            continue
        if (name.startswith((".", "superseded/", "project/", "live/", "10_archive/"))
                or any(term in name for term in ("status.html", "manuscript", "agents.coding.html",
                                                "agent-families/", "undermind.", "agents.coding/"))
                or path.suffix not in {".html", ".js", ".css", ".csv", ".jpg", ".png", ".md", ".yaml", ".json"}
                or (path.suffix == ".json" and path.name != "test_embeddings.json")):
            problems.append(f"Unexpected release file: {name}")
        if path.suffix == ".html":
            pages[path] = Page(path)
            duplicates = [key for key, n in pages[path].ids.items() if n > 1]
            if duplicates:
                problems.append(f"{name} has duplicate anchors {duplicates[:5]}")
        if path.suffix in (".html", ".md", ".csv", ".json", ".yaml"):
            text = path.read_text(encoding="utf-8")
            if any(term in text for term in ("file:///", "/Users/", "/Volumes/", "mth_review_working",
                                              "mth-participation-review-working", "localhost:", "127.0.0.1:",
                                              "manuscript-references.", "agents.coding.zip", "_scratch/")):
                problems.append(f"Internal reference in {name}")

    count = 0
    for path, page in pages.items():
        for link in page.links:
            url = urlsplit(link)
            if url.scheme or url.netloc:
                continue
            target = (path.parent / unquote(url.path)).resolve() if url.path else path
            if target.is_dir():
                target /= "index.html"
            # A redirect page passes the bookmark on, so look for it on the page it opens.
            for _ in range(3):
                stub = pages.get(target)
                if not (url.fragment and stub and "+ location.search + location.hash" in stub.text
                        and len(stub.links) == 1):
                    break
                target = (target.parent / unquote(urlsplit(stub.links[0]).path)).resolve()
            if (not target.is_relative_to(root) or not target.is_file()
                    or (url.fragment and target in pages and unquote(url.fragment) not in pages[target].ids)):
                problems.append(f"{path.relative_to(root)} -> {link}")
            count += 1
    home = pages[root / "index.html"]
    chapters = ("a", "b", "b-add", "c", "d", "e", "f")
    if "appendix-h" in home.ids or "appendix-i" in home.ids:
        chapters += ("h", "i")
    if "appendix-j" in home.ids:
        chapters += ("j",)
    main = ["#appendix-" + c for c in chapters] + ["#tables", "#protocols"]
    if home.contents[:len(main)] != main or len(home.contents) != len(set(home.contents)):
        problems.append("Check the order and uniqueness of the links in Contents.")
    if not {"reading-mode", "agents-review", "agents-assessment", "agents-schema", "decisions",
            "styles-review", "styles-assessment", "styles-schema", "agents-and-styles"}.issubset(home.ids):
        problems.append("Reading mode or a review section is missing.")
    tables = re.findall(r'>Table ([A-I]\d+)\. ', home.text.split('id="tables"><summary>')[-1].split('</details>')[0])
    protocols = re.findall(r'<summary>Protocol ([A-I][.\d]+)\. ', home.text)
    if len(set(tables)) < 50 or len(set(protocols)) < 22:
        problems.append("A numbered table or protocol is missing.")
    if problems:
        raise SystemExit("\n".join(problems[:30]))
    print(f"{len(pages)} pages, {count} local targets, {len(set(tables))} tables, "
          f"{len(set(protocols))} protocols. All checks passed.")


if __name__ == "__main__":
    check(sys.argv[1] if len(sys.argv) > 1 else "_site")
