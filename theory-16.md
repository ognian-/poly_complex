# Arithmetic Polyhedral Complexes — Native Tetrahedral Coherence

## Abstract

Works 257–270 extend intrinsic cellular higher descent by one full coherence
degree.  The oriented simplex now carries the literal tower

\[
\boxed{
\text{presentation vertex}
\longrightarrow
\text{correction edge }Q
\longrightarrow
\text{comparison face }H
\longrightarrow
\text{tertiary volume }K.}
\tag{16.1}
\]

The grading is not mnemonic.  In the Hom complex,

\[
\delta_r(f)=df-(-1)^rfd,
\tag{16.2}
\]

so that

\[
\delta Q=dQ+Qd,\qquad
\delta H=dH-Hd,\qquad
\delta K=dK+Kd.
\tag{16.3}
\]

For the admitted oriented tetrahedron, all four faces are native and
\(H=-f\); the volume is native and \(K=-t\).  Its boundary is the alternating
shell

\[
dK=H_{123}-H_{023}+H_{013}-H_{012}.
\tag{16.4}
\]

Removing the volume leaves a genuine \(H_2\) obstruction.  Attaching it with
multiplicity \(m\) gives \(\mathbb Z/m\), with \(m=0\) interpreted as
\(\mathbb Z\).  Rectangular coefficient maps preserve the tower but need not
reflect it.

The same degree-three boundary shape recurs natively in the coordinate-prime
Taylor/Koszul factor simplex and in a supplied HDAG joint-history three-event.
A bounded Taylor-backed ETP constructor gives a typed proof lift.  Ordinary
EML logarithm-transition data does something complementary: strict branch
cocycles have zero higher defects, while winding obstructs a lift.  It does
not supply a nonzero intrinsic \(H\) or \(K\) without additional gerbe-like
structure.

Thus the unified direction is now

\[
\boxed{
\text{arranged computation}
=
\text{typed cellular carrier}
+\text{fold/fiber}
+\text{graded descent tower}
+\text{carrier-specific admission}
+\text{symbolic realization space}.}
\tag{16.5}
\]

Object-per-dimension has become a strong native realization in the cellular
and factor sectors.  The global principle remains object-per-coherence-degree:
literal dimension, proof meaning, branch meaning, history meaning, and
hardware realization are related interfaces, not one frozen ontology.

## 1. Immutable predecessor boundary

Theory and Ledger 15 remain byte-identical:

```text
1c0afa155f98203bd01aa663a7f69540e9f88c41b9b099090d33fe426db73847  theory-15.md
5e7aeefb21294dcde104143ec782e75c051c1497caa87013866458bbd6b3636e  theorem-ledger-15.json
```

Theory 16 is additive.  Works 257–269 form a linear evidence campaign;
Work 270 reconstructs the promoted result independently before publication.
No predecessor experiment is replayed.  Earlier results enter through frozen
source and report identities, while this campaign spends its effort on new
three-dimensional evidence and new falsifiers.

## 2. Discovery surface

| work | question | exact outcome |
|---:|---|---|
| 257 | what would count as tertiary coherence? | graded signs, five semantic paths, falsifiers, and a frozen 42-point tournament |
| 258 | can incidence supply a native nonzero \(K\)? | yes: four native faces and one oriented volume; wrong sign and missing volume fail |
| 259 | is there a genuine quadruple overlap? | yes: six pairs, four triples, one fourfold core; attachment multiplicity gives \(H_2=\mathbb Z/m\) |
| 260 | do the signs and coefficients survive attack? | full Hom differential forces alternating signs; rectangular preservation holds; reflection fails |
| 261 | is factorization natively three-dimensional? | yes for the coordinate-prime Taylor/Koszul simplex with weighted volume boundary |
| 262 | can ETP carry the factor volume? | one declared Taylor-backed `rewrite:4` constructor succeeds; generic completeness remains false |
| 263 | does ordinary EML branch data supply \(K\)? | no nonzero intrinsic \(H/K\); strictness and winding isolate the exact obstruction and reopening datum |
| 264 | can HDAG history supply the volume? | yes when one joint-history three-event is supplied; forgetting is preserving but nonreflective |
| 265 | can a tertiary family stay virtual? | four schemas denote \(15\cdot10^{12}\) cells with closed observations and conflict guards |
| 266 | what does true 3D geometry reveal? | exact lengths, angles, curvature, volume, dual adjacency, and event trajectory; still no classifier |
| 267 | can scheduling and extraction retain \(K\)? | symbolic interchange, one commuting rewrite cube, and typing-before-cost extraction |
| 268 | which formulation survives? | bounded native tetrahedral coherence wins `42/42`; every broader claim keeps its veto |
| 269 | what is the largest theorem? | generic graded law, native cellular theorem, exact Taylor recurrence, and bounded semantic/operational corollaries |
| 270 | does an independent implementation agree? | 43 fresh reconstruction checks and 24 post-seal comparisons, with zero failures |

