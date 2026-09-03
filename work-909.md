# Work 909 — Theory 59 seals persistent proof geometry and guarded Kähler sectors

Status: complete. Date: 2026-09-03.

The campaign synthesis is [theory-59.md](theory-59.md), its 66-record status
ledger is [theorem-ledger-59.json](theorem-ledger-59.json), and the operational
selector is
[proof-geometry-kahler-atlas.md](proof-geometry-kahler-atlas.md).  The result
is integrated into [typed-complex.md](typed-complex.md), while the completed
charter remains
[proof-geometry-kahler-campaign.md](proof-geometry-kahler-campaign.md).

The publication checker is
[apoly/persistent_proof_kahler_theorem.py](apoly/persistent_proof_kahler_theorem.py),
with evidence in
[evidence/persistent-proof-kahler-theorem-v1.json](evidence/persistent-proof-kahler-theorem-v1.json).
The independent read-only seal is
[apoly/persistent_proof_kahler_capstone.py](apoly/persistent_proof_kahler_capstone.py),
with evidence in
[evidence/persistent-proof-kahler-capstone-v1.json](evidence/persistent-proof-kahler-capstone-v1.json).

## Promoted synthesis

Every finite typed witness map `w:W->T` has the two-term defect object

\[
\mathcal D(w)=[k[W]\to k[T]],
\]

whose `H_1` records competing witnesses and whose `H_0` records uncovered
targets.  For composable maps, the same connecting-map rank is subtracted
from both homological degrees.  This single finite theorem now governs
direct-versus-factorized lifts, compressed proof references versus the
append-only source ledger, and verified witnesses versus bounded theorem
obligations.

Proof compression is therefore exact and non-destructive.  Work 899 stores
4,120 routes in typed minimal acyclic forests with deterministic addresses
and complete rank/unrank reconstruction.  Work 900 admits only transparent,
externally checked macro expansions; shortest, Pareto, and diverse paths are
views, while all original and higher comparison paths remain.

The Kähler campaign contributes four carefully bounded advances:

- presentation frames obey an exact metric-pullback law, with `U*U-I` as
  the canonical Gram receipt and a rectangular version for rank skips;
- the explicit one-vertex rank-one harmonic endpoint map factors through
  `s=pi asinh(x)` and an exact center/separation fold;
- the paper's source mass is monotone for diagonal pure differentials, with
  strictness precisely on nonzero differential coordinates and a necessary
  branch guard; and
- exact-graph phase is controlled by the Hessian-minor determinant
  polynomial and becomes arbitrarily narrow under bounded-Hessian scaling.

Independent reflection adds the exact adapter

\[
U\mapsto H=U^*U-I
\mapsto\operatorname{graph}(\varepsilon d(x^THx/2))
\mapsto\arg\det(I+i\varepsilon H).
\]

It is strictly lossy: a nonzero trace-balanced Gram residual can have zero
phase.  This joins presentation metrics, exact Lagrangian geometry,
factorization minors, and the poly complex without collapsing their source
objects.

## Source-status result

Conjectures 3.4, 5.8, and 7.10 and Questions 5.18 and 6.24 in
[arXiv:2609.00978v1](https://arxiv.org/abs/2609.00978v1) remain globally
open.  The ledger records the exact proved sectors and the obligations still
missing.  BGP reflection is not arbitrary presentation independence, Horn
feasibility is not harmonic-path construction, local phase concentration is
not a Bridgeland slicing, and finite evidence does not remove spherical
completeness.

## Reflection and formal surface

The anonymous corpus contains 84 rows in nine families and 24 withheld
attacks.  Blind search retained all 27 heuristic paths, issued twenty review
requests, and promoted nothing.  Independent reconstruction caught every
attack, scoped four of five grammar extensions, and held two analogies for
lack of a native map.

[env-lean/EnvLean/ProofGeometryKahler.lean](env-lean/EnvLean/ProofGeometryKahler.lean)
contains 35 theorems in seven groups.  It compiles under Lean 4.33.0 with
warnings as errors and no proof escapes.  Its formal scope covers finite
witness profiles, balanced corrections, endpoint folds, flow signs,
two-dimensional Gram-phase identities, macro expansion, and typed
non-identifications—not the source paper's analytic or categorical claims.

The publication validates thirteen pre-publication archives.  Eleven
ordinary archives and thirteen corpus/deck structural checks contribute 157
inherited checks; the publication adds 34.  The ledger contains 58
closed/scoped and eight open records.  The independent capstone passes 31
read-only checks across twelve exact predecessor commits, thirteen evidence
archives, and eight public artifacts, importing no campaign module and
executing no builder, search, experiment, Lean compiler, or network call.

## Reproduction

```bash
PYTHONPATH="$PWD/apoly" python3 -m persistent_proof_kahler_theorem
PYTHONPATH="$PWD/apoly" python3 -m persistent_proof_kahler_capstone
```

Ledger SHA-256:
`7701a1b0bd3154c81dcc20aa75d19f9b61d52efedc41ad99487435ea42f6e54b`.
Publication archive SHA-256:
`dd3a95ccac954deb60a4de7464a4383a973a75e63d68a675c21576cc5dd400b2`.
Publication report digest:
`094a0371230615ff152f21e6d7ac7c1c840380c99b317483bb0dd6cb28f4bc7d`.
Capstone archive SHA-256:
`2345430a41f333ee14dd6ee6ef296bf49fd5dc110e9dda57bc3540a7f758b1c1`.
Capstone report digest:
`c5699d5bcab212b4cf6dccb68ce36394329f6eb57b72fa3c3b71d9f45a557b90`.

No historical Work was replayed.

> **Freeze evidence, not ontology.**
