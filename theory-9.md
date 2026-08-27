# Arithmetic Polyhedral Complexes — Witnessed Route and State Geometry

## Post–Work-180 successor theory

## Abstract

This document succeeds theory-8.md and records the Witnessed Route / Cell
Geometry campaign of Works 169–180.

Theory 8 organized arrangement-rich realizations over a typed semantic
release

\[
q:R\longrightarrow S
\]

and kept fibers, sections, comparison cells, state topology, metrics, and
indexed structure separate. Theory 9 resolves one of its central open
bridges: how complete execution lineages, partial states, local concurrency,
triangulations, dual rewrite geometry, and integral topology can coexist over
that release without being identified.

The common finite construction begins with a dependency poset \(P\). Its
order ideals form the state space \(J(P)\), its linear extensions are complete
lineages, and the concurrently enabled events at an ideal span a Boolean
cell. In the free \(q\)-event antichain this is the full cube \(Q_q\), with

\[
2^q\text{ corners}
\qquad\text{and}\qquad
q!\text{ maximal monotone routes}.
\]

The prefix staircase has one oriented simplex per route. Adjacent event swaps
are exactly shared internal facets, producing a permutohedral route dual.
With occurrence tokens and incidence signs retained, the staircase map is an
integral chain equivalence on the supplied carriers and preserves the
order-two \(P_4\) class. Endpoint Čech comparison remains a different layer,
as do proof comparisons, analytic branches, metrics, and physical schedules.

The resulting synthesis is

\[
\boxed{
\begin{array}{c}
\text{proof-relevant realization }R\xrightarrow{q}\text{ semantic interface }S\\[1mm]
+\ \text{dependency-indexed pure state diagram }X:J(P)\to\mathcal C\\[1mm]
+\ \text{route/staircase/dual geometry of enabled Boolean cells}\\[1mm]
+\ \text{optional witnessed Čech, chain, metric, branch, and index layers}.
\end{array}}
\tag{9.1}
\]

This is materially closer to a global theory: one exact state/lineage
construction now crosses polynomial occurrence cells, factor plans, EML
DAGs, ETP Peiffer schedules, and HDAG complete lineages. It remains a typed
common kernel rather than a claim that those sectors have identical
semantics.

The governing rule remains:

> **Freeze evidence, not ontology.**

---

## 1. Immutable predecessor boundary

The immediate predecessor surfaces remain byte-for-byte frozen:

~~~text
theory-8.md
  sha256 b1a435764c06b718d41799791f8ac9947dd7f3b268a736c4ed8412df4d523e20

theorem-ledger-8.json
  sha256 b821e504c6c073c488e8226394feb3c064acd3285c726c430ab79484ebe7f5c0
~~~

Theory 9 imports the release calculus of Theory 8 without rewriting it. In
particular, it retains:

* the dependent-fiber equivalence of every typed release;
* optional faithful cores and product coordinates;
* the distinction between commuting and Cartesian squares;
* local branch descent and its obstruction;
* supplied kernel-pair Čech comparison cells;
* independent state, metric, and virtual-index layers;
* the Work2/current coefficient cospan and integral colored-\(P_4\) bridge;
  and
* the absence of a fixed object-per-dimension ontology or final global
  categorical name.

The new evidence begins with the Work-169 route-cell charter and ends with
Work 179's exact-first promotion. Work 180 is a read-only synthesis.

## 2. Campaign map

| Work | Construction | Earned result |
|---:|---|---|
| 169 | typed charter | route cells, occurrence tokens, endpoint releases, optional layers, and four load-bearing controls |
| 170 | Boolean route core | \(2^q\) corners, \(q!\) routes, typed faces, endpoints, symmetry, and token retention through \(q=4\) |
| 171 | route dual | adjacent-swap permutohedral witnesses, actual higher cells, and pairwise-squares/no-cube control |
| 172 | signed staircase | token-preserving prefix triangulation and \(\partial T=T\partial\), locally and on factor/P4 carriers |
| 173 | integral equivalence | explicit \(T,R,H\), integral homology preservation, and retained \(P_4\cong\mathbb Z/2\) torsion |
| 174 | witnessed Čech | source-labelled comparison complexes, forgetful maps, missing-joint fibers, and state/Čech separation |
| 175 | naturality | positive typed transports plus minimal insertion, sign, and Hodge failures |
| 176 | geometry | orthoscheme, cubical, Kendall, Čech, and Hodge measurements with explicit carrier boundaries |
| 177 | indexed lift | symbolic pointwise route families, lazy observation, reindexing, tiling, legality guards, and block energy |
| 178 | cross-lineage transfer | order-ideal geometry for HDAG, EML, ETP, rank-skip, and factor fixtures |
| 179 | promotion | eight generic theorems, two generic negative boundaries, and nine adversarial counterexamples |
| 180 | synthesis | Theory/Ledger 9, additive integration, and a read-only campaign capstone |

