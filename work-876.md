# Work 876 — Theory 57 seals curved metric witness geometry

Status: complete. Date: 2026-09-02.

The campaign synthesis is [theory-57.md](theory-57.md), its 66-record status
ledger is [theorem-ledger-57.json](theorem-ledger-57.json), and the updated
operational selector is
[curved-metric-relation-atlas.md](curved-metric-relation-atlas.md).  The
result is also integrated into [typed-complex.md](typed-complex.md), while the
completed charter remains
[curved-categorical-metrics-campaign.md](curved-categorical-metrics-campaign.md).

The publication checker is
[apoly/curved_metric_witness_theorem.py](apoly/curved_metric_witness_theorem.py),
with evidence in
[evidence/curved-metric-witness-theorem-v1.json](evidence/curved-metric-witness-theorem-v1.json).
The independent read-only seal is
[apoly/curved_metric_campaign_capstone.py](apoly/curved_metric_campaign_capstone.py),
with evidence in
[evidence/curved-metric-campaign-capstone-v1.json](evidence/curved-metric-campaign-capstone-v1.json).

## Promoted synthesis

The campaign does not collapse its subjects into one universal ladder.  It
finds three typed spans:

\[
\begin{aligned}
(d,F)&\longrightarrow d^2=\operatorname{ad}_F,\\
(B,W)&\longrightarrow B^TWB
  \longrightarrow\text{tree/Fitting/valuation observers},\\
(W,\alpha)&\longrightarrow
  \text{reduction/cofiber/mass observers}.
\end{aligned}
\]

Explicit adapters join them.  Curvature objects strictly refine residual
operators because central `F` is lost by `ad`.  Idempotent folds retain the
receipt `(dp)^2`.  EML deck coordinates, aligned mass phases, and rank-one
quiver potentials share `B^TWB` without sharing semantics.  Hessian minors
enter the polynomial and factorization sectors.  Paired filtrations give a
nested relative fold, and the DVR localization model supplies a literal local
categorical-witness 2-fibre.

Clean-room reflection contributed two new cross-span laws.  For an exact
triangle with `M=m(A)+m(C)`, `b=m(B)`, and `z=|Z(B)|`,

\[
\boxed{M-z=(M-b)+(b-z),}
\qquad
\boxed{E_{\partial}-E_B=(M-b)(M+b).}
\]

The Work 868 witness family is realized by the projection triangle
`k^(q+1) -> k -> k^q[1]`, giving deficit `2q` and energy drop `4q(q+1)`.
For the paired-filtration total cofiber,

\[
\boxed{[T]=[E]-[A]-[B],}
\qquad
\boxed{h_{-1}-h_0=a+b-n}
\]

under the declared stable and finite-rank hypotheses.  Both are exact
observers, not witness classifiers.

## Formal and evidential surface

[env-lean/EnvLean/CurvedMetricWitnessGeometry.lean](env-lean/EnvLean/CurvedMetricWitnessGeometry.lean)
contains 30 theorems in six groups.  It compiles under Lean 4.33.0 with
warnings as errors and no proof escapes.  The file formalizes algebraic
shadows: central operator loss, twist and corner algebra, the scalar
phase-energy identities underlying the exact-triangle adapter, generic
incidence-Gram kernels, unit gauge covariance, and two-degree Euler
arithmetic.  It does not
pretend to formalize stability conditions, Matrix–Tree/Fitting theory,
analytic continuation, or categorical Kähler geometry.

The publication checks all twenty pre-publication evidence files and their
internal digests.  Eighteen ordinary archives contribute 252 checks; Work
873's corpus and withheld deck contribute fifteen structural checks, for
267 inherited checks.  The publication adds 35 checks.  The ledger records
52 closed/scoped statements and fourteen open frontiers.

The capstone passes 29 read-only checks across all twenty charter targets. It
does not rerun a campaign experiment or recompile Lean; it validates the
frozen publication, current nested evidence, status dependencies, source
hashes, and absence of filesystem mutation calls.

The atlas also records two bounded publication repairs.  Work 875 corrected
Work 874's prose-field serialization and its invalid nonzero-divisor gauge
guard.  A similar legacy prose serialization in the frozen Work 871 matrix is
documented without cascading regeneration through dependent discovery
archives; its seventeen route records and status counts are unchanged.

## Reproduction

```bash
PYTHONPATH="$PWD/apoly" python3 -m curved_metric_witness_theorem
PYTHONPATH="$PWD/apoly" python3 -m curved_metric_campaign_capstone
```

Ledger SHA-256:
`c92f7b2024d7b0d957bcd4b3097ddbe2052f017d387d4b29cfc657c995481d82`.
Publication archive SHA-256:
`5cf43c78626468434cf331f3f12de996c641216244e2c0e658daa3a877b82804`.
Publication report digest:
`b149cc532c501f88621f8daab6738659a22c849b1a5f1864f98ad52204818841`.
Capstone archive SHA-256:
`3d6c0c0035036987c093b8a19b98b7fdf98e28c7adc023c5588ec021e8da900f`.
Capstone report digest:
`16d251ccb55ae76585fc53945125fe75dc4526e76bd42e3331e4f07a08380e53`.

No historical Work was replayed.

> **Freeze evidence, not ontology.**
