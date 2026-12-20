# Research log — The Rank Equality

Chronological decision record. Newest at the bottom.

## 20 December 2026

- Direction fixed by the owner: PhD-level academic register; every equation shown with code;
  the Lean code of the result is central; the Riemann volume of the series guides the
  structure only; reserved DOI 10.5281/zenodo.25461026.
- Evidence base: the deep-research dossier of 20 December 2026 (33 sources) on OpenAI's
  `openai/math` release of 19 December 2026 (commit `25d68c071b4859f800ddbe07a3d51f37830104d2`,
  01:19:36 UTC 20 December 2026), family 386: four manuscripts (896, 606, 988 and 79 pages),
  the Lean scope document `lean/docs/386.md`, six comparator statements in five challenge
  files, the solution module `OAI.NumberTheory.BSD.WeakBSD` (108 lines), and the independent
  replay recorded by Andrew Sutherland at `math.mit.edu/~drew/openai-bsd/` (48 of 48 checks
  passed, last updated 2026-12-20 13:19 UTC).
- Primary artifacts fetched at the pinned commit and stored: the Lean challenge files, their
  JSON configurations, the solution module, the scope document, the paper READMEs, and the
  five PDFs (four of 19 December 2026 and the low-Selmer-corank paper of 7 October 2026), in
  `lean/` and `research/raw/`. SHA-256 and page counts are in `research/source_ledger.md`.
- Cover style drawn: attempt 0 drew vintage NASA poster from the full pool of 14, a collision
  with a style already printed in the series; attempt 1 drew **paper-cut layers** from the
  nine unused styles (seed `c34646f40736`). Recorded in `research/cover_draw.json`.
- Title: four candidates written to `research/title_candidates.md` and put to the owner.
  Working title **The Rank Equality**, subtitle *The Birch and Swinnerton-Dyer Conjecture,
  the Lean Proof, and the Leading Coefficient Left Open*.
- Structural guide: the Riemann volume of the series (parts: the claim; the mathematics; the
  method, step by step; the proof in natural language; the verification; the state of play;
  the verdict) adapted to this title's own shape, register and design.
- Interior design: "the referee's fair copy" — ivory paper ground, black ink, oxblood accent,
  Alegreya and Alegreya Small Caps, DejaVu Sans Mono for code (with explicit fallback for the
  three script letters the face lacks), XITS Math for mathematics. Different ground, palette,
  type and furniture from every earlier title.
- Chosen title: **The Rank Equality** (owner's confirmation, 20 December 2026); see
  `research/title_candidates.md`. The covers were built from `art/plate_front.png` and
  `art/plate_back.png` by `build/make_covers.sh` (paper-cut layers, light type on the dark
  fields). The back plate was regenerated once to restrict its bands to the frame and once to
  composite each band with its own region; both defects are recorded in `research/corrections.md`.
- The nine-curve table was recomputed after adding a `steps` column to `data/curves.tsv`
  (eight height steps for 389a1 and 5077a1); all nine quotients are 1 to five decimals except
  53a1 and 389a1, which print 0.99999.
- Covers bound into the book, after the owner's correction that they were left outside the PDF:
  `source/main.tex` now opens with `\fullbleed{../figures/cover_front.pdf}` on page 1 and closes
  with `\fullbleed{../figures/cover_back.pdf}` on the last page, both `\thispagestyle{empty}`,
  following the series convention read in `/workspace/The-Verifiability-Gap/source/main.tex`
  (there: 350 pages = one front cover, 348 interior, one back cover; `\bookPages` = total - 2).
  The main matter switches folios by hand (`\pagenumbering{arabic}` and `\@mainmattertrue`)
  rather than with `\mainmatter`, which on a twoside `openany` book inserts a blank leaf after
  the cover leaf. The half-title is page 2 and carries folio i; `\bookPages` prints 219 and the
  finished book has 221 pages, the interior having lost the one blank leaf that the old
  pagination needed before Part I.
