# Arithmetic Polyhedral Complexes — Guarded Semantic State and Directed Comparison Geometry

## Post–Work-192 successor theory

## Abstract

This document succeeds `theory-9.md` and records the Semantic State / Directed
Comparison Geometry campaign of Works 181–192.

Theory 9 constructed dependency-ideal state spaces, complete-lineage routes,
Boolean staircase subdivisions, route duals, and integral transfers.  Its
highest-value open question was whether partial states could carry actual
semantics functorially, and whether the geometry could extend through one
native non-Boolean cell without pretending that it was a cube.

Both questions now have positive, sharply bounded answers.

Let \(P\) be a finite dependency poset and \(J(P)\) its ideal category.  A
guarded semantic-state diagram assigns a typed state object \(X_I\) to every
ideal and a map

\[
u_{I,e}:X_I\longrightarrow X_{I+e}
\]

to every enabled event.  If every concurrently enabled pair satisfies its
exact guarded diamond, then these cover maps extend uniquely to a functor

\[
\boxed{X:J(P)\longrightarrow\mathcal C.}
\tag{10.1}
\]

This theorem is literal in two different semantic sectors: affine factor
normalization and guarded safe-real EML evaluation.  Typed natural morphisms
between such diagrams compose, EML sharing is a natural surjective
noninjective fold, and finite pointwise `Map_N` families can remain symbolic
under observation, reindexing, guards, and dependency-legal schedules.

The non-Boolean extension is Work-44 overlap cell 23:

\[
v_{11}\xrightarrow{e_{27}}v_{20}\xrightarrow{e_{45}}v_{10}
\qquad\Longrightarrow\qquad
v_{11}\xrightarrow{e_{29}}v_{10}.
\tag{10.2}
\]

Its oriented boundary is

\[
\partial F_{23}=e_{27}+e_{45}-e_{29}.
\tag{10.3}
\]

A token-preserving cone subdivision satisfies an exact local Stokes identity,
preserves the integral homology of the full finite Work-44 carrier
unimodularly, and exposes a circular interior link.  The same subdivision
admits two valid metrics with different curvature, proving that metric data is
additional declared structure rather than a consequence of unit operation
lengths.

The resulting synthesis is

\[
\boxed{
\begin{array}{c}
R\xrightarrow{q}S\quad\text{typed semantic release}\\
+\quad X:J(P)\to\mathcal C\quad\text{guarded state functor}\\
+\quad \mathsf{Mor}(X,Y)\quad\text{typed natural transformations}\\
+\quad K\quad\text{supplied directed comparison carrier}\\
+\quad (C_*(K),\partial),\ K^\vee\quad\text{integral and dual geometry}\\
+\quad \text{optional proof, branch, metric, and virtual-index layers}.
\end{array}}
\tag{10.4}
\]

This is a significant step toward a global theory: semantic composition and
directed cell geometry now meet in one typed interface.  It remains a common
kernel with optional enrichments, not a declaration that factor, EML,
polynomial rewrite, ETP, Work2, or HDAG objects have become identical.

The governing rule remains:

> **Freeze evidence, not ontology.**

---

## 1. Immutable predecessor boundary

The immediate predecessor surfaces remain byte-for-byte frozen:

~~~text
theory-9.md
  sha256 a47ad4ab37652a0e6ec2fa013f9c9ef2a4ede4e7945ae94b4f46e59c6c38624b

theorem-ledger-9.json
  sha256 4245d320e29f3d25f1e606b1f15d0c0aba54326c0cbca0a57530a2df9ba606fe
~~~

Theory 10 imports without rewriting:

* the proof-relevant release \(R\xrightarrow{q}S\);
* dependency ideals and complete-lineage routes;
* supplied Boolean cells and their signed staircase transfer;
* route-dual, endpoint-Čech, state-chain, and proof-cell distinctions;
* integral torsion and colored-to-neutral obstructions;
* virtual indexed families and legality guards; and
* the absence of a fixed operation-per-dimension ontology.

The new evidence begins with Work 181's semantic-state charter and ends with
Work 191's exact-first promotion.  Work 192 is a read-only synthesis.

## 2. Campaign map

