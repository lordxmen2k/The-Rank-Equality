#!/usr/bin/env python3
"""Gate: the manuscript is structurally complete.

Per chapter: title and label, a lead paragraph, at least one listing, one finding or
caveat box, four to six exercises with the same number of solutions at the back,
at least three index entries, a citation drawn from research/sources.tsv, and no
banned string.  Labels are unique across the whole manuscript.
"""
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
CH = ROOT / "source" / "chapters"
SOL = ROOT / "source" / "solutions"
NCHAPTERS = 17
WORD_FLOOR = 1300
BANNED = ["Mavis", "MiniMax", "PLACEHOLDER", "TODO", "lorem ipsum", "as an AI", "\\cite{"]


def sources():
    out = set()
    for line in (ROOT / "research" / "sources.tsv").read_text(encoding="utf-8").splitlines():
        if line.strip():
            out.add(int(line.split("\t")[0]))
    return out


def count_words(text):
    t = re.sub(r"\\listing\{[^}]*\}", " ", text)
    t = re.sub(r"\\idx\{[^}]*\}", " ", t)
    t = re.sub(r"\\label\{[^}]*\}", " ", t)
    t = re.sub(r"\\src\{[^}]*\}", " ", t)
    t = re.sub(r"\\ref\{[^}]*\}", " ", t)
    t = re.sub(r"\\eqref\{[^}]*\}", " ", t)
    t = re.sub(r"\\[A-Za-z]+\*?(\[[^\]]*\])?", " ", t)
    t = re.sub(r"[^A-Za-z0-9'\- ]", " ", t)
    return len(re.findall(r"[A-Za-z][A-Za-z'\-]+", t))


def main(numbers=None):
    bad = 0
    labels = {}
    SRC = sources()
    for n in (numbers if numbers else range(1, NCHAPTERS + 1)):
        name = "ch%02d.tex" % n
        path = CH / name
        if not path.exists():
            print("%s: missing" % name)
            bad += 1
            continue
        text = path.read_text(encoding="utf-8")

        def need(cond, msg, name=name):
            nonlocal bad
            if not cond:
                print("%s: %s" % (name, msg))
                bad += 1

        need(re.search(r"\\chapter\{[^}]+\}", text) is not None, "no chapter command")
        need("\\label{ch:%02d}" % n in text, "no chapter label")
        need("\\chapterlead{" in text, "no chapterlead")
        need("\\chapter*" not in text, "uses a starred chapter")
        need(len(re.findall(r"\\listing\{[A-Za-z0-9_]+\}", text)) >= 1, "no listing")
        need("\\begin{findingbox}" in text or "\\begin{caveatbox}" in text,
             "no findingbox or caveatbox")
        ex = len(re.findall(r"\\begin\{exercise\}", text))
        need(4 <= ex <= 6, "%d exercises (want 4--6)" % ex)
        idx = len(re.findall(r"\\idx\{[^}]+\}", text))
        need(idx >= 3, "%d index entries (want >= 3)" % idx)
        cites = sorted({int(x) for x in re.findall(r"\\src\{([0-9]+)\}", text)})
        need(len(cites) >= 1, "no citation")
        for c in cites:
            if c not in SRC:
                print("%s: cites [%d], not in research/sources.tsv" % (name, c))
                bad += 1
        for m in re.finditer(r"\\label\{([^}]+)\}", text):
            lab = m.group(1)
            if lab in labels:
                print("%s: duplicate label %s (also in %s)" % (name, lab, labels[lab]))
                bad += 1
            labels[lab] = name
        words = count_words(text)
        need(words >= WORD_FLOOR, "%d words (floor %d)" % (words, WORD_FLOOR))
        for b in BANNED:
            if b in text:
                print("%s: banned string %r" % (name, b))
                bad += 1
        if "??" in text:
            print("%s: literal ?? in source" % name)
            bad += 1

        spath = SOL / name
        if not spath.exists():
            print("solutions/%s: missing" % name)
            bad += 1
        else:
            stext = spath.read_text(encoding="utf-8")
            nsol = len(re.findall(r"\\begin\{solution\}", stext))
            if nsol != ex:
                print("solutions/%s: %d solutions for %d exercises" % (name, nsol, ex))
                bad += 1
            for b in BANNED:
                if b in stext:
                    print("solutions/%s: banned string %r" % (name, b))
                    bad += 1

    print("check_manuscript: %s" % ("ok" if bad == 0 else "%d problem(s)" % bad))
    return 1 if bad else 0


if __name__ == "__main__":
    args = [int(a) for a in sys.argv[1:]]
    sys.exit(main(args))
