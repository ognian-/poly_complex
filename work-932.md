# Work 932 — the first perfectoid semantic ComparisonNerve

Status: complete. Date: 2026-09-03.

The perfectoid realization is implemented in
[apoly/perfectoid_split_comparison.py](apoly/perfectoid_split_comparison.py),
with evidence in
[evidence/perfectoid-split-comparison-v1.json](evidence/perfectoid-split-comparison-v1.json).

The anonymous reflection layer is implemented by
[apoly/semantic_comparison_reflection_corpus.py](apoly/semantic_comparison_reflection_corpus.py)
and
[apoly/semantic_comparison_blind_search.py](apoly/semantic_comparison_blind_search.py),
with its corpus, withheld attacks, and search output in the corresponding
`semantic-comparison-*` evidence archives.

## 1. A genuine but controlled perfectoid realization

Let `X` be any perfectoid space over `Z_p`, and take the split `v`-cover

\[
U=\coprod_{i\in I}X\longrightarrow X
\]

for a finite nonempty label set `I`, with every component the identity.  Its
Cech nerve is

\[
U^{[n]}\cong\coprod_{I^{n+1}}X.
\]

For a global object

\[
M\in\mathcal D^a_{\widehat{\mathrm{solid}}}(\mathcal O_X^+),
\]

all labelled restrictions are copies of `M`.  Canonical identity maps supply
one actual comparison between every pair and their unique tuple
coherences.  Therefore, on this global-object fibre,

\[
N(\mathcal G_M)
\cong
N(\operatorname{Codisc} I)
\cong
\mathsf{ComparisonNerve}(I\to *).
\tag{932.1}
\]

This is the first case in which the formal ComparisonNerve is fully realized
by semantic arrows inside an actual perfectoid coefficient category.

The executable part verifies the integral extra-degeneracy contraction for
arities one through four, through degree five: 6,688 identities all pass.
The same schema is preserved after every base change `Y->X`.

The category-valued descent equivalence is not inferred from those finite
identities.  It is an instance of Anschuetz--Mann's theorem that
`X |-> D^a_hat-solid(O_X^+)` is a hypercomplete `v`-sheaf of
infinity-categories on perfectoid spaces.  The theorem's separate affinoid
identification guard is retained exactly.  See
[Descent for solid quasi-coherent sheaves on perfectoid spaces](https://arxiv.org/abs/2403.01951).

The proof ledger therefore has three visibly different entries:

- locally proved: index incidence, identity comparisons, contraction, and
  base-change schema;
- imported under source hypotheses: category-valued `v`-descent; and
- not claimed: arbitrary-cover codiscreteness, a proof of the source theorem,
  unguarded affinoid algebra identification, or `Rlim`/totalization
  commutation.

## 2. Degree-sensitive reflective visibility

Ten frozen campaign archives were converted into 64 anonymous rows in eight
families.  The corpus retains degrees, maps, residuals, coefficients, horn
tests, guards, and exact booleans, while removing lineage names, paper nouns,
category names, intended conclusions, and promotion labels.

An eighteen-production grammar examined 21 candidates.  It retained both
derivations for every candidate, issued eighteen review requests, and made
zero promotions.  Three attractive but false compressions were already
rejected by the anonymous data:

1. zero homology does not select a unique ontology;
2. finite solvability does not erase a derived-limit residual; and
3. a constant observed invariant does not force acyclic comparison topology.

The highest-value surviving requests are:

- use the first surviving residual degree to prioritize a native cell one
  relative dimension higher;
- prove naturality of the residual triangle under comparison base change;
- keep a separate derived-limit coordinate after finite totalization;
- retain comparison topology hidden by observer quotients; and
- recognize coefficient-sensitive stabilizer information.

These are visibility results, not theorems.  Work 933 must restore the native
semantics, reconstruct every promoted claim independently, and release all
twenty withheld falsifiers.

No historical Work was replayed.

> **Freeze evidence, not ontology.**