| Work | Construction | Earned result |
|---:|---|---|
| 181 | semantic-state charter | typed objects, guarded covers, diamonds, routes, morphisms, semantic/proof cells, and nonclaims |
| 182 | generic core | exact local diamonds iff endpoint-dependent extension on \(J(P)\), with adjacent-swap proof and Lean core |
| 183 | factor instance | literal \(Q_4\) semantic functor, release, reindexing, and translated-anchor naturality |
| 184 | EML instance | expanded/shared guarded functors and exact classification of sharing as a noninjective natural fold |
| 185 | morphisms | identities, composition, associativity, translation/reindex laws, sharing, and stable restrictions |
| 186 | comparison types | 25 semantic cells, one differently bounded proof cell, and missing-filler controls |
| 187 | non-Boolean tournament | native overlap triangle selected; bigons and quadrilaterals retained as reopenable alternatives |
| 188 | directed triangle | token-preserving oriented subdivision, supported dual, semantic image, and integral Stokes identity |
| 189 | native assembly | unimodular full-carrier homology preservation, link/Hodge calculation, and noncanonical metric fork |
| 190 | symbolic lift | lazy `Map_N` families, finite observation, reindexing, pointwise guards, and legal schedules |
| 191 | exact promotion | four cross-sector theorems, eight nonpromotions, twelve adversarial boundaries, and independent reconstruction |
| 192 | synthesis | Theory/Ledger 10, additive integration, and immutable read-only capstone |

## 3. Guarded semantic-state diagrams

### 3.1 Required data

A guarded semantic-state diagram consists of:

1. a finite dependency poset \(P\);
2. a typed state object \(X_I\) for each \(I\in J(P)\);
3. a typed cover map \(u_{I,e}\) for each event \(e\) enabled at \(I\);
4. an exact declared domain for every cover map;
5. occurrence-bearing event and route tokens; and
6. an equality test for guarded composites.

The cover map is total on its declared object.  Analytic partiality is handled
by refining the object or guard, not by silently making a total function
undefined on some of its elements.

### 3.2 Exact local diamonds

For two events \(e,f\) concurrently enabled at \(I\), the required square is

\[
u_{I+e,f}\,u_{I,e}
=u_{I+f,e}\,u_{I,f}
\tag{10.5}
\]

as typed maps on the exact common guarded domain.  Equality of terminal display
values without matching domains and types is weaker.

### 3.3 Route words survive

If the two composites in (10.5) agree, the words \((e,f)\) and \((f,e)\) remain
distinct route tokens.  Semantic equality controls evaluation; it does not
erase execution provenance.

## 4. The local-diamond extension theorem

Every pair of linear extensions of the same finite subposet is connected by
adjacent swaps of incomparable events.  Replacing one adjacent pair uses one
instance of (10.5).  Therefore every legal route from \(I\) to \(K\) has the
same guarded composite, and one may define

\[
X(I\subseteq K)=u_\rho
\tag{10.6}
\]

for any legal route \(\rho\).

Concatenation of routes gives

\[
X(I\subseteq L)
=X(K\subseteq L)X(I\subseteq K),
\qquad
X(I\subseteq I)=1_{X_I}.
\tag{10.7}
\]

Thus (10.6) is a functor.  Conversely, any such functor evaluates the two
length-two paths of every enabled square equally.  Hence:

\[
\boxed{
\text{exact guarded cover diamonds}
\iff
\text{endpoint-dependent functorial extension on }J(P).}
\tag{10.8}
\]

The proof is generic.  Executable enumeration of naturally labelled finite
posets through five events found 56,140 legal interval routes and no
disconnected adjacent-swap route graph.

Erasing guards is not a harmless simplification.  It changes the state objects
or admits inputs on which a cover map is undefined, so (10.8) no longer
applies.

## 5. Factor normalization as a semantic functor

The factor fixture has four named occurrence coordinates and defect state

\[
\delta=(\delta_0,\ldots,\delta_3)\in\mathbb F_3^4.
\tag{10.9}
\]

At ideal \(I\), every executed coordinate is fixed to a section anchor \(a_i\),
while pending coordinates remain free.  The cover map normalizes one enabled
coordinate:

\[
N_i(\delta)_j=
\begin{cases}
a_i,&j=i,\\
\delta_j,&j\ne i.
\end{cases}
\tag{10.10}
\]

The literal diagram has:

~~~text
16 objects
32 covers
24 diamonds
81 intervals
256 composable triples.
~~~