The EML candidate's negative result is part of the success: it separates
ordinary local-system strictness from genuinely higher branch geometry and
therefore prevents a false unification.

## 3. Definitions

### Definition 16.3.1 — graded correction tower

For finite-free chain complexes over a commutative ring, a graded correction
tower consists of homogeneous data \(Q,H,K\) in degrees one, two, and three,
with differential (16.2).  The three displayed formulas (16.3) follow from
parity.  They do not depend on choosing a polyhedral realization.

### Definition 16.3.2 — admitted oriented tetrahedral carrier

An admitted oriented tetrahedral carrier has four presentation vertices
\(p_i\), six oriented correction edges \(q_{ij}\), four oriented comparison
faces \(f_{ijk}\), and a supplied volume \(t_{0123}\), with simplicial
boundaries

\[
\partial[i,j,k]=[j,k]-[i,k]+[i,j],
\tag{16.6}
\]

\[
\partial[0,1,2,3]
=[1,2,3]-[0,2,3]+[0,1,3]-[0,1,2].
\tag{16.7}
\]

Under direct-minus-pasted convention, \(H_{ijk}=-f_{ijk}\) and
\(K=-t_{0123}\).  The word *supplied* is essential: a closed shell does not
infer a volume.

### Definition 16.3.3 — genuine quadruple panel

A genuine quadruple panel records four charts, all six pair regions, all four
triple regions with admitted face coherences, and one nonempty fourfold region
carrying an admitted tertiary cell.  Four unrelated faces, or a formal
tetrahedral drawing without a fourfold region, are not a genuine panel.

### Definition 16.3.4 — tertiary obstruction class

Let

\[
s=f_{123}-f_{023}+f_{013}-f_{012}\in\ker d_2.
\tag{16.8}
\]

The obstruction to an admitted integral volume filler is

\[
[s]\in H_2=\ker d_2/\operatorname{im}d_3.
\tag{16.9}
\]

When one volume is attached by \(d_3(t)=ms\), the bounded model gives
\(H_2\cong\mathbb Z/m\).  Algebraic vanishing still does not assign proof,
branch, factor, or history semantics.

### Definition 16.3.5 — preservation and reflection at degree three

A coefficient map preserves tetrahedral coherence when tensor transport sends
every \(Q/H/K\) equation to the corresponding equation.  It reflects
coherence when vanishing after transport implies vanishing before transport.
Rectangular maps preserve by the Kronecker mixed-product identity.  A
nonfaithful projection can kill a nonzero shell coefficient, so reflection
requires an additional faithful hypothesis.

### Definition 16.3.6 — Taylor factor tetrahedron

For the coordinate primes \(x_0,\ldots,x_3\), let one Taylor basis cell
\(e_I\) exist for every nonempty subset \(I\subseteq\{0,1,2,3\}\).  Its
boundary is

\[
d(e_I)=\sum_{i_k\in I}(-1)^k x_{i_k}e_{I\setminus\{i_k\}}.
\tag{16.10}
\]

This is an algebraic, factor-native object-per-dimension carrier.  Evaluating
all \(x_i\) at one maps it to cellular incidence, but that map is not
reflective.

### Definition 16.3.7 — admitted semantic lift

A semantic lift into the tetrahedral carrier is admitted only when it retains
the witness that gives the cells their source meaning.  Examples in this
campaign are a declared ETP `rewrite:4` proof and a supplied HDAG joint-history
three-event.  Exact boundary equations alone do not reconstruct those
witnesses.

### Definition 16.3.8 — branch obstruction carrier

