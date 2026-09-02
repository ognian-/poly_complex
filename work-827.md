# Work 827 — Fox product syzygies supply relative higher cells

Status: complete. Date: 2026-09-02.

[apoly/presentation_syzygy_dimensions.py](apoly/presentation_syzygy_dimensions.py)
constructs relations among relator columns before specialization. Canonical
evidence is in
[evidence/presentation-syzygy-dimensions-v1.json](evidence/presentation-syzygy-dimensions-v1.json).

## Object-per-dimension gains a native presentation ladder

For attaching cells labelled `r`, `s`, and `rs`, the Fox product rule is the
exact syzygy

\[
\boxed{-D(r)-rD(s)+D(rs)=0.}
\]

All 441 bounded word pairs satisfy it. Omitting the transporting coefficient
`r` fails already for `(a,b)`, although augmentation sends `r` to one and
recovers ordinary exponent additivity. The integer cellular syzygy is thus a
strict shadow of a group-ring higher cell.

The resulting relative ladder is operational:

\[
\text{relator residuals}
\leftarrow\text{generator differences}
\leftarrow\text{Fox columns}
\leftarrow\text{column syzygies}
\leftarrow\text{associativity coherence}.
\]

The 9,261 triple panels show that the two nested product decompositions have
the same word and Fox column. This gives object-per-dimension genuine new
traction: relative dimension records which attachment relation is being
resolved, not merely the absolute dimension of an ambient polyhedron.

A specialized kernel vector is not automatically such a higher cell; its
word provenance and transporting coefficients must reconstruct.

## Reproduction

```bash
PYTHONPATH="$PWD/apoly" python3 -m presentation_syzygy_dimensions
```

All 13 checks pass across 441 product syzygies and 9,261 associativity
coherences. Archive SHA-256:
`fde162f2f422cf366e1d0c9f7a65ba925e7d44151301730d8b7d1225ae17f74c`.
Report digest:
`e62ed8820d50ed2646ea645f12b819703f89be884c8403010147502d0347469c`.

No historical Work was replayed.

> **Freeze evidence, not ontology.**
