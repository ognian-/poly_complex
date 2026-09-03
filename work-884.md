# Work 884 — EML branch descent is obstructed by deck holonomy

Status: complete. Date: 2026-09-03.

The executable cover-graph model is
[apoly/eml_branch_sheaf_descent.py](apoly/eml_branch_sheaf_descent.py),
with evidence in
[evidence/EML-branch-sheaf-descent-v1.json](evidence/EML-branch-sheaf-descent-v1.json).

## Descent criterion

Give every oriented overlap edge an integer logarithm-sheet transition
`c_uv`.  Changing local branch choices by vertex integers `b_v` sends

\[
c_{uv}\longmapsto c_{uv}+b_v-b_u.
\]

The sum around every oriented cycle is invariant.  Exhaustive triangle,
square, and figure-eight cover graphs prove that vertex branch potentials
exist exactly when all cycle holonomies vanish.  The figure-eight has two
independent obstruction coordinates, agreeing with its cycle rank.

## Jets do not remove the obstruction

Seven logarithm sheets at the same nonzero input have identical derivatives
through order six.  After exponentiation they also have the same displayed
value.  Thus Work 883's higher jets improve local differential transport but
cannot reconstruct deck holonomy:

\[
\boxed{\text{local jet agreement}\not\Rightarrow
\text{global branch descent}.}
\]

This gives EML a precise witness fibre: a local branch torsor whose global
obstruction lies in graph cohomology.  The model is a finite cover nerve at
a nonzero input, not the full analytic sheaf and not continuation through
the logarithm branch locus.

## Reproduction

```bash
PYTHONPATH="$PWD/apoly" python3 -m eml_branch_sheaf_descent
```

All 17 checks pass across 837 transition assignments and 184,437 gauge
panels. Archive SHA-256:
`55920181736fd5de1ac3d4e1fe9e2110eceb9ca32eb623756ee82dfb65aa0cb9`.
Report digest:
`4d6036fd9c40cae6a67d1b7ae4ce222a93545e289cc30f23d7a473ca48a5f408`.
No historical Work is replayed.

> **Freeze evidence, not ontology.**