For ordinary logarithm branches, integer transitions form a local system on
\(\mathbb C^\times\).  Honest branch potentials have zero face and volume
coboundary.  Nonzero winding obstructs a single-valued lift across a face.
This is an obstruction carrier for the common descent tower, not a nonzero
native higher filler.  Path-homotopy 2-cells, a gerbe, or a 2-local system
would be additional admitted structure.

### Definition 16.3.9 — lazy tetrahedral family

A lazy family stores schemas for presentation vertices, correction edges,
comparison faces, and tertiary volumes over a symbolic index domain.  Finite
observations are normalized finite unions of half-open intervals.  They retain
orientation, coefficients, semantic admission, and \(Q/H/K\) provenance.

### Definition 16.3.10 — typed extraction

An extraction query specifies the semantic observations that must survive.
Candidate realizations are first filtered by endpoint, \(Q\), \(H\), formal
\(K\), admitted \(K\), geometry, and provenance requirements.  A declared cost
algebra acts only on the eligible set.  Cost cannot reconstruct omitted cells.

## 4. Native Tetrahedral Coherence and Taylor Recurrence Theorem

Let finite-free chain complexes carry the Hom differential (16.2).

1. The correction tower obeys (16.3), and \(\delta^2=0\).
2. In an admitted oriented cellular tetrahedron, the four native face
   coherences \(H=-f\) have alternating shell (16.8), and the native tertiary
   coherence \(K=-t\) satisfies (16.4).
3. Removing the volume leaves the obstruction (16.9); attaching it with
   multiplicity \(m\) gives \(\mathbb Z/m\) in the bounded primitive-shell
   model.
4. Rectangular coefficient maps preserve the entire tower, but arbitrary maps
   need not reflect its obstruction.
5. The coordinate-prime Taylor/Koszul complex supplies native weighted face
   and volume syzygies with the same oriented recurrence.  Evaluation
   \(x_i=1\) preserves the boundary equations without identifying factor and
   cellular semantics.

The following are bounded corollaries under their stated admission data: one
Taylor-backed ETP `rewrite:4` proof, one supplied HDAG joint-history
three-event, ordinary-EML winding obstruction, the closed lazy family,
three-dimensional metric observations, symbolic scheduling, a commuting
rewrite cube, and typed extraction.

### Proof

Expanding \(\delta_{r-1}\delta_r(f)\) gives two terms containing \(d^2\) and
two middle terms with opposite coefficients.  The first pair vanishes because
the source and target are chain complexes; the middle pair cancels.  This
proves \(\delta^2=0\) and fixes all signs in (16.3).

The standard oriented simplex has chain ranks \((4,6,4,1)\) and boundary
ranks \((3,3,1)\).  Direct matrix multiplication gives
\(d_1d_2=d_2d_3=0\).  Each direct-minus-pasted face discrepancy is
\(d(-f)\).  Since

\[
d_3(t)=(-1,1,-1,1)^T,
\]

choosing \(K=-t\) gives \(dK=(1,-1,1,-1)^T\), exactly the shell of the four
\(H=-f\) coordinates.  Choosing \(+t\) instead leaves
\((2,-2,2,-2)^T\).  The shell complex has rank-one \(H_2\), while the filled
simplex is acyclic above degree zero.  Quotienting its primitive cycle group
by the subgroup generated by \(ms\) gives \(\mathbb Z/m\).

Tensoring the incidence matrices with a coefficient map proves preservation.
The projection \((a,b)\mapsto a\) kills the nonzero vector \((0,1)\) and its
shell class, disproving arbitrary reflection.

For the Taylor complex, applying (16.10) twice cancels every two-removal term
with its opposite ordering.  In particular,

\[
d(e_{0123})
=-x_3e_{012}+x_2e_{013}-x_1e_{023}+x_0e_{123}.
\tag{16.11}
\]

Setting every \(x_i=1\) recovers the cellular matrices.  The nonzero
polynomial \(x_0-x_1\) maps to zero, proving nonreflection and preventing
semantic identification.  The remaining conclusions are direct bounded
applications of their supplied constructors and controls.  ∎

## 5. Relations among the unified lineages

### 5.1 Polyhedral complex and object-per-dimension

The main polyhedral line originally used dimension to organize arithmetic
state sums.  The topological line then showed that incidence, boundaries,
homology, Morse reduction, and higher cells carry information unavailable in
the scalar value.  Theory 16 supplies the strongest bridge so far: the
carrier's own oriented boundaries now generate successive comparison duties
through degree three.

