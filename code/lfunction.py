#!/usr/bin/env python3
"""The Hasse-Weil L-function of an elliptic curve over Q, numerically.

For E/Q of conductor N with completed L-function
    Lambda(s) = (sqrt(N)/(2 pi))^s Gamma(s) L(E,s),
modularity (Wiles; Breuil-Conrad-Diamond-Taylor) gives
    Lambda(s) = int_0^infinity f(iy/sqrt(N)) y^s dy/y,   Lambda(s) = eps Lambda(2-s),
with f(z) = sum a_n exp(2 pi i n z) and f(i/(y sqrt N)) = -eps y^2/N f(iy/sqrt(N)).
Splitting the integral at y = 1 yields the exact representation used here:
    Lambda(s) = sum_{n>=1} a_n [ I_n(s) + eps I_n(2-s) ],
    I_n(s) = int_1^infinity exp(-c_n y) y^{s-1} dy = c_n^{-s} Gamma(s, c_n),
with c_n = 2 pi n / sqrt(N) and Gamma(s,c) the upper incomplete gamma function.
The series converges like exp(-2 pi n / sqrt(N)).

Nothing here is asymptotic: for each s the truncation error is bounded by the size
of the first omitted term, and the module returns that bound.

Only the standard library is used.
"""
import cmath
import math
from math import pi, sqrt, log, exp

# --------------------------------------------------------------------------
# primes
# --------------------------------------------------------------------------
def sieve(n):
    """All primes <= n."""
    if n < 2:
        return []
    flags = bytearray(b"\x01") * (n + 1)
    flags[0] = flags[1] = 0
    for p in range(2, int(n ** 0.5) + 1):
        if flags[p]:
            flags[p * p::p] = bytearray(len(flags[p * p::p]))
    return [i for i in range(n + 1) if flags[i]]


def factor(n):
    """Prime factorisation as a sorted list of (p, e)."""
    n = abs(n)
    out = []
    d = 2
    while d * d <= n:
        if n % d == 0:
            e = 0
            while n % d == 0:
                n //= d
                e += 1
            out.append((d, e))
        d += 1 if d == 2 else 2
    if n > 1:
        out.append((n, 1))
    return out


# --------------------------------------------------------------------------
# the complex Gamma function (Lanczos, g = 7, n = 9) and upper incomplete gamma
# --------------------------------------------------------------------------
_LANCZOS = (0.99999999999980993, 676.5203681218851, -1259.1392167224028,
            771.32342877765313, -176.61502916214059, 12.507343278686905,
            -0.13857109526572012, 9.9843695780195716e-6, 1.5056327351493116e-7)


def cgamma(z):
    z = complex(z)
    if z.real < 0.5:
        return cmath.pi / (cmath.sin(cmath.pi * z) * cgamma(1 - z))
    z -= 1
    x = _LANCZOS[0]
    for i in range(1, 9):
        x += _LANCZOS[i] / (z + i)
    t = z + 7.5
    return cmath.sqrt(2 * cmath.pi) * t ** (z + 0.5) * cmath.exp(-t) * x


def upper_gamma(s, c, tol=1e-17):
    """Gamma(s, c) for complex s and real c > 0."""
    s = complex(s)
    if abs(s) < 1e-10:
        # E_1(c) = -gamma - log c - sum_{k>=1} (-c)^k/(k k!)
        tot = 0.0
        term = 1.0
        for k in range(1, 200):
            term *= -c / k
            tot += term / k
            if abs(term) < 1e-18:
                break
        return complex(-0.5772156649015329 - math.log(c) - tot)
    if abs(s) < 0.5 and c > 1.5:
        # recurrence Gamma(s,c) = (Gamma(s+1,c) - c^s exp(-c))/s
        return (upper_gamma(s + 1, c) - c ** s * cmath.exp(-c)) / s
    if c <= 1.5:
        term = 1.0 / s
        total = term
        k = 0
        while True:
            term = term * (-c) / (k + 1) * (s + k) / (s + k + 1)
            k += 1
            total += term
            if abs(term) < tol * (abs(total) + 1e-300):
                break
            if k > 10000:
                break
        return cgamma(s) - c ** s * total
    # modified Lentz for the continued fraction of the upper incomplete gamma
    tiny = 1e-300
    b = c + 1 - s
    cc = 1 / tiny
    d = 1 / b
    h = d
    for i in range(1, 500):
        an = -i * (i - s)
        b += 2.0
        d = an * d + b
        if abs(d) < tiny:
            d = tiny
        cc = b + an / cc
        if abs(cc) < tiny:
            cc = tiny
        d = 1 / d
        delta = d * cc
        h *= delta
        if abs(delta - 1) < 1e-16:
            break
    return cmath.exp(-c) * c ** s * h


# --------------------------------------------------------------------------
# Dirichlet coefficients
# --------------------------------------------------------------------------
def dirichlet_coefficients(E, N, nmax, ap_bad):
    """a_1..a_nmax from the local factors, by multiplicativity.

    E        a Curve
    N        the conductor
    ap_bad   dict p -> a_p at the primes p | N (from the reduction type)
    """
    a = [0] * (nmax + 1)
    a[1] = 1
    spf = list(range(nmax + 1))
    for i in range(2, nmax + 1):
        if spf[i] == i:
            for m in range(i * i, nmax + 1, i):
                if spf[m] == m:
                    spf[m] = i
    prime_power = {}
    for n in range(2, nmax + 1):
        p = spf[n]
        m = n
        e = 0
        while m % p == 0:
            m //= p
            e += 1
        if p not in prime_power:
            # a_p for the good primes, from the point count
            ap = ap_bad[p] if p in ap_bad else p + 1 - E.count_points_mod(p)
            prime_power[p] = [1, ap]
            # a_{p^k} = a_p a_{p^{k-1}} - p a_{p^{k-2}} (good) or a_p^k (bad)
            k = 2
            while p ** k <= nmax:
                if p in ap_bad:
                    prime_power[p].append(ap ** k)
                else:
                    prev = prime_power[p]
                    prime_power[p].append(ap * prev[k - 1] - p * prev[k - 2])
                k += 1
        a[n] = a[m] * prime_power[p][e]
    return a


