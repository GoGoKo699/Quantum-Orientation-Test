# From quantum channels to orientation

The educational anchor is John Watrous, *The Theory of Quantum Information*, Cambridge University Press, April 2018. The linked chapters are the author's standard-layout manuscript. [Author's edition and chapter list][watrous].

## Reading the anchor

| Read | Use here |
| --- | --- |
| §1.1 on complex vector spaces, operators, and tensor products | Interpret a calibrated real basis inside the complex query space and follow the tensor factors in the converse. [Chapter 1][watrous1] |
| §§2.1–2.3 on registers, channels, and measurements | Identify the probe density operator, unitary conjugation channel, unnormalized Choi operator, and two-outcome measurement. [Chapter 2][watrous2] |
| §3.1 on state discrimination and §3.3 on the completely bounded trace norm | Read the signed difference of two ensembles as information available to a measurement. The one-use channel setting gives context for the project's argument about many adaptive uses. [Chapter 3][watrous3] |
| §7.1.1 on symmetric and antisymmetric subspaces | Embed an ordered exterior basis into tensor registers and recognize the one-dimensional antisymmetric volume subspace. [Chapter 7][watrous7] |

## One call in two dimensions

Let the calibrated real basis be $`\lvert 0\rangle,\lvert 1\rangle`$. Prepare $`\lvert +i\rangle=(\lvert 0\rangle+i\lvert 1\rangle)/\sqrt2`$, apply the unknown channel, and measure the Pauli $`Y`$. In this dimension $`Y`$ is the Hermitian Hodge observable. A real orthogonal matrix $`O`$ satisfies

```math
O Y O^T=(\det O)Y.
```

The input has outcome $`+1`$ with certainty. The channel therefore sends it to the eigenspace whose outcome equals $`\det O`$. For the reflection $`O=\mathrm{diag}(1,-1)`$ the output is $`\lvert -i\rangle`$, which gives outcome $`-1`$. A real rotation returns the $`+1`$ outcome.

A diagonal coherent phase error gives a gradual change in the same experiment. For $`U=\mathrm{diag}(e^{i\theta_0},e^{i\theta_1})`$, the output has mean $`Y`$ value $`\cos(\theta_1-\theta_0)`$. The phase difference enters because the measurement compares the two amplitudes in the probe. [Model and promise](../science/model.md).

## Notation and proof steps

| Textbook object | Project use |
| --- | --- |
| Register $`\mathcal X`$ and its standard basis | Each query arm has space $`\mathcal X=\mathbb C^d`$. The specified basis also fixes the real matrices and the orientation used to define the Hodge star. |
| Unitary channel $`X\mapsto UXU^*`$ | The channel is invariant under a global phase on $`U`$. The orientation label must therefore be a property of its phase-equivalence class. |
| Choi operator $`J(\Phi)`$ | $`J(\Phi_U)=\mathrm{vec}(U)\mathrm{vec}(U)^*`$. Each call contributes one entry of $`U`$ and one conjugate entry to the probabilities of a compiled tester. The Hodge observable is a separate operator on the middle exterior power. |
| Antisymmetric subspace of tensor registers | $`\Lambda^m\mathbb C^{2m}`$ indexes $`m`$-subsets. The Hodge star pairs each subset with its complement and the normalized volume tensor spans $`\Lambda^{2m}\mathbb C^{2m}`$. |
| POVM effects and the trace rule | The Hodge eigenspaces are the two outcomes. Multiplying each outcome by the true sign gives a mean score equal to twice the success probability minus one. |

The project links these objects with two constructions. For the protocol, the Hodge star converts the orientation sign into a measurable exchange of eigenspaces. For the converse, averaging Choi moments with determinant weights selects the volume tensor at exactly the degree where it first occurs. Under a coherent phase error, that projection acquires a spectral coefficient. The same coefficient is the protocol's measured contrast. [Protocol and exact minimax proof](../science/minimax.md).

## Inversion under an unknown real basis

Use §§2.2–2.3 and §3.1 to track the Choi operator and the final state discrimination measurement. In the four-level problem, Haar averaging keeps the one-call weights on scalar, symmetric traceless, and antisymmetric matrices. Those weights agree for the two labels. Two forward calls on the same gate can preserve a relative phase between invariant amplitudes, which the witness measures through a pair of off-diagonal entries. For fixed-order adaptivity, the intermediate operation acts on the first output and retained memory before the second input is chosen. [Chapter 2][watrous2] · [Chapter 3][watrous3] · [Four-level problem and witness](../science/inversion.md).

[watrous]: https://cs.uwaterloo.ca/~watrous/TQI/
[watrous1]: https://cs.uwaterloo.ca/~watrous/TQI/TQI.1.pdf
[watrous2]: https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf
[watrous3]: https://cs.uwaterloo.ca/~watrous/TQI/TQI.3.pdf
[watrous7]: https://cs.uwaterloo.ca/~watrous/TQI/TQI.7.pdf