All 81 defect vectors are present at the empty ideal.  Coordinate release,
normalization routes, all 24 coordinate permutations, and 2,592
translated-anchor naturality squares verify exactly.

Translation by \(s\in\mathbb F_3^4\) is natural only if the target section is
translated too:

\[
T_sN_a=N_{a+s}T_s.
\tag{10.11}
\]

Keeping the target anchor fixed at zero fails for every nonzero tested shift.
This is the campaign's minimal parameter-transport control.

The theorem does not extend the four named factor bases or polynomial release
to arbitrary dimension.  Only the coordinate-normalization semantic kernel is
generic here.

## 6. Guarded EML functors

For

\[
E(x,y)=e^x-\log y,
\tag{10.12}
\]

the expanded occurrence fixture is

\[
u_L=E(x,1),\qquad
u_R=E(x,1),\qquad
z=E(u_L,u_R).
\tag{10.13}
\]

Its dependency has \(u_L,u_R<z\).  Seven rational input tokens determine five
ideal objects, five cover maps, one concurrency diamond, and two complete
routes.  All guards are retained:

\[
1>0\text{ at }u_L,u_R,
\qquad
u_R=e^x>0\text{ at }z.
\tag{10.14}
\]

Both schedules give

\[
z=e^{e^x}-x
\tag{10.15}
\]

on the declared safe-real domain.

The shared presentation computes one \(u\) and then \(z\).  Its base map folds
five expanded ideals onto three shared ideals with fiber sizes

\[
(1,1,3).
\tag{10.16}
\]

The state components are natural, total, and terminal-value preserving.  The
fold is surjective, noninjective, not full as a thin functor, and not a
geometric isomorphism.  It collapses the expanded scheduling square rather
than preserving it as a Boolean cell.

Safe-real EML does not encode complex logarithm sheets, analytic continuation,
or monodromy.  Those remain a future branch-aware enrichment.

## 7. Typed morphisms and composition

A morphism of semantic-state diagrams is a pair

\[
(f,\eta):X\longrightarrow Y,
\tag{10.17}
\]

where \(f:J(P)\to J(Q)\) is monotone and

\[
\eta_I:X_I\to Y_{f(I)}
\]

is total on the declared source object.  For every source cover, the exact
naturality square commutes.

Given \((f,\eta):X\to Y\) and \((g,\theta):Y\to Z\), define

\[
(g,\theta)(f,\eta)
=\bigl(gf,(\theta_{f(I)}\eta_I)_I\bigr).
\tag{10.18}
\]

Monotonicity, totality, typing, and cover naturality compose; identities and
associativity hold componentwise.

In the factor sector this calculus contains translated sections and coordinate
reindexings.  In EML it contains occurrence swap and sharing.  Stable guarded
restrictions compose in both sectors.  A pinned graph map lacking semantic
components is not admitted merely because its endpoints look compatible.

## 8. Semantic cells and proof cells

Every exact enabled-pair square determines a semantic comparison cell whose
boundary retains the two route words and whose witness is equality of guarded
composites.  The campaign constructs

\[
24\text{ factor semantic cells}+1\text{ EML semantic cell}.
\tag{10.19}
\]

A proof comparison cell has a different admission rule:

\[
\boxed{
\text{proof cell}
\Longleftrightarrow
\text{literal proof constructor plus exact boundary adapter}.}
\tag{10.20}
\]

The Work-126 inventory has one proof cell, comparing a named macro with its
literal expansion.  Its ETP Peiffer paths form a semantic scheduling square
but have no declared proof filler.  Thus common endpoints, parallel proof
paths, and semantic equality do not manufacture proof rank.

Closed higher boundaries remain equally disciplined.  Work 136's pairwise
supports lack a joint source history, and Work 171's route hexagon lacks a
source cube.  Neither is filled by inference.

## 9. The non-Boolean candidate tournament

The native Work-44 2-cell inventory has route-shape census

\[
\begin{array}{c|ccccc}
(|\rho_L|,|\rho_R|)&(1,1)&(2,1)&(1,3)&(3,1)&(2,2)\\
\hline
\#&33&9&5&1&35.
\end{array}
\tag{10.21}
\]

The 35 two-by-two cells are the earlier square-shaped sector.  All remaining
48 cells retain distinct edge tokens, exact composable paths, common semantic
values, and regular tokenized CW boundaries.

