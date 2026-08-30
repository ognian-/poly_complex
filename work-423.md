# Work 423 — The Horizontal Correction Has Bar Representatives

Status: complete. Date: 2026-08-30.

The four exact Work-411 periodic mismatches are

```text
lambda^3*u   x       :  1/18,
lambda^4*u   y^2     : -5/216,
lambda^6*u   x*y^2   : -35/2592,
lambda^7*u^2 1       :  41/3456.
```

Their negatives are now materialized as standard-factorial HKR bar sections.
Adding them to the naïve folded coefficients gives the Gauss--Manin
horizontal coefficients exactly in all four cases.

For every correction, Work 423 constructs first-layer normalized fillers for
three distinct perturbations:

```text
Fermat curvature       x^3+y^4,
family curvature       lambda*x^2*y^2,
Connes direction       u*B.
```

The literal counts are

```text
8 source antisymmetrizer terms,
295 Fermat filler terms,
138 deformation filler terms,
12 Connes filler terms.
```

All boundary equations vanish exactly.  Of the 445 fillers, 437 lie in the
original `lambda<=7`, `u<=2` window; the remaining eight belong to the
correctly retained next deformation order of the last correction.

This is stronger than prescribing a target class: the required coefficients
now have normalized chain representatives and first mixed HPL jets.  It is
still not called an MF Chern character, because no map from the Work-422
matrix-factorized diagonal has selected these representatives.  Nor is a
first perturbation jet called an all-order negative-cyclic cycle.

```text
report  Coh_poly/work423-e6-horizontal-bar-lift/v1
digest  6044dae79ac3cf49535765621e50827f929d7a61007d638c5913b8f4b2433dc5
```

> **Freeze evidence, not ontology.**
