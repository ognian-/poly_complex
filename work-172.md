# Work 172 — token-preserving staircase chains

Status: complete.

Date: 2026-08-27.

Fourth work of the Witnessed Route / Cell Geometry campaign.

## 1. Outcome

Work 172 constructs the signed staircase chain

\[
\operatorname{Tri}(c)
=
\sum_{\pi\in S_q}
\operatorname{sgn}(\pi)
[v_\varnothing,v_{\pi(1)},\ldots,v_{\{0,\ldots,q-1\}}]_{c,\pi}
\tag{172.1}
\]

for a complete oriented Boolean \(q\)-cell.  It proves the local identity

\[
\partial_\Delta\operatorname{Tri}(c)
=
\operatorname{Tri}(\partial_\square c)
\tag{172.2}
\]

and verifies it through \(q=4\).  More importantly, the construction glues
over all 81 faces of the literal factor \(Q_4\) and every one of the 113
native Work-138 occurrence cells through \(P_4\).

No inverse, chain homotopy, or homology transport is claimed yet.

## 2. Token rule for a simplex face

A simplex basis occurrence retains:

\[
(\text{support-cell token};\text{ordered vertex-occurrence tokens}).
\tag{172.3}
\]

An internal face of a route simplex keeps the source \(q\)-cell as support.
An external face is retagged with the actual executed or skipped native
boundary-cell token.

This is the minimal rule that permits both required behaviors:

- adjacent routes share and cancel their common internal simplex face; and
- boundary simplices glue to the declared lower-dimensional cell without
  identifying unrelated equal displays.

The parent route token is not part of the shared face basis.  The root cell
and ordered vertex occurrences are.

## 3. Proof of the local identity

There are three kinds of simplicial boundary terms.

For an internal deletion \(1\le j\le q-1\), exchange the two route axes on
either side of the deleted vertex:

\[
\pi\longleftrightarrow \pi s_j.
\tag{172.4}
\]

The deleted ordered vertex sequence and source support token are identical,
while the permutation signs are opposite.  This is a fixed-point-free
involution, so every internal term cancels.

For deletion of the initial vertex, group routes by their first axis \(i\).
Deleting that vertex gives every staircase simplex of the executed face once,
with coefficient \((-1)^i\).

For deletion of the terminal vertex, group routes by their last axis \(i\).
Deleting that vertex gives every staircase simplex of the skipped face once,
with coefficient \(-(-1)^i\).

These are exactly the cubical boundary signs.  This proves (172.2) for every
complete Boolean cell; the finite execution checks the token and sign
implementation through four axes.

| \(q\) | top simplices | raw boundary terms | internal terms paired away | surviving external terms |
|---:|---:|---:|---:|---:|
| 0 | 1 | 0 | 0 | 0 |
| 1 | 1 | 2 | 0 | 2 |
| 2 | 2 | 6 | 2 | 4 |
| 3 | 6 | 24 | 12 | 12 |
| 4 | 24 | 120 | 72 | 48 |

All surviving coefficients are \(\pm1\).

## 4. Global factor \(Q_4\)

Each of four axes may be skipped, pending, or executed.  These
\(3^4=81\) canonical face records form the actual Work-170 factor cube:

| dimension | face cells |
|---:|---:|
| 0 | 16 |
| 1 | 32 |
| 2 | 24 |
| 3 | 8 |
| 4 | 1 |

Their staircase top chains contain 168 simplex occurrences.  Across all
faces:

| check | count |
|---|---:|
| cellwise chain identities | 81 |
| failures | 0 |
| raw simplex-boundary terms | 520 |
| nonzero boundary terms after cancellation | 304 |
| nonunit coefficients | 0 |
| canonical face-support tokens | 81 |

This is the first chain-level construction on the literal factor-normalization
carrier.  The ranks happen to match a standard \(Q_4\), but the carrier is
still the Work-159 defect correction complex, not Work 144's calibration.

## 5. Global occurrence gluing through \(P_4\)

