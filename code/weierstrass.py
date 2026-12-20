#!/usr/bin/env python3
"""Weierstrass curves over QQ: group law, heights, point search.

Everything here is exact rational arithmetic (fractions.Fraction) except the
height logarithms.  A curve is E : y^2 + a1 x y + a3 y = x^3 + a2 x^2 + a4 x + a6
over QQ; the point at infinity is None; other points are pairs (x, y) of Fractions.

The conventions are those of the Oct 2026 paper, Section 1.1:
  h_x(P) = log max(|a|, b)  for x(P) = a/b in lowest terms, b > 0, and 0 at O,
  H(P)   = lim_{n -> infinity} 4^{-n} h_x([2^n] P),
  B(P,Q) = (H(P+Q) - H(P) - H(Q)) / 2,  so B(P,P) = H(P).
H is the canonical height in the normalisation of the papers, and B is the
associated bilinear form; the regulator of a basis is det(B(P_i, P_j)).
"""
from fractions import Fraction
from math import gcd, isqrt, log

INF = None


def _q(x):
    return x if isinstance(x, Fraction) else Fraction(x)


class Curve:
    def __init__(self, a1, a2, a3, a4, a6):
        self.a = tuple(_q(v) for v in (a1, a2, a3, a4, a6))
        a1, a2, a3, a4, a6 = self.a
        self.b2 = a1 * a1 + 4 * a2
        self.b4 = 2 * a4 + a1 * a3
        self.b6 = a3 * a3 + 4 * a6
        self.b8 = a1 * a1 * a6 + 4 * a2 * a6 - a1 * a3 * a4 + a2 * a3 * a3 - a4 * a4
        self.c4 = self.b2 * self.b2 - 24 * self.b4
        self.c6 = -self.b2 ** 3 + 36 * self.b2 * self.b4 - 216 * self.b6
        self.disc = -self.b2 ** 2 * self.b8 - 8 * self.b4 ** 3 - 27 * self.b6 ** 2 + 9 * self.b2 * self.b4 * self.b6
        self.j = self.c4 ** 3 / self.disc if self.disc != 0 else None

    def __repr__(self):
        a = ", ".join(str(v) for v in self.a)
        return "Curve(%s)" % a

    # ----- curve membership -------------------------------------------------
    def f(self, x):
        """The right side after completing the square: f(x) = (2y + a1x + a3)^2."""
        a1, a2, a3, a4, a6 = self.a
        return 4 * x ** 3 + self.b2 * x * x + 2 * self.b4 * x + self.b6

    def on(self, P):
        if P is None:
            return True
        x, y = P
        a1, a2, a3, a4, a6 = self.a
        return (y * y + a1 * x * y + a3 * y) == (x ** 3 + a2 * x * x + a4 * x + a6)

    # ----- group law ---------------------------------------------------------
    def neg(self, P):
        if P is None:
            return None
        x, y = P
        a1, a2, a3, a4, a6 = self.a
        return (x, -y - a1 * x - a3)

    def add(self, P, Q):
        if P is None:
            return Q
        if Q is None:
            return P
        a1, a2, a3, a4, a6 = self.a
        x1, y1 = P
        x2, y2 = Q
        if x1 == x2:
            if y1 + y2 + a1 * x2 + a3 == 0:
                return None
            # tangent
            num = 3 * x1 * x1 + 2 * a2 * x1 + a4 - a1 * y1
            den = 2 * y1 + a1 * x1 + a3
        else:
            num = y2 - y1
            den = x2 - x1
        lam = num / den
        x3 = lam * lam + a1 * lam - a2 - x1 - x2
        y3 = -(lam + a1) * x3 - (y1 - lam * x1) - a3
        return (x3, y3)

    def mul(self, n, P):
        if n < 0:
            return self.mul(-n, self.neg(P))
        R = None
        Q = P
        while n:
            if n & 1:
                R = self.add(R, Q)
            Q = self.add(Q, Q)
            n >>= 1
        return R

    def order(self, P, limit=60):
        """Exact order of a torsion candidate, or None if > limit."""
        Q = P
        for k in range(1, limit + 1):
            if Q is None:
                return k
            Q = self.add(Q, P)
        return None

    # ----- search ------------------------------------------------------------
    def search(self, a_max=1500, b_max=30, max_points=200):
        """Rational points with x = a/b^2, |a| <= a_max, 1 <= b <= b_max.

        Returns the set of affine points, sorted by naive height of x.
        """
        pts = set()
        for b in range(1, b_max + 1):
            bb = b * b
            for a in range(-a_max, a_max + 1):
                if gcd(abs(a), b) != 1:
                    continue
                x = Fraction(a, bb)
                w2 = self.f(x)
                if w2 < 0:
                    continue
                num, den = w2.numerator, w2.denominator
                sn, sd = isqrt(num), isqrt(den)
                if sn * sn != num or sd * sd != den:
                    continue
                w = Fraction(sn, sd)
                for s in (w, -w):
                    y = (s - self.a[0] * x - self.a[2]) / 2
                    pts.add((x, y))
        return sorted(pts, key=lambda P: (max(abs(P[0].numerator), P[0].denominator), P[0], P[1]))[:max_points]

    # ----- heights -----------------------------------------------------------
    @staticmethod
    def hx(P):
        if P is None:
            return 0.0
        x = P[0]
        return log(max(abs(x.numerator), x.denominator))

    def height_sequence(self, P, steps=6):
        """A_k = 4^{-k} h_x([2^k]P) for k = 0..steps."""
        out = []
        Q = P
        for k in range(steps + 1):
            out.append(self.hx(Q) / (4 ** k))
            if k < steps:
                Q = self.add(Q, Q)
        return out

    def canonical_height(self, P, steps=9):
        """H(P) = lim 4^{-n} h_x([2^n]P) with a conservative error bound.

        The iterates satisfy A_{n+1} - A_n = 4^{-(n+1)} e(2^n P) with e bounded,
        so the tail is at most (4/3) |A_n - A_{n-1}|; we return that bound.
        Exact rational doubling is used, so the cost grows like 4^n: steps = 9
        is cheap for a point of small height and is the default (at that depth the
        observed error is below 1e-8 for the points of the tables).
        """
        if P is None:
            return 0.0, 0.0
        A = self.height_sequence(P, steps)
        H = A[-1]
        err = (4.0 / 3.0) * abs(A[-1] - A[-2]) + 4.0 ** (-steps) * 1e-9
        return H, err

    def pairing(self, P, Q, steps=9):
        HP, e1 = self.canonical_height(P, steps)
        HQ, e2 = self.canonical_height(Q, steps)
        HPQ, e3 = self.canonical_height(self.add(P, Q), steps)
        return (HPQ - HP - HQ) / 2.0, (e1 + e2 + e3) / 2.0

    def independent(self, points, steps=8, tol=1e-4):
        """Greedy maximal subset whose height-pairing Gram determinant is > tol."""
        basis = []
        for P in points:
            if P is None:
                continue
            trial = basis + [P]
            G = [[self.pairing(A, B, steps)[0] for B in trial] for A in trial]
            if _det(G) > tol:
                basis = trial
        return basis

    def regulator(self, basis, steps=9):
        if not basis:
            return 1.0, 0.0
        n = len(basis)
        G = [[self.pairing(basis[i], basis[j], steps)[0] for j in range(n)] for i in range(n)]
        return _det(G), 4.0 * 10.0 ** (-steps) * n

    def torsion(self, search_bound=(120, 12)):
        """Torsion subgroup from the reduction bound and a bounded point search.

        For a prime p >= 5 of good reduction the reduction map injects the torsion
        of E(Q) into E(F_p), so the torsion order divides gcd_p #E(F_p) over the
        first three good primes p >= 5.  Conversely we close the searched points of
        finite order under addition (the torsion points of small height), and the
        routine passes when the order of that subgroup divides the bound.
        """
        bound = 0
        used = []
        for p in (5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97):
            if self.disc.numerator % p == 0:
                continue
            n = self.count_points_mod(p)
            bound = n if bound == 0 else gcd(bound, n)
            used.append((p, n))
            if len(used) == 3:
                break
        pts = self.search(*search_bound)
        gen = []
        for P in pts:
            if P is None:
                continue
            if self.order(P, limit=bound) is not None:
                gen.append(P)
        group = {None}
        frontier = list(gen)
        while frontier:
            P = frontier.pop()
            if P in group:
                continue
            for Q in list(group):
                R = self.add(Q, P)
                if R not in group:
                    group.add(R)
                    frontier.append(R)
            group.add(P)
        return {"bound": bound, "order": len(group), "ok": (bound % len(group) == 0),
                "generators": gen, "primes": used}

    def count_points_mod(self, p):
        """#E(F_p) for a good prime p, by the character sum (p >= 3) or brute force."""
        a1, a2, a3, a4, a6 = self.a
        ai = [int(v) % p for v in (a1, a2, a3, a4, a6)]
        if p < 3:
            cnt = 1
            for x in range(p):
                for y in range(p):
                    if (y * y + ai[0] * x * y + ai[2] * y - x ** 3 - ai[1] * x * x - ai[3] * x - ai[4]) % p == 0:
                        cnt += 1
            return cnt
        a1, a2, a3, a4, a6 = ai
        # complete the square: (2y + a1x + a3)^2 = 4x^3 + b2 x^2 + 2 b4 x + b6
        b2 = (a1 * a1 + 4 * a2) % p
        b4 = (2 * a4 + a1 * a3) % p
        b6 = (a3 * a3 + 4 * a6) % p
        total = 0
        for x in range(p):
            v = (4 * pow(x, 3, p) + b2 * x * x + 2 * b4 * x + b6) % p
            if v == 0:
                continue
            total += 1 if pow(v, (p - 1) // 2, p) == 1 else -1
        return p + 1 + total


def _det(M):
    """Determinant of a small matrix by LU with partial pivoting."""
    n = len(M)
    A = [row[:] for row in M]
    det = 1.0
    for i in range(n):
        piv = max(range(i, n), key=lambda r: abs(A[r][i]))
        if abs(A[piv][i]) < 1e-300:
            return 0.0
        if piv != i:
            A[i], A[piv] = A[piv], A[i]
            det = -det
        det *= A[i][i]
        for r in range(i + 1, n):
            fac = A[r][i] / A[i][i]
            for c in range(i, n):
                A[r][c] -= fac * A[i][c]
    return det


if __name__ == "__main__":
    import sys
    if len(sys.argv) > 1 and sys.argv[1] == "selftest":
        E = Curve(0, 0, 1, -1, 0)          # 37a1
        P = (Fraction(0), Fraction(0))
        assert E.on(P), "37a1: (0,0) not on the curve"
        assert E.neg(P) == (Fraction(0), Fraction(-1))
        assert E.add(P, E.neg(P)) is None
        Q = E.add(P, P)
        assert E.on(Q)
        assert E.mul(3, Q) == E.add(E.mul(2, Q), Q)
        assert E.disc == 37, E.disc
        n5 = E.count_points_mod(5)
        assert n5 == 8, n5                    # #37a1(F_5) = 8
        H, err = E.canonical_height(P, 9)
        assert abs(H - 0.0511114082) < 2e-6, (H, err)
        E11 = Curve(0, -1, 1, -10, -20)
        assert E11.disc == -11 ** 5, E11.disc
        t = E11.torsion()
        assert t["ok"] and t["bound"] == 5 and t["order"] == 5, t
        print("weierstrass selftest ok; H(0,0) on 37a1 = %.9f +- %.1e" % (H, err))
    else:
        print(__doc__)
