# Work 178 — dependency-ideal geometry across HDAG, EML, ETP, rank skips, and factor graphs

Status: complete.

Date: 2026-08-27.

Tenth work of the Witnessed Route / Cell Geometry campaign.

## 1. Outcome

Work 178 finds a concrete common construction that is narrower than a global
ontology and richer than a shared vocabulary.

Let \(P\) be a finite dependency poset.  Its partial execution states are the
order ideals

\[
J(P)=\{I\subseteq P:\;y\in I,\ x<y\Rightarrow x\in I\}.
\tag{178.1}
\]

Complete execution lineages are exactly the maximal chains of \(J(P)\), or
equivalently the linear extensions of \(P\).  At a state \(I\), let

\[
E(I)=\min(P\setminus I)
\tag{178.2}
\]

be the concurrently enabled events.  Every subset \(A\subseteq E(I)\)
spans the Boolean interval

\[
[I,I\cup A]\cong Q_{|A|}.
\tag{178.3}
\]

Thus a dependency poset canonically gives a cubical *schedule/state complex*.
A semantic route-cell realization needs one more hypothesis: pure,
path-independent state data at every ideal.  A proof-comparison cell remains
another separately supplied layer.

This one construction lands literally in five previously adjacent lines:

```text
HDAG complete lineages        maximal chains / linear extensions
EML tree and DAG schedules    order ideals of operation dependencies
ETP Peiffer siblings          a fork/join dependency square
rank-skip repair              a staged chain with no concurrency
factor-graph contraction      order ideals after a plan is chosen
```

## 2. Read-only HDAG cut

The three external papers remain byte-for-byte pinned and were not modified:

```text
3471b905651e29fdcb08fde1ad5d4d685cc29abcc8a4d1170076ee4e3f029ea5  paper1.tex
6e052440b118e64276a328769d7fd50ea3b6083a7a461a8cd435ebeed6da65b3  paper2.tex
39d05dd57cf1c16c6872b910fd3eaa8fa42fda6bb30697ca145bb22e5e7293bc  paper3_preview.tex
```

Seven exact anchors retain the pairwise/joint obstruction, fingerprint
sufficiency, path exactness, route-versus-complete-history distinction,
complete lineage, partition--forest complex, and Cech/state-fiber separation.
No paper enumeration is replayed.

## 3. Generic finite theorem screen

Every transitively closed relation contained in the natural order on
\(0,\ldots,q-1\) was enumerated through \(q=4\).  This gives the naturally
labelled poset census

\[
(1,1,2,7,40).
\tag{178.4}
\]

Across all 51 posets:

```text
order ideals                            407
linear extensions / maximal routes     285
adjacent-swap route edges               299
maximal-chain checks                    285 / 0 failures
swap-square checks                      299 / 0 failures
route-connectivity failures               0
Euler-one screens failing                 0
Boolean iff antichain checks             51 / 0 failures
maximum observed concurrency              4
```

The exhaustive statement is only about this bounded naturally labelled
panel.  The maximal-chain bijection and enabled-event Boolean interval are
generic definitions.  Euler characteristic one is retained as a screen, not
as a substitute for a homotopy proof.

The antichain case has no dependencies, so

\[
J(P)=2^P=Q_q,
\tag{178.5}
\]

and Work 170's full route cell is recovered.  General posets constrain the
cube rather than destroying the route construction.

## 4. One HDAG fixture, three different complexes

Take three independent, occurrence-labelled events.  Their dependency poset
is the three-element antichain.  The ideal-state complex is Q3:

\[
(c_0,c_1,c_2,c_3)=(8,12,6,1).
\tag{178.6}
\]

Its six complete lineages are the six permutations of the events.  Adjacent
incomparable swaps give the six edges of the route-dual hexagon.

All six lineages have the same final semantic realization, so their
kernel-pair Cech component is instead

\[
\Delta^5,
\tag{178.7}
\]

with six vertices and fifteen edges.

The same bounded data therefore carries three distinct structures:

| layer | vertices | edges | higher shape |
|---|---:|---:|---|
| ideal-state complex | 8 | 12 | six squares and one cube |
| route dual | 6 | 6 | one hexagon |
| endpoint Cech | 6 | 15 | full 5-simplex |

