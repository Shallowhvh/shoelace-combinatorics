"""Reproduce A078602 using Python 3.8+ and only the standard library."""

from collections import Counter
from itertools import permutations
from math import factorial
from pathlib import Path


def run_counts(n):
    """Count valid one-side orderings split into k nonempty visits, for each k."""
    # The endpoint has level 1. A mask groups orderings with identical
    # positions of monotone consecutive-level triples.
    patterns = Counter()
    for tail in permutations(range(2, n + 1)):
        order = (1,) + tail
        bad = 0
        for i, (a, b, c) in enumerate(zip(order, order[1:], order[2:])):
            if (b - a, c - b) in ((1, 1), (-1, -1)):
                bad |= 1 << i
        patterns[bad] += 1

    counts = [0] * (n + 1)
    for cuts in range(1 << (n - 1)):
        # A cut after position i or i+1 interrupts the triple starting at i.
        interrupted = cuts | (cuts >> 1)
        visits = 1 + bin(cuts).count("1")
        counts[visits] += sum(freq for bad, freq in patterns.items()
                              if bad & ~interrupted == 0)
    return counts[1:]


def cluster_formula(n):
    """Finite factorial sum. Polynomial products are truncated at degree n."""
    # Signed weights of connected clusters in a specified orientation.
    cluster = [0] * (n + 1)
    if n >= 3:
        cluster[3] = -1
    for m in range(4, n + 1):
        cluster[m] = -cluster[m - 1] - cluster[m - 2]

    endpoint = cluster.copy()
    endpoint[1] = 1
    ordinary = [2 * w for w in cluster]
    ordinary[1] = 1
    poly = endpoint
    weights = []
    for blocks in range(1, n + 1):
        weights.append(poly[n])
        if blocks < n:
            poly = [sum(poly[d - j] * ordinary[j] for j in range(1, d + 1))
                    for d in range(n + 1)]
    return sum(left * right * factorial(i + j)
               for i, left in enumerate(weights)
               for j, right in enumerate(weights))


def literal_count(n):
    """Try all interior permutations in OEIS's original perimeter numbering."""
    forbidden = set()
    for first in (1, n + 1):
        for low in range(first, first + n - 2):
            triple = (low, low + 1, low + 2)
            forbidden.update((triple, triple[::-1]))
    total = 0
    for middle in permutations(range(2, 2 * n)):
        path = (1,) + middle + (2 * n,)
        if all(t not in forbidden for t in zip(path, path[1:], path[2:])):
            total += 1
    return total


def main():
    published = {}
    for line in Path(__file__).with_name("oeis-baseline.txt").read_text().splitlines():
        if line.strip() and not line.startswith("#"):
            n, value = map(int, line.split())
            published[n] = value
    proposed = {9: 18888038399089, 10: 5833192525520409}
    symmetric = (1, 2, 7, 43, 350, 3547, 43011, 607042)  # OEIS A078676
    print("n\trun_squares\tcluster_formula\tliteral\tcomparison\tone_side_counts_by_k")
    for n in range(1, 11):
        runs = run_counts(n)
        squares = sum(count**2 for count in runs)
        formula = cluster_formula(n)
        direct = literal_count(n) if n <= 5 else None
        expected = published[n] if n <= 8 else proposed[n]
        if squares != formula or squares != expected:
            raise ValueError((n, squares, formula, expected))
        if direct is not None and squares != direct:
            raise ValueError((n, squares, direct))
        if n <= 8 and sum(runs) != symmetric[n - 1]:
            raise ValueError((n, sum(runs), symmetric[n - 1]))
        source = "OEIS" if n <= 8 else "proposed"
        print(n, squares, formula, direct if direct is not None else "-",
              source + " match", ",".join(map(str, runs)), sep="\t")


if __name__ == "__main__":
    main()
