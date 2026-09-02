# Work 755 — Independent reconstruction and adversarial gate

## Verdict on the blind candidates

The held-out questions are all answered, but not by promoting the raw corpus
implications.  Independent finite exhaustion and a separate Lean spine produce
three sharper laws.

### 1. The universal quotient test is fiberwise descent

For `q : X -> Y` and an observer `h : X -> Z`, a map on `Y` can reproduce `h`
exactly iff

\[
q(x)=q(x')\Longrightarrow h(x)=h(x').
\]

This is the kernel-pair/fiber-constancy criterion.  All 1,924 maps in the
bounded finite-set census satisfy the equivalence.  If it fails, the graph span
`(q(x),x)` retains enough fiber data to recover `x`.

For chain semantics, an acyclic kernel is the corresponding sufficient
condition for a quasi-isomorphism; a fresh nonacyclic kernel changes both
Betti numbers.  Orientation and metric visibility are explicitly refuted as
standalone safety conditions by a two-point collapse whose observer
distinguishes the collapsed points.

Thus the reflection cover is replaced by a principled statement:

\[
\boxed{\text{descend iff constant on the kernel pair; otherwise retain the fiber/residual.}}
\]

### 2. A higher cell needs a regular ambiguity link

Common core is an index for an ambiguity fiber, not a filling theorem.  The
independent checker exhausts 33,864 labelled simple graphs on three through six
vertices.  Connected 2-regular graphs occur exactly `(n-1)!/2` times, the
labelled cycle count.

An open four-vertex path has a common core but no cycle.  A figure eight is a
closed 1-chain but has a valence-four link and is not one regular-cell
boundary.  The refined gate is therefore a connected 2-regular ambiguity link,
coherent orientation, and compatible semantic boundary.  Equal endpoints or
closedness alone do not suffice.

### 3. Multivalued transport composes as a semantic span

All 4,096 triples of binary relations satisfy associativity of relational
composition.  A fresh 14-row positive span is total on both sides and commutes
with the semantic folds, while remaining genuinely nonfunctional.  Choosing
one target loses rows; inserting one value-changing row breaks the semantic
square.

So the qualified replacement for a function is a total
semantics-commuting correspondence.  Such correspondences compose by join and
projection—the native chart operation.

## Candidate accounting

All twelve shortlisted implications are adjudicated: four receive qualified
or definitional promotion, three are refined, and the rest remain bounded,
diagnostic, deferred, or rejected as universal laws.  In particular, the
search did its intended job—visibility—without deciding ingestion.

Fourteen adversarial mutations are caught.  They include the orientation and
metric shortcuts, nonacyclic kernels, open and singular links, lossy branch
selection, semantic mismatch in a span, a Plücker sign mutation, withheld-data
leakage, and proof escapes.

## Formal spine

[GeometricInsideOutside.lean](env-lean/EnvLean/GeometricInsideOutside.lean)
contains ten theorems: fiberwise factorization/descent, graph recovery,
associativity of relational composition, composition of semantic spans, signed
double-complex cancellation, triangle/square boundary cancellation, the
four-vector Plücker relation, and orthogonal residual energy.  It compiles with
warnings as errors and contains no `sorry`, `axiom`, or `admit`.

## Reproducibility

```bash
PYTHONPATH="$PWD/apoly" python3 apoly/geometric_chart_independent_checker.py
```

Frozen evidence: [geometric-chart-independent-checker-v1.json](evidence/geometric-chart-independent-checker-v1.json).
It records 30/30 checks, 14 caught attacks, archive SHA-256
`0aa8fbd4424123e2aeb384ac5086ffab247099fc1f66c1250fd154d847c2ba58`,
and report digest
`fbb94fbe909703406ac5d470dce5161752a30a6c3cae7dbb5c4d5a03abbe6322`.

Lean was checked with the repository's pinned Lean 4.33 toolchain and
`-DwarningAsError=true`.

## Status

**Three qualified laws promoted; corpus-only shortcuts rejected or refined.**
