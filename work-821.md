# Work 821 — Twisted Fox homology recovers an abelianly invisible commutator

Status: complete. Date: 2026-09-02.

[apoly/twisted_fitting_jump.py](apoly/twisted_fitting_jump.py) specializes
both seed presentations over finite unitary characters. Canonical evidence
is in [evidence/twisted-Fitting-jump-v1.json](evidence/twisted-Fitting-jump-v1.json).

## Extension and twisted homology see different depths

Every one-dimensional character sends `[a,b]` to one, so the empty and
commutator relators have identical abelian extension behavior. Nevertheless,
their specialized Fox columns differ. On every nontrivial square character
for `a`, the twisted Betti vectors are

\[
H(P_0)=(0,1,2),\qquad H(P_c)=(0,0,1).
\]

This occurs in 156 of 455 exact character panels. The commutator attachment
removes one twisted `H1` and one `H2` class even though its value-level
abelian holonomy is trivial.

The Fitting hierarchy explains the separation: the specialized Fox ranks
differ on exactly the same panels. The maximal determinant vanishes for both
presentations throughout the exact locus, so determinant alone is too coarse.
This is the first clear indication that representation-valued residual
transfer has several depths: extension, cellular linearization, module
presentation, and homology cannot be collapsed into one Boolean gate.

## Reproduction

```bash
PYTHONPATH="$PWD/apoly" python3 -m twisted_fitting_jump
```

All 12 checks pass across 455 exact character panels, including 156 strict
twisted separations. Archive SHA-256:
`53b706a78cbc4066b3ecfc1298d80e7edcbd5af4de975f6cb3e2cd58879c11d9`.
Report digest:
`fd3619f6ab2048f0e52aea59d252864a990b0b0ca2b2ed70cdc84521b0d147a8`.

No historical Work was replayed.

> **Freeze evidence, not ontology.**
