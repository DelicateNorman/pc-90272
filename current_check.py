"""Exact spin vs support-enumerated current tests. Uses no infinite-volume formulas."""

from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import prod


def spin(n, edges, active):
    # Last index n is fixed +; edge parameter a = exp(J) is an integer.
    z, m = 0, [0] * n
    pair = [[0] * n for _ in range(n)]
    for s in product((-1, 1), repeat=n):
        if any(s[j] == -1 for j in range(n) if not active >> j & 1):
            continue
        w = prod(
            a**2
            for i, j, a in edges
            if active >> i & active >> j & 1 and (s + (1,))[i] == (s + (1,))[j]
        )
        z += w
        for i in range(n):
            m[i] += s[i] * w
            for j in range(n):
                pair[i][j] += s[i] * s[j] * w
    return z, [Q(x, z) for x in m], [[Q(x, z) for x in row] for row in pair]


def current(edges):
    # Multiply each edge weight by 2*a. Classes 0, even positive, odd.
    out = Counter()
    for state in product(range(3), repeat=len(edges)):
        w = 1
        mask = odd = 0
        for k, ((i, j, a), c) in enumerate(zip(edges, state)):
            if c:
                mask |= 1 << k
            if c == 2:
                odd ^= (1 << i) | (1 << j)
            w *= (2 * a, (a - 1) ** 2, a * a - 1)[c]
        if not odd:
            out[mask] += w
    return out


def distribution(n, edges, left, right):
    merged = Counter()
    for u, s in left.items():
        for v, t in right.items():
            merged[u | v] += s * t
    data = [Counter() for _ in range(n)]
    for mask, weight in merged.items():
        components = [1 << i for i in range(n)]
        touched = 0
        for k, (i, j, _) in enumerate(edges):
            if not mask >> k & 1:
                continue
            if j == n:
                touched |= 1 << i
            else:
                combined = components[i] | components[j]
                for v in range(n):
                    if combined >> v & 1:
                        components[v] = combined
        for i, c in enumerate(components):
            data[i][c, bool(touched & c)] += weight
    total = sum(merged.values())
    assert total == sum(left.values()) * sum(right.values())
    return [{k: Q(w, total) for k, w in d.items()} for d in data]


def check(n, base, ghost):
    edges = base + ghost
    all_sites = (1 << n) - 1
    full = 2 ** (n + 1) - 1
    z, m, g = spin(n, edges, full)
    z0, _, g0 = spin(n, base, full)
    zero, plus = current(base), current(edges)
    ff = distribution(n, edges, zero, zero)
    fp = distribution(n, edges, zero, plus)
    pp = distribution(n, edges, plus, plus)
    count = strict = 0
    for i in range(n):
        q = sum(t for (_, hit), t in fp[i].items() if hit)
        h = sum(t for (_, hit), t in pp[i].items() if hit)
        assert h == m[i] ** 2
        assert 1 - h <= 1 - q <= 1 and (1 - q) ** 2 <= 1 - h
        assert h / 2 <= q <= h
        strict += h / 2 < q < h
        for j in range(n):
            same = sum(t for (c, _), t in fp[i].items() if c >> j & 1)
            assert same == g0[i][j] * g[i][j]
        for c in range(1, all_sites + 1):
            if not c >> i & 1:
                continue
            # Removing a site drops its ghost rescaling as well as its field.
            wc = spin(n, edges, full ^ c)[0]
            wc0 = spin(n, base, full ^ c)[0]
            scale = prod(a for v, _, a in ghost if c >> v & 1)
            ratio = Q(wc * z0 * scale, wc0 * z)
            assert 0 < ratio <= 1
            w0 = ff[i].get((c, False), 0)
            assert fp[i].get((c, False), 0) == w0 * ratio
            assert pp[i].get((c, False), 0) == w0 * ratio**2
            count += 1
    print(
        n, "sites;", len(ghost), "fields;", count, "component tests;", strict, "strict"
    )
    return strict


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("assertions required")
    check(1, [], [(0, 1, 3)])
    triangle = [(0, 1, 2), (0, 2, 3), (1, 2, 2)]
    check(3, triangle, [])
    assert check(3, triangle, [(0, 3, 2)]) > 0
    assert check(4, triangle, [(1, 4, 3), (3, 4, 2)]) > 0
    box = [(0, 1, 2), (1, 2, 4), (2, 3, 3), (0, 3, 2)]
    assert check(4, box, [(0, 4, 2), (2, 4, 3)]) == 4
