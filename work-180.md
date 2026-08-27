# Work 180 — witnessed route and state geometry synthesis

Status: complete.

Date: 2026-08-27.

Twelfth and final work of the Witnessed Route / Cell Geometry campaign.

## 1. Outcome

Work 180 closes Works 169–180 with a versioned theory, theorem ledger,
additive integration, and a read-only capstone. It introduces no new
experimental theorem and replays no predecessor experiment.

The campaign's central result is:

\[
\boxed{
\begin{array}{c}
\text{finite dependency system with pure ideal states}\\
\Downarrow\\
\text{cell complex of partial executions}\\
\Downarrow\\
\text{complete-lineage staircase and route dual}\\
\Downarrow\\
\text{token-preserving integral topology}.
\end{array}}
\tag{180.1}
\]

For a free \(q\)-event concurrency cell, this compresses:

\[
2^q\text{ partial states},
\qquad
q!\text{ complete execution routes},
\tag{180.2}
\]

their adjacent-swap coherence, and a signed integral subdivision.

This construction is literal in the factor and occurrence/partition–forest
sectors. Its dependency-ideal form also occurs in HDAG complete lineages,
safe-real EML trees/DAGs, ETP Peiffer schedules, and chosen factor plans.

The result is a substantial common substrate, not a semantic identification
of those lineages.

## 2. Frozen campaign cut

The read-only capstone pins the exact linear history:

~~~text
47ef13b  Work 168 root
30bd974  Work 169
40ea4d2  Work 170
3bd7f65  Work 171
60f7231  Work 172
1a2d466  Work 173
62098a0  Work 174
85fc218  Work 175
3db461a  Work 176
28e837b  Work 177
594a0be  Work 178
1615145  Work 179.
~~~

For each Work 169–179 it pins:

* the production source and report constants;
* the independent reconstruction;
* the release gate;
* the Work report;
* the exact commit and parent; and
* the two formal modules where generic Lean surfaces were claimed.

No report builder or predecessor gate is executed by the capstone.

## 3. Route/state theorem

Let \(P\) be a finite dependency poset. Its order ideals are

\[
J(P)=\{I\subseteq P:\ y\in I,\ x<y\Rightarrow x\in I\}.
\tag{180.3}
\]

Maximal chains in \(J(P)\) are the linear extensions of \(P\). At an ideal
\(I\), every subset of concurrently enabled events spans a Boolean interval.
If every ideal has a tokenized pure state and independent enabled updates are
path-independent, these intervals become semantic state cells.

For a supplied Boolean q-cell:

~~~text
dimension q           0   1   2   3   4
corners                1   2   4   8  16
complete routes        1   1   2   6  24
dual swap edges        0   0   1   6  36.
~~~

Every route gives one prefix staircase simplex. Adjacent swaps are exactly
shared internal facets. With orientation and occurrence tokens retained,

\[
\partial T=T\partial.
\tag{180.4}
\]

The global identity holds on all 81 factor-Q4 faces and 113 occurrence cells
through \(P_4\).

## 4. Integral and topological consequence

The staircase transfer is equipped with explicit integral chain maps and
homotopy:

\[
RT=1,
\qquad
TR-1=\partial H+H\partial.
\tag{180.5}
\]

It therefore preserves integral homology. In particular, the \(P_4\)
order-two class survives the subdivision even though:

~~~text
rational Hodge nullities     (1,0,0,0)
mod-two Betti vector         (1,0,1,1)
route-endpoint Cech homology contractible in positive degrees.
~~~

This is the campaign's strongest topological bridge: arrangement routes
produce a different integral carrier model without losing torsion.

## 5. Three layers over one source

The HDAG three-independent-event fixture displays the core separation:

| layer | finite shape |
|---|---|
| ideal-state complex | Q3 with \((8,12,6,1)\) cells |
| route dual | six-cycle |
| endpoint Čech | \(\Delta^5\), with fifteen edges |

The same complete lineages participate in all three, but their roles and
incidence differ.

The ETP Peiffer fixture adds a fourth distinction: its scheduling square is
not a proof-comparison 2-cell. A proof cell needs a proof-relevant
constructor.

## 6. Cross-lineage synthesis

### Polynomial and factor line

The polynomial state sum remains a semantic release. Factor and occurrence
carriers add state cubes, route tokens, staircase chains, dual coherence, and
indexed families over that semantics. A contraction plan is required before
a factor graph has one dependency geometry.

### EML

An EML occurrence tree has an order-ideal state complex. Sharing a repeated
subexpression is an explicit noninjective fold: the tested expanded V has
five ideal states and two routes, while its shared DAG has three states and
one route. Safe-real semantics is preserved; complex branches and monodromy
are not part of this adapter.

### ETP

Peiffer-independent rewrites produce a fork/join state square and two
execution routes. Proof coherence remains an additional field.

### Work2 topology

The colored-\(P_4\) adapter and the new integral staircase model now give two
literal ways to carry topological information into the current occurrence
line. Both retain the order-two obstruction that terminal semantics and
rational screens forget.

