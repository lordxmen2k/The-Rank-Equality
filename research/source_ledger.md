# Source ledger — The Rank Equality

The book's only source of truth. Every factual statement in the manuscript is written
from a row of this table; the number in the first column is the number the text prints
beside the citation. Where a classical result is mentioned only as the paper reports it,
the row says so and the edition does not present an independently verified identifier.

## A. Table of sources

| # | Source | Identifier / locator | What it supports in the book |
| --- | --- | --- | --- |
| 1 | openai/math, README.md | github.com/openai/math, commit 25d68c071b4859f800ddbe07a3d51f37830104d2 | catalogue framing ("raw research data, rather than polished academic papers"; "some of the unformalized results could have issues"); 756 manuscripts in 381 families; method note (about three hours of ChatGPT Pro thinking compute per result, about 4,000 problems posed); no reasoning trace for family 386 |
| 2 | openai/math, history.md | same commit | 7 October 2026 withdrawals (three manuscripts, a sign error in a stabilization-trace cancellation argument) and 14 revisions; the statement that the leading coefficient is left undetermined in general; the 12 December extended Riemann hypothesis entry |
| 3 | openai/math pull request #10 | github.com/openai/math/pull/10 | "Add December 19 mathematics manuscripts and Lean formalizations"; 23,659 files changed, +3,761,776 / −120, 23,624 new files, 23,600 new Lean sources; 752→756 manuscripts and 380→381 families; the author's own review note ("I did not run Lean or Comparator locally"); head commit da599f2cecbc41da346df8a6f7af76ef37f27771 |
| 4 | openai/math, lean/docs/386.md | same commit | scope of the formalisation: six comparator statements in five files; Sym^m E not formalised; Tate conjecture only in dimension ≤ 2 and compactly supported; p-primary Selmer corank = Mordell–Weil rank; function-field full BSD including finiteness in characteristic p; the line anchors of the comparator statements |
| 5 | OpenAI, On the Birch and Swinnerton-Dyer Conjecture for elliptic curves over ℚ | same commit, preprints/…-December-19-2026/paper.pdf (896 pp; 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465) | Theorems 1.1, 1.2, 1.3; the remark "We do not determine c_{r_alg} in general"; §1.1 Euler product; §1.2 earlier results; §1.3 sketch (2m ≤ W ≤ m+Q, Q ≥ m); Definition 1.6; §1.3.1–1.3.2; Part I (chapters 2–7) and Part II (chapters 8–16); Corollary 16.1 and its proof; Example 16.2; Corollary 16.3; Chapter 16 applications; the statement of Wiles's formulation and the remark on Euler factors at primes dividing 2Δ |
| 6 | Joseph Howlett, Scientific American, 20 December 2026 | scientificamerican.com/article/openai-solves-million-dollar-math-problem-the-birch-and-swinnerton-dyer-conjecture/ | "nearly a 1,000-page document"; "doesn't fully prove that formula. But the proof resolves the Clay problem as written"; the timing of the check ("close to 1 AM Eastern time on Sunday"); three millennium problems since September |
| 7 | OpenAI, Finiteness of Tate–Shafarevich groups of abelian varieties over number fields | same commit (606 pp; 37b8295c9791446bcef53fa201846a115a2c92cab465f51270330e49e1c9a8ee) | finiteness of Ш for every abelian variety over a number field; elliptic curves over ℚ as a separate theorem |
| 8 | OpenAI, The Riemann hypothesis for elliptic curves over ℚ and their symmetric powers | same commit (988 pp; 295c550cb8050dfc14c0258b193fe875fe3b8213bd3c93cbdebc8d090cd56b6d) | every zero of the completed L-function of E/ℚ has real part 1; for every m ≥ 1 every zero of the completed L-function of Sym^m E has real part (m+1)/2 |
| 9 | OpenAI, The Tate conjecture for divisors in positive characteristic | same commit (79 pp; 554975cf84b7c4b76d1f65b3b6efff0ea379d4cdd36c28679829feac8d5cc831) | divisor cycle map surjective over finitely generated fields of characteristic p; full BSD formula and finiteness of Ш for all abelian varieties over global function fields |
| 10 | openai/math, preprint README for the BSD paper | same commit | "leaves the leading coefficient undetermined in general" |
| 11 | Andrew Sutherland (MIT), Lean exports of OpenAI's proofs of weak BSD and related results | math.mit.edu/~drew/openai-bsd/, page updated 2026-12-20 13:19 UTC | 48 of 48 checks passed; six challenges × eight checks; the axioms propext, Classical.choice, Quot.sound; module and line counts (14,694 / 2,088,968 / 1,623,746; all six 19,775 / 2,937,788 / 2,266,284); Lean v4.34.1, Mathlib v4.34.1; the lakefile is not used because it runs code at configure; nine OAI.NumberTheory.BSD.RADCOM.Chase modules compiled native; verdict times 04:00–06:30 UTC; harness tests (a changed statement, an unpermitted axiom and a sorry are rejected); Formal Conjectures source (commit 6d4b1f31) and the comparison with Wiles's text |
| 12 | Clay Mathematics Institute, Birch and Swinnerton-Dyer Conjecture page | claymath.org/millennium/birch-and-swinnerton-dyer-conjecture/ | status "Unsolved" as of 20 December 2026; official description attributed to Andrew Wiles |
| 13 | Clay Mathematics Institute, Rules for the Millennium Prize Problems | claymath.org/millennium-problems/rules/ (revised 26 September 2018) | three conditions (Qualifying Outlet, two years, general acceptance); no direct submissions; no certification of outlets; sole discretion |
| 14 | Clay Mathematics Institute, Millennium Prize Description and Rules (PDF) | claymath.org/wp-content/uploads/2022/03/millennium_prize_rules_0.pdf | Qualifying Outlet definition, section 6(e); relaxed procedure; the standard "satisfactorily answered the questions raised by the Problem's official description" |
| 15 | openai/math commit 82134501e62799757b9ca899d24403885c3dd1bf | github.com/openai/math/commit/82134501e62799757b9ca899d24403885c3dd1bf | the earlier release-day state: an 893-page PDF under the title "The rank conjecture of Birch and Swinnerton-Dyer for elliptic curves over Q", author Dan Roberts, 00:31:14 UTC |
| 16 | openai/math repository metadata | github.com/openai/math | main branch at the merge commit 25d68c071b4859f800ddbe07a3d51f37830104d2, 01:19:36 UTC 20 December 2026; no later commit to main by the evening of 20 December |
| 17 | alphaXiv, version 2 of the paper | alphaxiv.org/abs/2612.birch-and-swinnerton-dyer-rank-conjecture | "Submitted 19 Dec 2026" (version 2); about 401,000 views; number 1 on Trending |
| 18 | openai/math, CONTENTS.md | same commit as [1] | family 386 entry: "resolves the Birch and Swinnerton-Dyer conjecture in its Millennium Prize formulation" — the looser sentence the book resolves against [2], [5], [10] |
| 19 | Andrew Wiles, The Birch and Swinnerton-Dyer Conjecture (official problem description) | claymath.org/wp-content/uploads/2022/05/birchswin.pdf | the conjecture as a Taylor expansion L(C,s) = c(s−1)^r + higher order terms with c ≠ 0, r = rank C(ℚ); the refined formula c* = |Ш| R_∞ w_∞ ∏_{p|2Δ} w_p / |C(ℚ)_tors|² in Remark 1; Remark 3 (function-field equivalence with finiteness of Ш); the omission of Euler factors at primes dividing 2Δ |
| 20 | OpenAI, Exact Birch–Swinnerton-Dyer Formula from Low Selmer Corank, 7 October 2026 | same commit, preprints/…-October-7-2026/exact-bsd-low-selmer-corank.pdf (94 pp; 64b46603e174462e5bb32d242852eb7f0afe6e519f26534e42fd3f178a16b885) | full leading-term formula for every E/ℚ whose full q-power Selmer group has corank zero or one at some prime q; no extra hypotheses on reduction, torsion, isogenies, complex multiplication or residual representations; Theorem 1.1 (s_q ∈ {0,1}) and formula (1.2) |
| 21 | openai/math, lean/ComparatorChallenges/BSD.lean | same commit (425a08acce69b71b7892d93baa139fe2692015faf332540e750c0bddeb7059fa) | the challenge statement: HasMeromorphicContinuation (line 31), WeakBSD (line 46), theorem weakBSD (line 56) with sorry (line 57); the Formal Conjectures header ("Copyright 2026 The Formal Conjectures Authors … This file was modified.") |
| 22 | openai/math, lean/OAI/NumberTheory/BSD/WeakBSD.lean | same commit (5811142e01e75762654579e9268875bf8c4f06e97064222ae2f2393696d1c52b) | the 108-line solution module: imports (lines 20–28), atlas_coeff (31–48), lSeries_eq (50–58), the proof of weakBSD (96–104) from RADCOM.main, the namespaced restatement of HasMeromorphicContinuation and WeakBSD |
| 23 | openai/math, lean/ComparatorChallenges/BSD.json | same commit (33ee4265f5cc16df1f120261e716c74be20fb401dcd6b4a581efe71f9085c674) | challenge and solution module names, theorem name, permitted axioms, enable_nanoda false |
| 24 | openai/math, lean/ComparatorChallenges/README.md | same commit (051459a45da1bedd1c0a6585a5b5e5425c7c40a369f2922d7b519e2fd02333b0) | the comparator recipe: install comparator, landrun, lean4export; lake update; lake exe cache get; lake env comparator ComparatorChallenges/<name>.json |
| 25 | Wikipedia, List of mathematical discoveries made with artificial intelligence | en.wikipedia.org/wiki/List_of_mathematical_discoveries_made_with_artificial_intelligence | places the result among three Millennium problems "resolved" by AI, and notes that as of December 2026 none has appeared in a peer-reviewed journal |
| 26 | Post-Cutoff, OpenAI's BSD rank conjecture proof | postcutoff.com/e/2026-12-19-openai-birch-swinnerton-dyer-rank-conjecture-lean/ | reception colour: the X posts of Dan Roberts, Sam Altman, Noam Brown; Scott Aaronson's comment; second-hand, labelled as such |
| 27 | Robert Hart, The Verge, 20 December 2026, 11:59 UTC | theverge.com/…/1059950/openai-solves-another-millennium-prize-mathematics-problem | "a relatively muted announcement, unaccompanied by a press release or detailed write up"; Martin Bridson on the rules "drawn up in a pre-AI era" and on eligibility of AI-assisted work |
| 28 | TechPulse Wire, 20 December 2026 | thetechpulsewire.com/2026-12-20-analysis-openai-birch-swinnerton-dyer-proof-896-pages-1-million-prize/ | the earliest-morning claim that the result was "not yet independently verified"; the 896-page count |
| 29 | Hacker News, item 50972208 | news.ycombinator.com/item?id=50972208 | 340 points at about 17:00 UTC on 20 December; the thread's subject is the sociology of machine mathematics |
| 30 | Clay Mathematics Institute, Millennium Prize Problems update, 4 December 2026 | claymath.org/news/millennium-prize-problems-update/ | the 10 September 2026 Navier–Stokes acknowledgement; the 4 December statement on Alpöge's Riemann hypothesis proof |
| 31 | Wikipedia, Alpöge's proof of the Riemann hypothesis | en.wikipedia.org/wiki/Alp%C3%B6ge%27s_proof_of_the_Riemann_hypothesis | the 20 November 2026 announcement, the Lean verification on 21 November, the scale of the formalisation and the absence of a journal publication |
| 32 | Science, "Math's metamorphosis", Breakthrough of the Year, 17 December 2026 | science.org/content/article/breakthrough-2026 | the wider context of machine mathematics in 2026 |
| 33 | Josef Waples, DataCamp, 20 December 2026 | datacamp.com/blog/openai-claims-proof-birch-and-swinnerton-dyer | an explainer that already cites the 48 checks and notes that Clay has accepted none of the claims |
| 34 | The Formal Conjectures Authors, FormalConjectures/Millennium/BSD.lean and FormalConjectures/Wikipedia/HasseWeil.lean | commit 6d4b1f31, latest change 15 December 2026 (as identified on Sutherland's page [11]) | the source text of the challenge statement: BSD.lean and HasMeromorphicContinuation; the file was "modified" and stripped to import only Mathlib |
| 35 | leanprover/comparator | github.com/leanprover/comparator (linked from the challenge README [24]) | the comparator tool used for the statement check; the workflow of README [24] is its documented use |

## B. Primary artifacts stored in this repository

| File | Pages | SHA-256 |
| --- | --- | --- |
| research/raw/on-the-bsd-conjecture.pdf | 896 | 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465 |
| research/raw/sha-finiteness.pdf | 606 | 37b8295c9791446bcef53fa201846a115a2c92cab465f51270330e49e1c9a8ee |
| research/raw/riemann-hypothesis-elliptic.pdf | 988 | 295c550cb8050dfc14c0258b193fe875fe3b8213bd3c93cbdebc8d090cd56b6d |
| research/raw/tate-conjecture-divisors.pdf | 79 | 554975cf84b7c4b76d1f65b3b6efff0ea379d4cdd36c28679829feac8d5cc831 |
| research/raw/exact-bsd-low-selmer-corank.pdf | 94 | 64b46603e174462e5bb32d242852eb7f0afe6e519f26534e42fd3f178a16b885 |
| lean/ComparatorChallenges/BSD.lean | — | 425a08acce69b71b7892d93baa139fe2692015faf332540e750c0bddeb7059fa |
| lean/ComparatorChallenges/BSD.json | — | 33ee4265f5cc16df1f120261e716c74be20fb401dcd6b4a581efe71f9085c674 |
| lean/ComparatorChallenges/ShaFiniteness.lean | — | e511005b54da30a731ab3f9dbc87cd0835af782647cca68248d6ed8ad4cb2c4a |
| lean/ComparatorChallenges/ShaAV.lean | — | 7100674c66288b7d557be6e7ed76075b287cc9e868f5e56efe324654c67a4cf0 |
| lean/ComparatorChallenges/FunctionFieldBSD.lean | — | 5447afed506fa0db28d6e1db2553937f9bdb28d97bc532c74d1a411672833817 |
| lean/ComparatorChallenges/TateDivisorsSurface.lean | — | 4cd2477296744ea41bbb47ab8dc1bcfb57cbe87817d2e6358a77124db47b67de |
| lean/ComparatorChallenges/README.md | — | 051459a45da1bedd1c0a6585a5b5e5425c7c40a369f2922d7b519e2fd02333b0 |
| lean/OAI/NumberTheory/BSD/WeakBSD.lean | — | 5811142e01e75762654579e9268875bf8c4f06e97064222ae2f2393696d1c52b |
| lean/docs/386.md | — | 2d6e6fe95f241c2d83931a2876414ea16c4591387ae9d7dce5d4e761b4cf97cd |
| lean/README.md | — | 292ff9d539f494158dfbf68d989ba85a82782a4343b2fe43088f8fa62525bf1b |
| lean/lean-toolchain | — | d5edba4e4b8faad9c1baeadb265716d20d03be4d1a2647dc5e35b0c0325bea7b |

All files in section B were fetched at the pinned commit
25d68c071b4859f800ddbe07a3d51f37830104d2 (main, 01:19:36 UTC, 20 December 2026).

## C. What this edition computed itself

The arithmetic tables of Chapters 4–7 and 15 are not quotations from a database: they are
computed by the code in `code/` with the standard library of Python alone, and the
identities they display are checked numerically to the stated precision. No online
database was reachable from the build environment (LMFDB returned a challenge page), so
no invariant is quoted from one. Where the tables agree with values in the literature the
agreement is a check, not a source.
