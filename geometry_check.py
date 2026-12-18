"""Geometric and scale checks independent of any Ising sampler."""

from fractions import Fraction as Q
from itertools import product
from math import log
from current_check import spin


def folds():
    # Direct homogeneous maps for the two types of reflection.
    def image(u, coeff, t):
        d = 2 * (sum(v * c for v, c in zip(u, coeff)) - t)
        norm = sum(c * c for c in coeff)
        assert d % norm == 0
        return tuple(v - c * (d // norm) for v, c in zip(u, coeff))

    def unit(i):
        return tuple(int(i == k) for k in range(3))

    def check(w, expected, coeff, t):
        assert t >= 0 and sum(v * c for v, c in zip(w, coeff)) >= t
        assert image(w, coeff, t) == expected
        assert image(expected, coeff, t) == w

    trials = 0
    for r in (1, 2, 5, 8):
        radius = 8 * r
        for b, c in product(range(radius + 1), repeat=2):
            check((radius, b, c), (radius, 0, c), unit(1), Q(b, 2))
            check((radius, 0, c), (radius, 0, 0), unit(2), Q(c, 2))
        for a, b, c in product(range(2 * r + 1), repeat=3):
            check((radius, 0, 0), (radius - b, b, 0), (1, -1, 0), radius - b)
            check(
                (radius - b, b, 0), (radius - b - c, b, c), (1, 0, -1), radius - b - c
            )
            check((radius - b - c, b, c), (a, b, c), unit(0), Q(radius - b - c + a, 2))
            trials += 1
    print(trials, "targets, integer and half-integer reflections")


def symmetric():
    # Exact checks of pair differences in small symmetric free graphs.
    tests = strict = 0
    for rows, cols in ((2, 3), (3, 3)):
        pts = list(product(range(rows), range(cols)))
        edges = [
            (i, j, 2)
            for i, (a, b) in enumerate(pts)
            for j, (c, d) in enumerate(pts)
            if i < j and abs(c - a) + abs(d - b) == 1
        ]
        g = spin(len(pts), edges, (1 << len(pts)) - 1)[2]
        maps = [(lambda a, b: (rows - 1 - a, b), lambda a, b: 2 * a < rows - 1)]
        if rows == cols:
            maps.append((lambda a, b: (b, a), lambda a, b: a < b))
        for reflect, inside in maps:
            for i, j in product(range(len(pts)), repeat=2):
                if inside(*pts[i]) and inside(*pts[j]):
                    k = pts.index(reflect(*pts[j]))
                    assert g[i][j] >= g[i][k]
                    tests += 1
                    strict += g[i][j] > g[i][k]
    assert strict
    print(tests, "exact pair comparisons;", strict, "strict")


def powers():
    # Use r as unit: M^2 at the proposed scale costs r^-1, contact averaging
    # contributes 10 powers of r times M^2 times D^-1/2.
    arm = Q(1, 2 * (2 + 10 - 1))
    assert 10 * arm - arm - Q(1, 2) == -2 * arm
    bulk = Q(4, 3)
    radius = arm / (3 - bulk)
    assert radius == Q(3, 110) and radius * bulk == Q(2, 55)
    assert arm / 2 == Q(1, 44)
    for n in list(range(8, 10000)) + [
        2**j + i for j in range(14, 600, 17) for i in (-1, 0, 1)
    ]:
        for k in (n // 2, n // 8):
            assert n * log(2 * k) <= 2**22 * k * log(2 * n)
    for n in range(1, 301):
        for s in range(1, n + 1):
            assert ((2 * n + 1) // (2 * s + 1)) * s * 3 >= n
    print(
        "mean",
        arm / 2,
        "radius",
        radius,
        "response",
        radius * bulk,
        "floor and packing checks",
    )


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("assertions required")
    folds()
    symmetric()
    powers()
