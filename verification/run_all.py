"""Finite checks for the orientation test, its memory cost, its circuit, and the inversion witness."""

from itertools import combinations, permutations, product
from math import comb, factorial, prod
from pathlib import Path
import subprocess
import sys

import numpy as np

from check_inversion import check_inversion_witness
from check_memory import check_memory


def hodge_matrix(d):
    m = d // 2
    basis = list(combinations(range(d), m))
    positions = {subset: index for index, subset in enumerate(basis)}
    operator = np.zeros((len(basis), len(basis)), dtype=complex)
    for index, subset in enumerate(basis):
        complement = tuple(i for i in range(d) if i not in subset)
        inversions = sum(subset) - m * (m - 1) // 2
        operator[positions[complement], index] = 1j ** (m * m) * (-1) ** inversions
    return basis, operator


def random_orthogonal(rng, d):
    orthogonal, _ = np.linalg.qr(rng.normal(size=(d, d)))
    return orthogonal


def check_wedge_contrast():
    rng = np.random.default_rng(114)
    worst = 0.0
    for d in (2, 4, 6, 8):
        basis, hodge = hodge_matrix(d)
        identity = np.eye(len(basis))
        np.testing.assert_array_equal(hodge, hodge.conj().T)
        np.testing.assert_array_equal(hodge @ hodge, identity)
        positive_sector = (identity + hodge) / len(basis)
        for sign in (1, -1):
            for width in (0.0, 0.08, 0.4):
                for _ in range(3):
                    left = random_orthogonal(rng, d)
                    right = random_orthogonal(rng, d)
                    if round(np.linalg.det(left @ right)) != sign:
                        left[:, 0] *= -1
                    phases = rng.uniform(-width / 2, width / 2, d)
                    unitary = left @ np.diag(np.exp(1j * phases)) @ right
                    wedge = np.array([
                        [np.linalg.det(unitary[np.ix_(s, t)]) for t in basis]
                        for s in basis
                    ])
                    contrast = np.trace(hodge @ wedge @ positive_sector @ wedge.conj().T)
                    spectral = np.mean([
                        np.cos(2 * phases[list(s)].sum() - phases.sum()) for s in basis
                    ])
                    worst = max(worst, abs(contrast - sign * spectral))
    if worst > 2e-13:
        raise AssertionError(f"Unexpected orientation contrast error: {worst}")
    print(f"Wedge contrasts in dimensions 2, 4, 6 and 8: max error {worst:.2g}")


def permutation_sign(order):
    inversions = sum(a > b for a, b in combinations(order, 2))
    return (-1) ** inversions


def signed_projection(d, rank):
    words = np.array(list(product(range(d), repeat=rank)), dtype=int)
    ids = {tuple(word): i for i, word in enumerate(words)}
    projector = np.zeros((len(words), len(words)))
    for order in permutations(range(d)):
        rows = [ids[tuple(order[i] for i in word)] for word in words]
        sign = permutation_sign(order)
        for flips in product((-1, 1), repeat=d):
            weights = sign * prod(flips) * np.prod(np.asarray(flips)[words], axis=1)
            projector[rows, np.arange(len(words))] += weights
    return words, projector / (2**d * factorial(d))


def check_signed_projection():
    d = 4
    _, below = signed_projection(d, 2)
    np.testing.assert_array_equal(below, np.zeros_like(below))
    words, at_threshold = signed_projection(d, d)
    volume = np.array([
        permutation_sign(word) if len(set(word)) == d else 0 for word in words
    ]) / np.sqrt(factorial(d))
    np.testing.assert_allclose(at_threshold, np.outer(volume, volume), atol=1e-15)
    print("Four-dimensional signed projection: zero below threshold and rank one at threshold")


def endpoint_contrast(m, k, delta):
    lo = max(0, k - m)
    hi = min(k, m)
    return sum(
        comb(k, x) * comb(2 * m - k, m - x) * np.cos(delta * (k - 2 * x))
        for x in range(lo, hi + 1)
    ) / comb(2 * m, m)


def matching_contrast(m, k, delta):
    def count_matchings(size):
        return prod(range(1, size, 2))

    return sum(
        comb(k, j) * comb(2 * m - k, j) * factorial(j)
        * count_matchings(k - j) * count_matchings(2 * m - k - j)
        * np.cos(delta) ** j
        for j in range(k % 2, min(k, 2 * m - k) + 1, 2)
    ) / count_matchings(2 * m)


def check_endpoint_minimum():
    rng = np.random.default_rng(517)
    for m in range(1, 15):
        for delta in (0.0, np.pi / 3, np.pi / 2 - 1e-8, *rng.uniform(0, np.pi / 2, 10)):
            contrasts = [matching_contrast(m, k, delta) for k in range(2 * m + 1)]
            direct = [endpoint_contrast(m, k, delta) for k in range(2 * m + 1)]
            np.testing.assert_allclose(contrasts, direct, atol=1e-13, rtol=0)
            np.testing.assert_allclose(min(contrasts), min(contrasts[m - 1:m + 1]), atol=1e-13)
            for k in range(m - 1):
                if contrasts[k + 2] > contrasts[k] + 1e-13:
                    raise AssertionError("Contrast increased along one endpoint parity")
    np.testing.assert_allclose(endpoint_contrast(2, 1, np.pi / 3), 0.5, atol=1e-15)
    np.testing.assert_allclose(endpoint_contrast(2, 2, np.pi / 3), 0.5, atol=1e-15)
    np.testing.assert_allclose(endpoint_contrast(500, 500, 2 / np.sqrt(1000)), np.exp(-0.5), atol=4e-4)
    print("Spectral endpoints through dimension 28, four-dimensional crossover, and scaling check")


def main():
    check_wedge_contrast()
    check_signed_projection()
    check_endpoint_minimum()
    check_inversion_witness()
    check_memory()
    sys.stdout.flush()
    script = Path(__file__).with_name("check_circuit.py")
    subprocess.run([sys.executable, "-B", str(script)], check=True)


if __name__ == "__main__":
    main()
