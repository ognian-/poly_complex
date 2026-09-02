# Geometric relation charts

Status: discovery charter opened at Work 739.

Date: 2026-09-02.

Governing rule:

> **Freeze evidence, not ontology.**

## 1. Aim

The project now has a family of exact local adapters among polynomial
complexes, positive presentations, folds, ETP/Koszul witnesses, guarded EML
macros, amplituhedron fibers, topological proof shells, relative gradings,
and metric residuals.  The next object should make these relations locally
recognizable and composable without pretending that they all inhabit one
kind of cell.

A **geometric relation chart** is a packed collection of typed local
realizations with the same exposed interface.  It is inspired by a parsing
chart, but its carrier is an incidence hypergraph rather than a string and
its entries retain semantic, proof, geometric, and residual data.

The campaign asks whether

\[
\boxed{
\text{local relation}
+\text{typed outside context}
+\text{rank-skip exactification}
=\text{globally reusable relation cell}.}
\tag{GRC.1}
\]

## 2. Input incidence schema

A finite typed incidence schema is

\[
\mathcal I=(V,E,\operatorname{src},\operatorname{tgt},
\operatorname{type},\mathbf g,\Gamma,\mathcal R),
\tag{GRC.2}
\]

where:

- \(V\) contains real and explicitly auxiliary cells;
- each hyperedge \(e\in E\) has an ordered input interface and output
  interface;
- \(\operatorname{type}\) records carrier, semantic, proof, and data sorts;
- \(\mathbf g\) is a grade vector;
- \(\Gamma\) records domain, branch, positivity, orientation, and coefficient
  assumptions; and
- \(\mathcal R\) records realization evidence.

Incidence need not be simplicial, thin, binary, or adjacent in any one
grading.  Cyclic semantic dependency, however, must be represented
explicitly as feedback, iteration, or a fixed-point constraint; it is not
silently treated as an ordinary downward cellular boundary.

## 3. Grade vector

No single integer is allowed to carry every meaning of dimension.  The
initial grade vector is

\[
\mathbf g(c)=
(g_{\rm carrier},g_{\rm relative},g_{\rm algebraic},
g_{\rm semantic},g_{\rm resolution}).
\tag{GRC.3}
\]

The entries mean:

| coordinate | role |
|---|---|
| carrier | dimension in a chosen geometric realization |
| relative | attachment or proof-boundary degree |
| algebraic | polynomial, exterior, Koszul, or jet degree |
| semantic | level in a typed operation or observer tower |
| resolution | number and placement of auxiliary exactification stages |

Undefined coordinates are absent, not zero.  Equality of two coordinates is
evidence, never a naming convention.

## 4. Interface signature

The interface of a chart item is

\[
\sigma=(B^-,B^+,\tau,\mathbf g,\Gamma,o,\nu),
\tag{GRC.4}
\]

where \(B^-\) and \(B^+\) are ordered incoming and outgoing boundary ports,
\(\tau\) is the sort profile, \(o\) is orientation data, and \(\nu\) is a
versioned presentation identifier.

Two items may be glued only after an exact interface adapter verifies:

\[
B_1^+\cong B_2^-,
\qquad
\tau_1=\tau_2,
\qquad
\Gamma_1\wedge\Gamma_2\ \text{is admissible}.
\tag{GRC.5}
\]

Matching names or dimensions alone are insufficient.

## 5. Chart item

A chart entry has the form

\[
\mathcal C(U,\sigma)=
\bigl(
U,\sigma,Z,P,\operatorname{Res},M,\operatorname{Der},\operatorname{Cost}
\bigr),
\tag{GRC.6}
\]

with:

- \(U\): its support subcomplex or virtual cell family;
- \(Z\): semantic value, relation, solution object, or partial section;
- \(P\): proof status and witnesses;
- \(\operatorname{Res}\): information lost by exposed observers;
- \(M\): optional metric, measure, or conditioning packet;
- \(\operatorname{Der}\): packed derivations producing the entry; and
- \(\operatorname{Cost}\): observer-specific cost data.

