# Channel model and orientation test

A real orthogonal gate has an orientation sign. In even dimension that sign is a property of the gate's unitary channel, despite the global phase becoming unobservable. A coherent superposition of two complementary antisymmetric states makes the sign measurable with half as many queries as the dimension.

## Oracle and promise

Fix a known orthonormal basis of $`V=\mathbb C^d`$. Real matrices and transpose refer to this basis. A query applies the channel $`\mathcal U(\rho)=U\rho U^\dagger`$ to one register. The same channel is used throughout the trial. The tester can apply known quantum operations, prepare ancillas, adapt to earlier outcomes and use phase-capable controls. Its oracle access consists of ordinary forward uses, including simultaneous uses on separate registers. Every invocation is charged and every trial returns a guess $`\widehat s\in\{-1,+1\}`$.

In the ideal promise $`U=O\in O(d)`$, the target is $`s=\det O`$. For coherent error, the promise is

```math
U=L e^{iH} R,\qquad L,R\in O(d),\qquad H\in\mathbb R^{d\times d}.
```

The real symmetric perturbation satisfies the width bound

```math
H^{\mathsf T}=H,\qquad \lambda_{\max}(H)-\lambda_{\min}(H)\le \Delta\lt\frac{\pi}{2}.
```

The experimenter knows the width bound $`\Delta`$. The factors and the spectrum of $`H`$ are unknown and fixed across calls. The sign to infer is $`s=\det(LR)`$. Performance is the infimum of the success probability over the promised channels, with bias $`2P_{\mathrm{success}}-1`$.

The [sequential variant](memory.md) adds a storage constraint. It counts all quantum systems retained between calls toward a joint dimension $`r`$ and allows unlimited classical records. The joint Hodge protocol below assumes unrestricted storage.

## The label survives global phase

Write $`U=O e^{iW}`$ with $`O=LR`$ and $`W=R^{\mathsf T}HR`$. Then $`U^{\mathsf T}U=e^{2iW}`$ and $`s=\det U\,e^{-i\mathrm{tr}W}`$. The eigenvalues of $`W`$ have width less than $`\pi/2`$. After fixing an eigenphase of $`U^{\mathsf T}U`$ as a reference, each other relative eigenphase has a unique lift in $`(-\pi,\pi)`$. Eigenvectors in a repeated eigenphase subspace share the same lift because the allowed width of $`W`$ is less than $`\pi`$. Thus any two permitted lifts of the eigenvalues of $`W`$ differ by one common multiple of $`\pi`$. In even dimension that shift leaves $`e^{-i\mathrm{tr}W}`$ unchanged. Rephasing $`U`$ by $`e^{i\phi}`$ adds $`\phi I`$ to $`W`$ and the two factors in the sign cancel the resulting phase.

The strict width bound is sharp for identifiability over this promise class. The gate $`\mathrm{diag}(i,1,\ldots,1)`$ admits opposite signs by taking its lone phase to be $`+\pi/2`$ or $`-\pi/2`$ and adjusting one real diagonal entry. Both choices have width $`\pi/2`$. In odd dimension, even the ideal channels of $`O`$ and $`-O`$ coincide while their determinant signs are opposite.

## The middle exterior power

Set $`d=2m`$. Let $`e_S`$ denote the normalized antisymmetric tensor on the increasing labels of an $`m`$-subset $`S\subseteq\{0,\ldots,d-1\}`$. On $`\Lambda^m V`$ define the complex-linear Hodge star $`*`$ by

```math
*e_S=\epsilon(S,S^c)e_{S^c},\qquad
\epsilon(S,S^c)=(-1)^{\sum_{j\in S}j-m(m-1)/2}.
```

Here $`\epsilon(S,S^c)`$ is the permutation sign of the concatenated increasing lists $`S,S^c`$. The bilinear form induced by the real coordinate dot product and the oriented unit volume determine this star. Orthogonal $`O`$ preserves the bilinear form and multiplies the unit volume by $`\det O`$, giving $`(\Lambda^m O)*(\Lambda^m O)^\dagger=(\det O)*`$. Since $`*^2=(-1)^{m^2}I`$, the observable $`J=i^{m^2}*`$ is Hermitian and satisfies $`J^2=I`$. Its diagonal vanishes in the subset basis.

Set $`D=\binom{d}{m}`$. Choose one representative from each unordered complementary pair with equal probability. For a chosen pair, prepare $`(e_S+Je_S)/\sqrt 2`$. The resulting mixed state is $`\rho_+=(I+J)/D`$. Applying the oracle once to each of the $`m`$ tensor factors realizes $`\Lambda^m U`$ on that state. Measure $`J`$ and report its sign. In the ideal promise this outcome equals $`s`$ with certainty because the orthogonal gate maps the positive Hodge eigenspace to the eigenspace with eigenvalue $`s`$.

In the occupation encoding the logical observable $`J`$ is the restriction of $`\bigotimes_{j=0}^{d-1}P_j`$, where $`P_j=X`$ for even $`j`$ and $`P_j=Y`$ for odd $`j`$. The product maps a subset bit string to its complement with amplitude $`i^m(-1)^{|S\cap\{j:j\text{ odd}\}|}`$, which equals $`i^{m^2}\epsilon(S,S^c)`$. The [circuit construction](circuit.md) gives the reversible preparation and encoding costs.

## What the same test measures with coherent error

Diagonalize the real symmetric $`H`$ with an orthogonal change of basis and absorb that change into $`L,R`$. Let $`\theta_1,\ldots,\theta_d`$ be the resulting diagonal entries and write $`\theta_S=\sum_{j\in S}\theta_j`$. With $`W_U=\Lambda^m U`$, the expected outcome is

```math
\mathrm{tr}(J W_U\rho_+W_U^\dagger)
=\frac{\mathrm{tr}(J W_U J W_U^\dagger)}{D}
=s\,b(H).
```

The spectral contrast is

```math
b(H)=\frac{1}{D}\sum_{|S|=m}\cos(\theta_S-\theta_{S^c}).
```

The first equality uses $`\mathrm{tr}J=0`$. Orthogonal covariance gives the factor $`s`$. On the diagonal core, the two applications of $`J`$ exchange complementary subset phases, producing $`e^{i(\theta_S-\theta_{S^c})}`$ up to an exchange of summation indices. Complementary pairs make the sum real. The [matching formula](minimax.md#the-least-favorable-spectrum) proves $`b(H)>0`$ under the promise and gives the exact worst case.

A determinant-negative result has a direct synthesis implication for real circuits on the same $`n`$ data rebits. A real orthogonal gate applied to only $`k\lt n`$ of them has determinant $`(\det G)^{2^{n-k}}=+1`$ on the full register. Any product of those gates also has positive determinant. The witness concerns real gates confined to the given data register.

