"""Independent small kernel and exponent checks, with exact matrix arithmetic."""

from fractions import Fraction as Q
from itertools import product
from math import dist


def semidefinite(matrix):
    while matrix:
        a, *row = matrix[0]
        if a < 0 or (not a and any(row)):
            return False
        matrix = [v[1:] for v in matrix[1:]]
        if a:
            matrix = [
                [entry - v * w / a for w, entry in zip(row, line)]
                for v, line in zip(row, matrix)
            ]
    return True


def kernel():
    # Punctured grid: an interior node can have more mass than a selected leaf.
    pts = list(product(range(3), range(2))) + [(3, 0), (4, 0)]

    def k(x, u):
        return Q(1, 1 + max(abs(a - b) for a, b in zip(x, u)))

    count = hidden = bad = 0
    for mask in range(1, (1 << len(pts)) - 1):
        group = {p for i, p in enumerate(pts) if mask >> i & 1}
        cols = [u for u in group for v in pts if v not in group and dist(u, v) == 1]
        potentials = {x: sum(k(x, u) for u in group) for x in group}
        for cap in set(potentials.values()):
            active = [x for x in group if potentials[x] <= cap]
            rows = [[k(x, u) for u in cols] for x in active]
            for u, c in zip(cols, zip(*rows)):
                assert sum(c) <= 2 * cap
                hidden += u not in active
                bad += sum(c) > cap
            gram = [[sum(a * b for a, b in zip(p, q)) for q in rows] for p in rows]
            # Check the actual spectral estimate by exact symmetric elimination.
            assert semidefinite(
                [
                    [12 * cap**2 * (i == j) - x for j, x in enumerate(row)]
                    for i, row in enumerate(gram)
                ]
            )
            count += 1
    assert hidden
    print(
        count,
        "Gram matrices;",
        hidden,
        "columns from unselected vertices;",
        bad,
        "above H",
    )
    assert not semidefinite([[1, 2], [2, 1]])


def powers():
    # Set r=n^p log(2n)^q. Balance the mark term against r^-1.
    p = Q(1, 14)
    q = Q(-5, 14)
    assert (6 * p - Q(1, 2), 6 * q + 2 + Q(1, 2)) == (-p, -q)
    assert p * Q(4, 5) == Q(2, 35) and p * Q(3, 5) == Q(3, 70)
    a = Q(1, 44)
    assert (-q / 2 - a) / (p / 2 - a) == 12
    print(
        "r exponents",
        p,
        q,
        "mean",
        p / 2,
        "variance",
        p * Q(4, 5),
        "radius",
        p * Q(3, 5),
    )


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("assertions required")
    kernel()
    powers()