This does not replace the multiplication/addition interpretation of selected
cells.  A typed complex may carry several compatible roles: algebraic value,
computational interface, correction tower, metric geometry, and proof or
history provenance.  Dimension provides a disciplined place for coherence;
type decides which meaning is active.

### 5.2 Factorization and ETP

Factorization now has the strongest independent object-per-dimension result.
The Taylor basis sizes

```text
4 vertices, 6 edges, 4 faces, 1 volume
```

are not decorative copies of the simplex: their polynomial weights are the
factor data, and the three-dimensional boundary is a native syzygy among
syzygies.  Cellular specialization reveals a shared incidence skeleton but
forgets the very information that makes the factor carrier useful.

ETP gains a concrete higher constructor interface.  The successful bounded
`rewrite:4` cell must retain its declaration, exact child proofs, literal
factor trace, weights, and orientation.  This is a proof-valued lift of the
factor tetrahedron, not evidence that arbitrary ETP proofs already have a
complete higher rewrite theory.

### 5.3 EML

EML remains the uniform microscopic syntax for elementary-function
refinement, but the branch probe changes its higher role.  Ordinary logarithm
transitions are strict 1-cocycles: honest local branches make their higher
defects vanish.  Nonzero winding is a failure to extend a lift, hence an
obstruction class rather than a filler.

This is productive separation.  An EML complex can map into the common
coherence tower through domain and branch data, while a genuinely nontrivial
EML face or volume requires explicitly enriched path-homotopy or gerbe-like
semantics.  The old rank-skip remains an auxiliary realization and a reopening
hint, not an intrinsic ordinary-branch cell.

### 5.4 Fold and HDAG history

The fold remains the released endpoint of an occurrence-rich DAG, and the
fiber records what folding forgets.  A supplied joint-history three-event now
binds four joint-history faces exactly as a volume binds its cellular shell.
Forgetting history preserves \(Q/H/K\) and every boundary equation, but it
does not reflect occurrence traces or the fact that the event happened.

This gives a direct theorem-transfer pattern for the HDAG project: higher
joint histories can be organized as cellular fillers, and missing joint
histories become homological obstructions.  Conversely, HDAG provenance is a
model for why formal equality in the polyhedral carrier is weaker than
semantic admission.

### 5.5 ETP, EML, and factorization as complementary interfaces

The lineages now occupy complementary positions:

| lineage | strongest current role |
|---|---|
| cellular/poly | universal oriented model and literal \(H/K\) carrier |
| Taylor/factor | native weighted syzygy tower and algebraic recurrence |
| ETP | proof-valued admission for one bounded factor-derived volume |
| EML | uniform analytic syntax plus domain/branch obstruction data |
| fold/HDAG | occurrence provenance and supplied history-valued fillers |

No row subsumes the others.  Their common interface is boundary and
coherence degree; their difference is the information forgotten by each
map.

## 6. Geometry and symbolic realization

The unit regular tetrahedron contributes exact edge lengths, face areas,
volume, dihedral angles, curvature defects, and a `K4` dual-face graph.  These
observables distinguish the correction tree, complete one-skeleton, shell,
fill, and elementary collapse.  They can guide locality, distortion, and
hardware extraction.

They do not classify semantic coherence.  The shell and fill have identical
entire boundary geometry but different \(H_2\); reversing volume orientation
preserves unsigned metrics but changes the \(K\) equation; a coplanar
realization retains incidence with zero Euclidean volume.

At scale, four schemas describe \(15N\) cells.  Spatial loop interchange is a
schedule decoration preserving local `presentation -> Q -> H -> K`
dependences; phase reversal is illegal.  Schedule, coefficient projection,
and finite restriction form one explicit commuting rewrite cube with counts
\((8,12,6,1)\).  The cube records independence of transformations without
equating their histories or claiming superiority to e-graphs.

Extraction confirms the semantic hierarchy.  An endpoint query can choose a
collapsed macro; an admitted-\(K\) query admits only the full typed carrier.
Cost is target-dependent and subordinate to the observation type.

## 7. Consequences for a global theory

The campaign significantly strengthens five global principles.

1. **Boundary is computational.**  A boundary is not only a validity check;
   it is the observable discrepancy between lower-dimensional routes.