Routes are not state corners, and common-endpoint Cech comparison is not
route-dual adjacency.  Deleting one observed lineage leaves five of six;
without the dependency poset or an independent completeness certificate, the
missing route is not inferred.

This is the first fixture in which complete lineage, state geometry, route
duality, and quotient coherence coexist on one typed record without being
identified.

## 5. EML sharing is a geometry-collapsing fold

Consider the strict-real EML computation

\[
u=E(x,1),\qquad z=E(u,u).
\tag{178.8}
\]

There are two representations.

### Expanded occurrence tree

The two occurrences \(u_L,u_R\) are computed separately before \(z\):

\[
u_L,u_R<z.
\tag{178.9}
\]

Its ideal complex has profile

\[
(5,5,1),
\tag{178.10}
\]

two complete schedules, and one Q2 scheduling cell.

### Shared DAG

The subexpression is computed once:

\[
u<z.
\tag{178.11}
\]

Its profile is

\[
(3,2),
\tag{178.12}
\]

with one schedule and no Q2 cell.

Both literal Work-127 terms have three tree gates and two structurally
hash-consed EML roots.  Their identity-sensitive operation DAGs have three
and two nodes respectively.  They agree on five safe-real inputs; a raw EML
node with negative right input is rejected by the log-domain guard.

The fold

\[
u_L,u_R\longmapsto u,qquad z\longmapsto z
\tag{178.13}
\]

maps five ideals onto three with fiber sizes \((1,1,3)\), sends both expanded
lineages to the one DAG lineage, and collapses the Q2 schedule cell.  It is a
literal semantic-preserving geometric morphism, but not a geometric
isomorphism.

This supplies a precise answer to what sharing does: it can reduce not only
gate count but concurrency geometry.  The result is safe-real only; complex
branch and monodromy data are not transported.

## 6. ETP paths have schedule cells without proof cells

Work 126 retains two four-step E46 Peiffer paths.  Their event dependencies
are

\[
\text{prefix}<\{\text{left},\text{right}\}<\text{suffix}.
\tag{178.14}
\]

The six ideal states are

```text
x*(y*z)
(x*y)*(y*z)
(y*x)*(y*z)        (x*y)*(z*y)
(y*x)*(z*y)
(x*y)*z.
```

The middle left/right rewrites are independent.  Their two orders are the
two maximal lineages of a profile

\[
(6,6,1).
\tag{178.15}
\]

Work 178 therefore supplies a literal *dependency-state* square.  Work 126
still supplies no proof-comparison 2-cell between the Peiffer paths, and its
one-step direct E46 path remains uncompared with either four-step path.

This distinction is productive:

\[
\boxed{
\text{commuting execution square}
\ne
\text{supplied proof-comparison cell}.}
\tag{178.16}
\]

The selected ETP implication graph is also not treated as the state complex.
Its edges are semantic implications with proof paths, not dependency
incidences among one computation's partial states.

## 7. Rank skips measure missing staging, not hidden concurrency

The Work-129 direct skip is the nonzero matrix

\[
J=[1].
\tag{178.17}
\]

Two consecutive chain differentials compose to zero, so \(J\) cannot be
their composite.  A one-phantom attempt still has nonzero square \([1]\) and
fails.

The four-coordinate repair inserts

```text
W, p+, p-, Ybar
```

and realizes the semantic triangle

\[
J=\rho\,\widetilde d_2\,\ell.
\tag{178.18}
\]

As an execution dependency it is the chain

\[
\ell<\widetilde d_2<\rho,
\tag{178.19}
\]

whose ideal profile is \((4,3)\), with one lineage and no concurrency cell.
The readout \(\rho\) remains a semantic readout, not a chain differential,
and the repair still has no geometric rank.

Rank-skip repair can therefore supply missing *stages* without producing a
Boolean route fiber.  Rank skip and concurrency are independent phenomena.

## 8. Factor graphs acquire route geometry only after planning

The raw Work-151 factor graph is an unordered relation network.  It does not
choose its own contraction schedule.  Four declared pure plans give:

