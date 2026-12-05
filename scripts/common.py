"""Shared helpers for harness scripts. Standard library only."""
import csv
import os
import re
import sys

DOMAINS = ["science", "technology", "procedure", "institutions", "geography", "period",
           "gear", "jargon", "logistics", "medicine", "culture"]
STATUSES = ["established", "contested", "extrapolation", "invention"]


def book_path(args):
    if not args:
        sys.exit("usage: script.py books/<slug> [...]")
    p = args[0].rstrip("/")
    if not os.path.isdir(p):
        sys.exit(f"not a directory: {p}")
    return p


def read_csv(path):
    if not os.path.exists(path):
        return []
    with open(path, newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    return [r for r in rows if any((v or "").strip() for k, v in r.items() if k != "id")]


def split_ids(value):
    return [x.strip() for x in re.split(r"[;,]", value or "") if x.strip()]


def md_tables(path):
    """Return list of tables; each table is a list of dicts keyed by header."""
    if not os.path.exists(path):
        return []
    tables, cur, header = [], None, None
    for line in open(path, encoding="utf-8"):
        line = line.rstrip("\n")
        if line.strip().startswith("|"):
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if header is None:
                header, cur = cells, []
            elif all(re.fullmatch(r":?-{2,}:?", c) for c in cells if c):
                continue
            else:
                cur.append(dict(zip(header, cells)))
        else:
            if header is not None:
                tables.append(cur)
            header, cur = None, None
    if header is not None:
        tables.append(cur)
    return tables


def field(path, name):
    """Read `name: value` from a markdown file."""
    if not os.path.exists(path):
        return ""
    for line in open(path, encoding="utf-8"):
        m = re.search(rf"\b{name}:\s*([^\s<][^<\n]*?)\s*(?:\s{{2,}}|$)", line)
        if m:
            return m.group(1).strip()
    return ""


def word_count(text):
    text = re.sub(r"<!--.*?-->", " ", text, flags=re.S)
    text = re.sub(r"^---\n.*?\n---\n", " ", text, flags=re.S)
    return len(re.findall(r"[A-Za-z0-9’'\-]+", text))


class Report:
    def __init__(self, title):
        self.title, self.errors, self.warnings, self.info = title, [], [], []

    def error(self, msg):
        self.errors.append(msg)

    def warn(self, msg):
        self.warnings.append(msg)

    def note(self, msg):
        self.info.append(msg)

    def print(self):
        print(f"# {self.title}\n")
        for line in self.info:
            print(line)
        if self.info:
            print()
        print(f"Errors: {len(self.errors)}   Warnings: {len(self.warnings)}")
        for e in self.errors:
            print(f"  ERROR  {e}")
        for w in self.warnings:
            print(f"  WARN   {w}")
        return 1 if self.errors else 0
