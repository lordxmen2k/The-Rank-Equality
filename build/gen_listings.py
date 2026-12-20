#!/usr/bin/env python3
"""Generate source/listings/<key>.tex from research/listings.tsv.

Each listing is an exact slice of a file in this repository: the manifest names the
path and the inclusive line range.  The gate check_listings.py re-renders every
slice and compares it byte for byte with the committed listing, so a listing can
never drift from its source.
"""
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
MANIFEST = ROOT / "research" / "listings.tsv"
OUT = ROOT / "source" / "listings"

HEADER = ("\\begin{listingpanel}{%s  /  lines %d--%d}\n"
          "\\begin{Verbatim}[numbers=left, firstnumber=%d, numbersep=6pt, "
          "xleftmargin=2.1em, fontsize=\\fontsize{7.3}{9.0}\\selectfont, "
          "breaklines, breakanywhere, breakautoindent=false, breakindent=2.1em, "
          "breaksymbolleft={}]\n")
FOOTER = "\\end{Verbatim}\n\\end{listingpanel}\n"


def read_manifest():
    rows = []
    for i, line in enumerate(MANIFEST.read_text(encoding="utf-8").splitlines()):
        if i == 0 or not line.strip():
            continue
        parts = line.split("|")
        if len(parts) != 5:
            raise SystemExit("manifest line %d: expected 5 fields, got %d" % (i + 1, len(parts)))
        key, path, first, last, note = parts
        rows.append((key, path, int(first), int(last), note))
    return rows


def render(row):
    key, path, first, last, note = row
    src = ROOT / path
    if not src.exists():
        raise SystemExit("listing %s: missing source %s" % (key, path))
    lines = src.read_text(encoding="utf-8").splitlines()
    if first < 1 or last > len(lines) or first > last:
        raise SystemExit("listing %s: line range %d--%d outside %s (%d lines)"
                         % (key, first, last, path, len(lines)))
    body = "\n".join(lines[first - 1:last])
    if "\\end{Verbatim}" in body:
        raise SystemExit("listing %s: slice contains the end of Verbatim" % key)
    text = (HEADER % (path, first, last, first)) + body + "\n" + FOOTER
    return text


def main():
    rows = read_manifest()
    OUT.mkdir(parents=True, exist_ok=True)
    keys = set()
    for row in rows:
        key = row[0]
        if key in keys:
            raise SystemExit("duplicate key in manifest: %s" % key)
        keys.add(key)
        text = render(row)
        dst = OUT / (key + ".tex")
        dst.write_text(text, encoding="utf-8")
        print("%-12s %s lines %d--%d" % (key, row[1], row[2], row[3]))
    print("wrote %d listings" % len(rows))
    return 0


if __name__ == "__main__":
    sys.exit(main())
