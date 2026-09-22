# Theory 237 — hierarchical search and exact projection residuals

Theory 237 implemented the planned four-level trajectory architecture: an
atlas-frontier selector, construction-shape predictor, local-rule reranker,
and route-value/checker-cost estimator, followed by hard verification and a
bounded exact Pareto oracle.  The evaluation is deliberately non-celebratory.
Under the same 256-check budget the hierarchy recovered 50 of 53 temporal
clients, versus 51 for the flat planner.  It did reduce mean recovered cost
from 3.47 to 3.16.  Shape prediction reached 91.8% accuracy and local-rule
top-five reached 91.1%, but those component scores did not yield a recovery
gain.

The reason is mathematically informative.  A state containing only a set of
type names and a target aliases constructions with different occurrence,
coefficient, branch, residual, tangent, and native-realization data.  On an
exact tangent hostile pair, any deterministic projected policy is correct on
at most one of two equally weighted states.  A ten-field rich-state schema
separates them and also distinguishes shared from unfolded EML occurrences.
The 24 exact optimizer results are therefore explicitly exact only on the
projected finite type-state graph.

The same lost-information law appeared independently in seven mathematical
lanes:

- the append automaton (R(2,4)) has exact resolvent amplification invisible
  to its characteristic roots;
- power dynamics extends to finite commutative monoids, while the
  noncommutative power map fails to be a homomorphism;
- derived (K(3)) base change retains a degree-one Tor class erased
  underivedly;
- the (U(\mathbb Z/27)\) congruence fibre yields an equivariant chain whose
  bouquet fold loses 80 occurrence labels;
- the Pascal response is a flat local system with characteristic-sensitive
  circle cohomology;
- spectral multiplicity transports while radius alone does not, and support
  topology alone does not determine gap;
- the literal (\mathfrak m^4) quotient is a Work2 native filler, whereas
  flexible strictification remains an equivalence with provenance debt.

This gives the campaign's central theorem-pattern:

> Across planning and mathematics, the useful invariant is the typed residual
> of projection.  Retaining occurrence, coefficient, branch, derived degree,
> multiplicity, operator weight, and native provenance turns similarities
> into exact statements or exact obstructions; erasing them produces false
> positives that a larger ranking model cannot repair.

The search grammar now contains 491 rules and produced 59 new routes, all
manually adjudicated.  Fourteen pinned corpus sources add guarded contacts
with factorization forests, weak proregularity, unitary disk-like categories,
spectral trickle-down, weighted compression, and negative native-fibre
theorems.  Twenty-one Lean theorems kernel-check the stable algebraic core.
Five benchmark obligations gained sharper local packets, but all fifteen hard
obligations remain open.  The prospective deck stays immutable and unscored;
reinforcement learning remains disabled.

Exact receipts and the complete successor list are in
[`theory237-synthesis.json`](theory237-synthesis.json).
