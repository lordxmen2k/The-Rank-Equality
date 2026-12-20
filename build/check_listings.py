#!/usr/bin/env python3
"""Gate: every listing is an exact slice of its source at the named lines.

Also checks that the manifest and the chapters agree in both directions (no key in
the manifest is unused, no \\listing{key} in a chapter is unknown) and that every
non-ASCII character in a slice is either in the code face or in the fallback list
declared by the preamble (parsed from the preamble, not copied here).
"""
import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import gen_listings as G

ROOT = G.ROOT
PREAMBLE = ROOT / "source" / "preamble.tex"


def fallback_codepoints():
    text = PREAMBLE.read_text(encoding="utf-8")
    return {int(m, 16) for m in re.findall(r'\\XeTeXcharclass"([0-9A-Fa-f]+)', text)}


def main():
    rows = G.read_manifest()
    keys = {row[0] for row in rows}
    bad = 0

    for row in rows:
        key = row[0]
        dst = G.OUT / (key + ".tex")
        if not dst.exists():
            print("listing %s: not generated" % key)
            bad += 1
            continue
        if dst.read_text(encoding="utf-8") != G.render(row):
            print("listing %s: committed file differs from its slice" % key)
            bad += 1

    used = set()
    for ch in sorted((ROOT / "source" / "chapters").glob("ch*.tex")):
        text = ch.read_text(encoding="utf-8")
        for m in re.finditer(r"\\listing\{([A-Za-z0-9_]+)\}", text):
            if m.group(1) not in keys:
                print("%s: unknown listing key %s" % (ch.name, m.group(1)))
                bad += 1
            used.add(m.group(1))
    for key in sorted(keys - used):
        print("manifest key never placed in a chapter: %s" % key)
        bad += 1

    from fontTools.ttLib import TTFont
    dej = TTFont(str(ROOT / "fonts" / "DejaVuSansMono.ttf")).getBestCmap()
    xit = TTFont(str(ROOT / "fonts" / "XITSMath-Regular.otf")).getBestCmap()
    fallback = fallback_codepoints()
    for row in rows:
        lines = (ROOT / row[1]).read_text(encoding="utf-8").splitlines()
        text = "\n".join(lines[row[2] - 1:row[3]])
        for ch in sorted(set(text)):
            cp = ord(ch)
            if cp > 127 and cp not in dej:
                if cp not in fallback:
                    print("listing %s: U+%04X missing from the code face and not in the fallback list"
                          % (row[0], cp))
                    bad += 1
                elif cp not in xit:
                    print("listing %s: fallback face lacks U+%04X" % (row[0], cp))
                    bad += 1

    print("check_listings: %s" % ("ok" if bad == 0 else "%d problem(s)" % bad))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
