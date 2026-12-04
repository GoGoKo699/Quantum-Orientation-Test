# Compiling the orientation test

The circuit uses $`m=d/2`$ registers of $`q=\lceil\log_2 d\rceil`$ qubits and queries the unknown gate once on each register. The basis labels $`0,\ldots,d-1`$ define the real structure. Each oracle preserves these labels' span, including when $`d`$ is smaller than $`2^q`$. The other gates act on known basis states and use no controlled version, inverse or matrix description of the oracle.

On the antisymmetric register subspace, write $`|S\rangle_{\wedge}`$ for the normalized alternating sum of ordered tuples of the $`m`$ elements of $`S`$, with the increasing tuple positive. The preparation makes one of the two normalized eigenvectors of the phase-adjusted Hodge observable in the span of $`|S\rangle_{\wedge}`$ and $`|S^c\rangle_{\wedge}`$. The readout converts the output back to an occupation string and measures a Pauli product. Both operations use the same reversible encoding.

## Reversible encoding

First sort the $`m`$ label registers in increasing order. An insertion sort starts stage $`j`$ with the first $`j`$ labels sorted, using zero-based positions. The stage compares positions $`j-1,j`$, then $`j-2,j-1`$, and so on up to $`0,1`$. Each pair swaps if its left label is larger. All swaps in a stage precede all skipped swaps because the inserted label first crosses the larger suffix, after which the remaining prefix is already sorted.

Give stage $`j`$ a $`q`$-bit displacement counter initialized to zero. At each step $`t=1,\ldots,j`$, compute the comparison into one flag, swap on the flag, and increment the counter on the same flag. After the increment the flag equals the predicate that the counter is $`t`$. Exclusive-or this predicate into the flag to clean it. Each comparison, swap, controlled increment and predicate computation uses $`O(q)`$ elementary gates and $`O(q)`$ reusable scratch qubits with ordinary reversible carry operations. For example, a controlled increment can compute carries into scratch from low to high, toggle the target bits from high to low, and erase each carry while its lower input bits still hold their old values. This circuit is unitary on all inputs, and the flag cleanup is exact on the promised label subspace.

For a sorted tuple with distinct labels, compute the $`d`$-bit occupation string by toggling the bit of each label. This costs $`O(mdq)`$ gates using equality comparisons against hard-coded labels. To erase the sorted tuple, scan the occupation string and maintain a reversible count of occupied labels already visited. Whenever a mode is occupied, exclusive-or its index into the tuple register selected by the count. The count identifies that mode's position in the sorted list. Scan backward to clean the count. A direct scan of all $`m`$ destination positions for each mode costs $`O(mdq)`$ gates. These operations also define a circuit outside the distinct-label subspace, where the sorted tuple need not be erased.

Every permutation of the elements of $`S`$ gives a distinct displacement vector $`c=(c_1,\ldots,c_{m-1})`$ with $`0\le c_j\le j`$. To see this, start with the sorted list and undo the stages in reverse order, reversing the first $`c_j`$ scheduled swaps of stage $`j`$. This reconstructs its input permutation uniquely. At each reverse step, the prefix for the preceding stage is sorted. The sign of the permutation is $`(-1)^{\sum_j c_j}`$, so the complete encoder acts on wedge basis states as

```math
 |S\rangle_{\wedge}|0\rangle_{\rm bits}|0\rangle_{\rm history}
   \longmapsto
 |0\rangle_{\rm labels}|S\rangle_{\rm bits}
   \bigotimes_{j=1}^{m-1}
   \frac{1}{\sqrt{j+1}}\sum_{a=0}^j (-1)^a |a\rangle_{c_j}.
```

The history state factors from the occupancy register for every superposition of wedge states. This property lets the protocol measure the occupancy register alone.

## Preparation and readout

For mode labels numbered from zero, the phase-adjusted Hodge observable on occupation strings with $`m`$ ones is