| representation | dependency shape | ideal-cell profile | routes |
|---|---|---:|---:|
| factored | `ADD < MUL` | \((3,2)\) | 1 |
| distributed shared | `MUL_L,MUL_R < ADD` | \((5,5,1)\) | 2 |
| distributed fresh | `MUL_L,MUL_R < ADD` | \((5,5,1)\) | 2 |
| explicit COPY | `COPY < {MUL_L,MUL_R} < ADD` | \((6,6,1)\) | 2 |

All 27 distributivity boundary checks and all 54 two-schedule evaluations
pass over F3.  Shared and raw-fresh plans have identical dependency geometry,
but their semantic interfaces differ.  Across 81 raw-fresh assignments,
naïve left and right projections each fail 36 times; the 27-point diagonal
is the exact shared fiber.

Hence

\[
\boxed{
\text{same dependency complex}
\not\Rightarrow
\text{same boundary semantics}.}
\tag{178.20}
\]

The diagonal/COPY relation remains the semantic adapter.

## 9. Geometry-preserving maps across representations

Three explicit event maps preserve and reflect order, induce ideal
bijections, preserve cube profiles, and preserve route counts:

1. the independent HDAG fixture to generic Boolean Q3;
2. the expanded EML occurrence tree to the shared arithmetic factor plan;
3. the ETP Peiffer fork/join to the explicit-COPY factor plan.

Only the first carries a semantic state adapter.  The latter two are genuine
geometric isomorphisms of dependency complexes with deliberately absent
semantic arrows.

This is a useful form of cross-lineage unification:

\[
\boxed{
\text{representations can share execution geometry
without sharing operations or denotations}.}
\tag{178.21}
\]

Conversely, the EML tree-to-DAG map shares denotation but collapses geometry.
The two directions together show why a global theory needs both semantic and
geometric map fields.

## 10. Transfer ledger

Thirteen decisions are retained:

```text
instantiated  10
guarded        2
obstructed     1
```

The instantiated rows cover the order-ideal core, HDAG Q3 and Cech layers,
EML DAG and sharing fold, ETP Peiffer square, staged rank repair, factor
plans, diagonal freshness, and cross-sector geometry maps.

The guarded rows are:

- ETP implication graph to state complex: no dependency adapter; and
- arbitrary DAG to semantic route cells: purity/path-independence absent.

The obstructed row is the nonzero direct rank skip as consecutive chain
differentials.

## 11. Independent reconstruction

The clean reviewer independently enumerates all 51 bounded posets, 407
ideals, 285 routes, and 299 swap edges; reconstructs every sector profile;
recomputes the F3 factor screens; and compares ten public surfaces.  It does
not import production until after its clean record is sealed.

```text
production digest  5c231c6fe6866bc23de3933071e7d1a5592b43e6ed97b5ef63f02f04ad0e2c30
clean digest       cce8b3f0946cb0c9938ed19ce3a43e0044b92f65d15113ef0c9710cd7c093fd7
public digest      6340d7a9115f990da37be13049b53e60d496bedece109bbd4f19869d22cf90cb
combined digest    702b63ed72a2a6a3ed0e30b351103a8a47c35a365c63fba3edc92ffa88e939d4
new checks         994
new failures       0
focused attacks    23
```

Predecessor experiments and paper enumerations are not replayed.

## 12. What is frozen—and what remains open

Frozen evidence:

- dependency ideals organize partial states and complete lineages;
- enabled incomparable events provide literal Boolean intervals;
- the antichain case recovers the Work-170 route cell;
- pure EML and chosen factor plans instantiate the construction;
- sharing can collapse dependency geometry while preserving value;
- ETP schedule coherence and proof coherence are distinct;
- rank repair supplies staging but not concurrency; and
- cross-sector dependency geometry can be isomorphic without a semantic map.

Not frozen as ontology:

- arbitrary DAGs are not presumed pure or path-independent;
- incomplete lineage samples are not completed by wishful inference;
- state, route-dual, and Cech complexes remain distinct;
- semantic equality is not inferred from geometric isomorphism;
- proof cells are not inferred from commuting schedules;
- factor graphs require chosen plans;
- rank readouts are not silently made differentials; and
- safe-real EML does not settle complex branching.

Work 179 can now ask a sharp promotion question: which exact hypotheses of
the dependency-ideal construction recur in both the HDAG/EML and
factor/route sectors, and which parts merit a formal generic theorem without
bundling semantics, proof cells, or topology into the poset itself?