### HDAG

Complete lineages become maximal chains of an ideal-state geometry. Their
adjacent swaps form route-dual cells, while realization fibers, endpoint
Čech cells, and partition–forest state complexes remain different typed
objects.

## 7. Additive integration

Work 180 appends, without rewriting predecessor content:

* section 14 to `route-cell-geometry.md`;
* section 23 to `typed-complex.md`; and
* section 26 to `operation-fold-geometry.md`.

The capstone compares each current file with its exact baseline bytes and
requires the baseline to be a prefix. The additions therefore extend rather
than retroactively edit the established theory surfaces.

Theory 8 and Theorem Ledger 8 retain their exact hashes:

~~~text
b1a435764c06b718d41799791f8ac9947dd7f3b268a736c4ed8412df4d523e20  theory-8.md
b821e504c6c073c488e8226394feb3c064acd3285c726c430ab79484ebe7f5c0  theorem-ledger-8.json
~~~

## 8. Global-theory consequence

The campaign moves the program significantly closer to a global theory.
Before Work 169, cubes, EML trees, Peiffer squares, factor plans, complete
lineages, and state complexes were carefully adjacent. After Work 179, a
single exact construction crosses them:

\[
\boxed{
\text{dependency poset}
\longmapsto
\text{ideal-state complex}
\longmapsto
\text{complete routes and swap dual}.}
\tag{180.6}
\]

The arrangement of operations in a complex now provably carries:

~~~text
partial states
complete execution lineages
joint independence cells
coherence between execution orders
an integral subdivision and homology
optional comparison, proof, metric, branch, and index layers.
~~~

This is more than an expression graph and more than an evolution sequence.
One q-cell is a compressed representation of all compatible partial and total
executions plus their coherence.

The advance is not a final global theory because the semantic state functor
has only bounded sector realizations, non-Boolean cells lack a common route
construction, and analytic/proof/metric adapters remain optional. The honest
conclusion is:

> We now have a reusable local-to-global substrate for operation arrangement,
> but not yet a complete global theory of its semantics.

## 9. Theory and ledger surfaces

`theory-9.md` develops the mathematical synthesis in 25 sections and 36
numbered equations.

`theorem-ledger-9.json` contains fifteen scoped records:

~~~text
proved       8
computed     2
refuted      3
definition   2.
~~~

Its refuted records are constructive boundaries:

1. pairwise route boundaries do not infer a filler;
2. dependency-geometry isomorphism does not infer semantic identity; and
3. nine overpromotion collapses fail on literal fixtures.

Every boundary names the extra witness that could reopen it.

## 10. Next discovery campaign

The next high-value campaign is a **semantic state functor with one
non-Boolean extension**:

1. choose one polynomial/factor fixture and one EML or HDAG fixture;
2. make their ideal-state assignments typed functors, with composition and
   sharing/refinement maps;
3. test when state squares induce semantic or proof comparison cells;
4. retain one missing-filler control;
5. extend route subdivision to one native non-Boolean or coupled cell;
6. measure integral and declared metric behavior; and
7. lift only the surviving construction to a virtual indexed family.

This tests one new interaction law between established layers rather than
adding another analogy.

## 11. Retained nonclaims

Work 180 does not assert:

1. that named axes or pairwise squares supply a cell;
2. that every native cell is cubical;
3. that routes, states, route duals, Čech cells, and proof cells are one type;
4. that unsigned or display-quotiented staircases are valid;
5. homology transfer without explicit integral maps;
6. torsion detection by rational Hodge or Čech data;
7. Hodge naturality from chain naturality;
8. one intrinsic metric, curvature, or CAT structure;
9. schedule freedom without dependency and numerical certificates;
10. complex branch transfer from safe-real EML equality;
11. semantic identity from dependency-poset isomorphism;
12. a complete rewrite theory, compiler IR, higher category, fibration,
    stack, or final global ontology; or
13. that any missing adapter is permanently impossible.

## 12. Read-only capstone

The capstone verifies:

~~~text
predecessor works                         11
independent reviews                       11
release gates                             11
formal modules                             2
predecessor report-builder calls           0
predecessor experiment replays              0
Theory/Ledger 8 mutations                   0
additive integration prefixes               3
Ledger 9 records                           15
focused capstone attacks                   15.
~~~

The release gate completes 142 checks with zero failures and rejects 17
capstone mutations or forged pins.

Frozen capstone report digest:

~~~text
04fc568eaaf55a124ec75f510e05391c7562726dd65811ff6afd8925a4eeecde
~~~

## 13. Artifacts

~~~text
apoly/witnessed_route_synthesis.py
experiments/exp195_witnessed_route_synthesis.py
route-cell-geometry.md
typed-complex.md
operation-fold-geometry.md
theory-9.md
theorem-ledger-9.json
work-180.md
~~~

The final handoff requires one exact `Work 180` commit and a clean worktree.
