# Corrections and open uncertainties

What had to be corrected while preparing this edition, and what remains uncertain. Nothing
here is smoothed over in the text.

## Record-level points

- **The catalogue sentence is not the proved statement.** `CONTENTS.md` (family 386) says the
  family "resolves the Birch and Swinnerton-Dyer conjecture in its Millennium Prize
  formulation". `history.md`, the paper and the preprint README all leave the leading
  coefficient undetermined in general. The book follows the paper.
- **The earlier commit carries 893 pages, the merge 896.** The commit
  `82134501e62799757b9ca899d24403885c3dd1bf` (author Dan Roberts, 00:31:14 UTC) holds an
  893-page PDF titled "The rank conjecture of Birch and Swinnerton-Dyer for elliptic curves
  over Q"; pull request #10's head `da599f2c` is stamped 00:51:35 UTC and the merge
  `25d68c07` 01:19:36 UTC. Not a discrepancy about the result.
- **The count of independent checks moved 40 to 48 during 20 December.** The 05:50 UTC reading
  of Sutherland's page covered five challenges (40 checks); the 13:19 UTC page lists a sixth,
  extracted elliptic-Riemann-hypothesis challenge, with all 48 passing.
- **The scope table's line range for the BSD statement** is `BSD.lean#L53-L56`; in the file at
  the pinned commit the theorem `weakBSD` begins on line 56 and its `sorry` is on line 57
  (line 53 is the `variable` binder). Recorded as an anchor slip, not a defect of the check.
- **Zenodo reservation.** The DOI 10.5281/zenodo.25461026 does not resolve (doi.org 404,
  DataCite 404, Zenodo API blocked from this network) because the record is reserved and not
  yet published. Expected; flagged for reconciliation at release.
- **No reasoning trace** exists for family 386 in the repository's reasoning summaries (they
  cover ten other families).

## Arithmetic and verification points

- The book's own arithmetic tables are computed by the code in this repository with
  standard-library Python and are *not* quotations from a database; where a known value
  exists in the literature it is cited, and the check is that the computed identities hold.
- The kernel replay is Sutherland's, not this book's: no Lean toolchain was available in the
  environment that built the book, and the book says so.

## Points found while writing and building this edition

- **The prime-sum normalisation in this edition's own code was wrong and was corrected.**
  `code/lfunction.py` divided the term for `p^j` by `p^{j/2}` instead of `p^j`, so `T_L` did not
  approach the analytic rank. The formula of the paper (§1.1, Corollary 16.1) is
  `T_L = -(2/L^2) sum A(p^j) log p p^{-j} (L - j log p)`; with that denominator the computed
  `T_L` approaches `r_an` for all nine curves (`data/table_tl.tsv`). The bug lived only in
  the book's code, not in the papers.
- **Two quotients print 0.99999, not 1.00000.** In the nine-curve table the quotient
  `c_r |tors|^2 / (Omega Reg prod c_p)` is printed 0.99999 for 53a1 and 389a1 because the
  computation truncates the height and the Cauchy integral at a finite number of steps. The
  table prints the digits it computed; the text says so.
- **`bsd.py table` needs eight steps for 389a1 and 5077a1.** The `steps` column of
  `data/curves.tsv` was added, and the table loop reads it; at the default of six steps those
  two regulators had not converged.
- **The back plate's bands were clipped and its compositing was rebuilt.** The first cut of
  `art/plate_back.png` let the band polygons run below the calm bottom fifth and failed the
  plate gate; they are now clipped at y = 2160. A second defect — the bands were composited
  with the "below the edge" mask instead of the band region, so only the top band showed —
  was found when the back cover was compiled and the picture did not match the bands the
  generator described; it was corrected and the plate regenerated.
- **The contrast gate checks different fields on the two covers.** The front cover sets
  light type on its slate-blue strip; the back cover sets its blurb above the first band and
  carries no type on a slate-blue strip (its top band is bone). The gate now measures the
  blurb field of the back plate instead of borrowing the front's strip.
- **`\Sha` is a macro.** Alegreya lacks U+0428 (Ш); the preamble defines
  `\Sha` as `\ensuremath{\mathrm{Ш}}`, which XITS Math and DejaVu Sans Mono both supply.
- **The plates pass the contrast gate with wide margins** after these fixes (front title
  field 14.55:1, credit field 12.08:1; the same fields on the back plate agree).
- **An unused dictionary in `build/make_data.py` had the wrong sign for 37a1.** `AP_BAD` was
  passed to `weighted_prime_sum` but never read, because the bad prime is excluded inside the
  sum; its 37a1 entry (1 instead of -1) was therefore harmless and misleading at once. The
  dictionary has been removed; the comment records why.
- **A typo in the paper's Example 16.2 is reported, not adopted.** The paper writes
  `y^2 = x^3 - 342x`; the point count it records (8 points at 5, A(5) = -2, A(25) = -6) belong
  to `y^2 = x^3 - 34^2 x`. Chapter 5 says so in a referee's note and verifies the recurrence
  for the stated counts; the printed "342" is read as a lost superscript.
- **A zero-location sentence in an early draft of Chapter 5 was wrong and was corrected.**
  The draft said every zero of `L(E,s)` has real part 1/2; in the book's normalisation the
  completion is `\Lambda(E,s) = (\sqrt N/2\pi)^s\Gamma(s)L(E,s)` with functional equation
  `s \leftrightarrow 2-s`, so the zeros in the critical strip have real part 1, and the
  companion paper states exactly that. The argument of the chapter needed only that the line
  `\operatorname{Re} w = -\sigma` with `0<\sigma<1/2` carries no zero.
- **The solutions environment printed `Chapter.0` on every solution.** The counter was never
  stepped. The preamble now steps it and the wrapper `source/solutions.tex` sets
  `\thesolution` to the chapter's own number and resets the counter per chapter, so the
  fourth solution of Chapter 3 prints as 3.4.
- **Two long-token overfulls in the back matter.** The 40-character commit hashes in the notes
  and the identifier `HasMeromorphicContinuation` in the glossary overflowed the measure (up
  to 101 pt); the hashes are now wrapped in `\seqsplit` and the glossary columns narrowed.
- **The back cover's mathematics now uses XITS Math** like the book, rather than the default
  Computer Modern math of the cover document.
