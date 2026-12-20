#!/usr/bin/env python3
"""Local data, periods, torsion, regulators and the BSD identity for E/Q.

The curves of this book's tables are chosen semistable with all bad primes >= 5,
so that the minimal model is integral, Tate's algorithm reduces to the
multiplicative case, and every constant is computed from the equation itself:

  * conductor  N = prod_{p | Delta} p            (semistable; Ogg's formula)
  * reduction  at p | N: multiplicative iff v_p(c4) = 0; split iff -c6 is a
               square mod p; c_p = v_p(Delta) if split, else 2 if v_p(Delta)
               is even and 1 if odd
  * root number eps = - prod_{p | N} (-1 if split else +1)
  * period     Omega_E = integral over E(R) of |omega|, both components when
               there are two, computed from the Weierstrass invariants
               g2 = c4/12, g3 = c6/216 by the arithmetic-geometric mean
  * height     H(P) = lim 4^{-n} h_x([2^n]P), B(P,Q) = (H(P+Q)-H(P)-H(Q))/2,
               regulator = det B(P_i,P_j) (conventions of Section 1.1 of the
               October 2026 paper)
  * torsion    the reduction bound gcd of #E(F_p) over good p >= 5, attained
               by a searched point
  * Sha        from  c_r = Omega Reg |Sha| prod_p c_p / |E(Q)_tors|^2,
               where c_r = L^(r)(1)/r! and r = r_an = r_alg

Usage:  python3 code/bsd.py selftest
        python3 code/bsd.py table
        python3 code/bsd.py one 11a1 0 -1 1 -10 -20
"""
import cmath
import math
import sys
from fractions import Fraction

from weierstrass import Curve
from lfunction import LSeries, sieve


# --------------------------------------------------------------------------
# local data at bad primes (multiplicative case, bad primes >= 5)
# --------------------------------------------------------------------------
def _vp(n, p):
    n = abs(n)
    v = 0
    while n % p == 0 and n:
        n //= p
        v += 1
    return v


class SemistableError(ValueError):
    pass


