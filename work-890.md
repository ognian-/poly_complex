# Work 890 — Truncation choices realize native Work2 squares and a cube

Status: complete. Date: 2026-09-03.

The executable oriented cell complex is
[apoly/work2_truncation_coherence_cells.py](apoly/work2_truncation_coherence_cells.py),
with evidence in
[evidence/Work2-truncation-coherence-cells-v1.json](evidence/Work2-truncation-coherence-cells-v1.json).

## Literal coefficient histories

The eight vertices are the coefficient choices in
`F2[t]/t^3`.  Three transition axes toggle `1`, `t`, and `t^2`; they give
twelve edges and six literal order-comparison squares.  All six orders of
the toggles reach the same endpoint.

An open square has first Betti number one; attaching its comparison face
kills that class.  The six faces of the cube form a shell with second Betti
number one; attaching the cube 3-cell kills it.  Consequently pairwise
commuting transports do not finish
three-way coherence:

\[
\boxed{\text{six pairwise fillers}\quad+
\quad\text{one comparison 3-cell}.}
\]

Deleting one face leaves a disk, while reversing one incidence sign breaks
`d^2=0`.  Thus both presence and orientation of the filler are structural
data.

This is a native Work2-style realization because every cell comes from an
actual coefficient transition and commuting history.  It is not asserted to
be an event in the external Work2 git lineage, and arbitrary commuting
diagrams still do not receive invented proof cells.

## Reproduction

```bash
PYTHONPATH="$PWD/apoly" python3 -m work2_truncation_coherence_cells
```

All 18 checks pass. Archive SHA-256:
`101198418031fb391b8bec0271cf975da083dc43fe56e79a73e30e50e5899e6d`.
Report digest:
`3a2166189499b0462a6227b86697e2f925e0135f833de3b073a0e0bd2ddbe9e8`.
No historical Work is replayed.

> **Freeze evidence, not ontology.**
