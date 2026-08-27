# Arithmetic Polyhedral Complexes — Faithful Cores and Typed Fiber Geometry

## Post–Work-168 successor theory

## Abstract

This document succeeds `theory-7.md` and records the Faithful Core / Typed
Defect Fiber campaign of Works 157--168.

Theory 7 distinguished faithful interfaces from lossy ones.  Theory 8
describes what can be constructed over a lossy typed release

\[
q:R\longrightarrow S.
\]

The always-available structure is the dependent-fiber equivalence

\[
R\simeq\sum_{s:S}q^{-1}(s).
\]

A right-inverse section selects a faithful core.  A product coordinate is
strictly stronger and identifies every fiber with a declared defect type.
Commuting squares transport fibers, but require unique lifting to be
Cartesian.  Same-fiber triples support a declared kernel-pair Čech comparison
complex.  Metrics and indexed-family structure can be added when their data
are explicit.  Semantic exactness and state-complex topology remain separate
layers.

The campaign promotes nine schemas only after identical hypotheses recur in
at least two sectors.  It gives sharp counterexamples to canonical sections,
degreewise-to-chain splitting, local-to-global gluing,
commutation-to-pullback, metric-independent optima, equality-only scheduling,
and pairwise-to-joint exactness.  It also exposes the missing data behind
automatic product coordinates, inferred higher cells, and the conflation of
HDAG realization fibers with partition–forest complexes.

The resulting synthesis is

\[
\boxed{
\text{proof-relevant realization}
\xrightarrow{q}
\text{semantic interface}
\quad+\quad
\begin{cases}
\text{dependent fibers and optional faithful cores},\\
\text{typed transport and supplied comparison coherence},\\
\text{optional metric and symbolic indexed structure},\\
\text{separate exactness certificates and state topology}.
\end{cases}}
\tag{8.1}
\]

This is a common theorem substrate, not a universal carrier or final
ontology.  The governing rule remains:

> **Freeze evidence, not ontology.**

---

## 1. Immutable predecessor boundary

The immediate predecessor surfaces are frozen as:

```text
theory-7.md
  sha256 6261984c760fca6cd03a23ab823dfa738b33da153509a35d4e39702db5d17ccb

theorem-ledger-7.json
  sha256 8aaa08679d3c32ce125c27b52465f58fdda5931b10f1a208fbd61bd87b018361
```

Theory 8 imports their claims and nonclaims without rewriting them.  In
particular it retains:

- faithful common-interface reconstruction;
- typed defects for nonfaithful releases;
- the root relation/cover/local-EML chart;
- factor, coefficient, branching, and colored-P4 adapters;
- exact primitive compositions only where types match; and
- the absence of a global adapter category, global defect group, or fixed
  object-per-dimension ontology.

The new evidence begins with Work 157's typed experiment record and ends with
Work 167's exact-first promotion kernel.

---

## 2. Campaign map

The eleven research works before this capstone establish:

| Work | Construction | Earned result |
|---:|---|---|
| 157 | typed charter | five lanes, six proposed release legs, one later corrected, and explicit unbuilt fields |
| 158 | dependent fibers | canonical dependent reconstruction, exhaustive root/path sections, faithful cores, and no symmetry-fixed section |
| 159 | structured splits | corrected factor `F3` coordinate and two additive coefficient head/tail products |
| 160 | chain splitting | fine/coarse chain direct sum; two degreewise-split colored-to-neutral maps obstructed by nonzero order-two connecting classes |
| 161 | descent | exact two-chart transition cocycle, holonomy one, and no global graph-cover section |
| 162 | transport | six commuting squares, five fiberwise equivalences, and one commuting non-Cartesian P4 square |
| 163 | comparison cells | 1,997 literal kernel-pair Čech 2-cells and 5,991 unique horn fillers in five release panels |
| 164 | metric geometry | six quotient metrics, section distortion, comparison-cell path excess, and fiberwise transport measurements |
| 165 | indexed families | unbounded symbolic map/matmul schemas, legal schedules, lazy materialization, and a Strassen decomposition control |
| 166 | HDAG transfer | bounded complete-lineage realization, strict exactness hierarchy, pairwise/joint obstruction, and a literal P4 theorem bridge |
| 167 | promotion | seven positive schemas and two negative boundaries across ten sectors |

