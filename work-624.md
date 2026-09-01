# Work 624 — Metric-realization attacks

Status: complete. Date: 2026-09-01.

All eighteen promoted parts were attacked in six independent modes:

```text
scope         18 / 18
countermodel  18 / 18
transport     18 / 18
arithmetic    18 / 18
observer      18 / 18
promotion     18 / 18
total        108 / 108
```

The most informative attacks were mathematical, not procedural:

- quotient base change is visibly nonflat, and \(N=2,A=1,m=2\) leaves full
  middle torsion even though rational Hodge nullity is zero there;
- in characteristic two, \(z^2-1=(z-1)^2\), blocking an unguarded modular
  Fourier decomposition;
- a nonorthogonal similarity and every selected lift shear change the unit
  spectrum, while transported Grams restore exactly the claimed isometry;
- the Gamma-nonreflection pair is separated by presentation traces, proving
  that the two observers have different loss rather than one repairing the
  other functorially;
- \((5,5)\) and \((1,7)\) have the same Hodge value and support but different
  Fitting ideals, while \((1,1)\) and \((1,2)\) give the converse failure;
- the Hopf-cell control retains identical chains and Hodge spectra while its
  cup square changes.

Attacks also enforce every scope guard: \(m>1\) in sign formulas,
characteristic zero in Fourier splitting, canonical charts in the CRT metric
witness, fixed lift-independent Grams in chain blindness, and the external
nature of the Hopf control.

No attack was converted into a stronger ontology. The secondary
lift-sensitive \(X_A\) obligation remains open.

> **Freeze evidence, not ontology.**