For a Work-138 occurrence cell, zero-dimensional vertex tokens are the actual
native state-cell digests.  External staircase faces are retagged with the
native execute/delete target cell.  The Work-138 orientation transport is
therefore tested rather than replaced.

| complex | source cells | top simplex occurrences | displayed path classes | collision excess | raw boundary terms | nonzero terms | negative transports | failures |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| \(P_1\) | 1 | 1 | 1 | 0 | 0 | 0 | 0 | 0 |
| \(P_2\) | 3 | 3 | 3 | 0 | 2 | 2 | 0 | 0 |
| \(P_3\) | 14 | 17 | 14 | 3 | 30 | 24 | 0 | 0 |
| \(P_4\) | 95 | 208 | 100 | 108 | 644 | 386 | 7 | 0 |

The \(P_4\) result is the strongest check.  It simultaneously retains:

- all 208 simplex occurrence tokens;
- only 100 displayed path classes, so 108 genuine token collisions;
- seven nontrivial negative orientation transports; and
- the exact native boundary identity for all 95 cells.

Collapsing equal displayed paths or dropping transport signs would destroy
this result.

## 6. What has and has not crossed the bridge

The campaign now has a literal chain map on generators:

\[
C_*^{\square}
\xrightarrow{\operatorname{Tri}}
C_*^{\Delta,\mathrm{tok}}.
\tag{172.5}
\]

The source is the factor face complex or the occurrence complex.  The target
is, so far, the tokenized simplex span generated by the staircase images and
their faces.  Work 172 establishes that the map respects boundaries.

It has not yet assembled the entire target chain basis independently, nor
constructed a collapse map, inverse, or chain homotopy.  Consequently a
chain-map result is promoted, while a homology-equivalence result is deferred.

## 7. Independent reconstruction

The clean reviewer implements separate sparse-chain arithmetic and rebuilds
the local involution counts, all factor face identities, all occurrence
boundary identities, the 108 \(P_4\) display collisions, and seven negative
transports.  It does not import Work-172 production.  Twenty public
projections agree.

| review layer | digest |
|---|---|
| clean | 3b5d83eb17c42b394646c539427337ffdaafd774386fa6469de9de42318fb6b2 |
| public | 6a3136ac0bf901a8ed16adcb7ca8eafe519a49982a12a143039492ac9e1109f9 |
| combined | 42056ce6fd9acac7a67d8090ead0335c39f74a2c9105a70778ee13645c762916 |

| frozen source | SHA-256 |
|---|---|
| production | 3a5f085654e1c23a791a6c0d1f29fa8ec35873b2bbfdbbd390808e80ed09f3c4 |
| review | 810b9cbb9fb11326c6998c77e5124b621cab5e6a91101376b73aba0e77560a51 |
| gate | 45943c07d918e87c6aeb4364d46fc08e5cecceea0b8223563c967e98c16e6928 |

Production identifier:

    Coh_poly/work172-staircase-route-chains/v1

Production digest:

    659686ae59daded3f18c30590bafae8004376a28985757d66cdb057cf0c27d0a

Release result:

    RESULT: 95 passed, 0 failed; 21 attacks rejected

No predecessor experiment is replayed.

## 8. Retained boundary

Work 172 does not claim:

- a staircase for a cell without a complete Boolean corner table;
- that cancelling simplex faces identifies their parent route occurrences;
- external gluing from equal vertex strings without native face maps;
- identification of the factor carrier with Work 144's \(Q_4\);
- naturality with the partition-forest presentation;
- a staircase inverse or chain homotopy;
- a homology isomorphism or transport of the \(P_4\) order-two class;
- a full route or Čech chain complex;
- metric, Hodge, indexed-family, or HDAG compatibility;
- factorial materialization of symbolic families;
- a joint source cell inferred from pairwise squares; or
- a global path fibration or route-cell ontology.

## 9. Next construction

Work 173 can now assemble the complete tokenized simplicial carrier, search
for a collapse or chain-homotopy inverse, and compute its integral homology.
The decisive test is whether the \(P_4\) order-two class survives literally,
or whether a precise missing basis, inverse, or gluing obligation blocks the
transport.
