# Learning milestones

The first fourteen milestones establish the oracle model, antisymmetry, and the language for comparing strategies. The next sixteen follow the construction and converse through the calibrated-error result, circuit realization and memory constraint.

## Background and preliminaries

### M01 — How does the basis define a real gate?

Recognize real vectors and matrices relative to the specified basis of a complex query space. Explain why entrywise conjugation and the choice of real structure matter before orientation can be assigned. [Model](../science/model.md) · [Watrous §1.1][c1].

### M02 — What does the determinant sign measure?

Use the action of a real orthogonal matrix on the ordered basis volume to distinguish the two orientations. Connect a one-coordinate reflection and a transposition to the sign character. Builds on M01. [Model](../science/model.md).

### M03 — When does orientation survive the phase quotient?

Distinguish the unitary representative from its conjugation channel. Compute the sign change under $`O\mapsto -O`$ and explain why orientation is a channel label in even dimension and ambiguous in odd dimension. Builds on M01–M02. [Model](../science/model.md) · [Watrous §2.2][c2].

### M04 — What is an ordinary forward query?

Track how a known preparation, an unknown channel call, and a known measurement fit together. Distinguish parallel calls and adaptive calls with intervening operations, and identify which resources are supplied in the model. Builds on M03. [Model](../science/model.md) · [Watrous §§2.1–2.3][c2].

### M05 — What does antisymmetry require of registers?

Use a tensor swap to see why swapping labels changes a wedge vector's sign and why repeated labels disappear. Connect an ordered set of distinct labels to its normalized superposition over permutations. Builds on M01 and M04. [Circuit](../science/circuit.md) · [Watrous §7.1.1][c7].

### M06 — What information lies in an exterior power?

Explain how a matrix acting on each arm of an antisymmetric state induces an action on subsets. Connect its coefficients to minors and its highest-degree action to the ordinary determinant. Builds on M02 and M05. [Scientific overview](../science/README.md) · [Watrous §7.1.1][c7].

### M07 — How does ordered volume pair complementary subsets?

Find the complement of an $`m`$-subset in $`2m`$ dimensions and determine the sign needed for their concatenation to agree with the ordered volume. See why the middle exterior power admits a pairing within one space. Builds on M05–M06. [Scientific overview](../science/README.md).

### M08 — How does the complement pairing become an observable?

Relate the square of the complex-linear Hodge star to the parity of $`m`$. Explain why its prescribed phase makes it a Hermitian involution and why the resulting eigenspaces can be read as signs. Builds on M07. [Proof](../science/minimax.md) · [Watrous §2.3][c2].

### M09 — How does a measured sign define a success rate?

Translate a mean signed score $`b`$ into success probability $`(1+b)/2`$. Distinguish the worst-case score from the score under a chosen input ensemble, and recognize why the latter can bound the former. Builds on M04 and M08. [Model](../science/model.md) · [Watrous §3.1][c3].

### M10 — What does the Choi operator retain?

Read a unitary channel's Choi operator as a rank-one outer product of its vectorized matrix. Locate one amplitude and one conjugated amplitude per use, and recover the disappearance of the global phase. Builds on M03–M04. [Proof](../science/minimax.md) · [Watrous §2.2][c2].

### M11 — Why do adaptive strategies still give linear tests of channel moments?

Follow a fixed strategy while keeping its query slots open. Explain how inserting each slot's Choi operator and summing histories preserves linearity in the tensor product, even when later operations depend on earlier outcomes. In the four-level inversion example, explain why a fixed basis shared by the calls requires averaging the tensor product as a whole. Builds on M04, M09, and M10. [Proof](../science/minimax.md) · [Four-level example](../science/inversion.md).

### M12 — What does determinant-weighted averaging select?

Compare ordinary averaging with averaging weighted by the determinant. Identify the tensors on which a signed permutation acts by its determinant, and see how this sign requirement restricts tensor coordinates. Builds on M02, M05, and M10. [Proof](../science/minimax.md) · [Watrous §7.1.1][c7].

### M13 — How is a coherent phase error specified?

Read the eigenvalues of a real symmetric generator $`H`$ as phases of $`e^{iH}`$ modulo a shared shift. Distinguish the width of this spectrum from the absolute phase, and connect the known real basis to the transpose in $`U^TU`$. Builds on M01 and M03. [Model](../science/model.md) · [Watrous §1.1][c1].

### M14 — How do the preparation, query, and converse fit together?

Trace one problem from its phase-invariant label through allowed queries to the sign score. Match the protocol side to the wedge observable and the converse side to the signed ensemble of Choi moments. Builds on M03–M13. [Scientific overview](../science/README.md).

## Narrative and innovation

### M15 — Why does an orientation reversal flip the Hodge eigenspace?

Use the induced action on the ordered volume to derive the conjugation rule for the middle-wedge Hodge observable. Explain why a rotation preserves a sign eigenspace and a reflection exchanges the eigenspaces. Builds on M06–M08. [Proof](../science/minimax.md).

### M16 — How does the noiseless test use exactly half the dimension?

