# Verification

Run the finite diagnostics from the repository root with Python 3.11 or newer.

```bash
python -m pip install -r verification/requirements.txt
python -B verification/run_all.py
```

The suite checks the determinant test and the four-level inversion witness.

| Diagnostic | What it checks |
| --- | --- |
| Wedge matrices from minors | Real and coherently perturbed gates of both orientations, using the trace contrast and Hermitian Hodge normalization in dimensions 2, 4, 6 and 8 |
| Signed permutation average | The zero signed contrast below threshold and the normalized volume projector at threshold in dimension 4 |
| Endpoint spectrum | Agreement of two finite formulas through dimension 28, the four-dimensional crossover, and one large-dimension scaling value |
| Reversible circuit | The finite ordered-tuple encoding and its inverse, plus the sign and phase of the local Pauli readout on occupation basis states |
| Four-level inversion witness | Exact one-call sector weights, a perfect calibrated probe, and the $`7/12`$ witness in the identity frame and two dense rational orthogonal frames |

The checks use deterministic inputs and seeded orthogonal draws. The general claims follow from the [proofs](../science/README.md).
