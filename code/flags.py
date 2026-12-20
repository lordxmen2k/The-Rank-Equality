#!/usr/bin/env python3
"""Finite models of three linear-algebra steps in the proof sketch.

The analytic arguments of the papers are not modelled here.  What is modelled is
the part of the sketch (Definition 2.1, Example 2.2 and the Gram-matrix criterion)
that is finite linear algebra over QQ:

  * Definition 2.1.  Two decreasing filtrations F, G of a finite-dimensional
    space V.  The mass of the pair of scores (u, v) is
        [ dim(F^u V cap G^v V) - dim(F^{>u} V cap G^v V)
          - dim(F^u V cap G^{>v} V) + dim(F^{>u} V cap G^{>v} V) ] / dim V.
    All masses are computed exactly with Fraction and checked to be >= 0 and to
    sum to one.

  * Example 2.2.  Three distinct lines in a plane, each with the filtration that
    gives the line score 1 and the quotient score 0.  Every pair of lines has
    the pair law mass 1/2 on (1, 0) and 1/2 on (0, 1), and no probability law on
    {0, 1}^3 has all three pair laws: every atom gives two equal coordinates, so
    every atom is excluded.

  * Gram criterion.  A matrix of pairwise pairings B(P_i, P_j) is nonsingular
    exactly when the P_i are independent modulo torsion.  The determinant is
    computed in exact arithmetic; a dependent vector makes it vanish.

Run:  python3 code/flags.py selftest
"""
from fractions import Fraction
from itertools import product

# --------------------------------------------------------------------------
# exact linear algebra over QQ
# --------------------------------------------------------------------------
def rank(rows):
    """Row rank over QQ of a list of rows of Fractions."""
    M = [[Fraction(x) for x in row] for row in rows]
    if not M:
        return 0
    m, n = len(M), len(M[0])
    r = 0
    for c in range(n):
        piv = None
        for i in range(r, m):
            if M[i][c] != 0:
                piv = i
                break
        if piv is None:
            continue
        M[r], M[piv] = M[piv], M[r]
        pv = M[r][c]
        M[r] = [v / pv for v in M[r]]
        for i in range(m):
            if i != r and M[i][c] != 0:
                f = M[i][c]
                M[i] = [a - f * b for a, b in zip(M[i], M[r])]
        r += 1
    return r


def det(M):
    """Exact determinant over QQ (0 for a square singular matrix)."""
    A = [[Fraction(x) for x in row] for row in M]
    n = len(A)
    if any(len(row) != n for row in A):
        raise ValueError("det: not square")
    d = Fraction(1)
    for c in range(n):
        piv = None
        for i in range(c, n):
            if A[i][c] != 0:
                piv = i
                break
        if piv is None:
            return Fraction(0)
        if piv != c:
            A[c], A[piv] = A[piv], A[c]
            d = -d
        d *= A[c][c]
        for i in range(c + 1, n):
            f = A[i][c] / A[c][c]
            for j in range(c, n):
                A[i][j] -= f * A[c][j]
    return d


def dim_intersection(A, B):
    """dim(span A cap span B) = dim span A + dim span B - dim span(A union B)."""
    both = [list(v) for v in A] + [list(v) for v in B]
    return rank(A) + rank(B) - rank(both)


def dim_of(basis, dim):
    return dim if basis is None else rank(basis)


# --------------------------------------------------------------------------
# Definition 2.1: the joint law of two filtrations
# --------------------------------------------------------------------------
class Filtration:
    """A decreasing filtration of Q^dim with finitely many jumps.

    cuts is a list of (score, basis) pairs.  The basis spans the next subspace
    strictly below the previous one; the last basis is empty (the zero space).
    The score is that of the quotient of the previous subspace by this one.
    """

    def __init__(self, dim, cuts):
        e = [[Fraction(1) if i == j else Fraction(0) for j in range(dim)]
             for i in range(dim)]
        self.dim = dim
        self.levels = [(None, e)]
        for score, basis in cuts:
            self.levels.append((score, [[Fraction(x) for x in v] for v in basis]))
        if self.levels[-1][1]:
            raise ValueError("the filtration must end at the zero subspace")

    def scores(self):
        return [self.levels[i + 1][0] for i in range(len(self.levels) - 1)]