The chart key never consists only of a numerical value.  At minimum it
contains the interface, semantic theory, guards, coefficient system,
orientation policy, and realization level.

## 6. Grammar productions

A production is a typed span or cospan

\[
(\mathcal C_1,\ldots,\mathcal C_k)
\xRightarrow{\rho}
\mathcal C
\tag{GRC.7}
\]

with:

- a gluing map on interfaces;
- a semantic composition theorem or declared constraint semantics;
- guard transport;
- proof provenance;
- a residual map;
- a realization effect; and
- an optional cost transformer.

Initial production kinds are:

\[
\begin{array}{l}
\text{glue},\ \text{substitute},\ \text{whisker},\ \text{restrict},\
\text{residue},\\
\text{fold},\ \text{factor},\ \text{refine},\ \text{coarsen},\
\text{differentiate},\\
\text{pull back metric},\ \text{exactify skip},\
\text{attach proof cell}.
\end{array}
\tag{GRC.8}
\]

A production may be partial.  Its admissibility guard is part of its type.

## 7. Rank-skipping production

A declared skip

\[
J_{r,s}:R_r\longrightarrow R_s,\qquad r-s>1,
\tag{GRC.9}
\]

must state which grade is skipped and whether \(J\) is incidence,
evaluation, compilation, proof transport, or another semantic map.

It cannot be represented as an iterated chain differential:

\[
\partial^{r-s}=0
\qquad (r-s\ge2).
\tag{GRC.10}
\]

The chart therefore stores \(J\) as a separate semantic readout while a
phantom bridge normalizes its incidence profile.

## 8. Private paired-cylinder exactification

For every finite additive skip, the first candidate normalization is a
private paired cylinder.  It contains source and target copies and a phantom
pair at every missing rank.  A valid repair must provide

\[
i:C\to\widetilde C,\qquad
q:\widetilde C\to C,\qquad
h:\widetilde C\to\widetilde C[1],
\tag{GRC.11}
\]

such that

\[
qi=\operatorname{id}_C,
\qquad
iq-\operatorname{id}_{\widetilde C}
=\widetilde\partial h+h\widetilde\partial.
\tag{GRC.12}
\]

Equivalently, the relative phantom attachment is acyclic:

\[
H_*(\widetilde C,C)=0.
\tag{GRC.13}
\]

The semantic square is separate:

\[
\operatorname{readout}
\circ\operatorname{bridge}
=J.
\tag{GRC.14}
\]

Equations (GRC.12) and (GRC.14) answer different questions.

## 9. Shared repairs and interaction obstruction

Private bridges are modular but may be large.  If repairs share helpers and

\[
D=d+\sum_i\delta_i,
\]

then individual square-zero conditions do not suffice.  Every pair must
satisfy

\[
\boxed{\delta_i\delta_j+\delta_j\delta_i=0.}
\tag{GRC.15}
\]

Higher overlap may create further coherence data.  The bridge interaction
graph and its obstruction labels belong in the chart.  Helper sharing is an
optimization only after these equations pass.

## 10. Realization ladder

Every chart item carries exactly one evidenced level of the following
ladder, together with any comparison maps:

| level | required evidence |
|---|---|
| formal incidence | a typed source/target declaration |
| signed linear | exact matrices over a named coefficient system |
| chain | adjacent differential with \(\partial^2=0\) |
| homology-neutral repair | explicit contraction or relative acyclicity |
| polygraphic | generators, paths, fillers, and composition laws |
| cellular | attaching maps and cellular boundary agreement |
| regular-CW | closure and attaching regularity |
| polyhedral | certified geometric realization |
| metric | lengths, angles, measures, or Hodge stars with transport law |

