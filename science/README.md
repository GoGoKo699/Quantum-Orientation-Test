# Read the orientation test

A gate supplied as a channel has an unobservable global phase. In a known real basis, the two real representatives of the same channel differ by a sign. For even dimension they agree on the determinant, so orientation is a channel property.

The [four-level inversion problem](inversion.md) uses the same ordinary forward calls with a different promise. Its two representatives have determinant $`+1`$, and the label selects between a fixed gate and its inverse in an unknown real basis.

Take $`d=2m`$ and write $`|S\rangle`$ for the antisymmetric state of an $`m`$-element basis subset. The Hodge star exchanges each subset with its complement, with a phase that accounts for the orientation of the full basis. Its Hermitian normalization $`J`$ takes opposite signs on the two output sectors when the unknown gate reverses orientation.

```math
J\,\bigwedge\nolimits^m O=\det(O)\,\bigwedge\nolimits^m O\,J.
```

One preparation, $`m`$ ordinary calls, and one signed measurement therefore distinguish the two classes. When the gate has a fixed small complex phase distortion, sampling over complementary pairs makes the contrast depend only on the perturbation spectrum.

## A three-qubit example

On three data qubits with a fixed real computational basis, every real gate supported on one or two qubits has positive full-register determinant. A real gate supported on $`k\lt 3`$ qubits contributes $`\det(G)^{2^{3-k}}=+1`$. Toffoli swaps one pair of computational basis states and has determinant $`-1`$. A negative result from four calls to an unknown real eight-dimensional channel therefore certifies that no circuit built from real one- and two-qubit gates on those same data qubits can implement it. The synthesis statement assumes real gates and no auxiliary workspace.

## Follow the proofs

1. [Model and protocol](model.md) defines the query interface and the Hodge measurement.
2. [Optimality and coherent errors](minimax.md) derives the adaptive lower bound and the finite and asymptotic noise guarantees.
3. [Circuit construction](circuit.md) reduces preparation and readout to trusted reversible operations.
4. [Replacement errors](replacement.md) treats input-independent replacement at the same query budget.
5. [Sequential memory](memory.md) bounds what a tester can do when its quantum register must fit through every gap between calls. The proof turns the signed average into a sequence of antisymmetry tests.
6. [Related work](related-work.md) records the oracle and theorem comparisons.

Use the [finite checks](../verification/README.md) to replay both orientations, the signed group average, the spectral minimization, and both memory-limited protocols.
