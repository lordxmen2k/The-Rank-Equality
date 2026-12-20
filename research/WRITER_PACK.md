# Writer's pack — The Rank Equality

You are writing one or two chapters of a book in LaTeX inside the repository
`/workspace/The-Rank-Equality`. Work only inside that repository. You write only the files
named in your brief: `source/chapters/chNN.tex` and `source/solutions/chNN.tex`. Do not modify
any other file (not the manifest, not the listings, not the data, not the preamble).

## Read first

1. `research/HOUSE_STYLE.md` — the rules of the house; follow them exactly.
2. `research/outline.md` — the brief of your chapter: sections, equations, listing keys, table
   or figure, exercise topics, sources.
3. `research/source_ledger.md` — the facts. Every factual claim must rest on a row of it.
   Cite with `\src{n}` and only with numbers that exist in `research/sources.tsv` (1..35).
4. `source/chapters/ch01.tex`, `source/chapters/ch02.tex` and their files under
   `source/solutions/` — the exemplars of voice, macros, boxes, tables and exercises.
5. `research/listings.tsv` — for each of your listing keys, path and line range. Place the
   listing with `\listing{KEY}`; never paste code yourself. You may quote a line of it in prose
   with its line number ("line 31 of `lean/ComparatorChallenges/BSD.lean`").
6. The data files of your brief: `data/table.out` (the main nine-curve table),
   `data/table_tl.tsv`, `data/table_height.tsv`, `data/ap_rows.tsv`. Copy every number exactly
   as it is printed there (digits, not rounded differently).

## What the gates enforce (your files must pass)

Structure, per chapter file:
- `\chapter{Title}` then `\label{ch:NN}` then `\chapterlead{...}` (three to five sentences).
- At least one `\listing{KEY}` from the keys assigned to you, placed near the first reference.
- At least one `\begin{findingbox}` or `\begin{caveatbox}` (both take an optional title in
  brackets; a finding states what the chapter establishes, a caveat a limit of it).
- A final `\section{Exercises}` with 4 to 6 `\begin{exercise}...\end{exercise}` environments.
- At least three `\idx{term}` entries, at the first serious use of a term.
- At least one `\src{n}` citation; every n in 1..35; do not cite a number that is not in
  `research/sources.tsv`.
- At least 1,300 words of prose (aim for 1,700–2,400); British spelling; no banned strings
  (Mavis, MiniMax, PLACEHOLDER, TODO, "as an AI", "\\cite{").
- Labels unique: only your chapter's `ch:NN`, plus `eq:`, `tab:`, `fig:`, `thm:` names
  unique to your chapter.

Solutions file `source/solutions/chNN.tex`:
- Starts with `\chapter*{Chapter NN}` and then exactly one
  `\begin{solution}...\end{solution}` per exercise, in order. The solution environment
  numbers itself; do not number by hand. If your chapter has a useful hint-style solution,
  write a complete one; be correct, and check every computation.

## LaTeX traps that will fail your compile

- Never put `\src` or any fragile command inside a `\caption`.
- No `\chapter*` inside a chapter file. No `\section*`.
- Inside `aligned` (or `align`) rows write a plain `\\`; never `\\[2pt]`.
- Never let `\bigl(` ... `\bigr)` span an alignment row.
- No `\textbar` in math. No bare `^` inside `\texorpdfstring`.
- A table must fit the 4.6 in measure. Use `\small` or `\footnotesize`,
  `\setlength{\tabcolsep}{3pt}` or `4pt`, booktabs rules, caption above the tabular, label
  after the caption. Check the compile log: any "Overfull \\hbox" is a problem and the gate
  fails on it — shorten cells, split the table in two, or reduce the type.
- A displayed equation that runs into the margin shows as an overfull box; break it.
- Figures: include exactly as your brief says; do not invent a figure file.

## Verify before reporting

From `/workspace/The-Rank-Equality`:

```sh
python3 build/check_manuscript.py NN      # NN is your chapter number, e.g. 05
./build/try_chapter.sh NN                 # compiles your chapter alone
```

The first prints `check_manuscript: ok` when your chapter and its solutions pass (it prints
only problems). The second must print `xelatex exit: 0`, no error lines, no `Overfull`, and
`0` for the warning count. Iterate until both are clean. It is normal that
`build/check_manuscript.py` with no argument complains about chapters that do not exist yet;
always pass your number.

In your final report give: the gate result, the listing keys you placed, the word-ish length
you achieved, and any factual point you could not verify (do not invent a fact; raise it).

## Voice

A referee's report written for a mathematician: complete propositions, no exclamation marks,
no advertising, no "breakthrough". Never say "the AI proved" or "the model proved"; the agent
is the artifact ("the paper", "the manuscript", "the Lean development", "the release"). No
"how this book was made" prose; no build tools; no assistant names. Keep uncertainty visible:
"according to [11]", "as reported", "this edition could not verify". British spelling.