The evidence-led selection rule requires a supplied native 2-cell, exact
semantics, token fidelity, a regular boundary, ordinary simplicial
compatibility for this first probe, cone-subdivision preconditions, no
canonical metric, and minimal boundary size.  It selects the nine triangle
class and then the least frozen representative, cell 23.

Bigons remain valid tokenized CW or \(\Delta\)-complex candidates; their two
parallel boundary edges cannot be represented by an abstract simplicial
complex.  Asymmetric quadrilaterals remain larger positive candidates.  Work
144's coupled-color object remains a missing-joint-filler control.  No option
is frozen as a permanent dead end.

## 10. Directed overlap geometry

At the source term

\[
(((0+0)\cdot0)+x),
\]

the long route applies an inner `add-zero` and then `mul-zero`; the short route
applies the overlapping outer `mul-zero`.  Both reach \(0+x\) and evaluate to
\(x\), but the route lengths are two and one.

This is genuine directed comparison geometry, not commuting independent axes.
The cell has three state vertices and signed boundary (10.3).  The occurrence
addresses, edge tokens, direction, and sign are all semantic-relevant carrier
data even though the scalar evaluation is constant.

## 11. Oriented subdivision and local Stokes

Introduce one interior carrier token \(b_{23}\) and radial edges from each
boundary vertex.  The three oriented triangles satisfy

\[
\begin{aligned}
\partial t_{27}&=e_{27}+r_{20}-r_{11},\\
\partial t_{45}&=e_{45}+r_{10}-r_{20},\\
\partial t_{29}&=-e_{29}+r_{11}-r_{10}.
\end{aligned}
\tag{10.22}
\]

Hence all radial terms cancel:

\[
\boxed{
\partial(t_{27}+t_{45}+t_{29})
=e_{27}+e_{45}-e_{29}.}
\tag{10.23}
\]

The native and subdivided local chain ranks are

\[
(3,3,1),\qquad(4,6,3),
\tag{10.24}
\]

and both have disk homology.  The explicit subdivision maps commute with both
boundaries over \(\mathbb Z\).

For an integral 1-cochain

\[
\omega=(\alpha,\beta,\gamma,\rho_{11},\rho_{20},\rho_{10}),
\]

the local Stokes pairing is

\[
\langle\omega,\partial S(F_{23})\rangle
=\alpha+\beta-\gamma
=\langle i^*\omega,\partial F_{23}\rangle.
\tag{10.25}
\]

The center and radial edges are carrier tokens, not newly invented rewrite
states or events.  Their semantic image is the constant identity at \(x\).

## 12. Supported internal dual

The three subdivided top triangles become dual vertices.  Each radial edge has
opposite signs in its two incident triangles and therefore determines one
oriented dual edge.  The three dual edges form a cycle filled by the dual cell
around \(b_{23}\).

The filler is legitimate because the primal source cell and its subdivision
are supplied.  A closed dual cycle alone would not justify it.  This preserves
the missing-filler boundary from the Boolean and colored controls.

The construction is an incidence dual.  No circumcentric, orthogonal, or
metric dual is inferred.

## 13. Assembly in the full native carrier

Replacing cell 23 inside the full finite Work-44 carrier changes chain ranks
from

\[
(50,111,83)
\quad\text{to}\quad
(51,114,85).
\tag{10.26}
\]

Every original vertex and edge token and the other 82 faces survive.  Exact
Smith computation gives

\[
H_*\cong(\mathbb Z,0,\mathbb Z^{21})
\tag{10.27}
\]

before and after subdivision.  The induced map on integral \(H_2\) has Smith
diagonal consisting of 21 ones and determinant one.  Thus this explicit
replacement preserves integral homology unimodularly.

There are no declared 3-cells.  The 21 free \(H_2\) classes remain unfilled;
homology is not a filler factory.  This carrier happens to have no integral
torsion, but no general torsion-freeness theorem is claimed.

## 14. Links, regularity, and global boundaries

The link of \(b_{23}\) has f-vector \((3,3)\), every vertex has degree two, and

\[
H_*\bigl(\operatorname{Lk}(b_{23})\bigr)
\cong(\mathbb Z,\mathbb Z).
\tag{10.28}
\]

It is a combinatorial circle.  Each boundary-vertex link is an interval with
f-vector \((3,2)\).  The selected subdivision is locally regular.

