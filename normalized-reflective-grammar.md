# The 607-rule grammar as typed incidence spans

Status: lossless normalization. Date: 2026-09-07.

Every explicit production is represented by

\[
 (L\xleftarrow{}I\xrightarrow{}R,	au,\Gamma,
   \operatorname{Res},\operatorname{Prov}),                \tag{NRG.1}
\]

where (L) is the ordered tuple of input sorts, (I) records each slot and
its sort, (R) is the output sort, (Gamma) is the full guard list, and the
remaining fields preserve rank effect, residual, authority status, evidence,
name, and original identifier.

The persistent grammar contains 607 entries.  Of these, 559 already have
explicit input and output sorts.  The first 48 are schema templates.  They
receive formal input slots but **no invented output type**, so they cannot be
silently composed as ground productions.  The explicit rules mention 1,017
distinct sorts and have 559 distinct full structural signatures.

Normalization changes representation only.  In particular,
`candidate-only`, `review-request-only`, and `observation-only` entries remain
non-theorems; obstruction and residual statuses remain visible.  A rule with
a shorter encoding receives no greater authority.

This span form supplies arbitrary incidence rather than tree-only syntax.
An output may meet any compatible input slot, multiple producers may meet the
same slot, and a schema may later be instantiated only through a separate
typed substitution.  Higher cells will record overlaps between these
incidences rather than pretending the grammar is a single derivation tree.

The executable artifact preserves all 607 normalized rows and pins the
source grammar digest.  Eleven checks prove the normalization counts and
authority separation.

> **Freeze evidence, not ontology.**