The campaign contains sealed production reports, independent reconstructions,
adversarial release gates, and proportionate formal proofs. Its capstone pins
rather than replays them.

## 3. The route cell

### 3.1 Required data

A Boolean route cell of dimension \(q\) has:

1. a source-cell occurrence token \(c\);
2. a finite occurrence-axis type \(A_c\), with \(|A_c|=q\);
3. a typed corner \(x_U\) for every \(U\subseteq A_c\);
4. supplied face restrictions for executing or skipping an axis;
5. pure, path-independent corner semantics; and
6. route tokens that retain \(c\) and a total ordering of \(A_c\).

The occurrence token is essential. Equal displayed paths can arise from
different source cells or route occurrences and cannot serve as chain basis
identifiers.

### 3.2 Corners and routes

Every corner is a subset of axes, so

\[
|Q_c^{(0)}|=2^q.
\tag{9.2}
\]

A maximal monotone route executes each axis once. Thus

\[
\operatorname{Route}(c)\cong\operatorname{Perm}(A_c),
\qquad
|\operatorname{Route}(c)|=q!.
\tag{9.3}
\]

For a route \(\pi\), its prefix states are

\[
U_k(\pi)=\{\pi_1,\ldots,\pi_k\},
\qquad 0\le k\le q.
\tag{9.4}
\]

All routes have common endpoints \(x_\varnothing\) and \(x_{A_c}\), while
their internal state sequence retains execution order.

### 3.3 What a route is not

A route is not:

* one corner of the source cube;
* one endpoint-equality edge in a Čech nerve;
* automatically a proof derivation;
* a physical schedule before a dependence and arithmetic model is declared;
* an analytic branch; or
* an intrinsic geodesic independent of metric choice.

These distinctions account for most otherwise tempting false transfers.

## 4. Staircase and permutohedral duality

Each permutation determines the prefix simplex

\[
\sigma_\pi=
[x_\varnothing,x_{U_1(\pi)},\ldots,x_{A_c}].
\tag{9.5}
\]

The \(q!\) simplices form the standard staircase subdivision of the supplied
Boolean cell. Every simplex contains the long diagonal

\[
[x_\varnothing,x_{A_c}].
\tag{9.6}
\]

Two route simplices share an internal facet exactly when their permutations
differ by one adjacent transposition. The internal dual graph is therefore
the adjacent-transposition Cayley graph of \(S_q\), and the supplied higher
dual cells form the permutohedron through the tested range.

For \(q=0,1,2,3,4\), the route counts and dual edge counts are

\[
(1,1,2,6,24),
\qquad
(0,0,1,6,36).
\tag{9.7}
\]

The corresponding permutohedral face vectors are

\[
(1),\ (1),\ (2,1),\ (6,6,1),\ (24,36,14,1).
\tag{9.8}
\]

The dual filler is justified by the source Boolean cell. Work 171's open
hexagon control has the same local swap boundary and no admitted 2-cell.

## 5. Signed integral staircase transfer

Orient the axis type. The fundamental staircase chain is

\[
T(c)=\sum_{\pi\in S_q}
\operatorname{sgn}(\pi)\,\sigma_\pi.
\tag{9.9}
\]

Deleting an internal prefix vertex pairs a route with its adjacent-swap
partner. Their permutation signs are opposite, so internal facets cancel.
Deleting the first or last vertex lands on an executed or skipped cubical
face with the appropriate incidence sign. Therefore

