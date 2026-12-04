"""Verify the four-level inversion witness by integer arithmetic."""

from fractions import Fraction

import numpy as np


def squared_norm(real, imag):
    return int(np.sum(real * real + imag * imag))


def check_frame(real, imag, scale, label):
    # The arrays hold 2*scale times the real and imaginary parts of the gate.
    identity = np.eye(4, dtype=np.int64)
    np.testing.assert_array_equal(real @ real.T + imag @ imag.T, 4 * scale**2 * identity)
    np.testing.assert_array_equal(imag @ real.T, real @ imag.T)

    trace_real, trace_imag = int(np.trace(real)), int(np.trace(imag))
    scalar_weight = Fraction(trace_real**2 + trace_imag**2, 16 * scale**2)
    symmetric_weight = Fraction(
        squared_norm(2 * (real + real.T) - trace_real * identity,
                     2 * (imag + imag.T) - trace_imag * identity),
        64 * scale**2,
    )
    antisymmetric_weight = Fraction(squared_norm(real - real.T, imag - imag.T), 16 * scale**2)
    assert (scalar_weight, symmetric_weight, antisymmetric_weight) == (1, 2, 1)

    # The first overlap is i*alpha. The second overlap is beta/sqrt(6).
    assert np.sum(real * real - imag * imag) == 0
    alpha = Fraction(int(np.sum(real * imag)), 8 * scale**2)
    trace_square_real = int(np.trace(real @ real - imag @ imag))
    trace_square_imag = int(np.trace(real @ imag + imag @ real))
    assert 2 * trace_real * trace_imag == trace_square_imag
    beta = Fraction(trace_real**2 - trace_imag**2 - trace_square_real, 8 * scale**2)
    assert (alpha, beta) == (Fraction(label, 2), 2)

    # The purification weights and sqrt(6) in B give the factor 1/6.
    score = alpha * beta / 6
    assert (1 + label * score) / 2 == Fraction(7, 12)


def check_inversion_witness():
    real = np.array([[1, 1, 0, 0], [-1, 1, 0, 0], [0, 0, 0, 0], [0, 0, 0, 2]])
    imag = np.array([[1, 1, 0, 0], [-1, 1, 0, 0], [0, 0, -2, 0], [0, 0, 0, 0]])
    labels = ((real, imag, 1), (real.T, -imag.T, -1))

    probe = np.array([0, 0, 1, 1])
    (a_real, a_imag), (b_real, b_imag) = [(r @ probe, i @ probe) for r, i, _ in labels]
    assert a_real @ b_real + a_imag @ b_imag == 0
    assert a_real @ b_imag - a_imag @ b_real == 0

    identity = np.eye(4, dtype=np.int64)
    vector = np.array([1, 2, 1, -1])
    denominator = int(vector @ vector)
    householder = denominator * identity - 2 * np.outer(vector, vector)
    reflection = np.diag([-1, 1, 1, 1])
    frames = ((identity, 1), (householder, denominator),
              (householder @ reflection, denominator))
    for frame, scale in frames:
        np.testing.assert_array_equal(frame @ frame.T, scale**2 * identity)
        for r, i, label in labels:
            check_frame(frame @ r @ frame.T, frame @ i @ frame.T, scale**2, label)

    print("Four-level inversion: one-call weights (1, 2, 1), calibrated perfection, witness 7/12")


if __name__ == "__main__":
    check_inversion_witness()
