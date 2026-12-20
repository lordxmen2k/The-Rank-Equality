#!/usr/bin/env python3
"""Generate the numerical tables under data/ from the code in code/.

Outputs:
  data/table_tl.tsv      T_L at L = 4..9 for the nine curves, beside r_an and the
                         predicted linear coefficient C = log(2 pi / sqrt(N)) + gamma
  data/table_height.tsv  A_k = 4^{-k} h_x([2^k] P) for k = 0..8 on 37a1 and on the
                         basis of 5077a1
  data/ap_rows.tsv       a_p, #E(F_p) and A(p) for 11a1 and 37a1 at p <= 37
  data/table.out         the main table (written by code/bsd.py table; read here)
"""
import math
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "code"))

from fractions import Fraction
from weierstrass import Curve
from lfunction import sieve, weighted_prime_sum

GAMMA = 0.5772156649015329

CURVES = [
    ("11a1", (0, -1, 1, -10, -20), 11, -1),
    ("17a1", (1, -1, 1, -1, -14), 17, -1),
    ("19a1", (0, 1, 1, -9, -15), 19, -1),
    ("37a1", (0, 0, 1, -1, 0), 37, 1),
    ("43a1", (0, 1, 1, 0, 0), 43, 1),
    ("53a1", (1, -1, 1, 0, 0), 53, 0),
    ("61a1", (1, 0, 0, -2, 1), 61, 0),
    ("389a1", (0, 1, 1, -2, 0), 389, -1),
    ("5077a1", (0, 0, 1, -7, 6), 5077, 1),
]
RAN = {"11a1": 0, "17a1": 0, "19a1": 0, "37a1": 1, "43a1": 1,
       "53a1": 1, "61a1": 1, "389a1": 2, "5077a1": 3}
# a_p at the bad prime for the semistable curves above (split => +1, nonsplit => -1,
# multiplicative with nonsquare c6; see code/bsd.py local_data)
# The bad prime N is excluded inside weighted_prime_sum (it sums over p nmid N),
# so no local a_N enters T_L; an earlier draft carried a dictionary here whose
# entries were never read, and one of them had the wrong sign.


def table_tl():
    primes = sieve(20000)
    rows = []
    for label, coeffs, N, _ in CURVES:
        E = Curve(*coeffs)
        vals = [weighted_prime_sum(E, N, L, primes)
                for L in (4, 5, 6, 7, 8, 9)]
        C = math.log(2 * math.pi / math.sqrt(N)) + GAMMA
        rows.append((label, N, RAN[label], C, vals))
    out = ["curve\tN\tr_an\tC\t" + "\t".join("T_%d" % L for L in (4, 5, 6, 7, 8, 9))]
    for label, N, r, C, vals in rows:
        out.append("%s\t%d\t%d\t%.6f\t%s"
                   % (label, N, r, C, "\t".join("%.6f" % v for v in vals)))
    (ROOT / "data" / "table_tl.tsv").write_text("\n".join(out) + "\n", encoding="utf-8")
    print("\n".join(out))


def table_height():
    out = ["curve\tpoint\tk\tA_k\tA_k_error_bound"]
    for label, coeffs, pts, steps in [
        ("37a1", (0, 0, 1, -1, 0), [("0,0", (Fraction(0), Fraction(0)))], 9),
        ("5077a1", (0, 0, 1, -7, 6),
         [("-1,-4", (Fraction(-1), Fraction(-4))),
          ("0,-3", (Fraction(0), Fraction(-3))),
          ("1,-1", (Fraction(1), Fraction(-1)))], 8),
    ]:
        E = Curve(*coeffs)
        for name, P in pts:
            assert E.on(P), (label, name)
            A = E.height_sequence(P, steps)
            for k, a in enumerate(A):
                err = (4.0 / 3.0) * abs(A[k] - A[k - 1]) if k >= 1 else float("nan")
                out.append("%s\t%s\t%d\t%.12f\t%.3e" % (label, name, k, a, err))
    (ROOT / "data" / "table_height.tsv").write_text("\n".join(out) + "\n", encoding="utf-8")
    print("\n".join(out[:12]))


def ap_rows():
    out = ["curve\tp\t#E(F_p)\ta_p"]
    for label, coeffs in [("11a1", (0, -1, 1, -10, -20)), ("37a1", (0, 0, 1, -1, 0))]:
        E = Curve(*coeffs)
        for p in [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37]:
            if E.disc % p == 0:
                continue
            n = E.count_points_mod(p)
            out.append("%s\t%d\t%d\t%d" % (label, p, n, p + 1 - n))
    (ROOT / "data" / "ap_rows.tsv").write_text("\n".join(out) + "\n", encoding="utf-8")
    print("\n".join(out))


if __name__ == "__main__":
    which = sys.argv[1] if len(sys.argv) > 1 else "all"
    if which in ("all", "tl"):
        table_tl()
    if which in ("all", "height"):
        table_height()
    if which in ("all", "ap"):
        ap_rows()
