# Work 283 — Differential Constraint Tournament and Promotion

Status: complete.

Date: 2026-08-28.

## 1. Frozen tournament result

The Work-271 rubric is applied unchanged after all probes.  The typed
differential-constraint atlas scores `45/45`.  A proposed one-operator,
one-carrier ontology also receives a superficial `45`, but its fatal veto
fires: it conflates ordinary derivation, jets, cellular boundary, Hom
differential, exterior coboundary, integration pairing, and carrier meaning.

The selected result keeps every comparison typed.

## 2. Promoted core theorem

### Typed Constraint--Koszul--Simplex Duality Theorem

For a finite constraint list `f=(f0,...,f_(n-1))`, the subset-indexed Koszul
boundary

\[
d_f(e_I)=\sum_k(-1)^k f_{i_k}e_{I\setminus i_k}
\]

satisfies `d_f^2=0`.  Under a coefficient map sending every `f_i` to one, it
becomes the augmented oriented boundary of the `(n-1)`-simplex, with Koszul
degree `p` mapping to cellular dimension `p-1`.  Dualizing gives simplicial
cochains and Stokes; with the Alexander--Whitney product the tetrahedral
cochains form a DGA.

Symbolic censuses through `n=6` perform 15 independent boundary-square checks
and 21 independently built specialization comparisons with no failures.  The
general result follows from pairwise cancellation of deleting `i` then `j`
against deleting `j` then `i`.

For a regular sequence this Koszul carrier resolves the constraint quotient.
The campaign proves regularity for the four compositional constraints and
retains `(x^2,xz)` as a positive-`H1` nonregular falsifier.

## 3. Differential companions

The promoted atlas adds, without identifying them:

- guarded relational composition and its closure/domain boundary;
- Jacobian, dual-number tangent, and conormal agreement;
- formal finite ODE jets and their characteristic obstruction;
- EML forward jets and provenance-bearing reverse cotangent folds;
- root-cover solution topology invisible to scalar/local data;
- the independent symbolic `Map_(10^12)` lift.

Nine exact/computed claims survive.  Two broad claims are refuted: one global
calculus operator, and reflection of solution topology by scalar evaluation.

```text
report identifier  Coh_poly/work283-differential-constraint-theorem/v1
report digest      ebd791dda661d1ef7b35923b94206fb61f921426f7431e0f1b6ccf1c96445a13
source sha256      01b43f63a5a2654856f6075b4653d9ac7fd431693655b9aece518faf80a09b4f
```

Work 284 must reconstruct the matrices, signs, topology, tournament, and
publication independently before Theory/Ledger 17 are written.

> **Freeze evidence, not ontology.**
