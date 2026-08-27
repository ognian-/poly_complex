# Work 179 — exact-first promotion of witnessed route geometry

Status: complete.

Date: 2026-08-27.

Eleventh work of the Witnessed Route / Cell Geometry campaign.

## 1. Outcome

Works 169--178 now support a small common kernel that occurs literally in
more than one sector.  Work 179 promotes that kernel and nothing larger.

The positive kernel is:

\[
\boxed{
\begin{array}{c}
\text{supplied Boolean occurrence cell}\\
\Downarrow\\
2^q\text{ partial states},\quad q!\text{ complete routes}\\
\Downarrow\\
\text{prefix staircase and internal route dual}\\
\Downarrow\\
\text{signed integral chain transfer}
\end{array}}
\tag{179.1}
\]

It extends pointwise to indexed families and from free Boolean cells to the
order-ideal geometry of a dependency poset, provided every ideal has a pure,
path-independent state.  Typed event-poset isomorphisms transport this
geometry.

It does **not** follow that all computational complexes are one object.  EML
analytic semantics, ETP proof cells, factor semantics, HDAG realizations,
branches, metrics, and endpoint comparisons remain additional typed data.

The release contains:

```text
promoted generic theorems                 8
promoted generic negative boundaries      2
literal evidence instances               27
distinct named sectors                    14
hypothesis-signature mismatches            0
sector shortfalls                          0
fresh constructive checks               2387
fresh failures                             0
named adversarial collapses rejected       9
predecessor experiment replays             0
```

## 2. Exact-first rule

A schema is promoted only when every cited instance carries the same literal
hypothesis tuple and at least two named sectors instantiate it.  Similar
conclusions under different premises do not count.

For a candidate schema (S), the gate requires

\[
\operatorname{Sig}(e)=\operatorname{Sig}(S)
\quad\text{for every evidence row }e,
\tag{179.2}
\]

and

\[
\left|\{\operatorname{sector}(e)\}\right|\geq 2.
\tag{179.3}
\]

This is the operational meaning of *freeze evidence, not ontology*.  We may
reuse a theorem when its inputs recur.  We do not decree that neighboring
representations are identical.

The ten predecessor sources and their report digests are pinned.  Their
experiments are not replayed.  Small probes reconstruct the promoted
implications independently.

## 3. Eight promoted theorems

### 3.1 Boolean route enumeration

Hypotheses:

1. a finite occurrence-axis type (A) is supplied;
2. one token-bearing corner is supplied for every subset of (A);
3. a route token retains one total order of (A).

Then, for (q=|A|),

\[
|Q_q^{(0)}|=2^q,
\qquad
|\operatorname{Route}(Q_q)|=q!,
\tag{179.4}
\]

every route begins at (arnothing), ends at (A), and changes one typed
axis at each step.  The same hypotheses occur in the factor Q4,
occurrence-fold cells, and the HDAG three-event antichain.

### 3.2 Staircase route-dual coherence

For a supplied Boolean cell with its standard prefix staircase, each route
indexes one top simplex.  Two route simplices share an internal facet exactly
when their route words differ by one adjacent transposition.  The supplied
internal dual around the common long diagonal is therefore the route
permutohedron through the witnessed range.

This occurs independently in factor, occurrence-fold, and HDAG-lineage
fixtures.  The word *supplied* matters: pairwise swaps do not create a missing
source cell.

### 3.3 Signed staircase chain map

For an oriented Boolean cell (c), retain the route token and set

\[
T(c)=\sum_{\pi\in S_q}\operatorname{sgn}(\pi)
[v_\varnothing,v_{\pi_1},\ldots,v_A]_{(c,\pi)}.
\tag{179.5}
\]

When all native faces and their incidence signs are supplied,

\[
\partial T(c)=T(\partial c).
\tag{179.6}
\]

Adjacent-route internal facets cancel with opposite signs.  The theorem
holds on all 81 factor-Q4 faces and all 113 occurrence cells through P4,
including seven negative native orientation transports.

### 3.4 Integral carrier chain equivalence

Let (T) and (R) be explicit integral chain maps satisfying

\[
RT=1,
\qquad
TR-1=dH+Hd
\tag{179.7}
\]

for an explicit integral (H).  Then (T_*) and (R_*) are mutually inverse
on integral homology.  This statement is instantiated by factor,
occurrence-fold, and colored carriers.  It retains the P4 order-two class.

No theorem replaces (179.7) by equality of ranks, rational Hodge nullities,
or contractibility of an endpoint Čech complex.

### 3.5 Typed naturality

A supplied bijection of source cells and occurrence axes, together with
transported corner tables, face tables, and orientation signs, transports
routes and signed staircase chains naturally.  Factor coordinate actions and
occurrence/partition-forest relabellings instantiate the same hypothesis
signature.

Hodge naturality is deliberately absent.  It additionally needs a unit
isometry whose coface environment matches; singleton insertion supplies the
chain map but fails that stronger test.

### 3.6 Pointwise indexed lift

