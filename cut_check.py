"""Exact support-conditioning checks. No input files; Python 3.12."""

from collections import Counter
from fractions import Fraction as Q
from current_check import spin, current


def supports(n, edges, ghost):
    # Combine currents only after enforcing even parity separately on each.
    pairs = Counter()
    for a, s in current(edges).items():
        for b, t in current(edges + ghost).items():
            pairs[a | b] += s * t
    total = sum(pairs.values())
    for key, w in pairs.items():
        marked = {i for j, (i, _, _) in enumerate(ghost, len(edges)) if key >> j & 1}
        adj = [set() for _ in range(n)]
        for j, (v, u, _) in enumerate(edges):
            if key >> j & 1:
                adj[v].add(u)
                adj[u].add(v)
        left = set(range(n))
        hits = set()
        while left:
            front = {left.pop()}
            seen = set()
            while front:
                seen.update(front)
                front = set().union(*(adj[v] for v in front)) - seen
            if marked & seen:
                hits.add(frozenset(seen))
            left -= seen
        yield hits, w, total


def remaining(n, U, E, fields):
    cut = set(range(n)) - U
    keep = sorted(cut)
    e = [(keep.index(i), keep.index(j), a) for i, j, a in E if i in cut and j in cut]
    g = [(keep.index(i), len(cut), a) for i, _, a in fields if i in cut]
    for hits, w, t in supports(len(cut), e, g):
        yield frozenset(frozenset(keep[j] for j in h) for h in hits), Q(w, t)


def audit(n, E, fields):
    vertices = set(range(n))
    full = (1 << (n + 1)) - 1
    raw = spin(n, E, full)[2]
    joint = Counter()
    mass = Counter()
    contacts = Counter()
    for hits, w, t in supports(n, E, fields):
        for h in hits:
            mass[h] += w
            joint[h, frozenset(hits - {h})] += w
        for i, j, _ in E:
            if (
                any(i in h for h in hits)
                and any(j in h for h in hits)
                and not any({i, j} <= h for h in hits)
            ):
                contacts[i, j] += w
    oriented = Counter()
    trials = 0
    for U, weight in mass.items():
        ref = Counter()
        for S, prob in remaining(n, U, E, fields):
            ref[S] += prob
        actual = {S: Q(w, weight) for (h, S), w in joint.items() if h == U}
        assert ref == actual
        mask = full ^ sum(1 << i for i in U)
        means = spin(n, E + fields, mask)[1]
        pair = spin(n, E, mask)[2]
        boundary = [
            (i, j, a) if i in U else (j, i, a) for i, j, a in E if (i in U) != (j in U)
        ]
        for u, v, a in boundary:
            hit = sum(p for S, p in ref.items() if any(v in h for h in S))
            assert hit <= means[v] ** 2 <= 2 * hit
            oriented[tuple(sorted((u, v)))] += hit * weight
        for y in vertices - U:
            for _, v, _ in boundary:
                assert means[y] * pair[y][v] <= means[v]
            for x in U:
                # tanh J=(a^2-1)/(a^2+1); use the sharper rational cut version here.
                cut = sum(
                    Q(a * a - 1, a * a + 1) * pair[y][v] * raw[u][x]
                    for u, v, a in boundary
                )
                assert raw[y][x] <= cut
                assert raw[y][x] * means[y] <= sum(
                    Q(a * a - 1, a * a + 1) * means[v] * raw[u][x]
                    for u, v, a in boundary
                )
                trials += 1
    assert contacts and all(oriented[i, j] == 2 * contacts[i, j] for i, j, _ in E)
    print(len(mass), "conditioned sets;", trials, "cuts;", len(contacts), "contacts")
    return trials


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("assertions required")
    audit(3, [(0, 1, 3), (1, 2, 2)], [(0, 3, 2), (2, 3, 3)])
    audit(4, [(0, 1, 2), (0, 2, 3), (1, 2, 2), (2, 3, 2)], [(0, 4, 2), (3, 4, 2)])
    audit(
        5,
        [(0, 1, 2), (1, 2, 3), (2, 3, 4), (0, 3, 3), (1, 4, 2)],
        [(0, 5, 3), (3, 5, 2), (4, 5, 2)],
    )