\[
\boxed{\partial T(c)=T(\partial c).}
\tag{9.10}
\]

The statement is local for every supplied oriented Boolean cell and global
when native face tokens and signs glue. It was checked on all 81 faces of
factor Q4 and all 113 occurrence cells through \(P_4\). Seven nontrivial
orientation transports in \(P_4\) are retained rather than normalized away.

The unsigned internal residual counts for Q2, Q3, and Q4 are

\[
(1,6,36),
\tag{9.11}
\]

whereas every signed internal residual is zero.

## 6. Integral chain equivalence and torsion

Work 173 constructs an integral carrier subdivision with maps

\[
T:C_*(K)\longrightarrow C_*(\operatorname{Stair}K),
\qquad
R:C_*(\operatorname{Stair}K)\longrightarrow C_*(K)
\tag{9.12}
\]

and a carrier homotopy \(H\) such that

\[
RT=1,
\qquad
TR-1=\partial H+H\partial.
\tag{9.13}
\]

Hence \(T\) and \(R\) induce inverse maps on integral homology. This is not an
inference from matching Betti numbers; the maps and identities are explicit.

The distinction matters at \(P_4\). Its rational Hodge nullities are

\[
(1,0,0,0),
\tag{9.14}
\]

while its mod-two Betti vector is

\[
(1,0,1,1)
\tag{9.15}
\]

and the named degree-two class has order two. The integral staircase model
retains that class. Rational Hodge theory and route-endpoint Čech
contractibility do not detect it.

## 7. Three comparison geometries

One source can support at least three distinct higher structures.

### 7.1 State geometry

Corners are partial execution states and faces record compatible collections
of independent executions. For the three-event antichain this is Q3:

\[
(c_0,c_1,c_2,c_3)=(8,12,6,1).
\tag{9.16}
\]

### 7.2 Route-dual geometry

Vertices are complete routes. Edges compare adjacent swaps, and higher cells
record their coherence. The Q3 dual is a hexagon with six vertices and six
edges.

### 7.3 Endpoint Čech geometry

Vertices are route occurrences over a common endpoint. If all six Q3 routes
release to the same endpoint, the full kernel-pair component is

\[
\Delta^5,
\tag{9.17}
\]

with six vertices and fifteen edges.

The three structures have different populations and incidence, despite
sharing a source and endpoint. A witness-labelled Čech complex can sit
between route provenance and the full endpoint nerve, but its simplices
require one joint source witness. Pairwise witnesses do not infer that joint
source.

## 8. Dependency-ideal geometry

Let \(P\) be a finite dependency poset. Its order ideals are

\[
J(P)=\{I\subseteq P:\ y\in I,\ x<y\Rightarrow x\in I\}.
\tag{9.18}
\]

At \(I\), the enabled events are the minimal remaining elements

\[
E(I)=\min(P\setminus I).
\tag{9.19}
\]

Every \(A\subseteq E(I)\) gives a Boolean interval

\[
[I,I\cup A]\cong Q_{|A|}.
\tag{9.20}
\]

Maximal chains in \(J(P)\) are exactly the linear extensions of \(P\). Two
linear extensions differ by a route-dual edge when they swap adjacent
incomparable events.

The poset alone gives combinatorial schedule geometry. To obtain semantic
state geometry, assign a pure state \(X_I\) to every ideal and require enabled
updates to be path-independent. Equivalently, the Boolean intervals must map
to commuting state diagrams. Proof comparison cells remain separately
supplied.

The finite naturally-labelled census through four events found:

~~~text
posets                         51
order ideals                  407
linear extensions             285
adjacent-swap edges           299
square failures                 0
route-connectivity failures     0.
~~~

The bounded census is evidence; the order-ideal, maximal-chain, and enabled
interval statements are generic.

## 9. Sharing as a geometric quotient

The EML fixture

\[
u=E(x,1),
\qquad
z=E(u,u)
\tag{9.21}
\]

has two dependency realizations.

The expanded occurrence tree computes \(u_L\) and \(u_R\) independently
before \(z\). Its ideal profile is

\[
(5,5,1),
\tag{9.22}
\]

with two complete routes and one Q2 scheduling cell. The shared DAG computes
\(u\) once, has profile

