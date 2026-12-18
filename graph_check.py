"""Brute checks of reverse multiplicity and the conditional contact identity."""

from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
from math import prod


def comp(n, edges, mask, root):
    reached = {root}
    while True:
        step = {
            v
            for i, e in enumerate(edges)
            if mask >> i & 1 and reached.intersection(e)
            for v in e
        }
        if step <= reached:
            return reached
        reached |= step


def bridges():
    # A ladder with rungs. 0 is y; 4 is u'. Different simple paths are possible.
    edges = [(i, i + 1) for i in range(4)] + [(5, 6), (6, 7), (1, 5), (2, 6), (3, 7)]
    trials = outside = maxlen = 0
    for mask in range(1 << len(edges)):
        if 4 not in comp(8, edges, mask, 0):
            continue
        cuts = []
        for i, edge in enumerate(edges):
            if mask >> i & 1:
                before = comp(8, edges, mask ^ (1 << i), 0)
                if 4 not in before:
                    cuts.append((set(edge), before))
        if not cuts:
            continue
        for keep in range(1 << 6):
            box = {0, 4} | {
                u for j, u in enumerate((1, 2, 3, 5, 6, 7)) if keep >> j & 1
            }
            inside = sum(1 << i for i, e in enumerate(edges) if set(e) <= box)
            via_outside = 4 not in comp(8, edges, mask & inside, 0)
            for cap in range(1, len(box) + 1):
                valid = [s & box for e, s in cuts if e <= box and len(s & box) <= cap]
                if valid:
                    trials += 1
                    outside += via_outside
                    maxlen = max(maxlen, len(valid))
                    assert len(valid) <= cap
                    assert all(a < b or b < a for a, b in combinations(valid, 2))
    assert maxlen >= 4 and outside
    print(
        trials,
        "nonempty inverse families;",
        outside,
        "need outside;",
        maxlen,
        "max bridges",
    )


def contacts():
    edges = [(0, 1), (1, 2), (2, 3), (3, 0), (0, 2)]
    p = Q(9, 25)
    tests = 0
    # 0=fixed closed, 1=fixed open, 2=random.
    for env in product(range(3), repeat=len(edges)):
        coins = [j for j, k in enumerate(env) if k == 2]
        fixed = sum(1 << j for j, k in enumerate(env) if k == 1)
        for target in (set(), {0}, {1, 3}, {0, 1, 2, 3}):
            err = 0
            for tosses in product((0, 1), repeat=len(coins)):
                mask = fixed + sum(t << i for i, t in zip(coins, tosses))
                w = prod(p if t else 1 - p for t in tosses)
                clusters = {frozenset(comp(4, edges, mask, x)) for x in target}
                labels = Counter()
                for j in coins:
                    labels[j] = sum(bool(c.intersection(edges[j])) for c in clusters)
                hits = sum(k == 2 for k in labels.values())
                opens = sum((mask >> j & 1) * k for j, k in labels.items())
                err += w * (p * sum(labels.values()) - opens - p * hits)
            assert err == 0
            tests += 1
    print(tests, "exact conditional contact expectations")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("assertions required")
    contacts()
    bridges()
