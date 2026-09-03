# Work 960 — ETP becomes a partial provenance-sensitive two-cell section

Status: complete. Date: 2026-09-03.

The adapter is
[apoly/etp_residual_segal_section.py](apoly/etp_residual_segal_section.py),
with frozen evidence in
[evidence/ETP-residual-Segal-section-v1.json](evidence/ETP-residual-Segal-section-v1.json).

## Result

Five frozen ETP comparison fibres map to relative degree-two roles in the
residual Segal fibration.  Two declared constructors lift:

- the E4 macro/definition-expansion comparison; and
- the oriented E46 Peiffer interchange between sibling rewrite orders.

Three targets remain open horns: E4 short/long, the native square, and the
native triangle.  Their component-defect rank is three over every tested
coefficient field.  Equal endpoints add no arrow, and the two supplied cells
do not manufacture a degree-three coherence cell.

## New structural lesson

The E46 Peiffer cell and the unfilled native square both project to the same
coarse `independent-square` boundary type.  One lifts and the other does not.
Thus boundary shape is not a conservative observer of proof realizability:

\[
\boxed{
\text{ETP lift fibre}=
(\text{constructor id},\text{path digests},\text{address trace},
\text{orientation},\text{signature}).}
\]

This is the first native reason the residual Segal object must be a
fibration rather than a single labelled cell complex.  The base describes
which kind of cell could attach; the fibre records whether this particular
boundary has an authorized constructor.

The section remains directed.  Reversing a constructor or completing it to a
groupoid would add proof arrows absent from ETP.  No native ETP ontology is
changed and no historical experiment is replayed.

> **Freeze evidence, not ontology.**
