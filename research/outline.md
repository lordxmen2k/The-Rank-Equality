# Outline — The Rank Equality

Title: **The Rank Equality**
Subtitle: *The Birch and Swinnerton-Dyer Conjecture, the Lean Proof, and the Leading Coefficient Left Open*
Facts dated 20 December 2026. Structure: five parts, seventeen chapters, solutions at the back.
Each chapter: lead paragraph, 3–6 sections, at least one code listing (exact slice of `code/` or
`lean/`), one finding or caveat box, a table or figure where the brief asks for one, four to six
exercises (solutions in `source/solutions/chNN.tex`), at least three index entries.

The register is that of a referee's report written for a reader who knows the definitions:
complete sentences, no advertising, uncertainty kept visible, British spelling. The book never
says "the AI proved"; it names the artifact, the commit, the check and the open remainder.

---

## Part I — The Claim

### 1. The statement the book is about
Thesis: state the Birch and Swinnerton-Dyer rank equality precisely, in the notation the whole
book uses, and name the one quantity — the leading coefficient — that the release of
19 December 2026 leaves open.
Sections: the curve and its L-function; Taylor coefficients c_j at s = 1; the two ranks r_alg and
r_an; Theorem 1.1 as the paper states it and Theorem 1.1 of Wiles's official description; the
refined coefficient c*; the map of the book.
Equations: E : y^2 + a_1xy + a_3y = x^3 + a_2x^2 + a_4x + a_6; b_2,b_4,b_6,b_8; Delta; j;
L(E,s) = prod_p (1 - a_p p^{-s} + ...)^{-1}; Lambda(E,s) = (sqrt(N)/2pi)^s Gamma(s) L(E,s);
Lambda(E,s) = eps Lambda(E,2-s); L(E,s) = sum_{j>=0} c_j (s-1)^j; r_alg = rank E(Q), r_an = ord_{s=1} L;
Theorem 1.1 (r_alg = r_an); refined c_{r} = Omega Reg |Sha| prod c_p / |tors|^2.
Listing: `W_curve` (the Weierstrass coefficients and the b-invariants).
Table: the two ranks and the leading coefficient for the nine curves of this book (from ch. 7,
one row as illustration: 37a1). Sources: 5, 19, 10, 2.

### 2. The release of 19 December 2026, and what it carries
Thesis: the artifact is a dated, pinned set of files; give the record exactly (commits, times,
counts, page counts, scope), including the contradiction between the catalogue sentence and the
paper, and the earlier withdrawals.
Sections: repository and commit chain; the four manuscripts and their Lean coverage; the
catalogue sentence and its three counter-texts; the 7 October 2026 withdrawals; who wrote what
and under what method statement; the independent check in one paragraph (taken up in ch. 14).
Equations: none beyond the statement; the counts table.
Listing: `BSD_thm` (the challenge theorem with its sorry).
Table: the four manuscripts, pages, Lean coverage; the commit chain.
Sources: 1, 2, 3, 4, 5, 7, 8, 9, 10, 15, 16, 17, 18, 20, 21.

### 3. What the claim does not include
Thesis: the rank equality is not the refined conjecture; separate the three layers (rank
equality; refined leading coefficient; everything the papers claim outside Lean), and show what
"full BSD" means in the one setting where the release does prove it (global function fields).
Sections: three layers of the conjecture; Wiles's formula c* and the paper's sentence "We do not
determine c_{r_alg} in general"; the scope table of Lean; symmetric powers and the Tate
conjecture in general dimension; the function field contrast.
Equations: c* = |Sha| R_inf w_inf prod_{p|2Delta} w_p / |C(Q)_tors|^2; the function-field
formula from FunctionFieldBSD.lean (Sha, regulator, torsion, chi, product of local c_v).
Listing: `FF_formula` (the predicted leading coefficient in the function-field challenge).
Table: claim-by-claim matrix: paper / Lean / this book's verdict.
Sources: 5, 19, 4, 9, 12, 18, 2, 10.

## Part II — The Mathematics

