# Exact query and coherent-error bounds

Write $`P_t(\Delta)`$ for the best worst-case success probability with at most $`t`$ forward calls under the [orientation promise](model.md). In dimension $`d=2m`$, the exact answers through the first informative query budget are

```math
P_t(\Delta)=\tfrac12\quad(0\le t\lt m),
\qquad
P_m(\Delta)=\tfrac12\bigl(1+\min\{a_m(\Delta),a_{m-1}(\Delta)\}\bigr).
```

The two candidate contrasts use coefficients of a polynomial.

```math
a_k(\Delta)=\frac{[z^k](1+2\cos(\Delta)z+z^2)^m}{\binom{2m}{k}}.
```

The lower budget yields zero worst-case bias even for adaptive testers. At $`t=m`$ the parallel Hodge test attains the adaptive optimum. In particular $`P_m(0)=1`$, giving the exact noiseless query complexity. With $`m`$ fixed and arbitrary fixed phase spectrum $`H`$ of width less than $`\pi/2`$, the optimal worst-case bias over its unknown left and right orthogonal factors is $`b(H)`$.

## Adaptive converse from signed volume

Let $`\mathcal B_d`$ be the finite group of real signed permutation matrices. Draw $`L,R`$ independently and uniformly from $`\mathcal B_d`$ and put $`U=L D_\theta R`$, where $`D_\theta=\mathrm{diag}(e^{i\theta_1},\ldots,e^{i\theta_d})`$. Both signs $`s=\det L\det R`$ have equal prior probability. This ensemble lies within the promise, so its optimal average success bounds the worst-case optimum from above.

For a fixed tester, the expected guess is a linear functional $`F`$ of the tensor product $`C(U)^{\otimes t}`$ of one-use Choi operators. This holds with adaptive operations because successive compositions are multilinear in the individual operator slots. Conditioning and summing over intermediate outcomes still gives a linear contraction of the tensor product. A tester that stops early can pad its remaining slots with calls on discarded registers. Therefore its average bias under the signed ensemble is $`F(A_t(\theta))`$, with

```math
A_t(\theta)=
\mathbb E_{L,R}\!\left[(\det L)(\det R)\,C(LD_\theta R)^{\otimes t}\right].
```

For the unnormalized Choi operator, its entries are products of two gate entries, one conjugated. Regroup the row output indices together with their conjugates and regroup the input indices likewise. This fixed reindexing sends $`C(U)^{\otimes t}`$ to $`U^{\otimes t}\otimes\overline U^{\otimes t}`$. Since signed permutations are real, the reindexed signed moment is

```math
P_{2t}(D_\theta^{\otimes t}\otimes\overline D_\theta^{\otimes t})P_{2t},
\qquad
P_{2t}=\mathbb E_{Q\in\mathcal B_d}[(\det Q)Q^{\otimes 2t}].
```

The group average is the orthogonal projector onto tensors that transform by the determinant character. Flipping one coordinate sign requires an odd number of occurrences of that coordinate in every nonzero tensor entry. Thus $`P_{2t}=0`$ when $`2t\lt d`$. At $`2t=d`$ each coordinate occurs once. Permuting the coordinates forces alternation of the entries, giving the one-dimensional range spanned by normalized unit volume $`\varepsilon`$.

At $`t=m`$ the coefficient of the volume projector is

```math
\left\langle\varepsilon,\left(D_\theta^{\otimes m}\otimes
\overline D_\theta^{\otimes m}\right)\varepsilon\right\rangle
=\frac{1}{\binom{d}{m}}\sum_{|S|=m}e^{i(\theta_S-\theta_{S^c})}=b(H).
```