A phantom chain cell is not thereby a native ETP, cellular, or polyhedral
cell.

## 11. Relational inside semantics

For finite constraint fixtures, local semantics is represented by a relation
on named ports.  If \(R_1\) and \(R_2\) share ports, gluing is natural join:

\[
R_1\Join R_2.
\tag{GRC.16}
\]

Internal ports are hidden by projection.  Natural join is associative and
commutative up to canonical port order, so different valid decomposition
orders give the same relational semantics.

This supplies the first exact chart kernel for arbitrary factor incidence.
It does not make unrestricted hypergraph parsing efficient.

## 12. Outside/context action

A context \(C[-]\) transports a local item without erasing its provenance:

\[
\rho:P\Rightarrow Q
\quad\longmapsto\quad
C[\rho]:C[P]\Rightarrow C[Q].
\tag{GRC.17}
\]

The campaign tests whether the following are typed representations of one
context-composition interface:

| observer | outside action |
|---|---|
| polynomial | spectator multiplication |
| ETP/Koszul | whiskering and coefficient action |
| EML/analytic | guarded substitution and chain-rule jet transport |
| fold | nesting or postcomposition |
| topology | attachment along a common boundary |
| metric | pullback or congruence |
| factorization | extension of a presentation support |

The operations are not asserted to be identical.  The proposed commonality
is the action law

\[
\operatorname{Act}_{C_2\circ C_1}
=\operatorname{Act}_{C_2}\circ\operatorname{Act}_{C_1}
\tag{GRC.18}
\]

on each admitted observer, with explicit residuals when an observer is
lossy.

Theory 50 gives the motivating polynomial instance:

