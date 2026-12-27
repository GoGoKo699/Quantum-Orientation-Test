"""Small sequential tests from density matrices, signed gates and wedge vectors."""

from itertools import combinations, permutations, product
from math import factorial

import numpy as np


def signed_gates(d):
    """All signed permutation matrices. Use determinants for the true labels."""
    perms = np.eye(d)[list(permutations(range(d)))]
    signs = np.array(list(product((-1, 1), repeat=d)))
    gates = (perms[:, None] * signs[None, :, None, :]).reshape(-1, d, d)
    return gates, np.linalg.det(gates)


def check_hodge_moment():
    """Compute the ideal signed Choi average directly in output-input order."""
    for d in (2, 4):
        gates, signs = signed_gates(d)
        m = d // 2
        if m == 1:
            amplitudes = gates.reshape(len(gates), -1)
        else:
            amplitudes = np.einsum("bij,bkl->bikjl", gates, gates).reshape(len(gates), -1)
        average = amplitudes.T @ (signs[:, None] * amplitudes) / len(gates)
        # Hodge observable on the original tensor registers, zero off the wedge.
        basis = list(combinations(range(d), m))
        j = np.zeros((d**m, d**m), dtype=complex)
        for subset in basis:
            complement = tuple(i for i in range(d) if i not in subset)
            def wedge(labels):
                v = np.zeros([d] * m)
                for order in permutations(labels):
                    v[order] = 1 if order == labels else -1  # m <= 2
                return v.ravel() / np.sqrt(factorial(m))
            sign = round(np.linalg.det(np.eye(d)[list(subset + complement)]))
            j += (1j ** (m*m) * sign) * np.outer(wedge(complement), wedge(subset))
        expected = np.kron(j, j.T) / len(basis)
        np.testing.assert_allclose(average, expected, rtol=0, atol=1e-14)
        if d == 2 and np.allclose(average, np.kron(j, j) / len(basis)):
            raise AssertionError("Missing input transpose changes the odd-degree sign")
    print("Signed Choi average: Hodge tensor and input transpose verified in dimensions 2 and 4")


def circular(d):
    pair = np.array([[1, 1], [1j, -1j]]) / np.sqrt(2)
    return np.kron(np.eye(d // 2), pair)


def record_scores(gates):
    """Integrate all distinct output plane records, weighting the signs."""
    d = gates.shape[-1]
    basis = circular(d)
    probs = abs(basis.conj().T @ gates @ basis[:, ::2]) ** 2
    moments = probs[:, ::2, :] - probs[:, 1::2, :]
    return sum(np.prod(moments[:, order, range(d // 2)], axis=1)
               for order in permutations(range(d // 2)))


def transfer_mask(d, r):
    """Average the actual block dephasing channels, excluding early stops."""
    mask = np.zeros((d, d))
    for labels in permutations(range(2, d)):
        for start in range(0, d - 2, r):
            block = labels[start:start + r]
            mask[np.ix_(block, block)] += 1
    return mask / factorial(d - 2)


def relay_scores(gates, r):
    d = gates.shape[-1]
    initial = circular(d)[:, 0]
    rho = np.outer(initial, initial.conj())
    adjoint = gates.conj().transpose(0, 2, 1)
    mask = transfer_mask(d, r)
    for _ in range(d // 2 - 1):
        rho = (gates @ rho @ adjoint) * mask
    out = gates @ rho @ adjoint
    return 2 * out[:, 1, 0].imag


def check_finite_protocols():
    for d in (2, 4, 6):
        gates, labels = signed_gates(d)
        m = d // 2
        record = np.mean(record_scores(gates) * labels)
        np.testing.assert_allclose(record, 2**m * factorial(m) / factorial(d), atol=1e-13)
        for r in range(1, d - 1):
            relay = np.mean(relay_scores(gates, r) * labels)
            full, rest = divmod(d - 2, r)
            h = (full * r * (r - 1) + rest * (rest - 1)) / ((d - 2) * (d - 3))
            expected = 2 * h**(m - 1) / (d * (d - 1))
            np.testing.assert_allclose(relay, expected, atol=1e-13)
            if r == 1 and not (abs(relay) < 1e-13 < record):
                raise AssertionError("Reading out the forwarded coordinate must kill the signal")
    print("Sequential protocols: signed gates through dimension 6, including singleton blocks")


def check_wrappers():
    """Wrap a fixed dense imperfect gate of negative orientation on both sides."""
    rng = np.random.default_rng(772)
    group, signs = signed_gates(4)
    left, _ = np.linalg.qr(rng.normal(size=(4, 4)))
    right, _ = np.linalg.qr(rng.normal(size=(4, 4)))
    if np.linalg.det(left @ right) > 0:
        left[:, 0] *= -1
    theta = np.array([0.04, -0.27, 0.61, 0.11])
    gate = (left * np.exp(1j * theta)) @ right
    contrast = np.mean([np.cos(2 * (theta[0] + theta[j]) - theta.sum())
                        for j in (1, 2, 3)])
    total = np.zeros(2)
    for l, sign in zip(group, signs):
        wrapped = l @ gate @ group
        values = np.array([record_scores(wrapped), relay_scores(wrapped, 2)])
        total += values @ (-sign * signs)
    np.testing.assert_allclose(total / len(group)**2, contrast * np.array([1/3, 1/6]),
                               atol=1e-13, rtol=0)
    print("Fixed imperfect reflection: all two-sided wrappers reproduce the spectral factor")


def check_projection():
    """Truncate a unit wedge across the last cut. Test all Schmidt ranks."""
    for t in range(2, 6):
        basis = np.eye(t)
        volume = np.zeros([t] * t)
        for order in permutations(range(t)):
            volume[order] = np.linalg.det(basis[list(order)]) / np.sqrt(factorial(t))
        flat = volume.reshape(-1, t)
        for r in range(1, t + 1):
            truncated = flat.copy()
            truncated[:, r:] = 0
            truncated /= np.linalg.norm(truncated)
            if np.linalg.matrix_rank(truncated) != r:
                raise AssertionError("Wrong rank after projection")
            # Dimension equals t, so the full wedge space consists of one line.
            np.testing.assert_allclose(abs(np.vdot(flat, truncated))**2, r/t, atol=1e-13)
    print("Individual wedge projection factors attained at all ranks through five registers")


def check_memory():
    check_hodge_moment()
    check_finite_protocols()
    check_wrappers()
    check_projection()


if __name__ == "__main__":
    check_memory()
