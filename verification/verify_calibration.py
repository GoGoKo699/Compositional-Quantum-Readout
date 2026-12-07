#!/usr/bin/env python3
"""Exhaustively check phase calibration for two symplectic tokens over F_2.

Run with Python 3.10 or later. Matrices act on column vectors. An integer
encodes a vector in (x_1,...,x_n,z_1,...,z_n) order, least significant
coordinate first. A subspace is a bit mask with bit v set for each member v.
"""

from fractions import Fraction
from functools import lru_cache
from itertools import product


def pairing(u, v, n):
    half = (1 << n) - 1
    cross = ((u & half) & (v >> n)) ^ ((v & half) & (u >> n))
    return cross.bit_count() % 2


def linear_map(columns):
    images = [0]
    for column in columns:
        images.extend([v ^ column for v in images])
    return tuple(images)


def compose(a, b):
    return tuple(a[v] for v in b)


def members(mask):
    while mask:
        bit = mask & -mask
        yield bit.bit_length() - 1
        mask ^= bit


def subspaces(d):
    spaces = {1}
    frontier = {1}
    for _ in range(d):
        larger = set()
        for mask in frontier:
            vectors = tuple(members(mask))
            for v in range(1 << d):
                if not mask & (1 << v):
                    coset = sum(1 << (v ^ w) for w in vectors)
                    larger.add(mask | coset)
        frontier = larger
        spaces.update(larger)
    return sorted(spaces)


def dimension(mask):
    return mask.bit_count().bit_length() - 1


def symplectic_group(n):
    d = 2 * n
    standard = tuple(1 << i for i in range(d))
    constraints = [
        (i, j, pairing(standard[i], standard[j], n))
        for i in range(d) for j in range(i)
    ]
    for columns in product(range(1, 1 << d), repeat=d):
        if all(pairing(columns[i], columns[j], n) == value
               for i, j, value in constraints):
            yield linear_map(columns)


def image(matrix, space):
    return sum(1 << matrix[v] for v in members(space))


def direct_optima(a, b, spaces, d):
    # ab means apply a first, then b. A direction for the output of ab
    # must be in b(U) and V; one for the output of ba must be in U and a(V).
    best = [0] * (2 * d + 1)
    left = [(u, image(b, u), dimension(u)) for u in spaces]
    right = [(v, image(a, v), dimension(v)) for v in spaces]
    for u, b_u, dim_u in left:
        for v, a_v, dim_v in right:
            known = (b_u & v).bit_count() + (u & a_v).bit_count() - 2
            cost = dim_u + dim_v
            best[cost] = max(best[cost], known)
    for budget in range(1, len(best)):
        best[budget] = max(best[budget], best[budget - 1])
    return best


def predicted_optima(a, b, spaces, d):
    matrix = compose(a, b)
    invariant = {dimension(u) for u in spaces if image(matrix, u) == u}
    best = []
    for budget in range(2 * d + 1):
        r = budget // 2
        second = r if budget % 2 or r in invariant else r - 1
        best.append((1 << r) + (1 << second) - 2)
    return best, invariant


def assert_formula(a, b, spaces, d):
    actual = direct_optima(a, b, spaces, d)
    formula, invariant = predicted_optima(a, b, spaces, d)
    assert actual == formula, (a, b, actual, formula)
    return invariant


def adaptive_one_qubit(a, b):
    # Independent of subspace calculations: keep all 16 frame hypotheses,
    # split the posterior on each admissible calibration answer, and optimize
    # the decoder/two future orders at every leaf by literal majority.
    frames = list(product(range(4), repeat=2))
    queries = [
        sum(1 << i for i, frame in enumerate(frames) if pairing(frame[slot], y, 1))
        for slot in range(2) for y in (1, 2, 3)
    ]
    tests = []
    for order in ("ab", "ba"):
        for y in (1, 2, 3):
            ones = 0
            for i, (h_a, h_b) in enumerate(frames):
                correction = b[h_a] ^ h_b if order == "ab" else a[h_b] ^ h_a
                if pairing(correction, y, 1):
                    ones |= 1 << i
            tests.append(ones)

    @lru_cache(maxsize=None)
    def solve(posterior, remaining):
        size = posterior.bit_count()
        if remaining == 0:
            correct = 0
            for test in tests:
                ones = (posterior & test).bit_count()
                correct += max(ones, size - ones)
            return Fraction(correct, size * len(tests))
        options = []
        for ones in queries:
            branches = (posterior & ones, posterior & ~ones)
            score = sum(
                Fraction(branch.bit_count(), size) * solve(branch, remaining - 1)
                for branch in branches if branch
            )
            options.append(score)
        return max(options)

    return [solve((1 << len(frames)) - 1, r) for r in range(5)]


def main():
    for n, expected_count, expected_spaces in [(1, 6, 5), (2, 720, 67)]:
        d = 2 * n
        spaces = subspaces(d)
        group = list(symplectic_group(n))
        assert len(group) == expected_count and len(spaces) == expected_spaces
        identity = tuple(range(1 << d))
        irreducible = 0
        for matrix in group:
            invariant = assert_formula(matrix, identity, spaces, d)
            irreducible += invariant == {0, d}
        assert irreducible > 0
        # Also check noncommuting pairs rather than always setting b=I.
        noncommuting = 0
        for a, b in zip(group[::max(1, len(group) // 13)], reversed(group)):
            if compose(a, b) != compose(b, a):
                assert_formula(a, b, spaces, d)
                noncommuting += 1
        assert noncommuting > 0
        print(f"n={n}: {len(spaces)} subspaces, {len(group)} symplectic products "
              f"({irreducible} irreducible), {noncommuting} additional "
              f"noncommuting pairs; all budgets verified")

    a = linear_map((2, 1))
    b = linear_map((1, 3))
    result = adaptive_one_qubit(a, b)
    assert result == [Fraction(1, 2), Fraction(1, 2), Fraction(7, 12),
                      Fraction(2, 3), Fraction(1)]
    print("One-qubit adaptive optima for budgets 0 through 4: "
          + ", ".join(map(str, result)))


if __name__ == "__main__":
    main()