\[
A_{T'}-A_T
=
\underbrace{\prod_{s\in S}h_s}_{\text{outside}}
\underbrace{z_{abcd}}_{\text{inside}}.
\tag{GRC.19}
\]

## 13. Packed ambiguity

Entries with the same typed boundary may have several derivations:

\[
\operatorname{Der}(\mathcal C)
=\{d_1,\ldots,d_k\}.
\tag{GRC.20}
\]

They may be packed together only when their shared semantic status is
certified.  Otherwise they remain neighboring candidate entries.

Examples of meaningful ambiguity include:

- triangulations of a polygon;
- positive adjoint presentations;
- EMLL tree and DAG realizations of one guarded macro;
- alternative tensor factorizations;
- private and compatible shared phantom repairs;
- different residue orders with orientation signs; and
- different fold histories with one effective output.

The positive presentation polytope must not be collapsed to its secondary
image merely because their vertices correspond in a finite panel.

## 14. Bounded-width computation

The chart is organized over a tree decomposition or another versioned
interface decomposition of the incidence hypergraph.  Its complexity is
parameterized by:

\[
w=\max\{\text{exposed interface width}\},
\tag{GRC.21}
\]

the local domain size, grammar size, and number of retained semantic
alternatives.

For fixed \(w\) and finite port domains, relational join and projection give
a finite dynamic program.  No polynomial-time, completeness, or compactness
claim is made for arbitrary unbounded incidence.

Virtual or indexed cells may remain symbolic.  Materialization is not part
of recognition unless a checker requests a finite witness.

## 15. Truth, provenance, and cost

Truth and optimization are separate fields.

An entry may carry a Pareto cost

\[
(n_{\rm real},n_{\rm phantom},w,\text{proof depth},
\text{residual rank},\text{metric distortion},\text{guard cost}),
\tag{GRC.22}
\]

but cost cannot merge entries, discharge a guard, or create a proof cell.

The initial truth states are:

\[
\text{literal},\quad
\text{derived},\quad
\text{externally proved},\quad
\text{finite exact},\quad
\text{candidate},\quad
\text{obstructed}.
\tag{GRC.23}
\]

Reflection may only create candidate entries.

## 16. Seed lineage panel

The first grammar will contain one bounded fragment for each row:

| lineage | seed object | expected chart role |
|---|---|---|
| poly | contextual wall circuit | exact inside relation |
| factorization | positive adjoint presentations | ambiguity fiber |
| secondary fold | normalized GKZ image | effective packed geometry |
| ETP/Koszul | syzygy and contraction filler | proof entry |
| EML | guarded strong-real macro and finite jets | partial context action |
| Work2/HDAG | square or pentagon proof shell | higher derivation cell |
| amplituhedron | source–Plücker–wall adapter | typed multistage incidence |
| object per dimension | relative/internal bigrading | chart grade vector |
| metrics | determinant line and residual Gram | lossy observer |
| equations | finite relation/factor graph | relational inside semantics |

These seeds are frozen summaries or fresh minimal fixtures.  Historical Work
executables are not replayed.

## 17. Discovery targets

The first three mathematical frontiers are:

1. **Relative/Koszul double complex.**  Construct an actual relative
   restriction map of Koszul complexes and test the total signed square.
2. **Nonlinear Plücker relation object.**  Replace the false affine-wall
   model at target corank two by a polynomial relation or syzygy object.
3. **Relation-aware positive boundary map.**  Determine whether positive
   residue and secondary boundary naturality are functions,
   correspondences, spans, or obstructed.

A fourth cross-cutting query asks whether polynomial spectator action, proof
whiskering, analytic chain rules, fold nesting, and metric pullback satisfy
one typed context-action interface.

## 18. Candidate-blind discovery protocol

The discovery sequence is:

\[
\text{charter}
\to\text{exact fixtures}
\to\text{chart rows}
\to\text{candidate-blind corpus}
\to\text{reflection}
\to\text{independent checker}
\to\text{attack/formal gate}.
\tag{GRC.24}
\]

The corpus contains no candidate fields, scores, search results, or expected
discoveries.  Reflection assigns visibility only.  The independent checker
reconstructs candidates without importing the search module or consuming
its scores.

## 19. Strong controls

Every implementation must reject:

- a one-branch phantom repair;
- an intermediate-target orphan residual;
- a square-zero but nonacyclic attachment advertised as homology-neutral;
- incompatible shared helpers with a nonzero cross term;
- a signed chain matrix advertised as a regular-CW realization;
- equal interfaces advertised as equal semantics;
- an EML equality with a missing branch or domain guard;
- a metric reset advertised as pullback covariance;
- a secondary collision advertised as coefficient equality;
- a target-corank-two divisor advertised as affine;
- a circular derivation used as its own proof; and
- a low-cost candidate promoted without evidence.

## 20. Frozen nonclaims

This campaign does not assume:

- that a completed global relation complex already exists;
- that all cell incidence is efficiently parsable;
- that every incidence structure has a regular-CW realization;
- that phantom exactification preserves application semantics without a
  readout theorem;
- that private repair is minimal or functorial;
- that shared helper compression is always possible;
- that chart ambiguity is semantic equality;
- that common context syntax makes observer actions identical;
- that every higher cell is homological;
- that positive maps are linear;
- that analytic branches glue globally;
- that finite recognition proves grammar completeness; or
- that reflection proves or ingests a relation.

## 21. Campaign gates

The campaign succeeds mathematically if:

1. every admitted finite additive skip has an exact private repair with
   \(i,q,h\) and separate readout;
2. a bounded-width relational chart is sound under gluing and projection;
3. several hidden cross-lineage motifs are recognized without false merges;
4. a large ambiguity family is packed more compactly than explicit
   enumeration;
5. at least one discovery target yields a theorem, a useful obstruction
   class, or a corrected representation; and
6. every promoted statement passes an independent and adversarial gate.

The engine is a discovery instrument.  Its success is measured by the
mathematics it makes visible, not by the number of chart entries it creates.

## 22. Theory 51 closure

Works 739--755 executed this charter. The resulting promoted object is
published in [theory-51.md](theory-51.md), with operational map
[geometric-chart-observer-atlas.md](geometric-chart-observer-atlas.md).

The campaign constructed private rank-skip exactification, its mixed sharing
obstruction, an eight-level realization ladder, a finite relational kernel,
typed context actions, a twelve-lineage seed grammar, blinded recognition,
Catalan packing, derived square/pentagon links, residual/Schur metrics, a
relative/Koszul double complex, nonlinear Plücker relation cells, positive
spans, and guarded analytic/calculus objects.

Independent reconstruction sharpened (GRC.1). A local relation is globally
reusable precisely relative to an observer that descends through its kernel
pair; otherwise the chart must retain sufficient fiber/residual data. A higher
relation cell additionally needs a regular oriented semantic link. Multivalued
transport is composed as a total semantics-commuting span.

The charter is therefore **executed, not closed as ontology**. General
separator complexity, global coherence generation, nonlinear Gale geometry,
genuine amplituhedron residue spans, and analytic sheaf semantics remain
explicit reopenings.

## 23. Theory 52 smooth weighted enrichment

Works 758–774 execute the smooth campaign. The chart now separates three
layers—typed discrete relations, generated smooth plots/local sections, and a
D-topological/homological shadow—and connects them only through explicit
adapters. Weighted inside/outside evaluation carries exact first and second
jets; quotient folds carry kernel-pair, metric, Hessian, and rank-ideal gates;
ambiguity links carry discrete connections and holonomy.

The central new chart interface is a typed representation

\[
\rho:\Pi_1(B)\to\mathcal C.
\tag{GRC.25}
\]

The path base may be a parameter lattice, a square/pentagon ambiguity link, or
an analytic continuation domain. The coefficient category may be rational
linear maps, general linear transports, sheet permutations, or additive
winding. A higher cell fills a loop only relative to the chosen
representation. This supplies a common grammar production without declaring
the coefficient categories equal.

The integrated chart is best viewed as a residual-complete observer lattice.
Every admitted lossy arrow names what it forgets; seven collisions prove the
branches cannot be flattened. A candidate-blind homological sieve can rank
cross-observer intersections, but its output remains outside the theorem
ledger until independent reconstruction and adversarial review.

The resulting scoped theory is published in [theory-52.md](theory-52.md) and
its operational selector in
[smooth-weighted-chart-observer-atlas.md](smooth-weighted-chart-observer-atlas.md).
The old frontier is enriched rather than erased: global sheaf semantics,
nonlinear covariant folds, ramification/monodromy comparison,
local-system-enriched ETP, metric curvature, differential/integral
object-per-dimension, genuine amplituhedron residues, and real search
benchmarks remain open.

## 24. Theory 53 reflective geometric enrichment

Works 777–794 turn the observer atlas into a bounded meta-grammar. The chart
parses arbitrary incidence separators, generates typed parallel routes, and
packs virtual or independent derivations without deleting guards, observer
packets, path representations, residuals, or provenance. Square, cube, and
associahedral cells record coherence among rewrite orders.

Residual comparison is coefficient-relative. Linear maps use image/coimage
factorization, groups use based quotients and conjugacy, permutations use
sheet actions and cycle type, relations use fibers, factorization uses ideals
and normalization, metrics use Gram/energy/curvature defects, and topology
uses boundaries, homology, and attaching words. Homology is a fast sieve; an
`H1`-zero word must still pass the selected path-groupoid representation.

The reflective stage generated anonymous candidates in integer, Boolean, and
noncommutative grammars. A separate clean-room reconstruction reduced eleven
requests to three bridge families and caught all sixteen frozen controls.
This validates grammar search as a visibility layer, not a proof layer.
Theory 53 and the operational routing table are published in
[theory-53.md](theory-53.md) and
[reflective-meta-grammar-observer-atlas.md](reflective-meta-grammar-observer-atlas.md).
