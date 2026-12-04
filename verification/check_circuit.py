"""Check the basis maps used by the compiled orientation test."""

from itertools import combinations, permutations, product
from math import factorial, isclose, prod, sqrt
from random import Random


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def encode(labels, dimension):
    """Insertion network, compressed history and reversible occupancy scan."""
    work = list(labels)
    history = []
    for end in range(1, len(work)):
        displacement = 0
        for step in range(1, end + 1):
            left = end - step
            flag = work[left] > work[left + 1]
            if flag:
                work[left], work[left + 1] = work[left + 1], work[left]
                displacement += 1
            require(flag == (displacement == step), "comparison flag did not clear")
        history.append(displacement)

    bits = [0] * dimension
    for label in work:
        bits[label] ^= 1

    # Check the values XORed out by the occupancy-controlled scan.
    destination = 0
    for mode, bit in enumerate(bits):
        if bit:
            work[destination] ^= mode
            destination += 1
    require(destination == len(labels), "occupation weight changed")
    require(not any(work), "sorted labels were left in the signal register")
    return tuple(bits), tuple(history)


def decode(bits, history):
    """Undo the encoder on its distinct-label image."""
    work = [mode for mode, bit in enumerate(bits) if bit]
    for end in range(len(work) - 1, 0, -1):
        displacement = history[end - 1]
        for step in range(displacement, 0, -1):
            left = end - step
            work[left], work[left + 1] = work[left + 1], work[left]
    return tuple(work)


def inversion_parity(labels):
    return sum(
        left > right
        for position, left in enumerate(labels)
        for right in labels[position + 1 :]
    ) % 2


def signed_counter_amplitudes(q, stop):
    """Simulate the rotation tree on a q-bit register for digits 0 through stop."""
    amplitudes = [0.0] * (1 << q)

    def fill(start, length, weight):
        if length == 1:
            amplitudes[start] = (-1) ** (start % 2) * weight
            return
        mid = length // 2
        count = min(stop + 1 - start, length)
        left = min(count, mid)
        if left:
            fill(start, mid, weight * sqrt(left / count))
        if count > left:
            fill(start + mid, mid, weight * sqrt((count - left) / count))

    fill(0, 1 << q, 1.0)
    return amplitudes


def check_displacement_registers():
    for width in range(1, 7):
        for stop in range(1 << width):
            amplitudes = signed_counter_amplitudes(width, stop)
            expected = 1.0 / sqrt(stop + 1)
            for digit, amplitude in enumerate(amplitudes):
                target = (-1) ** digit * expected if digit <= stop else 0.0
                require(isclose(amplitude, target, abs_tol=1e-14), "wrong counter amplitude")


def check_encoder():
    rng = Random(517)
    checked = 0
    for dimension in range(2, 13, 2):
        m = dimension // 2
        if m <= 4:
            sets = list(combinations(range(dimension), m))
        else:
            sets = [tuple(sorted(rng.sample(range(dimension), m))) for _ in range(6)]
        expected_histories = set(product(*(range(end + 1) for end in range(1, m))))
        require(len(expected_histories) == factorial(m), "wrong number of history states")
        for chosen in sets:
            seen = set()
            for labels in permutations(chosen):
                bits, history = encode(labels, dimension)
                require(decode(bits, history) == labels, "inverse did not recover labels")
                occupied = tuple(mode for mode, bit in enumerate(bits) if bit)
                require(occupied == chosen, "occupancy depends on label order")
                require(sum(history) % 2 == inversion_parity(labels), "wrong sign of history")
                seen.add(history)
                checked += 1
            require(seen == expected_histories, "history depends on the occupied subset")
            # Confirm the independent per-stage preparations give the wedge normalization.
            weight = prod(1.0 / sqrt(end + 1) for end in range(1, m))
            require(isclose(weight, 1.0 / sqrt(factorial(m)), abs_tol=1e-14), "wrong wedge norm")
    return checked


def check_pauli_readout():
    checked = 0
    for dimension in range(2, 15, 2):
        m = dimension // 2
        for chosen in combinations(range(dimension), m):
            bits = tuple(int(mode in chosen) for mode in range(dimension))
            complement = tuple(1 - bit for bit in bits)
            phase = prod(1j * (-1) ** bits[mode] for mode in range(1, dimension, 2))
            reverse = prod(1j * (-1) ** complement[mode] for mode in range(1, dimension, 2))
            hodge_phase = (1j ** (m * m)) * (
                (-1) ** (sum(chosen) - m * (m - 1) // 2)
            )
            require(phase == hodge_phase, "Pauli product differs from phased Hodge star")
            require(phase * reverse == 1, "Pauli product is not an involution")
            # Input coordinates are (1, eigenvalue*phase) in the S, complement basis.
            for eigenvalue in (-1, 1):
                output = (reverse * eigenvalue * phase, phase)
                require(output == (eigenvalue, phase), "complement cat has wrong eigenvalue")
            checked += 1
    return checked


def main():
    check_displacement_registers()
    encodings = check_encoder()
    readouts = check_pauli_readout()
    print(f"Signed preparation and reversible encoding passed on {encodings} ordered tuples.")
    print(f"Phased Hodge readout passed on {readouts} occupation strings.")


if __name__ == "__main__":
    main()