2. **Higher cells are witnesses.**  Faces and volumes witness equations among
   correction paths and among face comparisons.
3. **Obstructions are first-class outputs.**  Missing cells produce exact
   homology and monodromy classes rather than Boolean failure.
4. **Forgetting maps organize the lineages.**  Factor specialization, HDAG
   forgetting, ETP adapters, and branch projection preserve selected
   equations while exposing precisely what they do not reflect.
5. **Realization remains plural.**  Cellular dimension, factor degree, proof
   arity, branch level, history depth, index geometry, and machine schedule
   can realize the same coherence degree without becoming identical.

The candidate global object is therefore not a single scalar-valued complex.
It is a typed, fibered complex equipped with:

```text
semantic objects on cells
boundary/restriction maps
graded correction data
admission and provenance
obstruction classes
symbolic index families
metric and schedule decorations
exact or guarded extraction maps.
```

This is close to a common substrate for the main polynomial line, the Work2
topological line, ETP, EML, factorization, and fold/HDAG.  The theorem does not
yet establish a universal category or a complete local rewrite presentation;
it supplies a concrete four-level model that such a theory must preserve.

## 8. Refuted formulations and reopening data

| tempting formulation | frozen counterevidence | reopening datum |
|---|---|---|
| a closed four-face shell automatically has \(K\) | shell has \(H_2=\mathbb Z\) | admitted volume or vanishing obstruction with semantics |
| all carriers have native nonzero \(K\) | ordinary EML transitions are strict | path-homotopy 2-cells, gerbe, or 2-local system |
| ETP is generically complete through `rewrite:4` | only one declared Taylor sector exists | general constructor and completeness proof |
| every coefficient map reflects | projection kills `(0,1)` shell class | injectivity, faithful flatness, or derived hypothesis |
| cellular specialization identifies factor semantics | `x0-x1` specializes to zero | faithful comparison retaining weights |
| formal \(K\) reconstructs HDAG history | forgetful map loses provenance | supplied source three-event or reflective history functor |
| boundary metric classifies \(K\) | shell and fill are boundary-isometric | invariant using typed interior incidence |
| phase schedules are arbitrary | phase reversal violates dependence | legality proof or changed semantic schedule |
| cheapest extraction is canonical | winners change with query and cost | declared observation and target model |
| object-per-dimension is universal ontology | carriers realize degree differently | comparison or universality theorem |

These are not closed dead ends.  Each row states the smallest kind of evidence
that could reopen it.

## 9. Independent review

Work 270 reconstructs the result before loading the theorem module.  Its 43
fresh checks cover:

- all cellular incidences and Hom-differential signs;
- native \(H/K\), wrong signs, Stokes, shell and fill homology;
- \(\mathbb Z/m\), mod-2/mod-3 probes, and coefficient nonreflection;
- the Taylor weighted boundary and nonreflective specialization;
- strict EML branch cocycles and the winding attack;
- the HDAG restriction boundary;
- lazy scale, shell/fill geometry, scheduling, rewrite cube, and extraction.

Only after sealing that reconstruction does the review import Work 269.  All
24 compared public fields agree.

## 10. Frontier

The next wide frontier should avoid merely repeating the simplex one dimension
higher.  High-value orthogonal probes include:

1. compare the tetrahedral tower with totalizations, nerves, and spectral
   sequences, asking whether its obstruction filtration is functorial;
2. search for a genuine enriched EML 2-local-system or path-homotopy carrier
   rather than another rank skip;
3. test non-coordinate monomial ideals and minimal resolutions to discover
   where native factor volumes survive or cancel;
4. transfer the obstruction calculus to real HDAG joint-history data and ask
   whether history composition creates higher Massey-like operations;
5. compare the cubical rewrite-coherence representation with a bounded e-graph
   on the same transformations, measuring compression rather than assuming it;
6. introduce guarded approximate semantics and determine how error witnesses
   themselves occupy higher cells;
7. probe curvature, discrete forms, and Stokes pairings as dynamic objectives
   while retaining typed incidence as the semantic anchor;
8. seek the categorical comparison object whose forgetful functors recover
   polynomial value, factor syzygy, ETP proof, EML branch data, HDAG history,
   and machine realization without forcing their identification.

The governing rule remains:

\[
\boxed{\text{freeze evidence, not ontology}.}
\]
