# Work 742 — Geometric realization gates

## Result

Rank-skipping exactification now has an explicit realization ladder.  A chart
item is not promoted merely because its matrices square to zero or its relative
homology vanishes.  The bounded ladder is

\[
\text{formal incidence}\Rightarrow\text{signed chain}
\Rightarrow\text{homology-neutral}
\Rightarrow\text{polygraphic boundary}
\Rightarrow\text{cellular circle}
\Rightarrow\text{regular CW}
\Rightarrow\text{convex polyhedral}
\Rightarrow\text{metric realization}.
\]

Each arrow is a separate proof obligation; no converse is silently used.

## Separating fixtures

Five exact fixtures prevent the ladder from collapsing.

* An oriented bigon is a regular CW disk, but not a convex two-dimensional
  polytope.
* An equilateral triangle reaches all eight gates and carries positive area
  and three unit edge lengths.
* A coefficient-two boundary is square-zero and rationally contractible but
  fails the unit-incidence/polygraphic gate.
* An open two-edge boundary has unit coefficients but does not square to zero.
* Two disjoint oriented triangle cycles are square-zero with unit coefficients,
  but are not the single circle required as one regular 2-cell boundary.

The controls make precise what Work 740 and Work 741 deliberately did not
claim: algebraic phantom repair is not automatically a geometric cell.

## Chart policy

Every item records the strongest gate actually certified.  Formal helpers may
participate in recognition and semantics, while geometric queries may require
a stronger gate.  Coarsening cannot upgrade the tag without a fresh witness.
This lets arbitrary incidence be normalized without confusing it with a
regular CW or Euclidean realization.

The current tests are necessary and fixture-sufficient only.  They are not a
general regular-CW or polytope recognition algorithm.

## Reproducibility

```bash
PYTHONPATH="$PWD/apoly" python3 apoly/geometric_realization_gates.py
```

Frozen evidence: [geometric-realization-gates-v1.json](evidence/geometric-realization-gates-v1.json).
It records 20/20 checks and four caught mutations with archive SHA-256
`828a50964bcfa7f93a31efe199c72ccf9aadf38150cbd8cefc2b33edad5346ef`
and report digest
`9abbe2a543d3030d39c95996be5b7fd68927096a6b90f1aae3e2c4c814a0b156`.

## Status

**Promoted as a typed safety boundary.**  The individual realization notions
remain distinct; broader recognition remains open.