\[
(3,2),
\tag{9.23}
\]

and has one route.

The semantic fold

\[
u_L,u_R\longmapsto u
\tag{9.24}
\]

maps five ideals onto three with fiber sizes \((1,1,3)\), sends two lineages
to one, and collapses the scheduling square. Sharing is therefore a
semantic-preserving geometric quotient in this safe-real fixture, not a
geometric isomorphism.

Complex branch data is not part of this adapter. Retaining the same real
values does not justify erasing log sheets, domains, or monodromy.

## 10. ETP and proof relevance

The Work-126 Peiffer fixture has dependency shape

\[
\text{prefix}<\{\text{left},\text{right}\}<\text{suffix}.
\tag{9.25}
\]

Its ideal complex has profile \((6,6,1)\) and two complete schedules. The
middle executions commute as a state square.

That square is not a proof-comparison 2-cell. Work 126 supplies two proof
paths but no constructor comparing them, and its direct path remains another
unconnected derivation. This is the exact point at which schedule geometry
and ETP higher proof structure diverge.

The result is positive: ETP admits the dependency-state construction. It is
also a boundary: proof coherence requires a further proof-relevant layer.

## 11. Factorization and contraction plans

Factor graphs do not determine one execution geometry before a plan is
chosen. The factored, shared, fresh, and explicit-COPY plans have different
dependency profiles even when a common boundary tensor is available.

For the distributive boundary

\[
x(y+z)=xy+xz,
\tag{9.26}
\]

the factored plan is a chain, while the shared and fresh expanded plans have a
V-shaped dependency square. Explicit COPY adds a fork/join stage. All valid
selected plans agree on the declared diagonal boundary, but raw fresh
assignments fail either projection in 36 of 81 cases.

Thus

\[
\boxed{
\text{factor semantics}
\ +\
\text{chosen contraction/decomposition plan}
\ \Rightarrow\
\text{route geometry}.}
\tag{9.27}
\]

The graph alone supplies neither the plan nor its semantic correctness.

## 12. HDAG complete lineages

The three read-only HDAG papers distinguish terminal DAG data, route
encodings, complete histories, realization fibers, and partition–forest
state complexes. Theory 9 adds a precise common construction:

* atomic compatible events form a dependency poset;
* partial complete-lineage states form order ideals;
* complete lineages are maximal chains;
* independent event swaps span Boolean state cells;
* adjacent swaps form route-dual cells; and
* endpoint realization comparisons form a separate Čech layer.

For the three-independent-event fixture, the dependency-state geometry is
literally Q3. Its complete lineages are its six staircase routes. The
route-dual hexagon and endpoint \(\Delta^5\) remain distinct.

This sharpens “the fold is the bare essence of the DAG.” The fold can be the
semantic release, while the ideal-state complex records partial execution,
the route dual records complete-lineage exchange, and the partition–forest
complex records historical topology. None is merely another name for a
release fiber.

## 13. Typed geometric morphisms

An isomorphism of dependency posets transports:

* order ideals;
* enabled Boolean intervals;
* maximal chains;
* adjacent-swap route graphs; and
* their combinatorial face incidence.

Three exact geometry isomorphisms were constructed:

~~~text
HDAG antichain3  <-> generic Q3
expanded EML V   <-> factor shared V
ETP fork/join    <-> factor COPY fork/join.
~~~

Only the first carries the declared semantic adapter. The other two show that
geometrical morphisms between representations can be discovered before
semantic identification. They are useful comparison charts, not license to
transfer function values or proof cells.

The naturality principle is therefore typed:

\[
\boxed{
\text{transport exactly the structure preserved by the supplied adapter}.}
\tag{9.28}
\]

## 14. Metric and Hodge layers

The standard prefix simplex in Qq is an orthoscheme. Its Gram determinant is
one, and the \(q!\) simplices have total normalized cube volume one. This
supports several different geometries:

~~~text
cubical edge length
Euclidean orthoscheme length and angle
abstract simplex path length
Kendall distance in the route dual
endpoint-Cech graph distance
unit chain-basis Hodge geometry.
~~~

They answer different questions. For Q4, the route endpoint has cubical
length four, Euclidean chord length two, abstract simplex shortcut one, and
the route-dual Kendall diameter is six. The full endpoint Čech component has
diameter one.

