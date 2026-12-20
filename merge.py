"""Build one independent Immersive Translate CSV per direct child of subsets/."""

import argparse
import csv
import io
import re
import sys
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parent
HEADER = ["source", "target", "tgt_lng"]


def read_terms(directory):
    terms, seen = [], {}
    for path in sorted(directory.rglob("*.csv")):
        label = path.relative_to(directory.parent)
        if path.is_symlink() or directory.resolve() not in path.resolve().parents:
            raise ValueError(f"{label}: CSV must belong to this subset")
        with path.open(encoding="utf-8-sig", newline="") as f:
            reader = csv.reader(f, strict=True)
            if next(reader, None) != HEADER:
                raise ValueError(f"{label}: expected {','.join(HEADER)}")
            before = len(terms)
            for row in reader:
                where = f"{label}:{reader.line_num}"
                if len(row) != 3 or any(
                    not v or v != v.strip() or "\n" in v or "\r" in v for v in row
                ):
                    raise ValueError(f"{where}: expected three non-empty, trimmed fields")
                source, _, lang = row
                if lang != "zh-CN":
                    raise ValueError(f"{where}: expected zh-CN")
                key = unicodedata.normalize("NFC", source).casefold()
                if key in seen:
                    raise ValueError(f"{where}: duplicate {source!r}, first at {seen[key]}")
                seen[key] = where
                terms.append(row)
            if len(terms) == before:
                raise ValueError(f"{label}: missing data rows")
    if not terms:
        raise ValueError(f"No glossary entries in {directory}")
    return sorted(terms, key=lambda row: (-len(row[0]), row[0]))


def render(rows):
    buf = io.StringIO(newline="")
    writer = csv.writer(buf, lineterminator="\n")
    writer.writerow(HEADER)
    writer.writerows(rows)
    return buf.getvalue().encode("utf-8")


def build(root, subset=None, check=False):
    source = root / "subsets"
    output = root / "merged"
    names = sorted(p.name for p in source.iterdir() if p.is_dir() and not p.name.startswith("."))
    if not names or (subset is not None and subset not in names):
        raise ValueError(f"Choose a subset from: {', '.join(names) or '(none)'}")

    # Validate every requested subset before writing any files.
    plans = {}
    selected = names if subset is None else [subset]
    for name in selected:
        directory = source / name
        if not re.fullmatch(r"[a-z0-9][a-z0-9_-]*", name) or directory.resolve() != source.resolve() / name:
            raise ValueError(f"Invalid subset directory: {name}")
        rows = read_terms(directory)
        path = output / f"{name}.csv"
        if path.is_symlink():
            raise ValueError(f"Unexpected output link: {path}")
        plans[path] = (render(rows), len(rows))

    if check and subset is None:
        extras = set(output.glob("*.csv")) - plans.keys()
        if extras:
            raise ValueError("Unexpected output: " + ", ".join(sorted(p.name for p in extras)))
    for path, (data, count) in plans.items():
        if check:
            if not path.is_file() or path.read_bytes() != data:
                raise ValueError(f"{path.name} missing or stale. Run python merge.py {path.stem}")
        else:
            output.mkdir(exist_ok=True)
            path.write_bytes(data)
        print(f"merged/{path.name}: {count} terms")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("subset", nargs="?", help="one folder in subsets/ (default: build each separately)")
    parser.add_argument("--check", action="store_true", help="verify outputs without writing")
    args = parser.parse_args()
    try:
        build(ROOT, args.subset, args.check)
    except (OSError, ValueError, csv.Error) as error:
        sys.exit(str(error))
