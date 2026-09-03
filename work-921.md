# Work 921 — Theory 60 publishes higher witness descent

Status: complete. Date: 2026-09-03.

The campaign synthesis is [theory-60.md](theory-60.md), its 64-record ledger
is [theorem-ledger-60.json](theorem-ledger-60.json), and the operational
selector is [condensed-perfectoid-atlas.md](condensed-perfectoid-atlas.md).
The result is integrated into [typed-complex.md](typed-complex.md), while the
completed charter remains
[condensed-perfectoid-campaign.md](condensed-perfectoid-campaign.md).

The publication checker is
[apoly/condensed_perfectoid_theorem.py](apoly/condensed_perfectoid_theorem.py),
with evidence in
[evidence/condensed-perfectoid-theorem-v1.json](evidence/condensed-perfectoid-theorem-v1.json).
The independent read-only seal is
[apoly/condensed_perfectoid_capstone.py](apoly/condensed_perfectoid_capstone.py),
with evidence in
[evidence/condensed-perfectoid-capstone-v1.json](evidence/condensed-perfectoid-capstone-v1.json).

## Promoted synthesis

The main new theorem is that Theory 59's two-term witness defect

\[
[k[W]\to k[T]]
\]

is the first truncation of the augmented Cech comparison nerve.  Pairwise
witness comparisons have boundary `e_b-e_a` and span the old ambiguity
kernel.  Hence explicit comparison cells kill degree-one ambiguity, while
target noncoverage persists.  Relations among comparisons move into the
next relative degree rather than being erased.

This earns `ComparisonNerve(w)` as a finite grammar production and gives
object-per-dimension a canonical relative interpretation: targets,
witnesses, comparisons, relations among comparisons, and higher
presentation coherence occupy successive degrees.

These are formal kernel-pair comparisons.  A semantic proof homotopy or
realized ETP/Work2 cell still requires a separately checked realization
morphism.

Two finite covers also have a common-refinement span of augmented Cech chain
complexes.  The projections act coordinatewise and commute with every face
boundary.  Presentation alternatives can therefore be retained and related
without collapsing their proof paths.

## Condensed-perfectoid result

The campaign establishes a guarded attachment architecture

\[
\text{perfectoid base}
+\text{solid coefficient fibre}
+\text{Cech/hypercover incidence}
+\text{totalization fold}.
\]

It also proves or isolates the finite/profinite interfaces needed before an
infinite lift:

- finite point, inverse-limit point, and solid-measure defects differ;
- almost equivalences carry compositional ideal-valued receipts;
- tilting transports an observer packet, not additive structure through the
  sharp map;
- finite Cech totalization is a nested relative fold with a truncation
  receipt;
- quotient presentations use common refinements and cannot repair
  noncoverage;
- HN polygon balancing has a strict quadratic Lyapunov function and a
  rank-two center/separation coordinate; and
- completion witnesses, original witnesses, and spherical-extension
  witnesses are distinct.

Completed-solid `v`-hyperdescent and perfectoid tilting retain their source
hypotheses.  Diamond presentation independence, a Witt/prismatic additive
cell, HN/harmonic moduli realization, and a replacement for spherical
completeness remain open.

## Reflection and formal surface

The anonymous chart contains 64 rows and 28 withheld attacks.  Blind search
retained 24 candidate paths, emitted twelve review requests, and promoted
nothing.  Independent reconstruction disposed every request, caught all 28
attacks, proved the comparison-nerve and refinement-chain-map results, and
held the one cross-sort proposal lacking a native ideal-linear map.

[env-lean/EnvLean/CondensedPerfectoid.lean](env-lean/EnvLean/CondensedPerfectoid.lean)
contains 39 theorems in eight groups.  It compiles under Lean 4.33.0 with
warnings as errors and no proof escapes.  Its formal scope is the finite
algebraic, simplicial, receipt, slope, tail, and typed-separation spine—not
perfectoid spaces, solid modules, diamonds, or source conjectures.

The publication inherits 185 checks and adds 37.  The ledger records 55
closed/scoped statements and nine open frontiers.  The independent capstone
passes 34 read-only checks across eleven exact predecessor commits, twelve
frozen evidence archives, and eight public artifacts; it runs no builder,
search, experiment, Lean compiler, or network call.

## Reproduction

```bash
PYTHONPATH="$PWD/apoly" python3 -m condensed_perfectoid_theorem
PYTHONPATH="$PWD/apoly" python3 -m condensed_perfectoid_capstone
```

Ledger SHA-256:
`84accb0a78ab0a00de9250eb6e1a3885a92a7a79f132525e3256442a58bba9af`.
Publication archive SHA-256:
`d3e4a0388d63b047fe5002c1f4d523e1e035d309133e7a10be19efac3181e186`.
Publication report digest:
`3a9c9cda4931cdf46155fdfd361890746c0cfcadc8735f21b6d438317ae7bfed`.
Capstone archive SHA-256:
`ce54f9dab6a4a324444f9a083a17c9e5cf44eadce69cce7db3dd07058cbfd050`.
Capstone report digest:
`6e92f8bd7edf9bdcef22d290a6b04772ae9651d99c124e8cef975baddc587186`.

No historical Work was replayed.

> **Freeze evidence, not ontology.**