Signed relabellings and factor reindexings are unit isometries and intertwine
the tested Hodge operators. Singleton insertion is a chain-natural unit basis
injection yet fails every tested Hodge intertwining equation because the
coface environment changes. Chain naturality is therefore weaker than Hodge
naturality.

Flat internal orthoscheme facets do not imply a global CAT(0), curvature, or
intrinsic-metric theorem.

## 15. Indexed virtual route families

For a symbolic finite base \(D\), a pointwise family of q-cells has local
route fibers \(S_q\). Two global objects must be distinguished:

\[
\bigsqcup_{i\in D}S_q
\quad\text{and}\quad
\prod_{i\in D}S_q.
\tag{9.29}
\]

The first contains one local route occurrence at a named index. The second
contains one simultaneous choice at every index. Its cardinality is

\[
(q!)^{|D|}.
\tag{9.30}
\]

Work 177 keeps both symbolic. For Q4 over \(N=10^{12}\), only eleven schema
descriptors are retained and sixteen requested route nodes are materialized;
the \(24^N\) choice space is never enumerated.

Base reindexing, axis relabelling, face restriction, and guarded tiling
commute after local gauges are transported. A varying untransported gauge
fails all four controls. Ordered reductions reject illegal reversed
schedules even when a coarse exact-output screen agrees.

The pointwise staircase energy law is

\[
(I_D\otimes T_q)^{\mathsf T}(I_D\otimes T_q)=q!I_D.
\tag{9.31}
\]

This is an exact symbolic family law, not a global materialization theorem or
an IEEE reassociation license.

## 16. EML's role after the route campaign

EML remains a distinguished microscopic generator

\[
E(x,y)=e^x-\log y
\tag{9.32}
\]

with a highly uniform tree/DAG syntax. Theory 9 adds three useful structures
around it:

1. the occurrence DAG has a dependency-ideal state geometry;
2. sharing is an explicit quotient of that geometry; and
3. every EML node can carry a uniform derivative or jet rule while keeping
   its branch/domain data separate.

This does not make EML the ontology of the complex. Polynomial state sums,
algebraic relation cells, chain complexes, and HDAG fold states can be better
macroscopic charts. EML is a candidate refinement basis whose geometry can be
compared and selectively unfolded.

The next EML advance should be branch-aware: represent local analytic germs
or cover sections as state labels, then test whether the occurrence fold and
route naturality respect monodromy.

## 17. Object-per-dimension revisited

Theory 9 gives a stronger answer than assigning a named operation to each
dimension. A dimension records the arity of a coherent independence or
attachment phenomenon inside a typed carrier:

~~~text
0-cells  partial states or local values
1-cells  enabled executions, rewrites, transports, or comparisons
2-cells  commuting executions, proof comparisons, or Cech triples
q-cells  jointly supplied q-way independence or native attachments.
~~~

The same integer dimension can occur in different layers. A state square,
route-dual polygon, proof 2-cell, and Čech triangle are all two-dimensional,
but their boundary objects differ. Object-per-dimension becomes meaningful
through typed incidence, not numerology.

Rank skips reinforce this lesson. A nonzero direct semantic readout cannot be
the composite of consecutive chain differentials, since

\[
d_{k-1}d_k=0.
\tag{9.33}
\]

Inserted rank coordinates can stage the computation, but they form a chain
with no concurrency square in the tested repair. The readout remains an
external semantic map, not a differential or a geometrical rank theorem.

## 18. The polynomial line

The main polynomial invariant remains a particularly clean semantic release:

\[
\Phi(K)=\sum_F\prod_{v\in F}\ell(v).
\tag{9.34}
\]

Theory 9 enriches the carrier side. Occurrence-labelled distributive cells
can have:

* a Boolean state cube of independent corrections;
* \(q!\) normalization routes;
* a staircase integral model;
* a route-dual permutohedron;
* a witnessed comparison complex; and
* a symbolic indexed lift.

Equal polynomials do not identify those layers. Conversely, the signed
staircase equivalence proves that one important topological refinement does
preserve the integral carrier, including torsion invisible to the polynomial.