Every work has a sealed production report, a separate executable
reconstruction, and a release gate.  Works 158--167 also have generic Lean
cores where a formal theorem is claimed.

---

## 3. The minimal release kernel

The common required object is deliberately small:

\[
\mathsf{Release}(R,S)=\{q:R\to S\}.
\tag{8.2}
\]

Here `R` is a proof-relevant or arrangement-rich representation and `S` is a
declared retained interface.  The types carry coefficient, domain, branch,
orientation, port, and lineage information as appropriate.

The release alone supports a dependent fiber

\[
\mathsf{Fib}_q(s)=\{r:R\mid q(r)=s\}
\tag{8.3}
\]

and the canonical equivalence

\[
r\longmapsto(q(r),(r,\operatorname{refl})):
R\simeq\sum_s\mathsf{Fib}_q(s).
\tag{8.4}
\]

No choice is used in (8.4).  This matters because the fibers may vary in
cardinality and mathematical type.

The optional layers are:

```text
section / faithful core
product coordinate
transport square
declared comparison complex
metric
symbolic index family
symmetry action
source exactness certificate
separate state chain complex.
```

None is inferred from the presence of another.

---

## 4. Faithful cores are selected restrictions

A section is a right inverse

\[
\sigma:S\longrightarrow R,
\qquad q\sigma=\operatorname{id}_S.
\tag{8.5}
\]

Its range is a faithful core:

\[
q|_{\operatorname{range}\sigma}:
\operatorname{range}\sigma\xrightarrow{\sim}S.
\tag{8.6}
\]

This is a theorem for arbitrary types.  In the finite root and path fixtures,
all sections were enumerated.  In the HDAG word fixture, all shortest
sections were enumerated.  Every section gives a faithful restriction.

The word “core” therefore means a selected reconstructible subcarrier.  It
does not mean:

- a canonical normal form;
- the zero locus of every coordinate;
- a deformation retract;
- a homological core; or
- a hardware-optimal implementation.

Those stronger meanings require additional evidence.

### 4.1 Noncanonicity is structural

The root fiber-swap action fixes none of 16 sections.  Coefficient kernel
shears fix none of the 8 and 4 linear sections.  Conjugation on the bounded
HDAG realization fixes none of its nine shortest sections.

Thus:

\[
\boxed{
\text{a faithful core may exist abundantly while no invariant core exists}.}
\tag{8.7}
\]

A chosen chart, coordinate, metric, or objective may still select a useful
relative core.  Its dependency must remain visible.

---

## 5. Product coordinates are additional structure

A uniform defect coordinate consists of

\[
e:R\xrightarrow{\sim}S\times D,
\qquad q=\pi_1e.
\tag{8.8}
\]

Then each fiber is equivalent to `D`, and each `d:D` supplies a section.

Three literal coordinates were found:

\[
R_{\rm fresh}\simeq S_{\rm named}\times\mathbb F_3,
\]

\[
\mathbb F_2^4\simeq\mathbb F_2\times\mathbb F_2^3,
\qquad
\mathbb F_2^3\simeq\mathbb F_2\times\mathbb F_2^2.
\tag{8.9}
\]

The factor coordinate required a correction discovered in Work 159.  The
naive projection missed 36 of 81 raw records.  With

\[
\delta=x_R-x_L,
\qquad
q(r)=(x_L,y,z,o-\delta z),
\]

the coordinate becomes bijective and its zero fiber is exactly COPY.

This example shows why product coordinates are discoveries rather than
automatic consequences of uniform finite fibers.  Even another bijective
coordinate can have the wrong zero locus.

---

## 6. Splitting depends on the ambient mathematical type

Set-theoretic, additive, degreewise, and chain splitting are distinct.

The fine-to-coarse P4 chain map has two explicit integral chain sections and
a direct-sum decomposition with its duplicate-lineage kernel complex.  A
lineage involution exchanges the two sections, so neither is invariant.

The coarse-to-neutral and fine-to-neutral maps split in each degree as free
abelian groups, but neither has a chain section.  The neutral order-two class
has a selected lift whose boundary gives a nonzero connecting class.  Any
chain section would produce a closed lift, contradicting that obstruction.

Therefore:

\[
\boxed{
\text{degreewise split}\not\Rightarrow\text{chain split}.}
\tag{8.10}
\]