Every subset appears $`(m!)^2`$ times in the expansion over permutations of the $`d`$ positions. Hence $`A_m(\theta)=b(H)A_m(0)`$ even before fixing a tester. Every tester has $`|F(A_m(0))|\le1`$ because the latter quantity is its bias on the ideal signed ensemble. The [Hodge test](model.md#what-the-same-test-measures-with-coherent-error) attains bias $`b(H)`$ for every pair of orthogonal factors. Using a least-favorable spectrum in this signed prior and testing with the same Hodge protocol gives the stated minimax bound.

The [sequential memory converse](memory.md#why-feedback-cannot-avoid-the-memory-bound) bounds the ideal factor $`|F(A_m(0))|`$ more tightly when coherent storage is limited between calls. The same spectral coefficient applies.

## The least-favorable spectrum

Pair the $`d`$ coordinates by a uniform random perfect matching $`M`$. Independently choose one endpoint from every pair. The selected set is a uniform $`m`$-subset by permutation invariance. The conditional characteristic function factors over the matching, giving

```math
b(H)=\mathbb E_M\!\left[\prod_{\{i,j\}\in M}\cos(\theta_i-\theta_j)\right].
```

Shift the phases into $`[0,\Delta]`$, which preserves all differences. All cosine factors are positive. With the other coordinates fixed, the product in each matching is concave in the remaining coordinate, since it appears in exactly one factor. The average is separately concave, so replacing coordinates one at a time by endpoints can only decrease the minimum. Consequently some worst-case spectrum has $`k`$ phases equal to $`\Delta`$ and the remaining phases equal to zero.

For such a spectrum the matching product is $`c^K`$, with $`c=\cos\Delta`$ and $`K`$ the number of pairs meeting both phase classes. By symmetry, we can fix the perfect matching and uniformly label $`k`$ coordinates as the high phase. Assigning zero, one, or two high labels within a pair contributes $`1`$, $`2cz`$, or $`z^2`$, respectively. The average is $`a_k(\Delta)`$.

Symmetry gives $`a_k=a_{2m-k}`$. Differentiating $`(1+2cz+z^2)^m`$ and comparing coefficients gives

```math
(2m-k)a_{k+1}=2c(m-k)a_k+k a_{k-1},\qquad 1\le k\le m .
```

For these $`k`$, the right-hand side divided by $`2m-k`$ is a convex combination of $`c a_k`$ and $`a_{k-1}`$. The base pair $`a_0=1,a_1=c`$ satisfies $`c a_{k-1}\le a_k`$ and $`c a_k\le a_{k-1}`$ at $`k=1`$. The convex combination preserves both inequalities at $`k+1`$. It also gives $`a_{k+1}\le a_{k-1}`$. Thus the minimum of each parity class occurs at one of the two counts nearest the midpoint, and the global minimum is $`\min(a_m,a_{m-1})`$.

For example, at $`d=4`$ the two candidates are $`a_1=c`$ and $`a_2=(1+2c^2)/3`$. Their order reverses at $`\Delta=\pi/3`$, so a balanced phase split need not be least favorable.

## Coherent-error scaling

Fix $`\lambda\ge0`$ and take $`\Delta=\lambda/\sqrt d`$ as $`d=2m`$ grows. For either $`k=m`$ or $`k=m-1`$, the crossing count has expectation $`k(d-k)/(d-1)`$ and variance $`O(d)`$. To see the variance order, write $`K`$ as a sum of indicators over high-phase coordinates. For two distinct high-phase coordinates the probability that both pair with low-phase coordinates is $`(d-k)(d-k-1)/[(d-1)(d-3)]`$. The covariance is therefore $`O(1/d)`$ and the sum of individual variances is $`O(d)`$. It follows that $`K/d\to1/4`$ in probability. Using $`\log(\cos(\lambda/\sqrt d))=-\lambda^2/(2d)+O(d^{-2})`$ and boundedness of the matching product gives

```math
P_m(\lambda/\sqrt d)\ \longrightarrow\
\frac{1+e^{-\lambda^2/8}}{2}.
```

The limit concerns the smallest informative query budget as the promised coherent error shrinks with dimension. At fixed positive $`\Delta`$, no finite number of queries permits certainty on the entire promise. Both signs contain open subsets of the complex unitary group. Indeed, for $`U`$ close to a real orthogonal gate, the symmetric unitary $`U^{\mathsf T}U`$ has all phases close to zero. Its real and imaginary parts are commuting real symmetric matrices, so it is orthogonally diagonalizable with diagonal entries $`e^{2i\theta_j}`$ for arbitrarily small $`\theta_j`$. The resulting real-symmetric lift $`W`$ gives $`U e^{-iW}`$ real orthogonal with locally constant determinant. For any finite tester, the probability of returning one sign is real analytic in the matrix entries of $`U`$ and their conjugates. Vanishing on the open set of opposite sign forces it to vanish on the connected unitary group. The same argument rules out a conclusive outcome in an unambiguous version of the task.

## Independent input replacement

[Input-independent replacement](replacement.md) gives the affected protocol and exact minimax contrast when some query outputs are replaced by a fixed state.
