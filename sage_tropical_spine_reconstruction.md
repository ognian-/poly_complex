# Sage reconstruction of the tropical spine

Status: independently reconstructed. Date: 2026-09-07.

SageMath 10.9 rebuilt the campaign's finite exact tropical spine without
importing any project mathematics.  The receipt independently checks:

1. the involutive fork graph ideal is prime of dimension four and implies
   (uv-pq=0);
2. the displayed generators of ((x+y,x+z)) miss an initial generator in
   two of the six strict chambers, while the third circuit restores it;
3. the flattened and source characteristic polynomials factor as claimed
   and have two-dimensional Newton polytopes with respectively three and
   five vertices;
4. a nontrivial coefficient valuation changes the initial term across its
   predicted wall; and
5. the tree incidence matrix has no cycle kernel, whereas the triangle has
   one, with its three Bergman rays balanced modulo diagonal lineality.

This is a reconstruction receipt, not an appeal to Sage as an oracle.  The
mathematical proofs remain in Works 1709--1714, and no historical Work was
replayed.

The reproducible command is
`POLY_COMPLEX_ROOT="$PWD" APOLY_WRITE=1 sage "$PWD/apoly/sage_tropical_spine_reconstruction.sage"`.

> **Freeze evidence, not ontology.**
