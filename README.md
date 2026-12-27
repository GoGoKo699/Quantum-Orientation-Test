# Quantum Orientation Test

**Can ordinary calls to an unknown quantum gate tell whether it preserves or reverses real orientation?** In even dimension, a circuit using half as many calls as the dimension determines the sign exactly. Below that budget, even adaptive circuits have chance-level success in the worst case.

The circuit prepares a superposition of complementary antisymmetric states, applies the gate once to each occupied register, and measures the Hodge star. The measurement returns one bit and uses every trial. The oracle interface supplies forward quantum channels. Preparation and readout use $`O(d^2\log d)`$ additional gates and $`O(d\log d)`$ live qubits in the known-rotation gate model.

| Setting | Supported result |
| --- | --- |
| Real gate in even dimension $`d=2m`$ in a known basis | $`m`$ calls are necessary and sufficient |
| Fixed coherent phase distortion of width $`\Delta\lt\pi/2`$ | Exact worst-case success at $`m`$ calls |
| Width $`\Delta=\lambda/\sqrt d`$ at the same budget | Success approaches $`(1+e^{-\lambda^2/8})/2`$ |

In odd dimension, the representatives $`O`$ and $`-O`$ give the same channel and opposite orientations. In even dimension, the orientation survives both the channel's global-phase freedom and the stated small coherent distortion.

## When the gate accepts one register at a time

With twelve levels, six calls suffice for certainty with the joint test. Suppose the tester must release its quantum workspace after each call and can keep only classical records. Its bias (twice success minus one) is then at most $`1/720`$. Keeping ten coherent levels and feeding them into the next call already gives bias $`1/66`$.

For $`d=2m`$ and retained quantum dimension $`r=o(m)`$, the [sequential memory bounds](science/memory.md) give the leading logarithm of the best worst-case bias on real gates,

```math
-\ln\beta_m(r)=m\ln(m/r)+O(m).
```

The bound allows arbitrary classical feedback and fresh ancillas within each call. The forwarding protocol measures which block contains the output while preserving coherence within that block.

## Read the science

- [Scientific overview](science/README.md) introduces the test, its resource cost, and a three-qubit example.
- [Model and protocol](science/model.md) defines orientation and the complementary-state measurement.
- [Optimality and coherent errors](science/minimax.md) proves the adaptive lower bound and exact success curve.
- [Circuit](science/circuit.md) implements antisymmetric preparation and readout with reversible basis operations.
- [Related work](science/related-work.md) compares the ordinary-channel interface with controlled determinant estimation and group-oracle learning.
- [Inversion in an unknown real basis](science/inversion.md) gives a two-call witness for a different label and links to the exact optima in [Quantum-Spectral-Handedness](https://github.com/GoGoKo699/Quantum-Spectral-Handedness/blob/main/science/orthogonal-basis.md).

## Learn and reproduce

The [learning route](learning/README.md) connects the proofs to Watrous's *The Theory of Quantum Information* through [30 milestones](learning/MILESTONES.md).

Install the [verification dependencies](verification/requirements.txt) and run the checks from the repository root.

```bash
python -m pip install -r verification/requirements.txt
python -B verification/run_all.py
```

See the [verification guide](verification/README.md) for the finite test cases and their scope.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
