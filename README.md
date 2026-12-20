# The Rank Equality

**The Birch and Swinnerton-Dyer Conjecture, the Lean Proof, and the Leading Coefficient Left Open**

Gerald Enrique Nelson Mc Kenzie · Tico Internet LLC · 2026 First Edition ·
Apache License 2.0 · DOI `10.5281/zenodo.25461026`

> **Status: the manuscript is finished and the book builds. The book is not
> published.** The DOI above is reserved and does not yet resolve. The
> repository is public and holds the book, its code, its data and the Lean
> snapshot the book reads. The release it studies is the openai/math
> publication of 19 December 2026 at commit
> `25d68c071b4859f800ddbe07a3d51f37830104d2`.

## The claim and what is left of it

On 19 December 2026 OpenAI added to `openai/math` an 896-page manuscript,
*On the Birch and Swinnerton-Dyer Conjecture for elliptic curves over Q*,
proving that for every elliptic curve over the rational numbers the rank of the
Mordell–Weil group equals the order of vanishing of the L-function at 1. A
Lean 4 development formalises the statement in six comparator challenges; an
independent replay by Andrew Sutherland reports 48 of 48 checks passed with the
axioms `propext`, `Classical.choice` and `Quot.sound`.

The **refined formula** for the leading Taylor coefficient — Wiles's Remark 1
in the official problem description — is not proved in general. The paper and
its README say so; `CONTENTS.md` says the release "resolves the Birch and
Swinnerton-Dyer conjecture in its Millennium Prize formulation". The book
follows the paper: the rank equality is established, the coefficient is open,
and the catalogue sentence is true of the official description but not of the
refined formula.

The book states the conjecture, builds its objects from definitions and
computes their invariants for nine curves with the code it prints, reads the
Lean statement and the 108-line solution module line by line, reports the
checks and their limits, and weighs the Clay Mathematics Institute's rules
against the record of 20 December 2026.

## What is in this repository

```
source/                     the book: LaTeX scaffold, front and back matter,
                            five parts and seventeen chapters
source/chapters/            the seventeen chapters
source/solutions/           the solutions, one file per chapter
source/listings/            code listings, exact slices of code/ and lean/
code/                       the arithmetic of the book, standard-library Python
  weierstrass.py            curves, point counts, heights, regulators, torsion
  lfunction.py              Dirichlet series, completed L, the weighted prime sum
  bsd.py                    local data, periods, the refined identity, the table
  flags.py                  the joint law of two filtrations, Gram determinants
data/                       the computed tables the book prints (TSV, table.out)
lean/                       snapshot of the Lean files at the pinned commit:
                            six comparator challenges, BSD.json, docs/386.md
                            and the WeakBSD solution module
figures/                    the figure and the two cover PDFs
art/                        the two cover plates (1800 x 2700)
fonts/                      Alegreya, Alegreya SC, DejaVu Sans Mono, XITS Math
research/                   ledger, sources, log, style, outline, corrections
build/                      generators, gates and the build
output/                     the built PDF
```

## Build

```sh
./build.sh                    # tables, listings, gates, figures, book, verify
sh build/make_covers.sh       # the two covers, separately (a few minutes)
```

Dependencies: XeLaTeX with fontspec, xcolor, tikz, listings/fvextra,
booktabs, hyperref, imakeidx; Python 3 with numpy, PIL, fonttools, pypdf;
poppler utilities (`pdftotext`, `pdffonts`, `pdfinfo`); `makeindex`.

The build recomputes the arithmetic tables from `code/`, regenerates the
listings, runs the manuscript and plate gates, typesets the book, writes the
page and word counts into `source/generated.tex`, copies the PDF to
`output/The Rank Equality.pdf` and runs `build/verify.py` on it. It refuses to
run until `figures/cover_front.pdf` and `figures/cover_back.pdf` exist, because
the book includes them: the front cover is page 1 of the book PDF, full bleed
and without a folio, and the back cover is its final page. `\bookPages` counts
the interior, that is the total less those two pages, as in the series. No Lean
toolchain is required: the book reads a stored snapshot of the files at the
pinned commit and says where the kernel replay is Sutherland's.

The build is pinned: `SOURCE_DATE_EPOCH` is set to the facts date,
20 December 2026, so the PDF carries a fixed creation date.

## The gates

| gate | what it enforces |
| --- | --- |
| `build/check_listings.py` | every listing is the exact slice of its file at the manifest's lines; every manifest key is placed; every glyph in a listing is in the code face or the declared fallback |
| `build/check_manuscript.py` | per chapter: label, lead, listing, box, four to six exercises with a matching solution, three index entries, a citation, labels unique, prose word floor, banned strings |
| `build/check_plates.py` | plate size, mode, edge luminance, calm top quarter and bottom fifth, front and back differ |
| `build/check_contrast.py` | light cover type has contrast against the plate bands it sits on |
| `build/verify.py` | log errors, undefined references, overfull boxes above 25 pt, missing characters, warning count, trim 432 x 648 pt, embedded fonts, stray tokens, outline against the table of contents, safe area of every word |

## The record and its corrections

`research/source_ledger.md` is the only source of truth; `research/corrections.md`
records what had to be corrected while preparing this edition, including the
normalisation error in this edition's own prime-sum code, the anchor slip in
`lean/docs/386.md` (BSD.lean `L53-L56`, the theorem at line 56 with its
`sorry` at 57), and the two quotients that print 0.99999 in the nine-curve
table.

## Licence

Apache License 2.0. See `LICENSE`. The Lean files in `lean/` are a snapshot
of the openai/math repository at the pinned commit and carry the licence of
their source; the papers are cited, not redistributed in the book.
