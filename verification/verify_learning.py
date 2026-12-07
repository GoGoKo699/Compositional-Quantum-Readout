"""Reproducible checks for learning two transformations from matched Pauli states."""

import itertools
import json
import random

import numpy as np


SEED = 20261207


def polar(left, right, n):
    low = (1 << n) - 1
    return (((left & low) & (right >> n)).bit_count()
            + ((left >> n) & (right & low)).bit_count()) % 2


def quadratic(label, n):
    return ((label & ((1 << n) - 1)) & (label >> n)).bit_count() % 2


def linear(columns, word):
    result = 0
    while word:
        bit = word & -word
        result ^= columns[bit.bit_length() - 1]
        word ^= bit
    return result


def independent_basis(vectors):
    pivots = {}
    for vector in vectors:
        while vector:
            pivot = vector.bit_length() - 1
            if pivot not in pivots:
                pivots[pivot] = vector
                break
            vector ^= pivots[pivot]
    return list(pivots.values())


def random_symplectic(n, rng):
    """Choose a uniform symplectic basis via perpendicular complements."""
    remaining = [1 << j for j in range(2 * n)]
    x_columns, z_columns = [], []
    while remaining:
        a = linear(remaining, rng.randrange(1, 1 << len(remaining)))
        while True:
            b = linear(remaining, rng.randrange(1, 1 << len(remaining)))
            if polar(a, b, n):
                break
        x_columns.append(a)
        z_columns.append(b)
        remaining = independent_basis(
            v ^ (a * polar(b, v, n)) ^ (b * polar(a, v, n))
            for v in remaining
        )
    columns = x_columns + z_columns
    for i, j in itertools.product(range(2 * n), repeat=2):
        assert polar(columns[i], columns[j], n) == polar(1 << i, 1 << j, n)
    return columns


def pauli_matrix(label, n):
    identity = np.eye(2, dtype=complex)
    x = np.array([[0, 1], [1, 0]], dtype=complex)
    z = np.diag([1, -1]).astype(complex)
    y = np.array([[0, -1j], [1j, 0]], dtype=complex)
    physical = {(0, 0): identity, (1, 0): x, (0, 1): z, (1, 1): y}
    matrix = np.ones((1, 1), dtype=complex)
    for position in range(n - 1, -1, -1):
        factors = (label >> position & 1, label >> (n + position) & 1)
        matrix = np.kron(matrix, physical[factors])
    return matrix


def check_physical_probabilities(n, rng):
    d = 1 << n
    directions = list(range(1, d * d))
    paulis = [pauli_matrix(s, n) for s in range(d * d)]
    bell = [p.T.reshape(-1) / np.sqrt(d) for p in paulis]
    eye = np.eye(d, dtype=complex)
    error = 0.0
    for s in directions:
        for visibility in (0.0, 0.6, 1.0):
            source = [(eye + y * visibility * paulis[s]) / d for y in (-1, 1)]
            pair = sum(np.kron(rho, rho) for rho in source) / 2
            product_of_averages = np.kron(sum(source) / 2, sum(source) / 2)
            assert np.allclose(product_of_averages, np.eye(d * d) / d**2)
            measured = np.array([np.vdot(b, pair @ b).real for b in bell])
            expected = np.array([
                (1 + visibility**2 * (-1)**(polar(s, z, n) ^ quadratic(s, n))) / d**2
                for z in range(d**2)
            ])
            error = max(error, float(np.max(np.abs(measured - expected))))
            assert np.allclose(measured, expected)
            if visibility == 1:
                eligible = np.flatnonzero(measured > 1e-8)
                assert len(eligible) == d**2 // 2
                assert all(polar(s, int(z), n) == quadratic(s, n) for z in eligible)
    # Direct optimal one-copy sign guess when the dictionary is independent of the record.
    means = sum(paulis[1:]) / (d * d - 1)
    blind_success = 0.5 + np.linalg.norm(means, ord="nuc") / (2 * d)
    blind_bound = 0.5 + 1 / (2 * np.sqrt(d * d - 1))
    assert blind_success <= blind_bound + 1e-12
    # Test the separable-effects bound on random product effects and saturating identical
    # computational states. The last gives exactly 1/(d+1) by Pauli orthogonality.
    def haar_vector():
        v = [rng.gauss(0, 1) + 1j * rng.gauss(0, 1) for _ in range(d)]
        return np.asarray(v) / np.linalg.norm(v)

    def effect_mean_abs(a, b):
        return np.mean([abs(np.vdot(a, p @ a) * np.vdot(b, p @ b)) for p in paulis[1:]])

    k0 = 1 / (d + 1)
    assert abs(effect_mean_abs(eye[0], eye[0]) - k0) < 1e-12
    for _ in range(25):
        assert effect_mean_abs(haar_vector(), haar_vector()) <= k0 + 1e-12
    return {"n": n, "max_Bell_probability_error": error,
            "white_one_copy_optimal_sign_success": float(blind_success),
            "white_one_copy_upper_bound": float(blind_bound),
            "separable_effect_bound_attained": k0}