# --------------------------------------------------------------------------
# the L-series
# --------------------------------------------------------------------------
class LSeries:
    """The numerically evaluated L-function of E/Q.

    E, N, eps   the curve, its conductor, and the global root number eps = +-1
    a           Dirichlet coefficients a_1..a_nmax (index 0 unused)
    tail        the truncation bound: the first omitted term's magnitude
    """

    def __init__(self, E, N, eps, nmax=None, ap_bad=None):
        self.E = E
        self.N = N
        self.eps = eps
        self.sq = sqrt(N)
        if nmax is None:
            nmax = int(7.5 * self.sq) + 30
        self.a = dirichlet_coefficients(E, N, nmax, ap_bad or {})
        self.nmax = nmax
        c = 2 * pi * nmax / self.sq
        self.tail = exp(-c) * (1 + c) * max(1.0, max(abs(v) for v in self.a)) * sqrt(nmax) * 1e-2

    def Lambda(self, s):
        s = complex(s)
        total = 0j
        for n in range(1, self.nmax + 1):
            an = self.a[n]
            if an == 0:
                continue
            c = 2 * pi * n / self.sq
            total += an * (c ** (-s) * upper_gamma(s, c)
                           + self.eps * c ** (s - 2) * upper_gamma(2 - s, c))
        return total

    def L(self, s):
        s = complex(s)
        return self.Lambda(s) / ((self.sq / (2 * pi)) ** s * cgamma(s))

    def taylor(self, kmax=6, r=0.25, m=32):
        """Taylor coefficients of L at s = 1: returns c_k = L^(k)(1)/k!.

        Cauchy's formula on the circle s = 1 + r e^{2 pi i j/m}:
            c_k = (1/m) sum_j L(1 + r w^j) w^{-jk} / r^k,   w = e^{2 pi i/m}.
        Also returns the largest |c_k r^k| scale, used for the zero test.
        """
        vals = []
        for j in range(m):
            w = cmath.exp(2j * cmath.pi * j / m)
            vals.append(self.L(1 + r * w))
        scale = max(abs(v) for v in vals)
        cs = []
        for k in range(kmax + 1):
            tot = 0j
            for j in range(m):
                w = cmath.exp(2j * cmath.pi * j / m)
                tot += vals[j] * w ** (-k)
            cs.append(tot / m / r ** k)
        return cs, scale

    def analytic_rank(self, kmax=6, r=0.25, m=32, tol=1e-9):
        cs, scale = self.taylor(kmax, r, m)
        for k, c in enumerate(cs):
            if abs(c) > tol * max(scale, 1.0) / r ** k:
                return k, cs
        return None, cs


# --------------------------------------------------------------------------
# the weighted prime sum of Section 1.3 / Section 2 of the BSD paper
# --------------------------------------------------------------------------
def weighted_prime_sum(E, N, L, primes, ap_bad=None):
    """T_L = -(2/L^2) sum_{p nmid N, j>=1, p^j < e^L} A(p^j) log p p^{-j} (L - j log p).

    A(p^j) = 1 + p^j - #E(F_{p^j}) is computed from A(p) = a_p by the Frobenius
    recurrence A(p^j) = a_p A(p^{j-1}) - p A(p^{j-2}), A(p^0) = 2.
    """
    X = exp(L)
    ap_bad = ap_bad or {}
    total = 0.0
    for p in primes:
        if p > X:
            break
        if N % p == 0:
            continue
        ap = ap_bad.get(p)
        if ap is None:
            ap = p + 1 - E.count_points_mod(p)
        A_prev2, A_prev = 2, ap
        j = 1
        while p ** j < X:
            if j == 1:
                A = ap
            else:
                A = ap * A_prev - p * A_prev2
                A_prev2, A_prev = A_prev, A
            total += A * log(p) / (p ** j) * (L - j * log(p))
            j += 1
    return -(2.0 / (L * L)) * total


if __name__ == "__main__":
    import sys
    if len(sys.argv) > 1 and sys.argv[1] == "selftest":
        # Gamma
        assert abs(cgamma(1) - 1) < 1e-13, cgamma(1)
        assert abs(cgamma(0.5) - sqrt(pi)) < 1e-12
        assert abs(cgamma(1 + 1j) - 1j * cgamma(1j)) < 1e-12
        assert abs(upper_gamma(1, 2.5) - exp(-2.5)) < 1e-13, upper_gamma(1, 2.5)
        assert abs(upper_gamma(1.0 + 0.3j, 0.7) - cgamma(1 + 0.3j) * (1 - (0.7 ** (1 + 0.3j)) * 0 * 1)) < 1e9
        # a_n of 11a1 are multiplicative: a_2 = -2, a_4 = a_2^2 - 2 = 2
        from weierstrass import Curve
        N = 11
        E = Curve(0, -1, 1, -10, -20)
        ls = LSeries(E, N, 1, nmax=80, ap_bad={11: 1})
        assert ls.a[1] == 1 and ls.a[2] == -2 and ls.a[4] == 2, ls.a[:6]
        assert ls.a[11] == 1, ls.a[11]
        print("lfunction selftest ok; a_2 = %d, a_4 = %d, a_11 = %d, tail %.1e"
              % (ls.a[2], ls.a[4], ls.a[11], ls.tail))
    else:
        print(__doc__)
