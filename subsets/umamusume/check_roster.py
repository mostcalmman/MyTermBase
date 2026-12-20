"""Verify the two Umamusume name tables against a saved Japanese character page."""

import argparse
import csv
import re
import sys
from html.parser import HTMLParser
from pathlib import Path


class CharacterPage(HTMLParser):
    """Extract character names from the Japanese portal's profile cards."""

    def __init__(self):
        super().__init__()
        self.names = []
        self.in_name = False

    def handle_starttag(self, tag, attrs):
        if tag == "p":
            self.in_name = "name" in dict(attrs).get("class", "").split()

    def handle_endtag(self, tag):
        if tag == "p":
            self.in_name = False

    def handle_data(self, data):
        if self.in_name and data.strip():
            self.names.append(data.strip())


def check_roster(page, directory):
    html = page.read_text(encoding="utf-8")
    parser = CharacterPage()
    parser.feed(html)
    names = set(parser.names)
    links = set(re.findall(r'href="/character/([a-z0-9_-]+)/?"', html))
    if len(names) < 175 or len(names) != len(links):
        raise ValueError("Unexpected character page. Check the download and card markup.")
    sources = set()
    for category in ("roster", "npc"):
        with (directory / f"{category}.csv").open(encoding="utf-8-sig", newline="") as f:
            sources.update(row["source"] for row in csv.DictReader(f))
    missing = names - sources
    if missing:
        raise ValueError("Missing characters: " + ", ".join(sorted(missing)))
    print(f"Official roster: {len(names)}/{len(names)} covered")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("page", type=Path)
    try:
        check_roster(parser.parse_args().page, Path(__file__).resolve().parent / "characters")
    except (OSError, ValueError, csv.Error) as error:
        sys.exit(str(error))
