# Work 718 — Reflection-augmented amplituhedron candidate search

Status: complete. Date: 2026-09-02.

The nine query shapes frozen in Work 705 have now been applied to the
candidate-blind Work 717 corpus.  The executable search is
[apoly/amplituhedron_reflective_candidates.py](apoly/amplituhedron_reflective_candidates.py),
with immutable output
[evidence/amplituhedron-reflective-candidates-v1.json](evidence/amplituhedron-reflective-candidates-v1.json).

This Work is deliberately a visibility layer, not a proof layer.  All eight
results remain `unverified`; the salience score is neither probability nor a
truth value, and no candidate is ingested automatically.

## Four strong triggers

The search exposed four relations worth independent reconstruction.

1. **Wall circuit / adjoint.**  For the active wall functions
   \(h_{01},h_{12},h_{23},h_{34}\) of the positive
   \(\mathcal A_{5,2,2}\) lift fiber, the oriented Hodge circuit is

   \[
   (300,150,-150,-300).
   \]

   Its two signed halves agree exactly with the canonical numerator:

   \[
   300h_{01}+150h_{12}
   =150h_{23}+300h_{34}
   =450(1-4a).
   \]

   Dividing by \(h_{01}h_{12}h_{23}h_{34}\) therefore exposes two
   candidate partial-fraction decompositions of the same canonical form.
   The important surprise is normalization: the raw maximal-minor circuit,
   not merely its primitive sign vector, recovers the numerator exactly.

2. **Secondary positive-factorization fiber.**  Every nonnegative
   representation of an inactive Plücker affine function by the four active
   walls lies in a point or interval directed by the same primitive circuit
   \((2,1,-1,-2)\).  The corpus contains four segments, two points, and ten
   endpoints.  The proposed interpretation is that interval endpoints are
   alternative positive factorizations and the interval is their relative
   fold.

3. **A bounded dimension bridge.**  In all five frozen fixtures,

   \[
   \dim\ker Z
   =\dim\ker W^{\mathsf T}
   =\deg N,
   \]

   where \(Z\) is the source-to-target map, \(W\) the active-wall matrix,
   and \(N\) the canonical numerator.  This is only a five-fixture
   conjecture until the checker establishes its precise scope.

4. **Canonical versus metric transport.**  The sampled projective charts
   suggest that the canonical Jacobian is the orientation-refined square
   root of the metric-volume distortion,

   \[
   \det(J^{\mathsf T}J)=(\det J)^2.
   \]

   This is expected determinant algebra; its possible value is as an exact
   adapter between the canonical and metric observers, not as a novel
   standalone theorem.

## Four controls that must not be promoted

The same search intentionally retained risky outputs:

- total lift-fiber dimension does **not** always equal numerator degree;
- the Hodge and simplex data have no native ETP proof interpretation yet;
- a common associahedral carrier does not make raw EML associative; and
- square shells and pentagon shells do not have the same next-cell behavior.

These are useful controls because they force the independent checker to
distinguish a real bridge from a shared vocabulary or a near match.

## Discovery boundary

The search imported no checker and replayed no historical builder.  It
consumed only the frozen charter and frozen relational corpus.  Its output
claims zero proofs and zero automatic ingestion.  Work 719 must reconstruct
the mathematics independently, including counterexamples and missing-map
verdicts, before any result can enter the theorem spine.

## Reproduction

    python -c \
      'import sys; sys.path.insert(0,"apoly"); import amplituhedron_reflective_candidates as m; print(m.self_check())'

Frozen report digest:

    ceb35be3d07bc034b6e5a4a1d3e3e29ad04e67714e94ef03752b0b79b1d3700b

> **Reflection raises visibility; proof decides ontology.**