def local_data(E):
    """Conductor, reduction type, c_p, a_p and root number; semistable only."""
    if any(v.denominator != 1 for v in E.a):
        raise SemistableError("coefficients are not integers")
    D = int(E.disc)
    c4, c6 = int(E.c4), int(E.c6)
    if D == 0:
        raise SemistableError("singular curve")
    bad = [p for p, e in __import__("lfunction").factor(D)]
    if any(p < 5 for p in bad):
        raise SemistableError("a bad prime below 5: the table is semistable with p >= 5")
    if any(_vp(D, p) >= 12 for p in bad):
        raise SemistableError("the model may not be minimal at a bad prime")
    data = {}
    for p in bad:
        n = _vp(D, p)
        if _vp(c4, p) > 0:
            raise SemistableError("additive reduction at %d" % p)
        split = pow((-c6) % p, (p - 1) // 2, p) == 1
        cp = n if split else (2 if n % 2 == 0 else 1)
        data[p] = {"vD": n, "split": split, "c_p": cp, "a_p": 1 if split else -1,
                   "w": -1 if split else 1}
    N = 1
    for p in bad:
        N *= p
    eps = -1
    for p in bad:
        eps *= data[p]["w"]
    return {"N": N, "bad": data, "eps": eps}


# --------------------------------------------------------------------------
# real period by the arithmetic-geometric mean
# --------------------------------------------------------------------------
def _cbrt(z):
    """Principal cube root, taking the real branch on the real axis."""
    z = complex(z)
    if z == 0:
        return 0j
    if abs(z.imag) < 1e-14 * max(1.0, abs(z.real)):
        r = z.real
        return complex(math.copysign(abs(r) ** (1.0 / 3.0), r) if r != 0 else 0.0)
    return cmath.exp(cmath.log(z) / 3)


def cubic_roots(A, B):
    """Roots of X^3 + A X + B, as complex numbers with Re descending."""
    p, q = A, B
    disc = -4 * p ** 3 - 27 * q ** 2
    if disc > 0:
        # three real roots, trigonometric form
        rr = 2 * math.sqrt(-p / 3)
        arg = (3 * q / (2 * p)) * math.sqrt(-3 / p)
        arg = max(-1.0, min(1.0, arg))
        phi = math.acos(arg) / 3
        roots = [rr * math.cos(phi - 2 * math.pi * k / 3) for k in range(3)]
        roots.sort(reverse=True)
        return [complex(r) for r in roots]
    D = cmath.sqrt((q / 2) ** 2 + (p / 3) ** 3)
    u = _cbrt(-q / 2 + D)
    v = _cbrt(-q / 2 - D)
    w = cmath.exp(2j * cmath.pi / 3)
    r1, r2, r3 = u + v, w * u + w * w * v, w * w * u + w * v
    # the real root is the one with the smallest imaginary part
    rs = sorted([r1, r2, r3], key=lambda z: abs(z.imag))
    e1 = complex(rs[0].real, 0.0)
    others = sorted(rs[1:], key=lambda z: -z.imag)
    return [e1, others[0], others[1]]


def real_period(E):
    """Omega_E = integral over E(R) of |omega|, computed from c4 and c6."""
    g2 = float(E.c4) / 12.0
    g3 = float(E.c6) / 216.0
    # 4X^3 - g2 X - g3 = 0  <=>  X^3 + A X + B with A = -g2/4, B = -g3/4
    roots = cubic_roots(-g2 / 4, -g3 / 4)
    e1, e2, e3 = roots
    a = cmath.sqrt(e1 - e3)
    b = cmath.sqrt(e1 - e2)
    for _ in range(80):
        an = (a + b) / 2
        prod = cmath.sqrt(a * b)
        bn = prod if abs(an - prod) <= abs(an + prod) else -prod
        if abs(an - bn) < 1e-17 * abs(an):
            a, b = an, bn
            break
        a, b = an, bn
    omega1 = cmath.pi / ((a + b) / 2)
    if E.disc > 0:
        return 2 * omega1.real
    return omega1.real


# --------------------------------------------------------------------------
# torsion and rank from point search
# --------------------------------------------------------------------------
def torsion_info(E):
    """Torsion order, attained by a searched point (see Curve.torsion)."""
    t = E.torsion()
    return t["order"], t["ok"], t


def rank_and_regulator(E, target=None, steps=9, select_steps=5, a_max=400, b_max=20,
                       candidate_limit=36):
    """Greedy independent points from a bounded search, saturated, and the regulator.

    Independence is tested with the height pairing at shallow depth (cheap).  A
    greedy basis can be a proper sublattice (3P instead of P, say), which would
    multiply the regulator by the index squared; saturation replaces any basis
    point by a searched n-th root for n = 2, 3, 5, 7 until none exists.
    """
    from weierstrass import _det
    pts = E.search(a_max, b_max)[:candidate_limit]
    basis = []
    for P in pts:
        trial = basis + [P]
        G = [[E.pairing(X, Y, select_steps)[0] for Y in trial] for X in trial]
        if _det(G) > 1e-3:
            basis = trial
        if target is not None and len(basis) >= target:
            break
        if len(basis) >= 4:
            break
    changed = True
    while changed:
        changed = False
        for i, P in enumerate(basis):
            for n in (2, 3, 5, 7):
                for Q in pts:
                    if E.mul(n, Q) == P:
                        basis[i] = Q
                        changed = True
                        break
                if changed:
                    break
            if changed:
                break
    if not basis:
        return [], 1.0, 0.0
    reg, err = E.regulator(basis, steps)
    return basis, reg, err


# --------------------------------------------------------------------------
# the BSD identity
# --------------------------------------------------------------------------
def analyse(label, coeffs, steps=9, kmax=6):
    E = Curve(*coeffs)
    loc = local_data(E)
    N, eps = loc["N"], loc["eps"]
    ap_bad = {p: d["a_p"] for p, d in loc["bad"].items()}
    ls = LSeries(E, N, eps, ap_bad=ap_bad)
    r_an, cs = ls.analytic_rank(kmax)
    lead = cs[r_an].real
    basis, reg, reg_err = rank_and_regulator(E, target=r_an, steps=steps)
    tors, tors_ok, tors_detail = torsion_info(E)
    omega = real_period(E)
    prod_c = 1
    for p, d in loc["bad"].items():
        prod_c *= d["c_p"]
    r_alg = len(basis)
    sha = lead * tors * tors / (omega * reg * prod_c)
    sha_rounded = round(sha.real, 3) if abs(sha.imag) < 1e-9 else None
    return {
        "label": label, "curve": E, "N": N, "eps": eps, "bad": loc["bad"],
        "r_an": r_an, "r_alg": r_alg, "lead": lead, "omega": omega,
        "reg": reg, "reg_err": reg_err, "tors": tors, "tors_ok": tors_ok,
        "prod_c": prod_c, "sha": sha.real, "sha_3": sha_rounded,
        "basis": basis, "tail": ls.tail,
    }


def fmt_row(res):
    return ("%-6s %5d %3d %2d %2d %14.8f %12.8f %12.8f %4d %3d %10.5f"
            % (res["label"], res["N"], res["eps"], res["r_an"], res["r_alg"],
               res["lead"], res["omega"], res["reg"], res["tors"], res["prod_c"], res["sha"]))


if __name__ == "__main__":
    import pathlib
    args = sys.argv[1:]
    if args and args[0] == "selftest":
        # 11a1: L(1) = Omega/5
        r = analyse("11a1", (0, -1, 1, -10, -20))
        assert r["N"] == 11 and r["eps"] == 1 and r["r_an"] == 0 and r["r_alg"] == 0, r["N"]
        assert abs(r["omega"] - 1.2692093043) < 1e-6, r["omega"]
        assert abs(r["lead"] - 0.2538418609) < 1e-6, r["lead"]
        assert r["tors"] == 5 and r["tors_ok"] and r["prod_c"] == 5
        assert abs(r["sha"] - 1.0) < 1e-3, r["sha"]
        # 37a1: rank 1, L'(1) = Omega Reg (Sha = 1, c_37 = 1, torsion trivial)
        r = analyse("37a1", (0, 0, 1, -1, 0))
        assert r["N"] == 37 and r["eps"] == -1 and r["r_an"] == 1 and r["r_alg"] == 1, r
        assert abs(r["omega"] - 5.986917) < 1e-5, r["omega"]
        assert abs(r["reg"] - 0.0511114082) < 1e-6, r["reg"]
        assert abs(r["sha"] - 1.0) < 1e-3, r["sha"]
        print("bsd selftest ok: 37a1 Omega=%.9f Reg=%.9f Sha=%.6f" % (r["omega"], r["reg"], r["sha"]))
    elif args and args[0] == "table":
        root = pathlib.Path(__file__).resolve().parent.parent
        rows = [l for l in (root / "data" / "curves.tsv").read_text().splitlines()
                if l.strip() and not l.startswith("#")]
        print("%-6s %5s %3s %2s %2s %14s %12s %12s %4s %3s %10s"
              % ("curve", "N", "eps", "ran", "ralg", "L^(r)(1)/r!", "Omega", "Reg", "tors", "prod", "Sha"))
        for line in rows:
            parts = line.split("|")
            label, cs = parts[0], tuple(Fraction(x) for x in parts[1:6])
            steps = int(parts[6]) if len(parts) > 6 else 9
            r = analyse(label, [int(c) for c in cs], steps=steps)
            print(fmt_row(r))
    elif args and args[0] == "one":
        label = args[1]
        cs = [int(x) for x in args[2:7]]
        print(fmt_row(analyse(label, cs)))
    else:
        print(__doc__)