The full carrier is not thereby an ordinary simplicial or regular cube
complex.  Thirty-three native bigons remain.  The frozen square-corner audit
has duplicate-incidence excess 33 in 26 groups and 12 missing link triangles.
Consequently the earlier global cube-link CAT criterion remains inapplicable.

Local regularity is evidence about a neighborhood, not a repair of every
other attachment.

## 15. Metric nonuniqueness

Give the three boundary edges squared length one.  The same combinatorial
subdivision admits at least two exact piecewise-Euclidean declarations:

\[
\begin{array}{c|cccc}
\text{metric}&r^2&\cos\theta&3\theta&\text{center curvature}\\
\hline
\text{flat barycentric}&1/3&-1/2&2\pi&0\\
\text{unit radial cone}&1&1/2&\pi&\pi.
\end{array}
\tag{10.29}
\]

Both satisfy the triangle inequalities and preserve source semantics and
integral incidence.  The first is locally CAT(0) at the center; the second is
not.  Therefore unit boundary operation lengths do not determine radial
lengths, angles, curvature, or local CAT behavior.

Neither metric is canonical.  A future semantic/metric interaction law must
add hypotheses strong enough to choose or compare them.

## 16. Hodge data is declared, not topological

With orthonormal cellular bases, the native and subdivided Hodge nullities are
both

\[
(1,0,21),
\tag{10.30}
\]

as required by rational homology.  Their Laplacian traces differ:

\[
(222,479,257)
\quad\text{versus}\quad
(228,491,263).
\tag{10.31}
\]

The selected top generator maps to three orthonormal top simplices, so its
Gram factor is three.  The subdivision map is not an isometry under unit chain
weights.  Integral topology is preserved while unit Hodge spectra change.

No weighted discrete Hodge star has been selected.  Such a star would be a new
metric-dependent layer, not a consequence of the chain equivalence.

## 17. Lazy symbolic `Map_N`

For each surviving local law, Work 190 defines a symbolic family

\[
\operatorname{Map}_{i\in[0,N)}f_i.
\tag{10.32}
\]

An observation \(J\subset[0,N)\) materializes only the copies indexed by \(J\):

\[
\operatorname{res}_J\operatorname{Map}_N(f)
=\operatorname{Map}_J(f)\operatorname{res}_J.
\tag{10.33}
\]

A bijection of indices is natural only when types, guards, parameters, and
occurrence tokens are transported together.  One trillion-index families are
observed at three indices with zero ambient enumeration.

For factor normalization, all distinct-coordinate orders commute and
translated anchors remain necessary.  For EML, \(z_i\) must follow both
\(u_i^L,u_i^R\).  For the overlap family, \(e_{27,i}\) must precede
\(e_{45,i}\), while the direct comparison edge is \(e_{29,i}\).  Cross-index
interleavings do not legalize a dependency violation within one index.

The triangle boundary lifts by direct sum:

\[
\partial S(F_i)=e_{27,i}+e_{45,i}-e_{29,i}
\tag{10.34}
\]

with zero cross-index incidence.  Interacting indexed carriers remain an open
extension.

## 18. Four exact cross-sector promotions

Independent reconstruction in both factor and EML sectors promotes precisely:

1. **Guarded ideal-functor extension.** Exact local diamonds are equivalent to
   endpoint-dependent extension on \(J(P)\).
2. **Typed semantic-state diagram category.** Identities and componentwise
   composition preserve monotone bases, exact domains, and naturality.
3. **Lazy pointwise `Map_N` naturality.** Finite observation and typed
   bijection reindexing commute with pointwise maps.
4. **Guarded legal-schedule independence.** All linear extensions of the
   declared dependency give one guarded endpoint map.

The independent counts are

\[
\begin{array}{c|rr}
&\text{factor}&\text{EML}\\
\hline
\text{ideal routes}&168&16\\
\text{morphism checks}&4&4\\
\text{pointwise checks}&326&326\\
\text{schedule checks}&2128&727.
\end{array}
\tag{10.35}
\]

There are no failures.

## 19. Eight retained specializations

The promotion boundary is as important as the promotion:

* translated affine anchors remain factor-specific;
* named factor bases and polynomial release remain bounded specializations;
* EML sharing remains a sector-specific noninjective fold;
* complex branches and monodromy remain an open enrichment;
* the overlap-triangle chain identity remains polynomial rewrite geometry;
* piecewise metrics and curvature remain declared carrier structure;
* proof comparisons remain a separately constructed layer; and
* no faithful equivalence identifies all lineages or semantic targets.

