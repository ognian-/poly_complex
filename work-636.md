# Work 636 — Candidate-free secondary-fibre census

Work 636 freezes the campaign's discovery substrate before any cross-lineage
property is queried:

\[
\boxed{11\text{ typed families},\qquad11{,}119\text{ literal records}.}
\]

There is no candidate, score, target property, shared signature, or
cross-family filter in the census.  Literal objects retain their typed
namespaces; equal cardinalities do not merge them.

## Frozen families

| typed family | literal records |
|---|---:|
| (X_A) rank/Gamma group objects | 22 |
| (X_A) rank-one deck actions | 77 |
| (X_A) rank-one pinch quotients | 77 |
| ETP chain complexes | 944 |
| EML polynomial-jet objects | 1,100 |
| EML finite branch orders | 11 |
| arithmetic Gram rows | 510 |
| CRT chirality patterns | 62 |
| cyclic affine actions | 117 |
| finite character groups | 11 |
| finite binary weights | 8,188 |

Every family carries an independent digest.  The ETP records are regenerated
from the frozen rank-at-most-two matrix grammar; the other literal families
are copied from their already sealed evidence.  This is current campaign
enumeration, not replay of historical Works.

## Exact grammar boundary

The admitted objects are precisely:

- (X_A): (2\le N\le12), ranks one and two for Gamma orders, and every
  rank-one action (0\le a<N) for deck and pinch data;
- ETP: every composable (C_3\to C_2\to C_1) over (\mathbb F_2,\mathbb F_3)
  with each dimension one or two;
- EML jets: every degree-at-most-four polynomial over those two fields and
  truncation orders zero through three, plus branch orders two through twelve;
- Gram rows: every nonzero row in ([-6,6]^2) and ([-3,3]^3);
- CRT: every chiral/achiral pattern on one through five components;
- affine descent: every frozen cyclic action from Work 634;
- Fourier: every cyclic order two through twelve and every binary weight on it.

The named Hopf, (N=12), Work 618, and Work 621 controls are not members of
the discovery pool merely because they are memorable.  They may be applied
later as external controls after a property has selected a relation.

Work 633's exhaustive (2\times3) integer-matrix panel was added after the
Work 627 row grammar was frozen.  It remains valid mathematical evidence and
a useful nonclassification control, but it is deliberately excluded from
this tournament pool.  This freezes evidence without rewriting the charter.

## What has not happened yet

No record has been selected.  In particular, Work 636 does not ask which
families:

- have a nontrivial fibre;
- are torsors rather than homogeneous spaces;
- admit a symmetry quotient;
- have a nonzero character sector;
- share a derived complex;
- possess a metric or factorization separator.

Those are Work 637 queries.  Keeping that temporal separation makes the next
intersection genuinely property-defined instead of reverse engineered from a
favorite example.

The executable certificate is
[`apoly/secondary_fibre_census.py`](apoly/secondary_fibre_census.py), with the
literal archive in
[`evidence/secondary-fibre-census-v1.json`](evidence/secondary-fibre-census-v1.json).

> **Freeze evidence, not ontology.**

