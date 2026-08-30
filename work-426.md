# Work 426 — The first three-way comparison has cubes

Status: complete. Date: 2026-08-30.

Work 400 supplied a finite analytic witness window that had not yet been
given its own incidence geometry.  For each of the six `E6` basis columns,
the selected minimal inclusion is joined to the `x`-first and `y`-first
coordinate pullbacks by two nonzero corrected HPL homotopies.  This gives the
macro resolution

```text
C_HPL:  12 -> 18 -> H_E6.
```

Its twelve edges are not invented placeholders: the pinned Work 400 window
contains 53 homotopy coefficients, all twelve columns are nonzero, all twelve
retract equations hold, and neither contraction gauge changes the folded
minimal matrix.

Tensoring this analytic witness tree with the Work 425 proof--bar
biresolution gives the sparse four-term common refinement

```text
150 -> 615 -> 837 -> 378 -> H_E6.
```

The certified boundary ranks are `(372,465,150)`, hence the homology ranks are
`(6,0,0,0)`.  This is not an Euler-characteristic inference: 5,034 sparse
incidence coefficients satisfy `d^2=0`, while 2,142 sparse homotopy
coefficients satisfy all 1,980 SDR equations cell by cell.  No dense rank
elimination is needed.

The geometry explains the dimensions:

```text
225  proof/bar squares, repeated over the three analytic nodes,
390  proof/analytic or bar/analytic squares,
150  proof/bar/analytic cubes.
```

If the cubes are omitted, exactly 150 degree-two coherence classes remain.
Thus the first genuinely three-way relation is not another equality at the
common target: it is a family of cubes whose faces are the three pairwise
homotopies.

Explicit SDR projections recover both

```text
P tensor_H_E6 B
and
C_HPL
```

with zero chain-map, section, projection-section, or homotopy failures.  The
comparison therefore preserves all three named witness axes before folding.

The boundary is important: `C_HPL` is the finite Work 400 representative
window, not the entire relative twisted complex.  This work earns a literal
three-source macro comparison; it does not promote a global bar-to-twisted
chain map.

```text
report  Coh_poly/work426-e6-proof-bar-analytic-triresolution/v1
digest  25dcc3594e8650f0398c3f9379a5e90ef4776e3f22e66bcf957c74a096390e5d
```

> **Freeze evidence, not ontology.**