```math
 J_{\mathrm{occ}}
   = \bigotimes_{j\,\mathrm{even}}X_j
     \bigotimes_{j\,\mathrm{odd}}Y_j,
 \qquad
 J_{\mathrm{occ}}|S\rangle
   = \gamma_S |S^c\rangle,
 \qquad
 \gamma_S=i^m(-1)^{|S\cap\{j:j\text{ odd}\}|}.
```

The Hodge-star sign on increasing labels is $`(-1)^{\sum_{j\in S}j-m(m-1)/2}`$. Multiplying the star by $`i^{m^2}`$ gives the displayed Pauli action. The formula applies to odd $`m`$ as well, by using the relative phases $`\pm i`$ where required.

To prepare the eigenvalue-$`\nu`$ input, with $`\nu\in\{+1,-1\}`$, first prepare the signed counter states independently. A binary tree of known single-qubit rotations prepares the equal superposition of the digits from zero to $`j`$. At each prefix, the two amplitudes have squared magnitudes proportional to the counts of allowed digits in its two children. There are $`O(j+1)`$ nontrivial prefixes and each prefix control costs $`O(q)`$ reversible gates and a controlled rotation with reusable scratch. A Pauli $`Z`$ on the least significant bit supplies $`(-1)^a`$. The preparation is deterministic in the known-rotation gate model.

Use a Hadamard and controlled-NOT fanout to create the superposition of the all-zero and all-one occupation strings. Apply the phase $`\nu\gamma_S`$ to the all-one branch and flip the modes in $`S`$. This prepares $`(|S\rangle+\nu\gamma_S|S^c\rangle)/\sqrt2`$. Invert the encoder with the prepared history. It clears the occupation and history registers and leaves the desired signal state in the label registers.

Apply the $`m`$ ordinary queries in parallel. Their common unitary preserves the wedge subspace. Apply the encoder to the output, measure each even mode in the $`X`$ basis and each odd mode in the $`Y`$ basis, and multiply the outcomes. This measures the Hodge eigenvalue. A uniform choice of $`S`$ among size-$`m`$ subsets produces the mixed eigenstate of the robust test when the sampled set is discarded. One exact classical implementation uses the first $`m`$ elements of a uniformly shuffled array of $`d`$ mode labels. Classical fair-bit rejection sampling of the shuffle indices happens before querying the device and uses $`O(d\log d)`$ expected random bits.

## Resource accounting

| Resource | Upper bound for this construction |
| --- | --- |
| Calls to the unknown unitary | $`m`$ ordinary forward calls |
| Query depth | One layer given $`m`$ parallel access slots |
| Register qubits receiving the queries | $`m q`$ |
| Other live qubits | $`d+(m-1)q+O(q)`$ |
| Non-oracle elementary gates | $`O(d^2\log d)`$ |
| Final single-qubit Pauli measurements | $`d`$ |

The elementary count includes one- and two-qubit gates, Toffoli gates, and known rotations. A controlled known rotation and a Toffoli gate each decompose into a constant number of one- and two-qubit gates in this model. The bound comes from the insertion network, both occupancy conversion directions, and preparation of the known counter states. It excludes the internal cost of the black-box gate. The quantum circuit requires no random-access memory. The width includes the history registers even though they factor from the measured state.

In a discrete approximate universal basis, compile each known gate to a precision of order $`\varepsilon/G`$ when there are $`G`$ such gates. Telescoping the circuit errors bounds the resulting change in each outcome probability by $`O(\varepsilon)`$. Standard gate synthesis has polylogarithmic overhead in the inverse gate precision. The exact query theorem uses ideal operations, and these are upper bounds for a serial, all-to-all wrapper. Circuit depth on a restricted connectivity graph and optimal non-oracle costs remain separate questions.

Berry et al. use reversible sorting for antisymmetrization in first quantization. Here the signed displacement record also gives a deterministic inverse preparation and a local Pauli readout of the Hodge observable. [Berry et al., *Improved Techniques for Preparing Eigenstates of Fermionic Hamiltonians*](https://arxiv.org/abs/1711.10460) · [Dawson and Nielsen, *The Solovay–Kitaev algorithm*](https://arxiv.org/abs/quant-ph/0505030)
