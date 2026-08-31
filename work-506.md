# Work 506 — ETP relative coherence adapter

Status: complete. Date: 2026-08-31.

## Conditional proof reading

The Work-503 carrier now supports a stronger ETP adapter than the earlier
graph-and-face fixtures:

| carrier stratum | conditional ETP reading |
|---|---|
| vertices | proof presentations |
| edges | invertible proof comparisons and automorphisms |
| faces | supplied relations among proof comparisons |
| 3-cell | a supplied relation among those face relations |

This does not modify frozen native ETP.  It is an explicit adapter, and the
3-dimensional interpretation is licensed by a literal cell rather than
inferred from a vanishing boundary action.

## A nonabelian proof action

On three proof states, assign

\[
 a=x=1,\qquad t=(01),\qquad z=(012).
\]

The surviving `t,z` action generates the transitive nonabelian group
\(S_3\).  It has no individually fixed proof state, while its rational
permutation module has a one-dimensional invariant subspace.  Thus proof
selection and linearized proof release remain distinct.

All four face relations are flat:

\[
 a=1,\qquad x=1,\qquad xa^{-1}=1,\qquad t^2=1.
\]

Before quotienting, the crossing face is

\[
 fxf^{-1}a^{-1}=1.
\]

A separate noncommuting conjugacy probe satisfies this word but fails after
the two `f` occurrences are simply erased.  The fold whisker is therefore
load-bearing even though it normalizes away under the legitimate relative
quotient.

## What the 3-cell adds

The shell

\[
 R\,A\,(fXf^{-1})^{-1}=1
\]

freely reduces as a literal based word.  In the rank-three permutation
module, all faces are already flat whether or not the cell is present, but
the chain calculation changes:

| ETP coefficient complex | \(H_2\) dimension |
|---|---:|
| faces only | 4 |
| faces plus supplied 3-cell | 1 |

The 3-boundary has rank three, removing exactly three relation-dependency
directions.  This is the first shared-carrier panel in which ETP receives a
literal 3-dimensional coherence input rather than merely a warning that
one is absent.

The surviving twisted \(H_2\) dimension is not renamed “one ETP
coherence.”  It comes from the rest of the coefficient complex, including
the involutive sector.  Conversely, ordinary integral \(H_2=0\) does not
reflect the twisted ETP class.

## Relative covariance and attacks

Both boundary squares vanish before and after fold collapse, and the source
and quotient have the same twisted profile

\[
(H_3,H_2,H_1,H_0)=(0,1,2,1).
\]

The trivial rank-three coefficient system instead gives `(0,0,3,3)`, so
incidence and fiber dimension alone do not determine proof transport.

Eleven attacks retain the ontology boundaries.  They reject nontrivial
`a` or `x`, an order-three `t`, a nonbijective proof arrow, erased fold
whiskers, reordered shell terms, a missing 3-cell, ordinary rather than
transported shell coefficients, permutation-sign reflection, fixed-state
versus invariant-vector conflation, and interpretation of residual twisted
homology as a count of proof cells.

The resulting separation is precise:

\[
\boxed{
\text{flat proof action}
\;\neq\;
\text{supplied proof coherence}
\;\neq\;
\text{twisted homology class}.}
\]

~~~text
report  Coh_poly/work506-etp-relative-coherence-adapter/v1
digest  42906585f37eee449041b3629632a7d942331a9962d8470a735f8d2b70a3034a
~~~

> **Freeze evidence, not ontology.**