### 4. Elliptic curves, their coefficients and their L-functions
Thesis: build every object of the conjecture from its definition and compute it: the curve, its
discriminant, the point counts #E(F_p), the coefficients a_n and the completed L-function.
Sections: Weierstrass equations and invariants; points over Q and over F_p (Hasse bound);
a_p and the Euler product; the recurrence a_{p^k} = a_p a_{p^{k-1}} - p a_{p^{k-2}};
modularity and the completion; the approximate functional equation used by the code.
Equations: b-invariants; Hasse bound |a_p| <= 2 sqrt p; Euler product; recurrence; Lambda(s) =
int_0^inf f(iy/sqrt N) y^s dy/y; Lambda(s) = sum a_n [c_n^{-s} Gamma(s,c_n) + eps c_n^{s-2} Gamma(2-s,c_n)],
c_n = 2 pi n / sqrt N; eps = -prod_p w_p.
Listings: `W_count` (#E(F_p) by character sum), `L_dirc` (Dirichlet coefficients),
`L_series` (the completed series and L(s)).
Table: a_p for p = 2,3,5,7,...,37 for 11a1 and 37a1, with #E(F_p) and A(p) = p+1-#E(F_p).
Sources: 5 (sections 1.1, 16.1), 19.

### 5. The analytic rank as a limit of prime sums
Thesis: the analytic rank is not only an order of vanishing; it is the limit of a weighted count
of points over finite fields, T_L -> r_an, with the exact second-order term. This is Corollary 16.1
of the paper, and the numerical table of this chapter shows the limit and the correction.
Sections: A(p^j) and the Euler product at the centre; the triangular weight L - j log p;
Corollary 16.1 with its linear term; why the constant is log(2pi/sqrt(N_E)) + gamma; Goldfeld,
Sheth, Bober and the shape of the asymptotic; the computed T_L for nine curves.
Equations: A(p^j) = p^j + 1 - #E(F_{p^j}); A(p^j) = a_p A(p^{j-1}) - p A(p^{j-2}), A(1)=2;
T_L = -(2/L^2) sum_{p, j : p^j < e^L} A(p^j) log p p^{-j} (L - j log p);
Corollary 16.1: -sum_{p^j<e^T} A(p^j) log p p^{-j} (T - j log p) = (r_alg/2) T^2 + (log(2pi/sqrt(N_E)) + gamma)T + O_E(1);
hence T_L = r_an + O_E(L^{-1}).
Listings: `W_count` (used in ch. 4; here the recurrence built from it), `L_wps`.
Table: T_L at L = 4..9 for the nine curves next to r_an and the predicted linear coefficient
2(log(2pi/sqrt N) + gamma). Figure: T_L - r_an against L with the 2C/L curve.
Sources: 5 (Corollary 16.1, Example 16.2, section 1.1), 19.

### 6. Heights, pairings, and the regulator
Thesis: the Mordell–Weil group modulo torsion is a Euclidean lattice; build its height, the
canonical height H, the pairing B, and the regulator with exact rational arithmetic and a
bounded tail; explain what the saturation step in the code is protecting against.
Sections: naive height h_x; the doubling limit H(P) = lim 4^{-n} h_x([2^n]P); the bound
(4/3)|A_n - A_{n-1}|; the pairing B(P,Q) = (H(P+Q)-H(P)-H(Q))/2; independence and the Gram
determinant; the regulator as det(G); saturation; a height table.
Equations: h_x(P) = log max(|a|, b) for x = a/b; H(P); B(P,Q); Reg = det(B(P_i,P_j));
A_{n+1} - A_n = 4^{-(n+1)} e(2^n P); H = A_n + O(4^{-n}).
Listings: `W_height`, `B_rank`.
Table: A_0,...,A_9 for P = (0,0) on 37a1 and for a point of 5077a1; the regulator of the nine
curves with basis and error.
Sources: 5 (section 1.3.2 for the height of a space of sections; section 2 for the pairing),
19; classical attribution of the canonical height to the paper's [46] as cited.

### 7. The invariants of the refined conjecture: a table of nine curves
Thesis: compute every quantity in the refined formula for nine semistable curves with bad primes
at least 5, recover |Sha| from the identity, and report the quotient: nine values of Sha that are
1 to five decimal places. State the exact scope of what the computation proves.
Sections: the contributions c_p at a semistable prime; the real period Omega (AGM on g_2, g_3);
torsion; the analytic rank and the leading coefficient from the Cauchy integral; the quotient
Sha = c_r |tors|^2 / (Omega Reg prod c_p); what the table does not prove.
Equations: c_p = v_p(Delta) if split, 2 if v_p(Delta) even nonsplit, 1 if odd nonsplit (semistable);
w_p; eps = -prod w_p; g_2 = c_4/12, g_3 = c_6/216; Omega = 2 omega_1 or 4 omega_1 (Delta < 0);
wp(Delta) = omega_1; c_0 = (1/2pi i) oint L(1 + r w) dw/w (Cauchy); Sha formula.
Listings: `B_local`, `B_period`, `W_torsion`, `B_analyse`.
Table: the main table of the book (nine rows: N, eps, r_an, r_alg, c_r, Omega, Reg, tors, prod c_p, Sha).
Sources: 5, 19, 20 (the refined formula's conventions), 7.

### 8. The three companion papers, and where the proof uses them
Thesis: the rank argument is the trunk of a four-paper family. State what each companion proves
and exactly which point of the rank argument consumes it: finiteness of Sha for abelian varieties;
the elliptic Riemann hypothesis; the Tate conjecture for divisors and the function-field theorem.
Sections: finiteness of Sha (statement and scope); the elliptic Riemann hypothesis and its role
inside the rank argument; the Tate conjecture in dimension at most two; full BSD over global
function fields; the function-field equivalence in Wiles's Remark 3.
Equations: s_l = r_alg + corank_{Z_l} Sha(E/Q)[l^infty] (Kummer sequence); the function-field
leading coefficient; the cycle-class statement (image = Frobenius invariants), Q_l and Z_l.
Listings: `Tate_thm`, `Tate_thm_int`, `FF_thm`.
Table: the four papers, what each proves, the chapter of the rank argument that uses it.
Sources: 7, 8, 9, 4, 5, 19.

## Part III — The Proof in Two Directions

### 9. From points to vanishing (Theorem 1.2)
Thesis: give the architecture of the proof of r_alg <= r_an as the paper's Part I carries it,
from Definition 2.1 to the two height estimates, and check the combinatorial engine of the
argument in a finite model.
Sections: the claim and the two bounds 2m <= W <= m+Q; spaces of sections and their heights;
common quotients of two evaluations (Definition 1.6); the filtration language (Definition 2.1)
and the joint law; the upper bound m+Q; the lower bound 2m; averaging to T_L -> r_an; the
chapter map of Part I (chapters 2–7); the finite model.
Equations: 2m <= m + Q so Q >= m; Pr(X>=u, Y>=v) = dim(F^u V cap G^v V)/dim V; telescoping;
W_Q = {(a,b,c) : ax+by+cz=0}, -deg W_Q = (1/2) log(x^2+y^2+z^2);
T_L = (2/L^2) sum (L - j log p) A(p^j) log p / p^j... with the sign convention of ch. 5.
Listing: `F_law` (the joint law and its telescoping, code/flags.py).
Sources: 5 (sections 1.3, 1.3.1, 1.3.2, Definition 1.6, Definition 2.1, Example 2.2).

### 10. From vanishing to points (Theorem 1.3)
Thesis: the reverse direction builds points out of the zero: intersection numbers on a surface
become a quadratic form in the orders of vanishing, its quadratic coefficient is r, and the ranks
of Gram matrices of pairwise intersections turn that coefficient into r independent directions.
Sections: diagonal and graph of Frobenius on C x C; (1/2)(a Delta + b Gamma)^2 and the point
count; varying a and b at fixed degree; the quadratic term rt^2; Gram matrices and independence;
from a direction to a rational point; the chapter map of Part II (chapters 8–15).
Equations: Delta . Gamma_j = #C(F_{p^j}); Gamma_0 - H - V and Gamma_j - p^j H - V orthogonal to H, V;
(1/2)(a Delta + b Gamma)^2; rank of a nonsingular matrix of pairwise intersections;
det G != 0 iff independent over R.
Listing: `G_gram` (Gram determinant and independence, code/flags.py).
Sources: 5 (sections 1.3.1, Part II introduction, chapters 8–15).

### 11. The equality assembled, and its corollaries
Thesis: Theorems 1.2 and 1.3 give Theorem 1.1; the paper's Corollary 16.1 then delivers the
prime-sum formula unconditionally, and Corollary 16.3 passes the equality to sign components of
Galois twists. State what is used from outside the paper's own arguments.
Sections: Theorem 1.1 from 1.2 and 1.3; what the proof of 1.2 imports (the elliptic RH, the
explicit formula, analytic estimates); what 1.3 imports (the auxising elliptic curve); Corollary
16.1 (unconditional T_L); Corollary 16.3 (sign components); other applications of chapter 16;
the logical dependency diagram as a table.
Equations: T_L with the exact quadratic term; dim_Q (E(K) tensor Q)^chi = ord_{s=1} L(E^chi, s).
Listing: `B_selftest` (the selftest of code/bsd.py, which asserts the identities on 11a1 and 37a1).
Table: dependency of each theorem on the papers [5], [7], [8], [9].
Sources: 5, 7, 8, 9.

## Part IV — The Lean Proof

### 12. The comparator challenge: the statement in Lean 4
Thesis: explain exactly what is claimed in the challenge file, in Lean's own terms, and why the
statement is "weak" BSD with a meromorphic continuation. Quote the definitions and the theorem.
Sections: what the comparator method checks; HasMeromorphicContinuation; Module.finrank Z E.Point;
meromorphicOrderAt; WeakBSD; the header, the provenance (Formal Conjectures) and what
"modified" means; the configuration file (permitted axioms, enable_nanoda false); the path to a
solution module.
Equations: Lambda(E,s) = eps Lambda(E,2-s) in words; ord_{s=1} L = dim_Q E(Q) tensor Q.
Listings: `BSD_defs` (lines 24–47 of BSD.lean), `BSD_json` (BSD.json).
Table: the six comparator statements and their files, with the line anchors printed in 386.md and
the line numbers in the files (one anchor slip recorded).
Sources: 21, 23, 24, 4, 34, 35, 11.

### 13. The solution module and the shape of its proof
Thesis: the 108-line module that discharges the challenge is short because its proof is a call
into a large development; describe what is in the file and what the file's dependencies must
provide, and give the scale of the closure.
Sections: the imports and what each supplies; atlas_coeff (local polynomials determine the
coefficients); lSeries_eq (uniqueness of the meromorphic continuation); the proof of weakBSD; the
namespaced restatement of the definitions; the size counts of the closure; native compilation of
nine Chase modules; the repository's own review note.
Equations: none new; reference to ch. 12 for the statements.
Listings: `Weak_imports`, `Weak_atlas`, `Weak_lseries`, `Weak_proof`.
Table: modules / lines / code lines for BSD closure and all six challenges; nine Chase modules.
Sources: 22, 11, 3, 4, 5, 8.

### 14. Forty-eight checks: what a kernel establishes and what it does not
Thesis: report Sutherland's independent replay precisely (six challenges, eight checks each,
kernels, machines, verdict times, negative tests), and state the three limits: no prose is
refereed; symmetric powers and Tate beyond dimension two are outside the formalisation; the
identity of the statement with the intended conjecture is an argument, not a kernel theorem.
Sections: the page and its protocol; the eight checks; the verdict times; the negative controls;
the statement-fidelity argument (Formal Conjectures, Wiles, the constant epsilon word); the
limits; what would change the verdict.
Equations: the axiom list {propext, Classical.choice, Quot.sound}.
Listings: `ShaFin_thm`, `ShaAV_thm`.
Table: six challenges, files, verdict times, number of checks.
Sources: 11, 4, 21, 34, 19, 5, 8, 9, 1.

## Part V — The Verdict

### 15. The leading coefficient left open
Thesis: state the refined formula's status: what the 7 October 2026 paper proves (Selmer corank
0 or 1 in some prime), what the classical theorems cover, and what remains; compute the refined
coefficient for the nine curves as an illustration of the quantity at issue, with the caution that
numerics is not proof.
Sections: the refined formula and its conventions; what was known before 19 December (CM, rank
0 and 1, majority by height, parity); the October 2026 theorem; the s_l = r_alg + corank formula;
the nine-curve evaluation of c_r; what would close the gap.
Equations: c_r = L^{(r)}(E,1)/r!; refined formula; s_l = r_alg + corank_{Z_l} Sha[l^infty];
q-corank 0 or 1.
Listing: `B_analyse` (the evaluation of the refined identity).
Table: the same nine curves with c_r, Omega Reg prod c_p / |tors|^2, and their quotient Sha.
Sources: 20, 5, 19, 2, 7.

