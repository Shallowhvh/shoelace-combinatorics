#!/usr/bin/env python3
"""Count from ordered cross-side components using exact integer coefficients."""
import argparse
from itertools import permutations
from pathlib import Path

PUBLISHED = (2, 7, 54, 308, 2890, 25764)


def counting_tables(n):
    """Build Pascal rows and factorials through n."""
    binomials = [[1]]
    factorials = [1]
    for row in range(1, n + 1):
        previous = binomials[-1]
        binomials.append([1, *(a + b for a, b in zip(previous, previous[1:])), 1])
        factorials.append(row * factorials[-1])
    return binomials, factorials


def ordered_shapes(ll, rr, lr, special, extra, binomials):
    """Count ordered ordinary components and the shape of a fixed first one."""
    total = ll + rr + lr
    power = total + special
    if extra < 0:
        return 0
    if power == 0:
        return int(extra == 0)
    coefficient = sum(
        binomials[lr][j] * binomials[power + extra - j - 1][extra - j]
        for j in range(min(lr, extra) + 1)
    )
    return binomials[total][ll] * binomials[total - ll][rr] * coefficient


def distribute(count, slots, binomials):
    """Count ways to distribute an ordered list across consecutive slots."""
    if not slots:
        return int(count == 0)
    return binomials[count + slots - 1][count]


def completions(ll, rr, lr, start_left, binomials, factorials):
    """Join labeled components in a single chain whose final stub is right."""
    if lr % 2 != start_left:
        return 0
    left_slots = (lr + 1 + start_left) // 2
    right_slots = lr + 1 - left_slots
    return (
        factorials[ll] * factorials[rr] * factorials[lr]
        * (1 << (ll + rr))
        * distribute(ll, left_slots, binomials)
        * distribute(rr, right_slots, binomials)
    )


def count(n, tables=None):
    if n == 1:
        return (1, 1, 1, 1, 0, 0)
    binomials, factorials = counting_tables(n) if tables is None else tables
    # Tuples are (ordinary left surplus, first component present, start stub left).
    # Both endpoints use same-side edges, then two cases for only the right doing so.
    totals = []
    for surplus, special, start_left in ((0, 0, True), (1, 1, False), (0, 1, True)):
        total = 0
        for rr in range(n):
            ll = rr + surplus
            for lr in range(int(start_left), n - special - ll - 2 * rr, 2):
                extra = n - 1 - rr - (ll + rr + lr) - special
                shapes = ordered_shapes(ll, rr, lr, special, extra, binomials)
                chains = completions(ll, rr, lr, start_left, binomials, factorials)
                total += shapes * chains
        totals.append(total)
    both, first_lr, first_ll = totals
    one = 2 * (first_lr + first_ll)
    fixed = int(n == 2)
    oriented = both + one
    return ((oriented + fixed) // 2, oriented, fixed, 0, one, both)


def examples():
    """Tiny exhaustive test using segment endpoint orders and OEIS labels."""
    accepted = set()
    for middle in permutations(range(2, 6)):
        path = (1, *middle, 6)
        sides = [p <= 3 for p in path]
        if any(a == b == c for a, b, c in zip(sides, sides[1:], sides[2:])):
            continue
        edges = []
        for a, b in zip(path, path[1:]):
            low, high = sorted((a, b))
            if low <= 3 < high:
                edges.append((low, high))
        # The labels on the right increase in the direction opposite to height.
        if any(a < c and b < d for a, b in edges for c, d in edges):
            continue
        accepted.add("".join(map(str, path)))
    assert accepted == {"125346", "134256", "134526", "152346"}
    pairs = {tuple(sorted((p, "".join(str(7 - int(c)) for c in p[::-1]))))
             for p in accepted}
    assert pairs == {("125346", "134256"), ("134526", "152346")}
    return sorted(pairs)


def verify_rows(filename):
    for line in Path(filename).read_text().splitlines():
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        n, *values = map(int, line.split())
        expected = count(n)
        if len(values) not in (1, len(expected)) or tuple(values) != expected[:len(values)]:
            raise SystemExit(f"{filename}: mismatch for n={n}: {values} vs {expected}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("first", nargs="?", type=int, default=3)
    parser.add_argument("last", nargs="?", type=int, default=11)
    parser.add_argument("--compare", action="append", default=[], metavar="FILE")
    parser.add_argument("--examples", action="store_true")
    args = parser.parse_args()
    if not 1 <= args.first <= args.last:
        parser.error("require 1 <= first <= last")
    assert tuple(count(n)[0] for n in range(3, 9)) == PUBLISHED
    pairs = examples()
    if args.examples:
        for pair in pairs:
            print("Mirror pair", *pair)
    for filename in args.compare:
        verify_rows(filename)
    tables = counting_tables(args.last)
    for n in range(args.first, args.last + 1):
        print(n, *count(n, tables))


if __name__ == "__main__":
    main()
