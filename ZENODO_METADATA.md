# Zenodo deposit metadata — The Rank Equality

**This file is a draft. It is not a deposit.** The manuscript is finished and
the book builds; the deposit is the owner's action, because only the account
that holds the reservation can activate the DOI. The description below is the
argument of the book as it is written, not a marketing summary of it.

## Title

The Rank Equality: The Birch and Swinnerton-Dyer Conjecture, the Lean Proof,
and the Leading Coefficient Left Open

## Description

On 19 December 2026 OpenAI added to its public mathematics repository an
896-page manuscript proving that, for every elliptic curve over the rational
numbers, the rank of the Mordell–Weil group equals the order of vanishing of
the L-function at 1. A Lean 4 development formalises the statement in six
comparator challenges, and an independent replay by Andrew Sutherland reports
48 of 48 checks passed with the axioms `propext`, `Classical.choice` and
`Quot.sound`.

**The rank equality is proved and machine-checked. The refined formula for the
leading Taylor coefficient is not proved in general.** The paper and its README
say so; the repository's `CONTENTS.md` says the release "resolves the
Birch and Swinnerton-Dyer conjecture in its Millennium Prize formulation". This
book follows the paper: the rank equality is established, the leading
coefficient is open, and the catalogue sentence is true of Wiles's official
description — the Taylor expansion with non-zero leading term — but not of the
refined formula of his Remark 1.

The book states the conjecture, builds its objects from their definitions and
computes their invariants for nine curves with the code it prints, reads the
Lean statement and the 108-line solution module line by line, reports the
checks and their limits, and weighs the rules of the Clay Mathematics Institute
against the record of 20 December 2026.

The Lean code is central: the comparator statements, their JSON configuration
and the solution module are read as exact slices of the files at the pinned
commit `25d68c071b4859f800ddbe07a3d51f37830104d2`, and the book says plainly
what a kernel establishes and what it does not: no prose is refereed, the
symmetric powers and the Tate conjecture beyond dimension two are outside the
formalisation, and the identity of the statement with the intended conjecture
is an argument, not a kernel theorem.

17 chapters in five parts, with solutions to the exercises · Apache License 2.0.

## Creators

- **Name:** Nelson Mc Kenzie, Gerald Enrique
- **Affiliation:** Tico Internet LLC

## Fields

| Field | Value |
|---|---|
| Upload type | Publication → Book |
| Publication date | to be set on deposit |
| Publisher | Tico Internet LLC |
| Language | English |
| Version | v1 |
| Rights | Open access |
| Licence | Apache License 2.0 |

## Keywords

### Ten generic search terms

1. mathematics
2. number theory
3. elliptic curves
4. formal verification
5. Lean theorem prover
6. proof assistants
7. computational mathematics
8. mathematical proof
9. open problems
10. reproducibility

### Ten specific to this book

1. Birch and Swinnerton-Dyer conjecture
2. rank equality
3. analytic rank
4. Mordell–Weil group
5. Tate–Shafarevich group
6. leading Taylor coefficient
7. comparator challenge
8. Lean 4 formalisation
9. Clay Millennium Prize
10. machine-checked proof

## Related identifiers

`github.com/lordxmen2k/The-Rank-Equality` — the repository of the book, its
code, its data and the Lean snapshot, to be published with the book as a
related identifier of type Software with the GitHub scheme.

## Files to upload

| File | What it is |
|---|---|
| `output/The Rank Equality.pdf` | the book |
| `figures/cover_front.pdf` | the front cover, 6 × 9 in |
| `figures/cover_back.pdf` | the back cover, 6 × 9 in |

## Deposit

The DOI above, `10.5281/zenodo.25461026`, is the one reserved for this title and
the one printed in the book. At the time of writing it is **reserved and not yet
published**: a request to `https://doi.org/10.5281/zenodo.25461026` returns 404.

Publishing it is the owner's action, because only the account that holds the
reservation can activate it. The route that keeps the DOI the book already
states is to open the reserved record, upload the three files, and publish with
the title, description, creators and keywords as written here. Enabling the
Zenodo GitHub integration instead mints a *different* DOI, which would require
the book, both covers and the repository tag to be rebuilt.