Each nonpromotion records a missing common witness.  None is declared
permanently impossible.

## 20. Relation to EML, ETP, Work2, factorization, and HDAG

### 20.1 EML

EML remains the most economical tested syntax for elementary analytic
evaluation.  The new result gives its occurrence trees and shared DAGs a
guarded state functor, natural sharing morphism, and lazy indexed semantics.
It does not yet give a branch-aware global analytic object or a complete
equational presentation.

### 20.2 ETP

ETP supplies proof-relevant derivation paths.  Semantic-state geometry can
recognize a Peiffer scheduling square, but a proof comparison needs its own
constructor.  This locates rather than eliminates the adapter problem between
execution coherence and proof coherence.

### 20.3 Work2 topology

Work2 contributes integral state complexes, colored occurrence distinctions,
connecting obstructions, and missing-joint controls.  The overlap subdivision
shows that non-Boolean directed comparison cells can participate in exact
integral topology.  It does not identify their homology with Work2's colored or
partition--forest homology without a chain map.

### 20.4 Polynomial and factor lines

The polynomial rewrite fiber supplies the native non-Boolean carrier.  The
factor line supplies one literal semantic functor and a rich naturality action.
This is a real division of labor: polynomial cells contribute directed
geometry, while factor normalization tests the categorical semantic kernel.
Prime and factorization invariants have not yet been recovered from carrier
topology.

### 20.5 HDAG

HDAG complete lineages already have dependency-ideal and fold geometry.  The
present theorem states exactly what additional data is needed for a semantic
state functor: typed state objects, guarded cover maps, and exact diamonds.
The frozen HDAG maps were not promoted where such semantic components were
absent.  This makes theorem transfer concrete without pretending it is already
complete.

## 21. What arranging operations in a complex now means

The campaign isolates six forms of information carried by arrangement:

\[
\begin{array}{c|l}
\text{dependency}&\text{which partial executions and schedules exist}\\
\text{semantic state}&\text{what every partial execution means}\\
\text{comparison cells}&\text{which distinct routes are explicitly related}\\
\text{integral incidence}&\text{how local comparisons glue and cancel}\\
\text{dual/link structure}&\text{how comparison neighborhoods meet}\\
\text{metric decoration}&\text{length, angle, curvature, energy, and cost choices}.
\end{array}
\tag{10.36}
\]

A terminal value retains almost none of this.  An expression tree retains some
dependency but no quotient-state or integral carrier by itself.  The complex
is valuable precisely because it can hold these layers together with typed
maps and expose when one layer forgets another.

## 22. A revised prospective global record

The evidence supports the optional-field research object

\[
\begin{aligned}
\mathsf{DirectedSemanticArrangement}_\Gamma=\bigl(
&R,S,q;\ P,X;\ \mathsf{Mor};
\mathsf{Cell}_{\rm sem},\mathsf{Cell}_{\rm proof};\\
&K,\partial,S_K,K^\vee;
\mathsf{Guard},\mathsf{Branch},\mathsf{Metric},\mathsf{Index}\bigr).
\end{aligned}
\tag{10.37}
\]

Here:

* \(R\xrightarrow{q}S\) is a proof-relevant semantic release;
* \(X:J(P)\to\mathcal C\) is the guarded semantic-state functor;
* \(\mathsf{Mor}\) contains typed natural transformations such as translation or sharing;
* semantic and proof comparison cells retain different admission rules;
* \(K\) is a supplied carrier with integral boundary;
* \(S_K\) is a witnessed subdivision or refinement map;
* \(K^\vee\) is a supported incidence dual;
* \(\mathsf{Guard}\) and \(\mathsf{Branch}\) distinguish partiality from analytic continuation;
* \(\mathsf{Metric}\) contains declared geometry or Hodge data; and
* \(\mathsf{Index}\) contains virtual families, observation, reindexing, and schedules.

Only constructed fields are populated.  This record is not yet asserted to be
a fibration, double category, stack, operad, universal compiler IR, or final
ontology.  Those names should be earned by interaction and composition laws.

## 23. Global significance and remaining gap

Theory 9 had a common geometry without a common semantic functor.  Theory 10
now has:

