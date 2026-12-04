# Input-independent replacement

Consider the forward channel that, independently at each call, acts as $`\operatorname{Ad}_U`$ with probability $`1-p`$ and discards its input and prepares a fixed state $`\sigma`$ with probability $`p`$. The replacement state and probability are independent of the unknown gate. The replacement flag need not be observed.

At the minimum budget $`m=d/2`$, the exact minimax contrast is the optimal coherent-error contrast from the [spectral promise](minimax.md) multiplied by $`(1-p)^m`$.

## Attainment

Choose the preparation sector $`r\in\{+1,-1\}`$ uniformly and prepare the normalized mixed state

```math
\rho_r=\frac{I+rJ}{\binom{d}{m}}
```

on the middle exterior power. Apply the forward channels to the $`m`$ registers and multiply the signed readout by $`r`$. Outside the wedge subspace the measurement can be completed arbitrarily, as long as the same measurement is used for both values of $`r`$.

In the signed average the preparation equals $`J/\binom{d}{m}`$. Each term of $`J`$ in the wedge basis has the form $`c_S |S^c\rangle\langle S|`$. On any one input arm the bra and ket labels belong to disjoint sets, so tracing out that arm annihilates the term. Every replacement branch thus contributes zero signed contrast. The all-good branch contributes the ideal spectral contrast and occurs with probability $`(1-p)^m`$.

## Adaptive converse

Give a hypothetical tester the full list of replacement positions. Each branch containing a replacement uses fewer than $`m`$ unknown gates. The determinant-weighted group moment is zero at that order, so this branch carries zero average orientation contrast under the same least-favorable prior as in the coherent-error converse. The remaining branch has contrast at most the optimal $`m`$-call value. Averaging proves the upper bound even with the extra flags, and the unflagged circuit attains it.