The connecting theorem is generic, but the current nonzero instances remain
specific to the two colored P4 arrows.

---

## 7. Local sections and descent

The root chart experiment provides local sections on two chart vertices.
Transitions on the two overlap edges are respectively the identity and deck
flip.  Their sum around the graph cycle is one in `F2`.

All four chartwise sheet choices fail one overlap equation.  Consequently the
connected double cover has no global graph section, even though every local
transition is a fiber equivalence.

The sharp statement is

\[
\text{global section exists}
\iff
\text{cycle holonomy vanishes}
\tag{8.11}
\]

for the declared graph model.  It is not yet a global theorem about analytic
square roots, logarithms, sheaves, or arbitrary covers.

Descent is therefore an optional layer above faithful local cores, not a
synonym for their existence.

---

## 8. Fiber transport and the Cartesian boundary

A commuting square

\[
\begin{array}{ccc}
R&\xrightarrow{f}&R'\\
q\downarrow&&\downarrow q'\\
S&\xrightarrow{g}&S'
\end{array}
\qquad
q'f=gq
\tag{8.12}
\]

always restricts to a fiber map

\[
q^{-1}(s)\longrightarrow(q')^{-1}(g(s)).
\tag{8.13}
\]

Fiber equivalence requires injectivity and an appropriate lifting condition.
The factor translation, two coefficient shears, and two root transitions
satisfy it.  The colored fine-to-coarse square over neutral P4 does not: its
positive-degree relative kernel ranks are `(10,21,8)`.

Hence:

\[
\boxed{
\text{commuting}\not\Rightarrow\text{Cartesian}.}
\tag{8.14}
\]

The relative fiber is useful information about what transport forgets.

---

## 9. Supplied comparison cells

For a typed release, the kernel pair has arrows

\[
R\times_SR=\{(r_0,r_1):q(r_0)=q(r_1)\}.
\]

A same-fiber triple gives a literal comparison 2-cell in the declared Čech
complex.  Its boundary compares

\[
(r_0,r_1),(r_1,r_2)
\qquad\text{with}\qquad
(r_0,r_2).
\tag{8.15}
\]

Work 163 constructs 1,997 such cells over root, path, factor, and coefficient
releases.  Work 166 constructs 3,118 more over a bounded word realization.
All three kinds of 2-horn have unique fillers.

This is the first higher construction promoted across five sectors.  Its
interpretation is exact:

> The Čech cells certify formal coherence among representatives already
> declared equal by `q`.

They do not certify that a recombined source history existed, that the cells
belonged to the original polyhedral carrier, or that an all-length nerve is
contractible.  Those are separate claims.

---

## 10. Exactness is separate from quotient coherence

The HDAG papers distinguish:

\[
\text{path-multiset exact}
\Longrightarrow
\text{path-set exact}
\Longrightarrow
\text{image valid}.
\tag{8.16}
\]

Both converses fail.  Removing a duplicate preserves support but not
multiplicity; adding an extra expressed path preserves input image validity
but not exact support.

There is a second independent obstruction.  Three pairs may each be
witnessed in different histories while their joint triple has no witness.
The Work-136 parity ensembles and the HDAG coherence fixture instantiate this
same boundary in different carrier kinds.

Therefore the following layers must not be collapsed:

```text
semantic equality of released values
formal comparison coherence in a kernel-pair nerve
source support exactness
source multiplicity exactness
joint-history exactness.
```

A fingerprint or exhaustive joint-lift registry supplies information the
quotient alone does not contain.

---

## 11. Metric fiber geometry

When a source metric is declared, minimum inter-fiber distance need not be a
metric on the quotient.  Theory 8 uses its shortest-path closure:

\[
d_q(s,t)=\operatorname{spath}
\min_{q(r)=s,q(r')=t}d_R(r,r').
\tag{8.17}
\]

Every release is then nonexpanding.  A right-inverse section satisfies

\[
d_q(s,t)\le d_R(\sigma s,\sigma t).
\tag{8.18}
\]

Six finite schemas measure fiber diameters, section distortion, and transport.
The path and two coefficient schemas have unique isometric sections under
their declared metrics.  Root sections tie in dilation but one minimizes
total excess.  Factor generator Hamming ties all constant-defect sections,
whereas full-record Hamming favors COPY.

This fork is positive evidence and a guardrail:

\[
\boxed{
\text{geometry can select an algebraically meaningful core, but only
relative to declared metric data}.}
\tag{8.19}
\]

For a supplied comparison cell, the broken-path excess

\[
d(r_0,r_1)+d(r_1,r_2)-d(r_0,r_2)
\]

is a genuine measured statistic.  It is not yet promoted as angle, curvature,
or a CAT condition.

---

## 12. Symbolic indexed computation

A large complex should be represented by finitely many schemas rather than a
materialized operation graph.  For a pointwise release,

\[
q^I(x)(i)=q(x(i)),
\]

and every index equivalence `e:J≃I` gives

\[
q^J(e^*x)=e^*(q^Ix).
\tag{8.20}
\]

This theorem occurs in the factor family and the bounded HDAG lineage model.
Work 165 also stores a symbolic matmul domain, tiling coordinates, and fixed
dependences.  Five schedules preserve those dependences; reverse `k` computes
the same exact result but reverses all 74 ordered accumulation edges.

Strassen changes eight scalar products to seven.  It is an exact ring
decomposition, not a reindexing of the same operation instances.  Thus:

```text
reindexing/schedule       same indexed operations and legal dependence order
decomposition             different operations, same mathematical map
approximation             different semantics with an error certificate.
```

These distinctions are prerequisites for a geometry-based optimizer.

---

## 13. Complete lineage and the HDAG bridge

Work 166 uses a bounded exact model:

\[
q:W_{\le3}(a,b,c)\longrightarrow S_3,
\]

where `a,b,c` are the three transpositions.  Forty words realize six
permutations with fiber profile

\[
2\times3+1\times4+3\times10.
\]

There are 36,000 set sections and nine shortest sections.  Conjugation forms
three orbits of three and fixes no shortest section.  The global realization
is lossy, while every selected six-word core is faithful.

This models Paper 3's architectural distinction:

```text
canonical semantic realization
noncanonical proof-relevant implementation
formal coherence within realization fibers.
```

It does not replay the paper's 7,440 semantic morphisms or prove its
all-length Čech theorem.

### 13.1 The literal P4 theorem transfer

Work 138 already gives a natural `S_m`-equivariant integral chain
isomorphism between the neutral occurrence complex and the partition–forest
complex through `m=4`.  Hence

\[
H_2(P_4)=\mathbb Z/2
\]

is a type-matched shared theorem object.  Work 160's connecting obstructions
land in that same neutral complex.

This is distinct from a realization fiber.  Complete-lineage Čech fibers are
formal nerves of word representatives; `P_m` is an integral cubical chain
complex of fold states.  Their different topology is expected, not a
contradiction.

---

## 14. Exact-first promoted schemas

Work 167 applies one rule: identical hypotheses in at least two distinct
sectors.  Seven positive theorems pass:

1. dependent-fiber reconstruction;
2. section-to-faithful-core equivalence;
3. fiber equivalence from supplied product coordinates;
4. fiber maps from commuting squares and their composition;
5. direct/composite coherence in a declared kernel-pair Čech 2-cell;
6. the nonexpanding section lower bound; and
7. pointwise indexed reindexing naturality.

Two negative boundaries also pass:

8. no invariant section when the declared section action has no fixed point;
9. pairwise witnesses do not force joint support.

Across these schemas there are 27 evidence instances in ten named sectors,
with no hypothesis mismatch or one-sector promotion.

The promoted object is therefore a theorem interface with optional fields,
not a claim that every sector inhabits every field.

---

## 15. Relationship to the main polynomial line

The original polynomial face-sum invariant remains the simplest semantic
sector.  A polynomial complex has at least three potentially different
representations:

```text
proof-relevant occurrence/cell arrangement
released polynomial or coefficient interface
factorized or expanded implementation.
```

Theory 8 clarifies the questions to ask of each release:

- Is it faithful on a selected core?
- What stays in each dependent fiber?
- Is there a structured factor coordinate?
- Which rewrites transport fiber data?
- Which comparison cells are actually supplied?
- Does a metric live on the carrier, the fiber, or the quotient?
- Can the construction lift pointwise to a virtual indexed family?

Polynomial equality alone answers none of the arrangement questions.  It is
one possible `S`, not the whole complex.

---

## 16. ETP, Exp-Minus-Log, and factorization

### 16.1 ETP

ETP continues to provide a regular expression-tree representation and
candidate operation geometry.  It enters the release kernel only through a
literal evaluator or representation map.  Similar arity, dimension, or
semantic value does not construct that map.

### 16.2 Exp-Minus-Log

The Exp-Minus-Log operator

\[
E(x,y)=e^x-\log y
\]

remains a distinguished microscopic chart for elementary-function syntax.
The root experiment shows how a finite EML macro can meet an algebraic
relation and cover locally while retaining domain, branch, deck, and jet
data.

Theory 8 does not identify EML expression fibers with HDAG transaction
fibers.  A typed adapter between analytic partial maps and occurrence
relations remains a high-value open construction.

### 16.3 Factorization

Factor graphs provide the strongest current product-coordinate instance.
The occurrence difference is not merely a cardinality defect; it is an affine
`F3` torsor coordinate with a COPY zero section.  The metric fork then shows
how alternative carrier geometries can or cannot rediscover that section.

This is a plausible template for factorization more broadly: retain a
semantic boundary, an implementation fiber, optional structured coordinates,
and explicit cost geometry.

---

## 17. Object-per-dimension and topological meaning

The campaign does not revive a fixed dictionary such as “dimension two is
multiplication.”  Instead, dimension can carry several typed roles:

```text
native operation cell
proof-rewrite history
comparison simplex
state-transition cube
chain degree
metric face or tile.
```

The role is declared by the carrier and its attaching maps.  Work 163's Čech
2-cells and P4's chain 2-cells are both genuine two-dimensional structures,
but they have different vertices, boundaries, and semantics.

This is the productive form of object-per-dimension: dimensions organize
incidence and composition inside a typed chart; adapters, not numerology,
relate charts.

---

## 18. Work2 topology and coefficient interfaces

The Work2/current bridge remains a cospan

\[
\mathbb F_2^4\longrightarrow\mathbb F_2
\longleftarrow\mathbb F_2^3.
\]

Theory 8 adds explicit head/tail product coordinates, linear-section
censuses, kernel shears, quotient metrics, and symbolic-family compatibility
on the selected maps.  It still supplies no carrier, history, or chain map
between the source projects.

The topological bridge is instead P4, where an explicit integral chain
isomorphism exists.  This demonstrates the governing method:

> A narrow literal chain adapter supports more transfer than a broad analogy
> between coefficient tables.

---

## 19. Toward a computational geometry

The release kernel suggests a multiscale optimizer architecture:

\[
\begin{array}{c}
\text{semantic macrocomplex}\\
\downarrow\text{ selective refinement}\\
\text{proof-relevant realizations over a stable interface}\\
\downarrow\text{ comparison cells and certified identities}\\
\text{structured implementation fibers}\\
\downarrow\text{ metric/cost extraction}\\
\text{hardware realization}.
\end{array}
\tag{8.21}
\]

The semantic object remains an anchor.  Alternative schedules,
decompositions, and approximations occupy typed layers and carry different
certificates.  Indexed schemas keep large operation families virtual.

The higher-dimensional contribution is not merely visual.  Independent
rewrites can be represented by commuting comparison cells rather than all
sequences being enumerated.  Work 163 supplies the first finite comparison
geometry; whether it compresses useful optimization spaces beyond e-graphs
remains an empirical question.

---

## 20. A prospective global object

The evidence supports a provisional layered record

\[
\mathsf{FibredArrangement}_\Gamma=
(R,S,q,\mathsf{Fib},\mathsf{Choice},\mathsf{Coord},
 \mathsf{Trans},\mathsf{Comp},\mathsf{Exact},
 \mathsf{State},\mathsf{Metric},\mathsf{Index}).
\tag{8.22}
\]

Only `(R,S,q,Fib)` is always present.  The remaining fields are optional:

- `Choice` is a section or atlas of local sections;
- `Coord` is a structured product chart;
- `Trans` contains commuting squares and typed fiber maps;
- `Comp` is a supplied comparison complex;
- `Exact` stores support, multiplicity, joint, or analytic certificates;
- `State` is a separate chain/cubical complex of states;
- `Metric` contains declared distances and costs; and
- `Index` stores virtual families, schedules, and guards.

This record is a research interface.  Theory 8 does not claim that it is a
fibration, stack, equipment, double category, higher topos, or universal
compiler IR.  Those names become appropriate only after their axioms are
constructed.

---

## 21. Open bridges

The following questions are now sharply posed.

1. **EML/HDAG adapter.**  Can an analytic EML macro and a complete-lineage
   operation relation share a typed partial-map interface with branch data?
2. **Higher Čech structure.**  Which releases admit all-length comparison
   nerves, contractions, or meaningful nontrivial higher topology?
3. **Joint semantic cells.**  Can source joint witnesses attach semantic
   fillers above formal kernel-pair cells?
4. **Chain realization of lineage.**  Can a word-realization release be
   linearized so Work 160's nonsplitting theorem applies literally?
5. **Descent beyond roots.**  Do factor, coefficient, or implementation cores
   form useful local atlases with measurable obstruction cocycles?
6. **Metric naturality.**  Which adapters transport declared metrics, Hodge
   operators, or error bounds, and which change them predictably?
7. **Decomposition discovery.**  Can tensor or polynomial identities create
   new parameterized fiber rewrites analogous to Strassen?
8. **Approximation.**  Can errors and validity regions compose over the same
   indexed comparison geometry?
9. **P4 transfer.**  Which theorems about partition–forest state topology feed
   back into arithmetic occurrence complexes, and conversely?
10. **Universality threshold.**  Which optional-field axioms recur often
    enough to justify a stronger categorical name?

Each is an invitation to add data, not a declaration that missing data cannot
exist.

---

## 22. Retained nonclaims

Theory 8 does not assert:

- a canonical section for every surjection;
- a product split from constant fiber cardinality;
- equality of set, additive, degreewise, and chain splitting;
- a global analytic root section or sheaf theorem;
- that every commuting square is Cartesian;
- that formal Čech cells are native semantic cells;
- an all-length Čech theorem from the two-skeleton;
- that pairwise witnesses determine joint or multiset exactness;
- one canonical metric or cost model across representations;
- that path excess is already curvature;
- equality of denotation, schedule, decomposition, and approximation;
- an identification of realization fibers with partition–forest complexes;
- a carrier or history map from the Work2/current coefficient cospan;
- an EML/HDAG adapter;
- one fixed operation per cell dimension;
- a global defect type, factorization system, fibration, stack, equipment,
  higher category, or compiler IR; or
- that any absent structure is permanently impossible.

---

## 23. High-value successor campaign

The next campaign should probe a **semantic-cell / state-topology bridge**.
The release kernel is now stable enough that the next gain should come from
one new interaction between optional layers, not another list of release
maps.

A high-value scope is:

1. choose two releases with actual Čech 2-cells and one source joint-witness
   system;
2. construct a typed map, span, or obstruction between formal comparison
   cells and semantic joint cells;
3. linearize the comparison/state data in one bounded fixture and test chain
   transport, including the Work-160 closed-lift obstruction;
4. add one declared metric and ask whether the chain or semantic transport is
   nonexpanding, isometric, or has a measured defect;
5. lift the surviving construction to a symbolic indexed family; and
6. compare the result with an EML/factor or HDAG/P4 lane only when a literal
   interface matches.

A failed bridge with a minimal type or boundary obstruction is a successful
outcome.  Promotion should again require identical hypotheses in two sectors.

---

## 24. Final governing statement

A complex of mathematical operations carries more than a denotation and more
than an evolution sequence.  It carries:

```text
local typed operations
incidence and joint placement
proof-relevant realizations
a released semantic interface
the fibers of forgotten lineage
optional faithful cores and coordinates
transport squares and supplied comparison cells
source exactness certificates
separate state topology
metric, cost, and symbolic index data.
```

Theory 8 adds the first common calculus for these layers:

> Release maps canonically organize realizations into dependent fibers.
> Sections expose faithful cores; stronger coordinates, descent, transport,
> comparison cells, metrics, indexed structure, exactness, and state topology
> are additional typed data with their own theorems and obstructions.

That calculus brings the polynomial, factor, coefficient, root/EML, Work2,
object-per-dimension, compiler, and HDAG lineages materially closer to a
global theory.  Its strength is precisely that it unifies their interfaces
without erasing the structures that make each lineage informative.
