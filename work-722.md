# Work 722 — Read-only seal of the amplituhedron campaign

Status: complete. Date: 2026-09-02.

The reflection-augmented amplituhedron campaign is sealed by
[apoly/amplituhedron_campaign_capstone.py](apoly/amplituhedron_campaign_capstone.py)
and
[evidence/amplituhedron-campaign-capstone-v1.json](evidence/amplituhedron-campaign-capstone-v1.json).

The capstone imports no campaign implementation and calls no builder.  It
reads frozen JSON and publication files only, recomputes every archive
digest, resolves every ledger dependency, and audits its own source as
read-only standard-library code.

## Sealed surface

\[
\boxed{
17\text{ Works},\quad
17\text{ archives},\quad
339\text{ passing archive checks},\quad
36\text{ theorem records}.}
\]

Of the ledger records, 35 are scoped, promoted, or independently verified.
One is deliberately open: construction of a higher-degree canonical adjoint
from a higher-dimensional wall-relation space.

The reflective boundary is also sealed:

- eight candidates were surfaced without proof or automatic ingestion;
- an external reconstruction promoted four, rejected three, and deferred
  one;
- fourteen adversarial mutations were caught;
- five legal metamorphic changes survived; and
- twelve algebraic statements form the Lean spine.

## Final campaign result

The campaign did more than attach amplituhedron vocabulary to the framework.
It produced a new generic theorem:

> For a positively oriented convex quadrilateral, the two signed halves of
> the raw maximal-minor circuit of its wall matrix are exactly its
> canonically normalized adjoint and hence its two triangulation
> partial-fraction decompositions.

In the exact \(\mathcal A_{5,2,2}\) fiber, the same primitive wall relation
also directs the positive coefficient fibers of inactive Plücker functions.
Their endpoints are alternative positive factorizations.  This connects
canonical form, positive factorization, Hodge relations, fold fibers, and
proof provenance on one complex while retaining their types.

The higher source geometry is equally concrete: every polygon flip is a
tetrahedron boundary, squares cancel, and pentagons retain a source
\(4\)-simplex.  Canonical/projective transport remains separate from affine
and metric transport, with orientation identified as the residual lost by
metric volume.

## Preserved opening

The next frontier is not “more of the same” and is not included in this
seal.  A pentagon has relation-space dimension two and adjoint degree two,
so the successful corank-one formula demands a higher relation object.  The
natural successor is to test exterior powers, compound minors, and secondary
positive certificate complexes as constructors of higher-degree adjoints.

The native ETP map and guarded EML macro route also remain open.  Their
absence is recorded as a typed boundary, not a permanent rejection.

## Reproduction

    python -c \
      'import sys; sys.path.insert(0,"apoly"); import amplituhedron_campaign_capstone as m; print(m.self_check())'

Frozen report digest:

    c611d79adb9487ead4eb87cfea182164dcdfa3f2d7a22aa5fec0afb826f5b81e

> **Freeze evidence, not ontology.**