\[
\boxed{
\text{a cross-sector semantic category}
+\text{ a positive directed non-Boolean integral carrier}.}
\tag{10.38}
\]

That is a significant advance.  The functor theorem explains when local
operation updates become coherent global state semantics.  The triangle shows
that comparison geometry and Stokes-type chain laws are not confined to
Boolean concurrency cubes.  The `Map_N` lift shows how the construction can
remain symbolic at scale.

The principal remaining gap is interaction.  The semantic functors are fully
realized in factor and EML, while the strongest non-Boolean integral carrier
comes from the polynomial rewrite fiber.  Its semantic image is constant and
local, not yet an interacting fibration of rich semantic objects over a
non-Boolean carrier.  Branches, factorization, proof constructors, Work2
homology, and metrics still attach through separate typed adapters.

## 24. High-value successor campaign

The next campaign should construct an **interacting semantic carrier with one
branch-aware representation comparison**.

A coherent discovery-driven scope is:

1. define a minimal carrier-over-state record in which supplied directed
   2-cells map to semantic comparisons without becoming proof cells;
2. assemble several sharing Work-44 triangles or a triangle-plus-bigon patch,
   so indexed copies interact through actual shared states or edges;
3. construct the same record for one EML operation with two representations,
   preferably an EML root/log macro and its algebraic-cover or local-germ
   representation;
4. make domain and branch transport explicit on a simply connected positive
   region before probing monodromy around a branch locus;
5. test whether a factorization or prime-sensitive polynomial invariant is
   visible in the semantic fiber, chain topology, or comparison dual;
6. retain one Work2 colored/missing-joint control and one ETP missing-proof
   control;
7. lift only a surviving interacting law to a virtual indexed family; and
8. compare the resulting representation with e-graph congruence or a
   polyhedral schedule transformation on one finite costed example.

The campaign should seek one real interaction theorem, not a universal name.
A negative branch, factor, or metric transport is valuable if it identifies a
minimal missing adapter.

## 25. Retained nonclaims

Theory 10 does not assert:

* that guard erasure preserves semantic-state functors;
* that equal semantic maps erase route or occurrence tokens;
* that every closed lower boundary has a higher filler;
* that semantic comparison cells are proof cells;
* that EML sharing is injective, full, or a geometric isomorphism;
* translated-anchor naturality with a fixed target anchor;
* arbitrary-dimensional factor bases or polynomial releases;
* complex EML branch or monodromy semantics from safe-real checks;
* that every native path-pair cell is Boolean, simplicial, or regular;
* that bigons or asymmetric quadrilaterals are invalid;
* that the selected overlap triangle is a cube;
* sign-independent subdivision or Stokes identities;
* fillers for nonzero \(H_2\) classes without declared 3-cells;
* a general torsion-freeness theorem;
* an arbitrary-cell subdivision theorem;
* global regularity from one locally regular cell;
* a canonical metric, curvature, CAT structure, or Hodge star;
* Hodge spectral invariance under subdivision;
* arbitrary event permutations rather than dependency-legal schedules;
* cross-index interaction for the pointwise triangle family;
* identification of factor, EML, polynomial, ETP, Work2, and HDAG targets;
* a complete EML equational theory or Reidemeister presentation;
* a universal compiler IR or proof that higher cells outperform e-graphs; or
* a final global category, fibration, stack, or ontology.

No currently absent adapter is declared permanently impossible.

## 26. Final governing statement

The bare essence uncovered by this campaign is:

> A dependency complex becomes semantic when typed guarded updates satisfy
> exact local diamonds.  Its directed cells retain comparisons between
> distinct routes; integral boundaries record how those comparisons glue;
> and optional dual, branch, metric, proof, and indexed structures preserve
> information that semantic evaluation alone forgets.

Equivalently,

\[
\boxed{
\text{arrangement}
=\text{dependency}
+\text{partial meaning}
+\text{witnessed comparison}
+\text{incidence}
+\text{typed optional enrichment}.}
\tag{10.39}
\]

This is not yet the final global theory.  It is the first version in which
semantic composition, natural representation change, non-Boolean directed
geometry, integral Stokes behavior, and lazy symbolic scaling coexist as
proved components of one research interface.  The remaining differences are
not clutter to erase; they are the exact locations where the next discoveries
must occur.