def learn_one(n, hidden, rng):
    width = 2 * n
    count = width**2 + width
    low = (1 << n) - 1
    pivots = {}
    prompts = set()
    trials = 0
    while len(pivots) < count:
        trials += 1
        assert trials <= 12 * count + 128
        x = rng.randrange(1, 1 << width)
        prompts.add(x)
        s = linear(hidden, x)
        while True:
            z = rng.randrange(1 << width)
            if polar(s, z, n) == quadratic(s, n):
                break
        swapped = (z >> n) | ((z & low) << n)
        row = x << width**2
        for j in range(width):
            if (x >> j) & 1:
                row ^= swapped << (width * j)
        rhs = quadratic(x, n)
        while row:
            pivot = row.bit_length() - 1
            if pivot not in pivots:
                pivots[pivot] = (row, rhs)
                break
            prior_row, prior_rhs = pivots[pivot]
            row ^= prior_row
            rhs ^= prior_rhs
        if not row:
            assert rhs == 0
    answer = 0
    for i in sorted(pivots):
        row, rhs = pivots[i]
        bit = ((row & answer).bit_count() % 2) ^ rhs
        answer |= bit << i
    recovered = [(answer >> (j * width)) & ((1 << width) - 1) for j in range(width)]
    assert recovered == hidden
    assert [quadratic(col, n) for col in hidden] == [
        (answer >> (width**2 + j)) & 1 for j in range(width)
    ]
    return recovered, trials, len(prompts)


def check_transfer(n, rng):
    real = [random_symplectic(n, rng) for _ in range(2)]
    learned, trials, distinct = [], [], []
    for matrix in real:
        estimate, used, words = learn_one(n, matrix, rng)
        learned.append(estimate)
        trials.append(used)
        distinct.append(words)
    max_label = 1 << (2 * n)
    xs = list(range(1, max_label)) if n <= 4 else rng.sample(range(1, max_label), 300)
    changed = 0
    for x in xs:
        sa = linear(real[1], linear(real[0], x))
        sb = linear(real[0], linear(real[1], x))
        changed += int(sa != sb)
        for (first, second), physical in zip(((0, 1), (1, 0)), (sa, sb)):
            prediction = linear(learned[second], linear(learned[first], x))
            assert prediction == physical
            if n <= 2:
                p = pauli_matrix(physical, n)
                estimator = pauli_matrix(prediction, n)
                dim = 1 << n
                for y in (-1, 1):
                    rho = (np.eye(dim) + y * p) / dim
                    success = np.trace(rho @ (np.eye(dim) + y * estimator) / 2).real
                    assert abs(success - 1.0) < 1e-12
    return {"n": n, "examples_a_b": trials, "distinct_input_prompts_a_b": distinct,
            "tested_word_prompt_pairs": 2 * len(xs), "order_sensitive_prompts": changed}


def main():
    rng = random.Random(SEED)
    output = {"seed": SEED,
              "direct_density_checks": [check_physical_probabilities(n, rng) for n in (1, 2)],
              "recovery_and_transfer": [check_transfer(n, rng) for n in range(1, 9)]}
    print(json.dumps(output, indent=2))


if __name__ == "__main__":
    main()
