# Gate inversion in an unknown real basis

Consider the four-level unitary

```math
U=\operatorname{diag}\!\left(\frac{1+i}{2}\begin{pmatrix}1&1\\-1&1\end{pmatrix},-i,1\right).
```

Every call applies the same channel, induced by $`V=Q U Q^T`$ or $`V=Q U^{-1} Q^T`$ for one fixed, unknown $`Q\in O(4)`$. The two displayed gate representatives have determinant $`+1`$. The label here selects the inversion class, while the [orientation test](model.md) labels the sign of a real orthogonal representative. Both tasks use ordinary forward channel calls.

| Basis promise | One call | Two parallel calls | Two fixed-order adaptive calls |
| --- | ---: | ---: | ---: |
| Known real basis | $`1`$ | $`1`$ | $`1`$ |
| Unknown real orthogonal basis | $`1/2`$ | $`0.765319232262183\ldots`$ | $`0.854756228500919\ldots`$ |
| Arbitrary unknown complex unitary basis | $`1/2`$ | $`1/2`$ | $`1/2`$ |

The table gives optimal worst-case success. In the known basis, the probe $`(e_3+e_4)/\sqrt{2}`$ gives orthogonal outputs. In an arbitrary complex basis, the shared spectrum $`\{1,1,i,-i\}`$ makes the two unitary conjugacy classes equal, so chance is optimal at every query budget. The exact two-call optima and adaptive advantage for the real promise are derived in [Quantum-Spectral-Handedness](https://github.com/GoGoKo699/Quantum-Spectral-Handedness/blob/main/science/orthogonal-basis.md).

## One call erases the label

In an unnormalized Choi vector $`\operatorname{vec}(V)`$, real conjugation acts as $`Q\otimes Q`$. This representation splits into the scalar identity, symmetric traceless matrices, and antisymmetric matrices. These three inequivalent irreducible sectors have dimensions $`1,9,6`$. For both $`U`$ and $`U^{-1}`$, the squared norms in those sectors are $`1,2,1`$. Haar averaging therefore gives the same one-call Choi operator, $`P_0+(2/9)P_{\rm st}+(1/6)P_{\rm a}`$. The Haar prior gives the upper bound, and a fair guess attains it.

## Two calls reveal a relative phase

Use a reference of the same dimension as the two input registers. Let $`\phi=\operatorname{vec}(I_4)/2`$, let $`P_0=|\phi\rangle\langle\phi|`$, and let $`P_{\rm a}`$ be the two-register antisymmetric projector. Prepare the canonical purification of $`\rho=P_0/2+P_{\rm a}/12`$. Apply the two calls in parallel. On the outputs and reference, define

```math
A=\phi_{\rm out}\otimes\phi_{\rm ref},\qquad B=\operatorname{vec}(P_{\rm a})/\sqrt 6.
```

Both vectors are invariant under the simultaneous real orthogonal change of basis. Measure $`M=i|A\rangle\langle B|-i|B\rangle\langle A|`$. Guess $`U`$ on outcome $`+1`$, guess $`U^{-1}`$ on $`-1`$, and guess uniformly on outcome zero.

Before the purification weights, the overlap with $`A`$ is $`\operatorname{Tr}(VV^T)/4=\pm i/2`$, positive imaginary for $`U`$. The overlap with $`B`$ is $`((\operatorname{Tr}V)^2-\operatorname{Tr}(V^2))/(2\sqrt 6)=2/\sqrt 6`$. The purification weights multiply these amplitudes by $`1/\sqrt 2`$ and $`1/\sqrt{12}`$, respectively. The expectation of $`M`$ is therefore $`\pm 1/6`$ for every $`Q`$, and the test succeeds with probability $`7/12`$ under either label. The [finite witness check](../verification/check_inversion.py) reproduces the sector weights and the measured score using integer and rational arithmetic.