### 16. The prize, the rules, and the reception
Thesis: the Clay conditions and the record of 20 December; the reception's contradictions traced
to the aggregation horizon; the institution's own statement about the rules; the wider 2026 context.
Sections: the three conditions and the Qualifying Outlet; the status page on 20 December; what the
rules make of a machine-checked proof; the reception and its contradictions table; the context of
2026; what would change the assessment.
Equations: none.
Listing: `L_scope` (the scope section of lean/docs/386.md).
Table: claim in circulation / primary record / reading (six rows).
Sources: 12, 13, 14, 6, 27, 28, 11, 15, 26, 29, 30, 31, 32, 33, 25, 17, 18.

### 17. The verdict
Thesis: the referee's paragraph. The rank equality is proved in a 896-page manuscript and
mechanically checked in Lean 4; the leading coefficient is open in general; the prize conditions
are unmet; the notebook is now the referee's.
Sections: what is settled; what rests on an unchecked manuscript; what the kernel does and does
not replace; the leading coefficient as the next theorem; the habits of reading this kind of
artifact (a dated file, a pinned commit, a named check, an open remainder); a closing paragraph.
Equations: none.
Listing: `C_readme` (the comparator recipe of the challenge directory).
Table: none; one finding box and one caveat box.
Sources: 5, 11, 20, 13, 19, 6.

## Solutions

`source/solutions/chNN.tex` holds solutions for chapters 1–17, numbered per chapter.