Prepare a positive Hodge eigenstate, apply the gate once per query register, and associate the resulting Hodge measurement with the determinant sign. Recover the one-call experiment in dimension two as a special case. Builds on M04, M09, and M15. [Two-dimensional example](WATROUS_BRIDGE.md#one-call-in-two-dimensions) · [Proof](../science/minimax.md).

### M17 — How do diagonal gates expose the query threshold?

Restrict the input to diagonal matrices with entries $`+1`$ or $`-1`$. The orientation is the product of all $`d`$ signs, while a $`t`$-call probability contains at most $`2t`$ sign factors. Explain why averaging against orientation cancels every term when $`2t\lt d`$. Builds on M02, M10–M12, and M16. [Proof](../science/minimax.md).

### M18 — Why does the first surviving tensor describe volume?

At $`2t=d`$, use coordinate sign flips to force each coordinate to appear once. Use permutations of those coordinates to fix the relative signs. Connect the resulting one-dimensional tensor sector to the normalized antisymmetric volume. Builds on M05, M12, and M17. [Proof](../science/minimax.md).

### M19 — Why does the noisy label have a sharp promise boundary?

Compare the phases of $`U^TU`$ to twice the phases of $`H`$. Explain how a short arc fixes the relative half-phase choices and how the remaining common choice leaves the sign fixed for even $`d`$. Examine the two labels of $`\mathrm{diag}(i,1,\ldots,1)`$ at width $`\pi/2`$. Builds on M03 and M13. [Model](../science/model.md) · [Proof](../science/minimax.md).

### M20 — Why does the noisy test mix complementary pairs?

Prepare a uniform ensemble of positive Hodge eigenvectors, one per complementary pair. Describe how the two branches acquire the phases of complementary $`m`$-subsets and how their relative phase gives a cosine after the measurement. Builds on M07–M09, M15, and M19. [Proof](../science/minimax.md).

### M21 — Why must an adaptive tester obey the same fixed-spectrum limit?

Take independent determinant-weighted signed-permutation averages on the two sides of the phase error. At the query threshold both averages project onto the volume tensor. Identify the scalar contraction between them with the protocol's spectral contrast. Builds on M11, M18, and M20. [Proof](../science/minimax.md).

### M22 — How can the spectral contrast be written using matchings?

Form a uniform pairing of the $`d`$ coordinates and choose one from each pair. Explain why this yields a uniform $`m`$-subset and why the conditional contrast is the product of the cosines of the paired differences. Builds on M20–M21. [Proof](../science/minimax.md).

### M23 — Why is a two-point spectrum least favorable?

Fix an interval of promised width. Use positivity of the cosine factors and their concavity in one coordinate at a time to move phases to the endpoints while preserving or decreasing the contrast. Builds on M19 and M22. [Proof](../science/minimax.md).

### M24 — How is an endpoint spectrum reduced to a coefficient?

Count the ways a fixed pairing sees lower-phase, mixed, or upper-phase pairs. Explain why assigning $`k`$ upper phases leads to the coefficient of $`z^k`$ in $`(1+2\cos(\Delta)z+z^2)^m`$, divided by $`\binom{2m}{k}`$. Builds on M22–M23. [Proof](../science/minimax.md).

### M25 — Which endpoint counts have to be compared?

Use the coefficient recurrence to follow its even and odd subsequences separately toward a balanced partition. Explain why the candidates are $`k=m`$ and $`k=m-1`$, and give an example where the more balanced count gives the higher contrast. Builds on M24. [Proof](../science/minimax.md).

### M26 — Where does the inverse-square-root tolerance come from?

At either minimizing count, track the fraction of matching edges that cross the phase split. Combine its limit of $`1/4`$ with the small-angle logarithm of the cosine at $`\Delta=\lambda/\sqrt d`$. Recover both the limiting bias and the success probability. Builds on M09, M22, and M25. [Proof](../science/minimax.md).

### M27 — What changes when an input is replaced?

Explain how randomizing the input eigenspace sign and multiplying it into the output score isolates a signed Hodge operator. Show why discarding any one query input annihilates its signed contribution, and why independent replacement leaves the all-good probability as a factor. Builds on M08, M20, and M21. [Replacement analysis](../science/replacement.md).

### M28 — What does the Hodge readout cost in gates and memory?

Follow the preparation from a complementary superposition to an antisymmetric tensor probe. After the calls, follow the conversion to an occupation-bit representation and connect its local Pauli measurements to the product sign. Account separately for query calls, trusted gates, and workspace. Use the signed moment to bound the score by a sequence of antisymmetric projection probabilities. Show how Schmidt rank limits each factor and why the resulting product and block forwarding agree in the leading logarithm for $`r=o(m)`$. Builds on M05, M07–M08, M16 and M21. [Circuit](../science/circuit.md) · [Two-call example](WATROUS_BRIDGE.md#two-calls-with-limited-memory) · [Sequential bounds](../science/memory.md).

### M29 — What is possible with a positive phase-error width?

Distinguish positive minimax bias from exact or unambiguous discrimination. Relate finite-query outcome probabilities to analytic functions on the unitary group and explain the consequence of requiring a zero error probability on an open set of opposite labels. Builds on M11, M19, and M26. [Proof](../science/minimax.md).

### M30 — What does the orientation test certify?

Connect the even-dimensional phase quotient, the $`d/2`$ threshold, and the coherent-error calibration law into one operational claim. Explain how the guarantee depends on the real basis, the phase width and the workspace that survives between calls. At twelve levels compare the joint measurement, the classical-record ceiling and the ten-level forwarding strategy. Compare the determinant label with the inversion labels of two gates with determinant $`+1`$. Use the invariant amplitudes to derive the $`7/12`$ witness success and the spectra to explain the complex-basis limit. Builds on M14–M29. [Scientific overview](../science/README.md) · [Inversion witness](../science/inversion.md).

[c1]: https://cs.uwaterloo.ca/~watrous/TQI/TQI.1.pdf
[c2]: https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf
[c3]: https://cs.uwaterloo.ca/~watrous/TQI/TQI.3.pdf
[c7]: https://cs.uwaterloo.ca/~watrous/TQI/TQI.7.pdf