Factorization becomes a search over typed decompositions and plans within the
same semantic boundary. Prime/factor structure, tensor rank, and
hardware-specific cost remain promising decorations whose interaction with
route geometry is now sharply testable.

## 19. The Work2 topological line

The Work2/current coefficient cospan remains a narrow semantic bridge. The
colored-\(P_4\) chain adapter remains the literal topological bridge. Theory 9
adds the staircase subdivision as a second integral model of the same
occurrence carrier and proves that it preserves the order-two class.

The HDAG partition–forest perspective then explains why this is valuable:
state topology can detect organization and obstructions forgotten by terminal
semantics or formal endpoint coherence. Route geometry supplies local charts
inside that topology when independent events are genuinely supplied.

This creates a reusable two-way program:

* import HDAG lineage/forest constructions as typed state carriers;
* export route triangulations, integral comparison maps, and missing-filler
  controls back to HDAG settings;
* compare only through explicit chain, state, or realization maps.

## 20. A prospective global record

The combined evidence supports a richer research interface

\[
\mathsf{WitnessedArrangement}_\Gamma=
(R,S,q,P,X,\mathsf{Cell},\mathsf{Route},\mathsf{Tri},\mathsf{Dual},
 \mathsf{Comp},\mathsf{Chain},\mathsf{Metric},\mathsf{Branch},\mathsf{Index}).
\tag{9.35}
\]

Its fields mean:

* \(R\xrightarrow qS\) is the Theory-8 proof-relevant release;
* \(P\) is a finite or symbolic dependency object;
* \(X:J(P)\to\mathcal C\) assigns pure partial states;
* Cell records actually supplied independent-event cells;
* Route records complete lineage occurrences;
* Tri is the signed staircase transfer where orientations exist;
* Dual records adjacent-swap coherence around supplied cells;
* Comp contains witnessed or formal endpoint comparisons;
* Chain contains integral state topology and typed adapters;
* Metric contains declared carrier geometries;
* Branch contains domains, sheets, descent, and monodromy; and
* Index contains virtual families, schedules, tilings, and guards.

Only the fields actually constructed in a sector are present. In particular,
Comp does not follow from Dual, Chain does not follow from counts, and Branch
does not follow from safe-real equality.

This is not yet named a double category, higher category, fibration, stack,
or universal compiler IR. It is the smallest current record that can state
all exact cross-lineage results without type erasure.

## 21. What has become globally significant

The campaign changes the status of the global-theory program in four ways.

### 21.1 A common local shape is now proved

Before the campaign, cubes, lineages, EML trees, Peiffer squares, factor
plans, and HDAG folds were adjacent analogies. Now finite dependency systems
with pure ideal states give one literal construction linking them.

### 21.2 Geometry carries computation, not merely presentation

One q-cell compresses \(2^q\) partial states, \(q!\) complete execution
orders, their adjacent-swap coherences, and a signed integral subdivision.
This is information that a terminal scalar or one expression tree does not
retain.

### 21.3 Topology has an exact transport law

The staircase is not merely a visualization. It is an integral chain
equivalence with explicit inverse and homotopy data. It preserves torsion and
exposes exactly why rational or Čech summaries can miss it.

### 21.4 The nonidentifications are organized

State cells, route duals, endpoint comparisons, proof cells, branches, and
metrics now have explicit types and counterexamples. This prevents the global
record from becoming vacuous while leaving every missing adapter open to
discovery.

Thus the advance is significant but not final:

\[
\boxed{
\text{we have a reusable local-to-global substrate for operation arrangement,
not yet a complete global theory of its semantics}.}
\tag{9.36}
\]

## 22. Open bridges

The highest-value next questions are interaction laws between already real
layers.

1. **Semantic state functor.** For which EML, factor, polynomial, and HDAG
   sectors does \(X:J(P)\to\mathcal C\) extend functorially under composition,
   refinement, and sharing?
2. **Witnessed dual-to-proof map.** When does an adjacent-swap state square
   induce an ETP or polygraphic proof 2-cell, and what is the exact obstruction
   when it does not?
3. **Branch-aware routes.** Can EML route cells be labelled by analytic germs
   or a local system so that sharing and reindexing transport monodromy?
