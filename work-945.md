# Work 945 — HN order permits braiding exactly inside equal-slope blocks

Status: complete. Date: 2026-09-03.

The executable chart is [apoly/hn_braid_legality.py](apoly/hn_braid_legality.py),
with evidence in [evidence/HN-braid-legality-v1.json](evidence/HN-braid-legality-v1.json).

## Result

For a finite Harder–Narasimhan word, reassociation preserves the ordered
factors.  An adjacent braid preserves HN order exactly when the two slopes
are equal.  Hence maximal equal-slope blocks factor the legal stabilizer;
their symmetric-group orders are products of block factorials.  Pure braid
data remains in the kernel of that permutation observer.

In the three-factor wall family `(t,0,-t)`, the two outer factors reverse as
`t` crosses zero and the stabilizer jumps from order one to order six on the
equal-slope wall.  This makes the ramification-like locus intrinsic: it is
where an observer fiber gains isotropy.

The metric supplies an important negative result.  Variance energy is
preserved by every permutation, including the unequal-slope swaps that HN
order forbids.  Metric invariance therefore cannot certify braid legality;
the order and stabilizer observers are indispensable.

This closes the combinatorics only for the finite chart.  It does not
construct the source category's central charge, Hom vanishing, local
finiteness, support property, or global HN filtrations.  Harmonic-Catalan
weights are also not called harmonic paths.

> **Freeze evidence, not ontology.**