For a family (i\mapsto Q_i) of already supplied route cells and an explicit
index equivalence, route geometry lifts pointwise.  Face restriction,
reindexing, guarded tiling, and transported local gauges commute.  The
staircase operator is block diagonal and obeys

\[
(I_D\otimes T_q)^{\mathsf T}(I_D\otimes T_q)=q!I_D.
\tag{179.8}
\]

The disjoint family of local routes and the Cartesian space of simultaneous
route choices remain different objects:

\[
\bigsqcup_{i\in D}S_q
\neq
\prod_{i\in D}S_q.
\tag{179.9}
\]

### 3.7 Dependency-ideal route geometry

Let (P) be a finite dependency poset.  Assume every order ideal has a
tokenized pure state and concurrently enabled incomparable events have
path-independent updates.  Then:

* order ideals are partial execution states;
* linear extensions are complete routes;
* enabled event subsets span Boolean schedule cells;
* adjacent incomparable swaps span route-dual edges.

The exact premises occur in HDAG complete lineages, the safe-real EML DAG
fixture, the ETP Peiffer schedule square, and chosen factor contraction plans.
They do not occur in every raw graph or proof presentation.

### 3.8 Dependency-poset geometry transport

An event bijection preserving and reflecting the strict dependency relation
transports order ideals, enabled cubes, maximal chains, and adjacent-swap
geometry.  Three literal isomorphisms instantiate the theorem:

```text
HDAG antichain3       <-> generic Q3          semantic adapter supplied
expanded EML V        <-> shared-factor V      geometric adapter only
ETP fork/join         <-> factor COPY plan     geometric adapter only
```

The last column is not cosmetic.  A poset isomorphism supplies no analytic,
algebraic, or proof-cell interpretation by itself.

## 4. Two promoted negative boundaries

### 4.1 No filler from a witnessed boundary

If named boundary or pairwise comparison cells are supplied, the joint source
or filler field is absent, and higher cells are proof-relevant constructors,
then the boundary remains unfilled.  This is instantiated by both:

* the pairwise-squares/no-cube route control;
* the ETP fixture, whose state scheduling square has no proof-comparison cell.

A later construction may add a filler.  The negative theorem says only that
the present lower-dimensional data does not manufacture it.

### 4.2 State, route-dual, and Čech separation

Separately typed layers with a distinguishing incidence or cardinality
invariant cannot be identified without an additional structure-preserving
adapter.  Two central panels are:

| fixture | state layer | route-dual layer | endpoint Čech layer |
|---|---:|---:|---:|
| factor Q4 | 16 corners | 24 vertices, 36 edges | 24 vertices, 276 edges |
| HDAG Q3 | 8 vertices, 12 edges | 6 vertices, 6 edges | 6 vertices, 15 edges |

The occurrence P4 route dual has 129 edges while its witnessed endpoint Čech
layer has 273.  Common provenance or common endpoints do not erase those
differences.

## 5. Fresh constructive reconstruction

Ten small probes independently rebuild the promoted implications:

| probe | checks | failures | negative controls |
|---|---:|---:|---:|
| Boolean routes and typed faces | 376 | 0 | 0 |
| shared-facet/adjacent-swap duality | 297 | 0 | 0 |
| signed staircase boundary | 73 | 0 | 3 |
| integral inverse toy carrier | 53 | 0 | 1 |
| typed route naturality | 1236 | 0 | 0 |
| pointwise indexed lift | 230 | 0 | 1 |
| dependency ideals | 79 | 0 | 1 |
| poset-isomorphism transport | 28 | 0 | 2 |
| no inferred filler | 6 | 0 | 2 |
| typed layer separation | 9 | 0 | 3 |

The signed control is particularly diagnostic.  Internal residual terms for
the unsigned Q2, Q3, and Q4 staircase sums are respectively

\[
(1,6,36),
\tag{179.10}
\]

whereas every signed internal residual is zero.

The integral probe uses the two-term complex

\[
\mathbb Z\xrightarrow{\;2\;}\mathbb Z
\tag{179.11}
\]

and the explicit degreewise basis change (T=R=-1).  It is intentionally
small: it verifies that integral inverse data transports the residual parity
class, not that a rational screen somehow discovers torsion.

## 6. Nine adversarial reconstructions

| attack | literal obstruction | required repair |
|---|---|---|
| token collapse | two Q2 route orders have one displayed endpoint | retain cell and order tokens |
| inferred cube | three pairwise squares, zero joint constructor | supply source/filler |
| Čech/state conflation | Q3 state, route hexagon, and Δ5 incidence differ | typed comparison maps |
| false torsion transfer | P4 rational nullity misses its order-two class | integral (T,R,H) |
| sign errors | unsigned residuals are ((1,6,36)) | retain all incidence signs |
| illegal schedule | store/reduce/load reverses three dependencies | dependency-legality proof |
| branch erasure | (+) and (-) sheets over (1) share a radicand | sheet/domain/monodromy tokens |
| metric overclaim | Q4 yields lengths (4,2,1,6,1) in five metrics | declare the metric layer |
| forced lineage identification | EML V has two routes; shared DAG has one | retain the noninjective fold |

