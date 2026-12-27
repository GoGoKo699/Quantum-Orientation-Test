# How much memory must survive between calls?

A real gate in dimension $`d=2m`$ reveals its orientation exactly with $`m`$ calls and a joint [Hodge measurement](model.md). Suppose the calls must come one at a time and only $`r`$ coherent levels survive from each call to the next. What is left of the signal?

Let $`\beta_m(r)`$ be the supremum of the worst-case bias $`2P_{\mathrm{success}}-1`$ on ideal real gates at this budget. For sublinear retained dimension,

```math
-\ln\beta_m(r)=m\ln(m/r)+O(m),\qquad r=o(m).
```

The leading term is sharp because $`\ln(m/r)\to\infty`$. With only classical records the bias decays on a factorial scale. Forwarding a compressed output through $`r=d-2`$ levels gives bias at least $`2/[d(d-1)]`$ for $`d\ge4`$. This last guarantee is polynomially small. The exact transition to constant bias remains open.

## What crosses the cut

Each round starts with the retained register and an unlimited classical record. It allows fresh local ancillas, one ordinary call to the same unknown channel, and an arbitrary instrument before the next cut. All systems available again in a later round, including unmeasured references, count jointly toward $`r`$ in every classical branch. There is no separate entangled resource across rounds. The experiment uses every trial. An early decision can be padded with calls on disposable inputs. The memory charge omits transient workspace, classical computation and the cost of implementing known controls.

## Turning an average into a guarantee

The signed score is the expected guess multiplied by the true orientation. Choose two independent uniform signed permutations $`L,R`$ once, use $`LUR`$ in every slot and multiply the guess by $`\det L\det R`$. The wrappers are known gates and their labels are classical. For any ideal $`U\in O(d)`$, the resulting signed score is exactly the original tester's average signed score on a uniform signed permutation.