4. **Non-Boolean native cells.** Which bigons, triangles, asymmetric
   quadrilaterals, or coupled-color cells admit an analogous route subdivision
   without inventing a cube?
5. **Curvature interaction.** Do angular defect, link conditions, Hodge
   energy, or path excess predict algebraic simplification or schedule
   quality on a declared carrier?
6. **Factor and tensor decomposition.** Can a semantic decomposition rewrite
   change dependency fibers in a certified Strassen-like way?
7. **Prime/factor structure.** Which polynomial factorization invariants are
   visible in route, dual, or carrier-chain geometry?
8. **Indexed extraction.** Can route-coherent symbolic families feed an
   equality-saturation or MLIR backend without materializing the global
   choice product?
9. **Higher coherence compression.** Do supplied squares, cubes, and
   permutohedral cells compress transformation spaces beyond term e-graphs in
   measurable examples?
10. **HDAG theorem transfer.** Can partition–forest chain maps or complete
    lineage exactness supply new carrier homology theorems here, and can the
    integral staircase simplify their proofs?

Each question asks for a typed map or measured obstruction. None assumes the
answer in advance.

## 23. High-value successor campaign

The next campaign should construct a **semantic state functor with one
non-Boolean extension**.

A coherent scope is:

1. choose one polynomial/factor fixture and one EML or HDAG fixture whose
   dependency-ideal geometry is already known;
2. promote their ideal-state assignments from finite tables to typed
   functors, including composition and sharing/refinement maps;
3. test whether supplied state squares map to semantic or proof comparison
   cells, retaining a missing-cell control;
4. extend the route construction to one native non-Boolean cell from Work 141
   or one coupled-color cell from Work 144;
5. compare integral carrier, route-dual, and declared metric behavior under
   that extension;
6. lift only the surviving construction to a virtual indexed family; and
7. promote a theorem only after the same hypotheses recur in both sectors.

The discovery target is not a larger list of analogies. It is one new
interaction law between semantics and state geometry, plus the smallest
counterexample locating its boundary.

## 24. Retained nonclaims

Theory 9 does not assert:

* that named axes or pairwise squares supply a Boolean cell;
* that every native topological cell is cubical;
* that routes are state corners;
* that route duals are endpoint Čech complexes;
* that commuting state squares are proof-comparison cells;
* that common endpoints imply one joint source witness;
* that unsigned or display-quotiented staircase chains are valid;
* homology transfer without explicit integral chain-equivalence data;
* detection of integral torsion by rational Hodge theory;
* Hodge naturality from chain naturality alone;
* one intrinsic metric, curvature, or CAT structure;
* that disjoint local route fibers equal the Cartesian global choice space;
* schedule freedom for ordered or IEEE reductions without a legality/error
  certificate;
* complex branch or monodromy transport from safe-real EML equality;
* semantic equivalence from dependency-poset isomorphism;
* that EML sharing is a geometric isomorphism;
* that raw factor graphs select their own contraction plan;
* that rank skips are consecutive chain differentials;
* a fixed operation or object kind per dimension;
* a complete EML equational theory, global rewrite presentation, compiler IR,
  fibration, stack, higher category, or final global ontology; or
* that any presently absent adapter is permanently impossible.

## 25. Final governing statement

A complex arranges operations in more than an evaluation order. When its
incidence is typed, it can simultaneously carry:

~~~text
partial execution states
complete lineages
local independence cells
adjacent-swap coherence
a signed integral subdivision
state homology and torsion
endpoint comparison witnesses
proof comparisons
semantic releases and realization fibers
branch/domain data
declared metrics and Hodge operators
symbolic indexed families and schedule guards.
~~~

Theory 9 isolates the first exact geometry common to the polynomial, factor,
EML, ETP, Work2, and HDAG lines:

> A dependency system with pure ideal states gives a cell complex of partial
> executions. Its complete lineages triangulate supplied concurrency cells;
> adjacent swaps form a dual coherence geometry; and signed,
> token-preserving staircase maps transport integral topology.

The remaining layers are not noise. Their separateness records exactly what
the common geometry forgets. A global theory becomes credible not by erasing
those differences, but by making their adapters and obstructions first-class
mathematical structure.
