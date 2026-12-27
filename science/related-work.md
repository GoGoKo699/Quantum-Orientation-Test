# Related work

## Determinant estimation under different gate access

Agerskov and Splittorff prepare a totally antisymmetric state in the top exterior power and use phase estimation to read the determinant of a unitary. Their orthogonal specialization uses $`d`$ controlled applications for an exact sign, and their extension to contractions uses controlled access to a block encoding. The present protocol uses the middle exterior power and $`d/2`$ forward calls to the ordinary channel in even dimension. The sign is the change of a Hodge observable, which survives global phase in the supplied channel. Araújo, Feix, Costa, and Brukner formalize the distinction between an unknown black box and access that permits coherent control of it. [Quantum determinant estimation](https://doi.org/10.1103/mr7q-3z8s) · [Quantum circuits cannot control unknown operations](https://arxiv.org/abs/1309.7976)

Matrix-vector queries give a different determinant problem. The oracle studied by Childs returns numerical vector information about a real matrix, while a unitary channel acts on a quantum state. The determinant-sign lower bound in that setting and its application to convex-body volume by Zhang concern those respective interfaces. [Matrix-vector query problems](https://arxiv.org/abs/2609.05679) · [Quantum convex-body volume estimation](https://arxiv.org/abs/2610.04987)

## Parity and signed group averages

Restricting the gate to a diagonal sign matrix gives the parity problem. The $`d/2`$ query lower bound of Farhi, Goldstone, Gutmann, and Sipser is the corresponding ideal obstruction. Copeland and Pommersheim develop character methods for finite group coset identification, and Bae analyzes full oracle identification for the signed-permutation group. Here the signed subspace is the determinant line at degree $`d`$. Its rank-one projector controls the whole adaptive signed Choi contrast, including a coherent diagonal phase factor between the two real group actions. The [minimax proof](minimax.md) uses this to compute a sharp success probability over all spectra of a specified width. [Parity lower bound](https://doi.org/10.1103/PhysRevLett.81.5442) · [Symmetric oracle problems](https://doi.org/10.22331/q-2021-03-07-403) · [Hyperoctahedral group query complexity](https://arxiv.org/abs/2604.13554)

Berry and colleagues give a reversible sorting method for antisymmetrizing first-quantized fermion registers. That state-preparation primitive applies to complementary lists, and the Hodge readout then turns their relative phase into an outcome from local Pauli measurements in the occupation encoding. [First-quantized antisymmetrization](https://doi.org/10.1038/s41534-018-0071-5)

## Memory between calls

[Bisio, D’Ariano, Perinotti and Sedlák](https://doi.org/10.1103/PhysRevA.85.032333) study the quantum memory required to implement a strategy with classical assistance. The [sequential test](memory.md) uses this distinction between quantum and classical storage. It optimizes the orientation score over all allowed strategies at a fixed query budget. The individual antisymmetric projection bounds multiply along a single causal experiment. Achieving one of them does not imply that a tester can achieve all of them simultaneously.

## Orientation and spectral handedness

Quantum-Spectral-Handedness distinguishes the hidden conjugacy orbit of a known projective spectrum from the orbit of its inverse. Its hidden basis is unitary and the decision depends on phase-balanced spectral invariants. The orientation label here comes from the component of a real orthogonal factor in a known real structure. For a real orthogonal gate $`O`$, the gates $`O`$ and $`O^{\mathsf T}`$ have identical determinant signs. They also belong to the same orthogonal conjugacy class, as is seen by reversing the angle on each real rotation plane. The two decision problems therefore encode different information about a gate. [Quantum-Spectral-Handedness](https://github.com/GoGoKo699/Quantum-Spectral-Handedness)

Low-Rank-Quantum-Symmetry uses exterior powers of spectral bands to recover a state symmetry subgroup from copies and a known group action. The exterior power here acts on each call to the unknown gate, and the observable detects a component sign. [Low-Rank-Quantum-Symmetry](https://github.com/GoGoKo699/Low-Rank-Quantum-Symmetry)

See the [structured bibliography](../references/references.bib) for citation details.
