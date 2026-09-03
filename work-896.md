# Work 896 — Theory 58 seals stratified witness descent

Status: complete. Date: 2026-09-03.

The campaign synthesis is [theory-58.md](theory-58.md), its 70-record status
ledger is [theorem-ledger-58.json](theorem-ledger-58.json), and the operational
selector is
[stratified-witness-transport-atlas.md](stratified-witness-transport-atlas.md).
The result is integrated into [typed-complex.md](typed-complex.md), while the
completed scope remains
[stratified-witness-descent-campaign.md](stratified-witness-descent-campaign.md).

The publication checker is
[apoly/stratified_witness_descent_theorem.py](apoly/stratified_witness_descent_theorem.py),
with evidence in
[evidence/stratified-witness-descent-theorem-v1.json](evidence/stratified-witness-descent-theorem-v1.json).
The independent read-only seal is
[apoly/stratified_witness_campaign_capstone.py](apoly/stratified_witness_campaign_capstone.py),
with evidence in
[evidence/stratified-witness-campaign-capstone-v1.json](evidence/stratified-witness-campaign-capstone-v1.json).

## Promoted synthesis

For observer maps $q_i:W_i\to O_i$, transport above a base arrow $f$ is
first the relation

\[
L_f=\{(w_0,w_1):q_1(w_1)=f(q_0(w_0))\}.
\]

Empty, singleton, and multiple fibres distinguish obstruction, unique
transport, and choice.  Every pasted lift is a direct lift, but a direct lift
need not factor through the middle observer, and distinct middle witnesses
can remain as path data.  The global theory is consequently stratified into
strict, torsor/relation, partial, lax/obstructed, and arithmetic regions; it
is not one unqualified strict fibration.

Two clean-room discoveries provide unusually strong bridges.  For a finite
map $q:W\to O$, free linearization over a field gives

\[
\boxed{
\dim\ker k[q]=A(q),\qquad
\dim\operatorname{coker}k[q]=V(q).}
\]

Finite witness ramification is therefore an actual two-degree homology
profile, not merely a matching index.  Separately, a fibrewise free
transitive group action survives every cartesian base change.  That torsor
law applies—with distinct guards—to Lozenge central curvature fibres,
truncation-kernel fibres, and local EML logarithm sheets.

The remaining laboratories identify where strictness breaks:

- direct-minus-pasted transport is a gauge-invariant triangle curvature;
- Lozenge corners retain a crossing commutator receipt;
- EML third jets transform by derivative-order weights while branch
  holonomy remains invisible to finite jets;
- Gram and tree formulas commute with specialization while kernels,
  critical loci, and Fitting strata ramify;
- pairs of subspaces in $\mathbf F_2^3$ are classified at the precise
  $GL(3,2)$-orbit level by their two-degree attachment signature;
- truncation towers and transverse Beck--Chevalley squares are different
  fold geometries; and
- a literal coefficient cube supplies native Work2 faces and a 3-cell,
  proving that pairwise coherence alone leaves an $H_2$ shell.

## Reflection and formal surface

The blinded corpus contains 81 rows across nine anonymous families.  Its
search emits twelve guarded review requests and zero promotions.  Clean-room
reconstruction admits two new theorems, holds five analogies for lack of a
native map, and catches all 26 withheld attacks.

[env-lean/EnvLean/StratifiedWitnessDescent.lean](env-lean/EnvLean/StratifiedWitnessDescent.lean)
contains 32 theorems in seven groups.  It compiles under Lean 4.33.0 with
warnings as errors and no proof escapes.  Its formal scope includes
compatible-relation pasting, direct-lift nonfactorization, finite
ramification balance, pullback torsors, triangle gauge curvature, the corner
receipt, graded covariance, coefficient controls, cellular boundaries, and
typed non-identifications.  Analytic sheaves, Fitting schemes, stable
categories, and the final global categorical envelope remain outside that
formal subset.

The publication validates twenty pre-publication evidence files.  Eighteen
ordinary archives and twelve structural reflection checks contribute 314
inherited checks.  The publication adds 34 checks.  The ledger has 61
closed/scoped records and nine open records.

The independent capstone passes 29 read-only checks across nineteen commits,
twenty frozen evidence archives, and eight publication artifacts.  It imports
no campaign module, runs no builder, experiment, search, Lean compiler, or
network operation, and performs no filesystem mutation.

## Reproduction

```bash
PYTHONPATH="$PWD/apoly" python3 -m stratified_witness_descent_theorem
PYTHONPATH="$PWD/apoly" python3 -m stratified_witness_campaign_capstone
```

Ledger SHA-256:
`f16a9be370a74cf80e66d204a7172561556d5a965319f20895714cc0ac9c1fdc`.
Publication archive SHA-256:
`384f4ffab05dc5c64041f675a0a1fc7542a0b6e1e65acd6690fb69143ccede47`.
Publication report digest:
`8f27da417f71efc81a657e40cfa98dde4a69f7e08059b87f7d10929d9038a10d`.
Capstone archive SHA-256:
`ecfdfe23b4c2ed9f8437c05550170a28f4f76188baeaf903248c06a87eef8ad5`.
Capstone report digest:
`3adc854bce60a69a9b393d9fcbb97e7df1a5c19cc6cf82ced4ff7bec42fd07fe`.

No historical Work was replayed.

> **Freeze evidence, not ontology.**
