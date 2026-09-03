# Work 933 — Theory 61 publishes the semantic ComparisonNerve

Status: complete. Date: 2026-09-03.

The campaign synthesis is [theory-61.md](theory-61.md), its operational
selector is [semantic-comparison-atlas.md](semantic-comparison-atlas.md), and
the cumulative architecture is updated in [typed-complex.md](typed-complex.md).
The formal finite spine is
[env-lean/EnvLean/SemanticComparisonNerve.lean](env-lean/EnvLean/SemanticComparisonNerve.lean).

The independent reconstruction is
[apoly/semantic_comparison_cleanroom.py](apoly/semantic_comparison_cleanroom.py),
with frozen evidence in
[evidence/semantic-comparison-cleanroom-v1.json](evidence/semantic-comparison-cleanroom-v1.json).
The publication and read-only capstone are provided by
[apoly/semantic_comparison_theorem.py](apoly/semantic_comparison_theorem.py)
and
[apoly/semantic_comparison_capstone.py](apoly/semantic_comparison_capstone.py).

## Promoted result

For actual comparison data `G` over `w:W->T`, there is a canonical map

\[
N(G)\longrightarrow
\mathsf{ComparisonNerve}(w)
=N(\operatorname{Codisc}_T W).
\]

After any compatible stable realization, its semantic, total, and coverage
cofibres form a natural triangle

\[
R_{\rm sem}\to R_{\rm tot}\to R_{\rm cov}
\to\Sigma R_{\rm sem}.
\]

A first residual class in degree `d` is killed at chain level by a native
relative `(d+1)`-cell with that class as boundary.  This makes the
homological sieve exact as a repair specification, while leaving semantic
existence as an explicit obligation.

The split perfectoid `v`-cover `coprod_I X->X` supplies the first actual
perfectoid realization: restrictions of a global completed-solid object
have canonical identity comparisons, so their actual nerve is the full
codiscrete ComparisonNerve on `I`.  Category-valued totalization remains an
instance of the sourced hypercomplete `v`-descent theorem.

## Clean-room and formal surface

The standard-library-only clean room reconstructs 5,704 contraction
identities, 1,795 cone-map pairs, 27,651 naturality diagrams, 7,364
base-change panels, 28 repair panels, all eighteen search requests, and all
twenty withheld attacks.  It imports no campaign module and replays no
historical Work.

The Lean file contains 44 theorems covering finite comparison boundaries,
codiscrete counts, residual bookkeeping and transport, relative-degree
repair, ontology and observer separation, factorization symmetry, branch
indices, signed totalization, base change, inverse-limit warnings, and proof
authority.  It compiles under Lean 4.33.0 with warnings as errors and no
proof escapes.  It does not formalize infinity-categories, perfectoid
spaces, solid modules, analytic branches, or `v`-hyperdescent.

## Boundary and continuation

Residual transport is universal for composable maps inside a chosen stable
category.  A universal semantic realization of every lineage is not yet
constructed.  The next frontier is the nonsplit perfectoid comparison
category together with its derived-limit tower, followed by geometric
realization of the factorization stabilizer/ramification shadow and
metric-valued residuals.

No historical Work was replayed.

> **Freeze evidence, not ontology.**