Every attack is a useful neighboring construction.  None is frozen as a
permanent impossibility: each row states the extra witness that would reopen
it.

## 7. Independent review

The clean-room review imports no Work-179 production module while rebuilding:

```text
Q0--Q4 (corners, routes, dual edges)   (1,1,0) ... (16,24,36)
signed/unsigned internal residuals     (0,1), (0,6), (0,36)
dependency profiles                    antichain3, V, fork/join, chain4
typed layer panels                      factor Q4, HDAG Q3, occurrence P4
nine attack witnesses                   all independently rejected
reconstruction checks                   81 / 0 failures
```

Only after sealing that result does the review import the public report.  Its
18 comparisons all agree, and all 17 production mutation attacks remain
visible.  No predecessor experiment is replayed.

Frozen review digests:

```text
clean     3928cc8fc2230c0fb4f239b91593348cb63eabe66ab128a48d0a06cb1fd6b803
public    ea6364fc0976e9e9fbe126d73b0befd9a568575f0d74893b939616424e727014
combined  cafd65189a0d664b3b05dbfa9d2a207736e2a369599b3c1109d1a4aa7d874d3e
```

## 8. Formal surface

[`env-lean/EnvLean/WitnessedRoutePromotion.lean`](env-lean/EnvLean/WitnessedRoutePromotion.lean)
imports the Work-170 route core and proves, without proof escapes:

* full route endpoints and common adjacent-route endpoints;
* insertion of an enabled event preserves an order ideal;
* two enabled distinct events form a commuting ideal-state square;
* explicit equivalences and explicit homology inverses are bijective;
* signed cancellation and failure of unsigned cancellation;
* noninjectivity of display-token, branch, and lineage erasures;
* absence of a cube or proof cell in free empty-constructor fixtures;
* cardinal separation of state/route and route-dual/Čech panels;
* illegality of the reversed three-event schedule;
* literal inequality among competing Q4 metric values.

The release gate compiles the imported route core, the earlier exact-first
kernel, and the new module in a fresh temporary Lean environment with warnings
as errors.  It rejects `sorry`, `admit`, `axiom`, `unsafe`, `opaque`,
`partial`, `native_decide`, and `sorryAx`.

## 9. What is now genuinely common

The unifying object is not “a graph” and not “an EML tree.”  The promoted
common substrate is a typed dependency/state geometry:

\[
\boxed{
\begin{array}{c}
\text{events with dependencies}\\
\Downarrow\\
\text{ideal-state complex}\\
\Downarrow\\
\text{complete lineages and swap dual}\\
\Downarrow\\
\text{optional semantic, proof, metric, and Čech decorations}.
\end{array}}
\tag{179.12}
\]

For a free antichain this recovers the full Boolean route cell.  For EML
sharing it records a quotient that collapses concurrency.  For ETP it records
schedule geometry while keeping proof comparison separate.  For HDAG it
places complete lineages over the same order-ideal base without identifying
the route dual with the realization Čech complex.  For factor plans it starts
only after a contraction/decomposition plan is chosen.

That is a substantial unification: one exact construction now crosses all
five lineages.  Its restraint is also part of the result.

## 10. Retained nonclaims

1. The promoted schemas are not a global ontology of all computational
   complexes.
2. Dependency-poset isomorphism does not imply semantic or proof equivalence.
3. Pairwise faces, commuting schedules, and closed shells do not infer a
   higher cell.
4. Endpoint Čech, state, route-dual, staircase, and proof-comparison layers
   remain distinct.
5. Integral torsion moves only through explicit integral chain data.
6. Unsigned or display-quotiented chains do not inherit the staircase theorem.
7. Ordered and floating reductions require their own legality/error theory.
8. Safe-real EML evidence carries no complex branch or monodromy transfer.
9. No metric or Hodge structure is intrinsic without declaration.
10. Sharing folds need not be geometric isomorphisms.
11. Indexed disjoint fibers are not Cartesian simultaneous choices.
12. No arbitrary-dimensional completeness, complete rewrite theory, compiler,
    or global-theory completeness theorem is claimed.

## 11. Artifacts

```text
apoly/witnessed_route_promotion.py
apoly/witnessed_route_promotion_review.py
env-lean/EnvLean/WitnessedRoutePromotion.lean
experiments/exp194_witnessed_route_promotion.py
work-179.md
```

Production report digest:

```text
2675ea78dd94d87bb494d96566082f22b670a9aef123f63889e3dc57bf31ff76
```

## 12. Handoff to Work 180

Work 180 should not add another speculative theorem.  It should publish the
campaign as a readable layer over the repository:

1. add the Work-169--179 outcome to `theory-9.md` and
   `theorem-ledger-9.json`;
2. integrate the additive index without rewriting Theory/Ledger 8;
3. construct a read-only capstone that checks all frozen artifacts and the
   twelve-work ancestry;
4. state the global-theory consequence and the next discovery frontier;
5. finish with a clean worktree and one exact `Work 180` commit.
