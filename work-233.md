# Work 233 — A real lazy factor `Q/H` bundle

Status: complete.

Date: 2026-08-28.

Fourth work of the Coherent Fibered Descent campaign.

## 1. Why the old carrier could not contain `H`

The Work-225 interacting factor-resolution carrier has only degrees `0` and
`1`. Its nonzero `Q:C_n→B_(n+1)` is genuine, but every possible
`H:C_n→B_(n+2)` has zero target. The missing extraction candidate therefore
could not be obtained by attaching metadata to the old graph.

Work 233 adds one contractible three-term coherence complex per *requested*
factor block. It does not add one per ambient block. At `N=10^12`, the largest
observation still requests only three blocks.

## 2. The completed bundle

For each of `(0,1)`, `(1,2)`, `(1)`, and `(0,1,2)`, two corrected squares are
composed. Their child corrections paste as

```text
Q_paste = Q_2 R_1 + S_2 Q_1.
```

A separately supplied, nonzero blockwise `H` defines

```text
Q_direct - Q_paste = dH - Hd.
```

Both corrections are exact homotopy squares. Their homotopy-fiber maps differ
by the boundary of a degree-one fiber homotopy whose sole lower-left block is
`H`. This sign is the fiber counterpart of the cone's `-H` block.

## 3. Lazy gluing and provenance

The original graph `Q`, both child-correction provenance records, the pasted
correction schema, and `H` all intersect and union exactly on the four closed
observations. No ambient index is visited. This is the first actual candidate
that satisfies the correction interface rejected as empty in Work 226.

The thickening is not declared canonical, `H` is supplied rather than inferred
from `Q`, and neither factor completeness nor generic indexed descent is
claimed. Its value is constructive: the formerly impossible interface is now
inhabited and can be compared against an independent carrier.
