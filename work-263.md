# Work 263 — EML Branch Tetrahedron and the Monodromy Boundary

Status: complete.

Date: 2026-08-28.

## 1. Ordinary logarithm branches are stricter than expected

A logarithm branch is a lift through

```text
C -> C^x
```

with deck group `Z`.  On four contractible charts, branch indices
`(0,1,-1,2)` induce edge transitions

```text
(1,-1,2,-2,1,3).
```

Their four Čech face values and the tetrahedral value are all zero because

```text
delta1 delta0 = 0,
delta2 delta1 = 0.
```

Thus an honest ordinary logarithm local system admits zero-winding face lifts,
but those lifts do not provide the campaign's required nonzero `H` or `K`.
The structure is strictly flat on this panel.

## 2. Nonzero monodromy obstructs; it does not fill

Giving edge `01` one deck step produces face defect `(1,1,0,0)`.  Its value
on face `012` is winding one.  Such a boundary has no single-valued logarithm
lift on a disk avoiding zero.  Calling that winding a branch filler would
reverse its actual meaning.

Likewise, injecting face data `(1,0,0,0)` leaves alternating volume defect
`-1`.  A formal rank skip can algebraically add a coordinate that fills it,
but that coordinate is not native geometry of the ordinary branch local
system.

## 3. Consequence and reopening path

This is a useful negative result.  The existing rank-skipped EML `H` remains
valid, but it is not promoted to intrinsic.  A nonzero native branch face or
volume needs additional semantics, such as:

- explicit path-homotopy cells;
- a gerbe or `2`-local-system of branch transitions;
- another EML-like generator with richer intrinsic topology.

The result is bounded to ordinary logarithm local systems; it does not rule
out these enrichments or all EML representations.

```text
report identifier  Coh_poly/work263-eml-branch-tetrahedron-probe/v1
report digest      11f79b9ac5830983e5963937259f6cd0f1e0d68139e2cd09a700e682db3b0b9a
source sha256      dab0889791e0a4b9bb03b7aaba7a4b24e94a95eec4078b48b5284d9b0c5bf700
```

> **Freeze evidence, not ontology.**
