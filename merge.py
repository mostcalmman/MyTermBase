"""Build the UTF-8 Immersive Translate glossary from the editable CSVs."""

import argparse
import csv
import io
import re
import sys
import unicodedata
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parent
HEADER = ["source", "target", "tgt_lng"]


def read_terms(directory):
    terms, seen = [], {}
    for path in sorted(directory.glob("*.csv")):
        with path.open(encoding="utf-8-sig", newline="") as f:
            reader = csv.reader(f, strict=True)
            if next(reader, None) != HEADER:
                raise ValueError(f"{path.name}: expected {','.join(HEADER)}")
            for row in reader:
                where = f"{path.name}:{reader.line_num}"
                if len(row) != 3 or any(not v or v != v.strip() or '\n' in v or '\r' in v for v in row):
                    raise ValueError(f"{where}: expected three non-empty, trimmed fields")
                source, _, lang = row
                if row == HEADER or (directory.name == "zh_Hans" and lang != "zh-CN"):
                    raise ValueError(f"{where}: unexpected header or language")
                key = (unicodedata.normalize("NFC", source).casefold(), lang)
                if key in seen:
                    raise ValueError(f"{where}: duplicate {source!r}, first at {seen[key]}")
                seen[key] = where
                terms.append(row)
    if not terms:
        raise ValueError(f"No glossary entries in {directory}")
    return sorted(terms, key=lambda row: (-len(row[0]), row[0], row[2]))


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
    for category in ("name", "npc"):
        with (directory / f"{category}_{directory.name}.csv").open(encoding="utf-8-sig", newline="") as f:
            sources.update(row["source"] for row in csv.DictReader(f))
    missing = names - sources
    if missing:
        raise ValueError("Missing characters: " + ", ".join(sorted(missing)))
    print(f"Official roster: {len(names)}/{len(names)} covered")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("target", nargs="?", default="zh_Hans")
    parser.add_argument("--check", action="store_true", help="verify the merged CSV without writing")
    parser.add_argument("--roster", type=Path, help="check a downloaded umamusume.jp/character/ HTML file")
    args = parser.parse_args()
    if not re.fullmatch(r"[a-zA-Z][a-zA-Z0-9_-]*", args.target) or args.target == "merged":
        parser.error("expected a language directory such as zh_Hans")
    rows = read_terms(ROOT / args.target)
    if args.roster:
        check_roster(args.roster, ROOT / args.target)
    buf = io.StringIO(newline="")
    writer = csv.writer(buf, lineterminator="\n")
    writer.writerow(HEADER)
    writer.writerows(rows)
    data = buf.getvalue().encode("utf-8")
    output = ROOT / "merged" / f"{args.target}_merged.csv"
    if args.check:
        if output.read_bytes().replace(b"\r\n", b"\n") != data:
            sys.exit(f"{output.name} is stale. Run python merge.py {args.target}")
    else:
        output.parent.mkdir(exist_ok=True)
        output.write_bytes(data)
    print(f"{output.name}: {len(rows)} terms")


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, csv.Error) as error:
        sys.exit(str(error))
