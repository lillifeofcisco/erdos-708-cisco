"""Exact finite obstruction to the fixed grouping rule used in the 44-case proof.

Run: python verify_grouping_obstruction.py
Requires Python 3.8+ and only its standard library.
"""
from collections import Counter
from math import gcd, isqrt

M = 9000


def prime_divisor_counts(limit):
    counts = [0] * (limit + 1)
    for prime in range(2, limit + 1):
        if counts[prime] == 0:
            for multiple in range(prime, limit + 1, prime):
                counts[multiple] += 1
    return counts


def fixed_groups(a, omega):
    """Enumerate two nonempty groups of full prime powers via coprime divisors."""
    candidates = []
    for left in range(2, isqrt(a) + 1):
        if a % left:
            continue
        right = a // left
        if gcd(left, right) != 1:
            continue
        # A group with just one prime base is handled separately by the proof.
        x = left if omega[left] >= 2 else 0
        y = right if omega[right] >= 2 else 0
        candidates.append((max(x, y), min(x, y)))
    return min(candidates)


def main():
    omega = prime_divisor_counts(M)
    originals = [a for a in range(2, M + 1) if omega[a] >= 3]
    assert max(originals) == M
    occurrences = Counter()
    for a in originals:
        for label in fixed_groups(a, omega):
            if label:
                occurrences[label] += 1

    eligible = {b for label in occurrences for b in range(label, M + 1, label)}
    needed = sum(occurrences.values())
    print(f'Originals: {len(originals)}')
    print(f'Composite-group occurrences: {needed}')
    print(f'Distinct eligible interval elements: {len(eligible)}')
    print(f'Shortfall: {needed - len(eligible)}')
    if (len(originals), needed, len(eligible)) != (4105, 4616, 4564):
        raise ValueError('Unexpected certificate counts')


if __name__ == '__main__':
    main()