To see this, use the [signed volume proof](minimax.md#adaptive-converse-from-signed-volume). In the regrouped moment, averaging on either side projects onto the normalized volume tensor. The middle factor $`U^{\otimes d}`$ acts there by $`\det U`$, which cancels the true sign in the score. Conversely the worst-case bias of any strategy is bounded by that same ensemble average. We can therefore optimize under this finite prior.

For a fixed coherent error spectrum in the [phase-width promise](model.md), the middle scalar becomes $`s\,b(H)`$. Thus the optimal bias with unknown orthogonal factors is exactly $`b(H)\beta_m(r)`$. With only a width bound, take the [minimum spectral contrast](minimax.md#the-least-favorable-spectrum) as multiplier. The same wrapper works without knowing the spectrum.

## Why feedback cannot avoid the memory bound

Let $`\Pi_t`$ project onto the antisymmetric subspace of $`t`$ registers. Extend the Hermitian Hodge observable $`J`$ by zero outside that subspace at $`t=m`$, and write $`D=\binom{d}{m}`$. In output-then-input Choi order the ideal signed moment is

```math
A=\frac{J\otimes J^{\mathsf T}}{D},
\qquad
-\frac{\Pi_m\otimes\Pi_m}{D}\preceq A
\preceq\frac{\Pi_m\otimes\Pi_m}{D}.
```

Indeed the entry on output strings $`x,x'`$ and input strings $`y,y'`$ is the product of the permutation signs of $`(x,x')`$ and $`(y,y')`$ divided by $`d!`$, zero for repeated labels. This follows from the two volume tensors. In the Hodge form the phases cancel, and the two wedge normalizations give $`D(m!)^2=d!`$. The inequalities follow from $`J^2=\Pi_m`$.

For clarity, run the tester against a source that collects each emitted input and supplies the next subsystem of a state $`\sigma`$ on all outputs. No collected input is returned. Let $`\mathcal E_\pm`$ map $`\sigma`$ to the resulting unnormalized collected inputs for each final guess. These maps are completely positive and their sum preserves trace. With unnormalized Choi matrices in collected-input then supplied-output order, set $`T_\pm`$ to their full transposes with the factors swapped. They are positive. The Choi trace rule gives

```math
\mathrm{Tr}[T_\pm(\sigma\otimes M^{\mathsf T})]
=\mathrm{Tr}[M\mathcal E_\pm(\sigma)].
```

This also gives the tester contraction on the actual calls. For a product of measure-and-prepare maps, each effect on a collected wire can be evaluated at the end, since the tester never sees that wire again. The tensor product of those effects is $`M`$ and the prepared states form $`\sigma`$. Such products span the Choi space, so linearity extends it to the gate calls.

It follows that the absolute signed score $`|\mathrm{Tr}[(T_+-T_-)A]|`$ is at most the probability that the collected inputs pass $`\Pi_m`$ when the source supplies $`\sigma=\Pi_m/D`$. Here $`\Pi_m`$ is real. This auxiliary experiment is only for the bound.

We can check $`\Pi_t`$ on the first $`t`$ emitted inputs as each arrives, with no feedback to the tester. The projectors are nested and act on registers the tester has released. The joint probability of passing every check equals the final projection probability.

Condition on earlier checks passing and the classical prefix. At the cut before round $`t`$, trace out the undelivered outputs when computing the next input's marginal. Even though the outputs were entangled, the earlier inputs now share with the tester only a register of dimension at most $`r`$. Preparing the next input locally therefore gives a mixture of pure states of Schmidt rank at most $`r`$ across earlier inputs versus new input. This follows by decomposing the state before preparation and applying each local Kraus operator. Conditioning on future outcomes would invalidate this step.

For unit $`u\in\Lambda^{t-1}V`$ and $`v\in V`$, the length of $`\Pi_t(u\otimes v)`$ is at most $`1/\sqrt t`$. Choose a basis containing $`v`$. Terms of the wedge expansion containing $`v`$ vanish and the others map to orthogonal normalized wedges times $`\pm1/\sqrt t`$. For a unit vector with at most $`r`$ Schmidt terms, their coefficients sum to at most $`\sqrt r`$. Squaring the triangle bound, then averaging over the mixture, bounds each conditional probability by $`\min(1,r/t)`$. Multiplication yields

```math
\boxed{\displaystyle \beta_m(r)\le\prod_{t=1}^m\min(1,r/t).}
```

## Keeping only classical records

Pair the coordinate axes into $`m`$ planes. In each plane use the circular basis $`(e_a\pm i e_b)/\sqrt2`$ in a fixed coordinate order. Send the positive circular vector of each plane once. Measure every output separately in the union of all circular bases. Multiply the measured signs if all output planes are distinct, guessing fairly otherwise.

On a signed permutation, a plane split across two output planes gives a fair sign even conditioned on its measured plane. Otherwise each plane contributes the determinant of its signed two-coordinate map. Exchanging whole planes has positive determinant, so the product is correct whenever all pairs remain intact. Exactly $`2^m m!`$ of the $`d!`$ permutations preserve the pairing. After the wrapper,

```math
\frac{2^m m!}{(2m)!}\le\beta_m(1)\le\frac1{m!}.
```

At $`d=2`$ this is the exact one-call test.

## Forwarding a compressed output

Take $`d\ge4`$ and $`r\ge2`$. Reserve the first coordinate plane for preparation and readout. Partition the remaining $`N=d-2`$ coordinates uniformly into blocks of sizes $`b_j`$, filling blocks of size $`\min(r,N)`$ with at most one smaller remainder. Draw an independent partition at each of the $`m-1`$ transfers.

1. Start in the positive circular state of the reserved plane.
2. After each nonfinal call measure the block label, treating the reserved plane as a separate outcome. On that outcome guess fairly. Otherwise compress the selected block isometrically into the retained register and restore its coordinate labels before the next call.
3. Read the final circular sign in the reserved plane, guessing fairly outside it.

The block and partition labels are classical. Relabeling the basis by block and position, padding the last block if needed and measuring the block implements each compression. Reading the coordinate within the block would destroy the desired interference.

Follow the two initial labels under a uniform signed permutation. If their images separate into different blocks, subsequent permutations act on a diagonal mixture and the final sign has mean zero. A nonzero score requires both labels to return to the reserved plane at step $`m`$, with neither returning earlier. Their $`2(m-1)`$ intermediate labels must all be distinct, since a repetition could be followed backwards to an earlier return.

There are $`N!`$ assignments of the remaining labels to these ordered paths, and two final pairings. Returning in order gives two cycles of length $`m`$, of joint sign positive. Returning exchanged gives one cycle of length $`2m`$, of negative sign, and reverses the circular readout. The relative phase of the paths contains every coordinate sign once. Thus every surviving contribution is correct.

Two distinct intermediate labels share a block with probability $`h`$ at each independent transfer. Consequently

```math
h=\frac{\sum_j b_j(b_j-1)}{N(N-1)},
\qquad
\beta_m(r)\ge\frac{2h^{m-1}}{d(d-1)}.
```

For $`r\ge N`$ there is only one forwarding block, so $`h=1`$. At $`d=8`$, keeping all six intermediate coordinates gives bias $`1/28`$. Keeping only a classical record gives at most $`1/24`$ at this size. The bounds overlap here. At $`d=12`$, forwarding ten levels gives $`1/66`$, above the classical ceiling $`1/720`$.

## Matching the leading logarithm

For $`2\le r\le N`$, at least half the coordinates lie in full blocks, so $`h\ge(r-1)/[2(N-1)]`$. Together with the classical construction this bounds $`-\ln\beta_m(r)`$ above by $`m\ln(m/r)+O(m)`$ for $`1\le r\le m`$. The converse product is $`r!r^{m-r}/m!`$ on this interval. Stirling's formula gives the opposite bound with the same order of additive error. For $`r=o(m)`$ the relative error in the logarithm tends to zero. These estimates leave an exponential factor possible in the bias itself.

[Verification](../verification/README.md) · [Resource model](model.md) · [Related work](related-work.md)
