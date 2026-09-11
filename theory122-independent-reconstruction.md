# Theory 122 independent reconstruction

Status: complete independent finite check. Date: 2026-09-11.

## Reconstruction 122.45

An independent executable enumerates Jacobian monomials rather than using
the campaign's Hilbert convolution, discovers roots and reduces determinant
matrices afresh, rebuilds IVHS blocks, constructs the twisted bar boundary
from normalized words, and recomputes the representation-cell dimensions.
It imports no Theory 122 lane calculator.

It reproduces:

- Milnor numbers `36,1296` and `-1` multiplicities `6,186`;
- the `m=2` split `20+146+20` and determinant tensor rank `36`;
- fifteen IVHS blocks, dimensions `456 -> 108`, kernel `348`;
- boundary Tor `(1,1)` and `S^{2 sigma}` homology `(2,2,3)`;
- twisted boundary ranks `2,8,26,80,242,728`, two-dimensional homology; and
- Connes-rank pattern `1,0,1,0,1,0`.

This verifies the finite spine, not the source-backed Hodge, vanishing-cycle,
Orlov, genuine-spectrum, or edgewise theorems.

> **Freeze evidence, not ontology.**

