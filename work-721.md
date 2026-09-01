# Work 721 — Theory 49 publication and amplituhedron observer atlas

Status: complete. Date: 2026-09-02.

The reflection-augmented amplituhedron campaign is now published as
[theory-49.md](theory-49.md), with machine-readable ledger
[theorem-ledger-49.json](theorem-ledger-49.json) and compact comparison guide
[amplituhedron-observer-atlas.md](amplituhedron-observer-atlas.md).
The publication checker is
[apoly/amplituhedron_campaign_theorem.py](apoly/amplituhedron_campaign_theorem.py),
with archive
[evidence/amplituhedron-campaign-theorem-v1.json](evidence/amplituhedron-campaign-theorem-v1.json).

## Promoted theory

Theory 49 promotes a typed positive-fold packet:

\[
(\text{positive source}\to\text{target},
\text{lift fiber},\text{source chains},\Omega,
\text{Hodge circuits},\text{metric residual},\text{gates}).
\]

Its strongest new generic statement is the quadrilateral wall-circuit
theorem: the two signed halves of the raw maximal-minor circuit are exactly
the canonically normalized adjoint, and hence the two canonical
partial-fraction decompositions.

The selected \(\mathcal A_{5,2,2}\) fixture adds the factorization result:
the primitive wall circuit also directs all positive certificate fibers of
the inactive Plücker functions.  Four are intervals whose endpoints are
alternative positive factorizations; two are rigid points.  Canonical
triangulation and positive redundancy proof are therefore two releases of
one wall-relation line.

## Unified consequence

The campaign now gives one concrete complex on which the principal lineages
meet without becoming identical:

- the poly sector supplies canonical forms and physical boundary poles;
- the fold sector supplies target equality with retained lift and proof
  fibers;
- factorization supplies wall products, adjoints, and positive certificate
  alternatives;
- Work2 topology supplies tetrahedral and \(4\)-simplex witnesses;
- object-per-dimension supplies the relative attachment grading;
- metric geometry supplies Hodge projectors and distortion residuals;
- EML supplies a sharp nonassociative control; and
- ETP remains a visible but still untyped route.

The source circuit and wall circuit are explicitly kept apart.  Their
commonality is maximal-minor/Hodge construction, not literal identity.

## Publication boundary

The ledger contains 36 records:

- 35 scoped, promoted, or independently verified records; and
- one open higher-corank frontier.

The publication consumes all 16 campaign archives and their 316 passing
checks.  It also freezes ten forbidden extensions with explicit reopening
conditions.  In particular, it does not promote the five-fixture dimension
bridge to all amplituhedra, does not equate total lift dimension with
adjoint degree, and does not use common associahedral incidence as an EML or
ETP semantic adapter.

The existing living syntheses now carry dedicated post-campaign sections:

- `typed-complex.md` records the positive packet and relative-degree laws;
- `operation-fold-geometry.md` records lift, chain, wall, and metric folds;
  and
- `distortion-associahedral-atlas.md` records the new amplituhedron adapter.

## Next mathematical opening

The quadrilateral theorem identifies the successor precisely.  A pentagon
has a two-dimensional wall-relation space and a degree-two adjoint, so a
single linear circuit cannot suffice.  The next campaign should construct a
degree-\(r\) adjoint from an \(r\)-dimensional relation space, while testing
whether its positive certificate polytope is a secondary-complex shadow.
That is a creative higher-corank problem, not a request to increase a
completion score.

## Reproduction

    python -c \
      'import sys; sys.path.insert(0,"apoly"); import amplituhedron_campaign_theorem as m; print(m.self_check())'

Frozen report digest:

    61cdf96b44cb27d5090630af3aa2a23719accf1233f8ae294f8842e418dbbfa1

> **Freeze evidence, not ontology.**