def joint_law(F, G):
    """Mass of every pair of scores (Definition 2.1), exactly."""
    masses = {}
    for i in range(len(F.levels) - 1):
        A, A1 = F.levels[i][1], F.levels[i + 1][1]
        u = F.levels[i + 1][0]
        for j in range(len(G.levels) - 1):
            B, B1 = G.levels[j][1], G.levels[j + 1][1]
            v = G.levels[j + 1][0]
            m = (dim_intersection(A, B) - dim_intersection(A1, B)
                 - dim_intersection(A, B1) + dim_intersection(A1, B1))
            masses[(u, v)] = Fraction(m, rank(F.levels[0][1]))
    return masses


def check_law(masses):
    """Every mass non-negative and the total mass one; returns the total."""
    for key, m in masses.items():
        if m < 0:
            raise AssertionError("negative mass at %r" % (key,))
    total = sum(masses.values())
    if total != 1:
        raise AssertionError("masses sum to %r, not 1" % (total,))
    return total


def positive(masses):
    """The part of a mass table carried by the atoms of positive mass."""
    return {key: m for key, m in masses.items() if m != 0}


def line_filtration(dim, vector):
    """The filtration giving a line score 1 and its quotient score 0."""
    return Filtration(dim, [(1, [vector]), (0, [])])


def three_lines():
    """Example 2.2: the three pair laws of three distinct lines in Q^2.

    Returns the pair laws (each as a dict) and the atoms of {0,1}^3 compatible
    with all three pair laws at once; the list of atoms is empty.
    """
    lines = [(1, 0), (0, 1), (1, 1)]
    fil = [line_filtration(2, list(v)) for v in lines]
    pairs = {}
    for i in range(3):
        for j in range(i + 1, 3):
            law = joint_law(fil[i], fil[j])
            check_law(law)
            if positive(law) != {(1, 0): Fraction(1, 2), (0, 1): Fraction(1, 2)}:
                raise AssertionError("unexpected pair law %r" % (law,))
            pairs[(i, j)] = law
    atoms = []
    for a in product((0, 1), repeat=3):
        if all(a[i] != a[j] for (i, j) in pairs):
            atoms.append(a)
    return pairs, atoms


# --------------------------------------------------------------------------
# the Gram criterion
# --------------------------------------------------------------------------
def gram(vectors, pairing):
    """The Gram matrix G_ij = B(v_i, v_j) of a list of vectors."""
    return [[pairing(u, v) for v in vectors] for u in vectors]


def independent(vectors, pairing):
    """A nonsingular Gram determinant certifies independence."""
    if not vectors:
        return False
    return det(gram(vectors, pairing)) != 0


def dot(u, v):
    """Standard pairing on Q^n."""
    return sum(Fraction(a) * Fraction(b) for a, b in zip(u, v))


if __name__ == "__main__":
    import sys
    if len(sys.argv) > 1 and sys.argv[1] == "selftest":
        # a filtration of Q^2 by a line, and its joint law with another
        F = line_filtration(2, [1, 0])
        G = line_filtration(2, [1, 1])
        law = joint_law(F, G)
        total = check_law(law)
        assert positive(law) == {(1, 0): Fraction(1, 2), (0, 1): Fraction(1, 2)}, law
        # a two-step filtration of Q^3: a plane, then a line inside it
        H = Filtration(3, [(2, [[1, 0, 0], [0, 1, 0]]), (1, [[1, 0, 0]]), (0, [])])
        K = Filtration(3, [(1, [[0, 0, 1]]), (0, [])])
        law2 = joint_law(H, K)
        check_law(law2)
        # Example 2.2: every pair law is the same, no joint law exists
        pairs, atoms = three_lines()
        assert len(pairs) == 3 and atoms == [], atoms
        # the Gram criterion: independent and dependent triples
        v1, v2, v3 = (1, 0, 0), (1, 1, 0), (2, 1, 0)
        assert independent([v1, v2], dot)
        assert det(gram([v1, v2], dot)) == Fraction(1)
        assert not independent([v1, v2, v3], dot)
        assert det(gram([v1, v2, v3], dot)) == 0
        print("flags selftest ok; joint law total = %s; " % total
              + "three lines: %d pair laws, %d compatible atoms; " % (len(pairs), len(atoms))
              + "Gram det = %s (independent) and %s (dependent)"
              % (det(gram([v1, v2], dot)), det(gram([v1, v2, v3], dot))))
    else:
        print(__doc__)
