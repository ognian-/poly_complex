# Witnessed Operation Folds and Computational Geometry

## A discovery charter for unifying arithmetic carriers, ETP, Exp-Minus-Log, factorization, Work2 topology, and metric structure

Status: **research charter and staged work map; no new cross-lineage theorem is claimed**.

Date: 2026-08-26.

Source snapshots:

    primary continuation:
      audit-4-continuation @ 4e0a6cf9ca2951ca46b1f8caccef1784312d79c6
      through Work 134

    homology / topology continuation:
      origin/main @ a06cdf89ddd4526251a034eedc9ba3c3e2e5bf5e
      through Work2 50

    typed integration charter:
      typed-complex.md @ 787a0d6

    HDAG fold papers:
      /home/ogi-agent/matsen/hdag-fold-tex/paper1.tex
      sha256 3471b905651e29fdcb08fde1ad5d4d685cc29abcc8a4d1170076ee4e3f029ea5

      /home/ogi-agent/matsen/hdag-fold-tex/paper2.tex
      sha256 6e052440b118e64276a328769d7fd50ea3b6083a7a461a8cd435ebeed6da65b3

      /home/ogi-agent/matsen/hdag-fold-tex/paper3_preview.tex
      sha256 39d05dd57cf1c16c6872b910fd3eaa8fa42fda6bb30697ca145bb22e5e7293bc

The third HDAG document is a theorem-boundary preview.  Its signed-component
recursion and arity-nine diagonal calculation are explicitly provisional and
are not imported by this charter.

This document does not merge Git histories, change any theorem ledger, reopen
a frozen presentation, identify ETP with Exp-Minus-Log semantics, create a
primary-carrier-to-Work2 realization, or promote an HDAG theorem to operation
complexes without an adapter.  It proposes one concrete substrate on which
those comparisons can be attempted and falsified.

The governing rule remains:

> **Freeze evidence, not ontology.**

The proposed synthesis is:

\[
\boxed{
\text{typed local operations}
+
\text{witnessed occurrence folding}
+
\text{joint-display structure}
+
\text{native realization topology}
+
\text{typed metric geometry}.
}
\]

---

## 1. Executive thesis

A mathematical operation in isolation supplies a local rule or relation.
Placing operations in a complex adds substantially more information:

- which ports and variables are identified;
- which operation occurrences share a value;
- which local contexts can occur jointly in one complete realization;
- which decompositions, proofs, or schedules realize the same boundary map;
- which transformations commute;
- which pairwise compatibilities fail to assemble coherently;
- which loops carry defects, monodromy, or provenance;
- how far apart alternative realizations are;
- and how carrier geometry changes or constrains those realizations.

The central candidate object is therefore not a scalar evaluator and not an
untyped graph.  It is a **witnessed operation fold**:

\[
q:\coprod_{h\in H}S_h\twoheadrightarrow K,
\]

where each \(S_h\) is one complete typed operation history or realization,
the coproduct retains every occurrence separately, and \(q\) identifies
occurrences only through a declared key and a contextual admissibility test.

The scalar or algebraic value of the result is a decategorification.  It
forgets occurrence identity, contextual placement, proof lineage, alternative
factorizations, and the topology of the realization fiber.

The strongest current candidate for the meaning carried by arrangement is:

\[
\boxed{
\text{typed co-realizability of local operation patches,
together with the higher space of their global realizations}.
}
\]

For path histories, the HDAG result shows that an exact terminal fold can
reconstruct the pairwise witness relation used during construction.  For
branching trees, circuits, and cell complexes this self-witnessing property is
not available automatically.  Until a theorem proves otherwise, the safe
persistent object is the fold together with its typed joint-display data.

---

## 2. What the HDAG fold sequence teaches

The three HDAG papers form a useful construction ladder.  The lesson is the
order in which structure is earned, not a demand that every operation complex
copy the phylogenetic definitions.

### 2.1 Occurrence-rich unfold and quotient

For a finite history ensemble, Paper 1 takes the disjoint union of all node
instances and quotients by a merge key.  This separates:

- an occurrence from its quotient class;
- a cheap key proposing an identification from a predicate admitting it;
- node-local content from contextual placement;
- and quotient structure from exactness of the represented ensemble.

The standard stored key is safe against beyond-key phantoms but is neither a
canonical nor an extremal exact fold.  Coarser exact folds can exist when a
relational witness predicate controls their new crosses.

### 2.2 Local content is not composability

Paper 1 proves a sharp no-potential statement: a merge key built only from
node-local state and strictly coarser than the stored key can be defeated by
parallel contexts.  The quotient then splices an upper context to a lower
context that never occurred with it.

The reusable distinction is:

    content frame       what a local occurrence computes or stores
    placement frame     where and with what it may be used

In the operation setting, an opcode, face word, semantic value, support set,
or endpoint is content.  Port typing, substitution address, collar, domain,
branch, source incidence, and joint lineage are placement.

### 2.3 Pairwise evidence is not joint realizability

The HDAG witness predicate rejects any merge creating an unrealized pairwise
cross.  It is sound for phantom exclusion but cannot certify exactness.
Three contexts can occur in all three pairs while never occurring together in
one input.

This is the first direct bridge to higher operation geometry.  Pairwise
witnesses describe a one-skeleton.  Joint witnesses provide the missing
higher simplices or cubes.

### 2.4 Exactness is separately certified

The history papers distinguish input-derived edges, phantom-freedom,
extension-freedom, path-set exactness, and path-multiset exactness.  A
canonical fingerprint certifies the final expressed multiset.

For computations, semantic equality alone is weaker than source-lineage
exactness.  A provenance phantom may accidentally compute the same function.
It remains an invalid reconstruction of the source ensemble even when its
numeric evaluator agrees.

### 2.5 Conditional self-witnessing

Paper 2 proves that an exact path fold reconstructs pairwise co-display from
reachability.  The witness table can then be construction workspace rather
than permanent payload.

The path hypothesis is load-bearing.  In a tree, siblings co-occur but are not
comparable.  Binary EML trees, factorization trees, general circuits, and
polyhedral carriers therefore require a new displayed-subcomplex notion.

### 2.6 The quotient becomes operational

Paper 3 adds:

- typed semiring queries;
- proof-carrying edits and reversible journals;
- direct chain maps, relation-valued spans, and mixed zigzags;
- Hodge transport defects;
- state-expanded transaction cubes and relative homology;
- a proof-relevant word polygraph;
- formal kernel-pair and Cech coherence;
- and partition--forest complexes for local fold fibers.

The reusable lesson is that a quotient is not merely compressed storage.  Its
occurrence classes, lineage, and fibers can support their own operation
calculus and topology.

---

## 3. The proposed data contract

Fix a typed semantic context

\[
\Gamma=
(R,\mathsf{Sort},\mathsf{Eq},\mathsf{Open},\mathsf{Branch},
\mathsf{Diff},\mathsf{Orient},\mathsf{Mode}),
\]

using the meanings already declared in typed-complex.md.

A preliminary witnessed operation fold is a record

\[
\mathsf{OperationFold}_\Gamma=
\left(
H,\{S_h\}_{h\in H},U,q,K,\tau,\mathcal W,Z,\mathsf{Cert}
\right).
\]

### 3.1 Source histories

Each \(S_h\) is a finite typed open operation history.  The initial admitted
carrier kinds are deliberately explicit:

    operation_path
    rooted_term_tree
    shared_operation_DAG
    proof_rewrite_path
    carrier_move_path
    bounded_cell_diagram

Every source history declares:

- input and output interface;
- operation and wiring occurrences;
- port order and sorts;
- domain and branch records where applicable;
- source occurrence identifiers;
- orientation and presentation version;
- and a canonical normalized encoding.

A path, tree, DAG, and cell diagram are different carrier kinds.  They are not
coerced to one another merely because all have vertices and edges.

### 3.2 Unfold

The unfold is

\[
U=\coprod_{h\in H}\operatorname{Occ}(S_h).
\]

It retains source identity and occurrence multiplicity.  Two occurrences with
the same syntax or denotation remain different in \(U\).

### 3.3 Fold quotient

The fold map

\[
q:U\twoheadrightarrow K
\]

must preserve every structure named by its fold type:

- occurrence sort and operation role;
- port incidence and order;
- boundary interface;
- orientation;
- guards and branch charts;
- and any declared carrier attaching data.

The quotient is allowed to forget source identity only in the quotient class.
The certificate layer continues to know which source occurrences map to each
class.

### 3.4 Stored key, candidate key, and admissibility

Retain three separate records:

    sigma       full stored occurrence key
    kappa       cheaper candidate-bucketing key
    W           contextual merge-admissibility predicate

The stored key should initially include all local typed interface data.
Candidate keys may use semantic coordinate, operation kind, anchor, support,
or a witness-profile identifier.

Equality of the candidate key never performs a merge by itself.

An admissibility decision records:

- the proposed classes;
- every newly combinable typed patch;
- the witness used for each patch;
- whether only pairwise or full joint evidence was checked;
- and the exact source histories carrying that evidence.

### 3.5 Display language

The walks, trees, or subcomplexes combinatorially present in \(K\) are not
automatically admitted computations.  Define

\[
\operatorname{Display}(K)
\]

as the typed language of quotient realizations that satisfy the current
display policy.

Possible policies include:

    all_typed_paths
    all_typed_trees
    source_lifted_only
    pairwise_witnessed
    jointly_witnessed
    exact_fingerprint_certified

The policy name is part of the presentation version.

---

## 4. Joint display as a local-to-global object

Let \(\mathsf{Patch}(K)\) be a category or explicitly finite registry of typed
open patches of \(K\), with restriction maps given by admissible subpatch
inclusions.

Define the witness presheaf

\[
\mathcal W(P)
=
\left\{
(h,\widetilde P):
\widetilde P\hookrightarrow S_h,\;
q(\widetilde P)=P
\right\}.
\]

This records not merely that the quotient classes of \(P\) appear somewhere,
but that the full port- and incidence-preserving patch lifts into one source
history.

Restriction forgets part of a lifted patch.

The presheaf is the safe general object.  Calling it a sheaf requires a
declared site and proofs of locality and unique gluing.  Those are future
promotion obligations.

### 4.1 Lineage nerve

A cheaper initial shadow is the witness-labelled semi-simplicial lineage
object

\[
\mathcal L_n(K)
=
\left\{
(c_0,\ldots,c_n;h,\widetilde c_0,\ldots,\widetilde c_n):
q(\widetilde c_i)=c_i,\;
\widetilde c_i\in S_h
\right\}.
\]

Faces forget occurrences.  Degeneracies should not be added until repeated
occurrences and normalization are specified.

Its layers have the following readings:

    L_0     quotient classes with source lifts
    L_1     pairwise co-occurrence witnesses
    L_2     jointly realized triples
    L_n     higher joint occurrence data

For structured patches, class tuples alone may forget wiring.  The production
implementation must therefore retain a patch-labelled refinement in addition
to the tuple shadow.

### 4.2 Witness arity

Define the **witness arity** of a frozen fold family to be the least \(r\), if
one exists, for which witnessed patches of size at most \(r\) determine the
admitted complete display language.

This is initially a measured or proved family-relative quantity.

It may distinguish:

- paths, where pairwise reachability can suffice after exactness;
- trees, where sibling and slot witnesses are required;
- bounded-treewidth constraint complexes;
- highly shared DAGs;
- and general cell complexes with unbounded coherence requirements.

No finite witness arity is assumed globally.

### 4.3 Phantoms

A quotient display is a **lineage phantom** when it contains a typed patch
that does not lift jointly into any source history under the declared source
granularity.

A lineage phantom becomes a **semantic phantom** only if its denotation is
undefined, differs from every admitted source denotation, or violates another
declared semantic obligation.

This distinction prevents accidental semantic equality from erasing
provenance corruption.

---

## 5. Exactness is a vector, not one boolean

The history papers supply a useful hierarchy, but general computation adds
semantic collapses that make some axes incomparable.  Every fold should store
an exactness vector.

    incidence_derived
      every quotient incidence has at least one source occurrence

    type_safe
      every quotient class and port seam respects its declared types

    pairwise_phantom_free
      every newly used pairwise cross has a witness

    joint_patch_phantom_free(scope)
      every used patch in the declared scope has a joint lift

    display_support_exact
      normalized quotient displays equal normalized source displays as a set

    display_multiset_exact
      normalized quotient displays equal the source multiset

    semantic_support_exact(mode)
      quotient denotations equal the source denotations in the named mode

    source_lineage_exact
      every admitted display retains its intended source-instance relation

    proof_history_exact
      proof-relevant operation words and cells retain the declared lineage

The report records implications actually proved for the carrier kind.  It
must not assume that semantic exactness implies display or provenance
exactness.

Duplicating every source realization is the canonical control: it can preserve
the quotient, pair witnesses, and semantic support while changing the source
multiset.

---

## 6. Four higher structures must remain distinct

The unified program needs several related complexes.  Giving them different
names is more important than choosing the final categorical envelope.

| Object | Cells encode | Question |
|---|---|---|
| joint-display nerve \(\mathcal L(K)\) | jointly lifted quotient patches | What may coexist in one admitted realization? |
| quotient-state fiber \(\mathcal Q(K)\) | partitions, sharing choices, fold histories | How can occurrences be identified or kept separate? |
| native operation complex \(\mathcal N(K)\) | declared rewrites, commuting cells, replayed higher cells | Which transformations are actually supplied? |
| semantic Cech completion \(\check C(Z)\) | all histories with equal semantic realization | What is the formal all-equality coherence envelope? |

### 6.1 Joint-display nerve

This is an admissibility object.  Its higher simplices are evidence of joint
occurrence, not equations between operation paths.

### 6.2 Quotient-state fiber

This records ways of folding an occurrence family.  The partition--forest
complex \(P_m\) is one exact candidate when the local fiber satisfies its
strong interchangeability hypotheses.

### 6.3 Native operation complex

Terms or presentations are 0-cells, elementary certified operations are
1-cells, declared path comparisons are 2-cells, and replayed coherences are
higher cells.

Endpoint equality, a common sink, a closed chain boundary, and a formal Cech
horn are not native cells.

### 6.4 Semantic Cech completion

For a realization

\[
Z:\operatorname{Display}(K)\longrightarrow\mathsf{Sem}_\Gamma,
\]

the kernel pair and its full Cech nerve formally connect all histories in one
semantic fiber.  This can make every semantic-image fiber contractible.

That contractibility is formal semantic coherence.  It is not native rewrite
contractibility, geometric contractibility, or evidence that the supplied
operation cells are complete.

Work 44 is the decisive control: its genuine finite occurrence-typed rewrite
fiber is simply connected but has \(H_2\cong\mathbb Z^{21}\).  The full Cech
fiber of its constant semantic image would be contractible.

### 6.5 Relative operation classes

Completion can kill an absolute obstruction while retaining its operational
origin relatively.

The model is a pair

\[
(X,X_{\mathrm{native}})
\]

or

\[
(X^{\mathrm{complete}},X^{(r)}).
\]

Paper 3's transaction cubes and Work 123's primitive 3-cell both exhibit this
shape.  Relative homology should be computed whenever higher completion is
intended to erase a native cycle.

---

## 7. How the current lineages enter

### 7.1 Primary arithmetic carriers

A primary carrier history is a certified path in a versioned geometric move
presentation.

The relevant layers are:

    Phi                   polynomial denotation
    kappa                 oriented face-word occurrence inventory
    carrier               triangulated or cellular ball/sphere data
    collar                placement and interface witness
    move word             proof-relevant operation lineage
    presentation version  scope of connectivity and metric claims

Equal \(\Phi\) is not a fold key.  Equal face-word displacement is not a
composability certificate.  Works 133--134 show the intended discipline:
integral span proposes a move pattern; literal seams and the full collar show
composability; a source-only matcher and arbitrary-exterior theorem earn a
carrier move.

The two Work-133 ground paths have the same face-word column sequence while
retaining different intermediate occurrences.  This is a first finite example
of semantic collection forgetting operation lineage.

### 7.2 ETP

ETP terms are rooted trees over one binary operation.  A contextual proof step
already stores the right occurrence-fold payload:

- law identifier;
- substitution;
- occurrence address;
- surrounding context;
- direction;
- source and target term;
- and composable seam.

Parallel derivations remain distinct.  A separately declared comparison cell
may relate them.

The one-operation syntax makes ETP a strong structural control for EML, but
the two semantic interpreters remain different.

### 7.3 Exp-Minus-Log

Exp-Minus-Log uses one binary operation

\[
E(x,y)=\exp(x)-\log(y)
\]

with a charged constant and explicit wiring.

An EML tree is occurrence-rich syntax.  Hash-consing or explicit copying gives
a quotient DAG.  Folding across several expressions is a further quotient
problem.

Occurrences share a fold coordinate only after agreeing on:

- value and port sorts;
- operands or normalized semantic coordinate;
- maximal domain;
- branch chart and basepoint;
- charged constants;
- and required derivative or jet order.

One operation kind is much weaker than one semantic coordinate.

Work 132's tree/DAG/copy fixture is the first literal fold pilot.  Its source,
EML, and direct-five views remain a cospan through the common source; there is
no target-to-target compiler.

### 7.4 Factorization

A factorization object should treat alternative decompositions as histories
in one typed semantic fiber.

Its operations may include:

- factor permutation;
- reassociation;
- unit transfer;
- refinement and coarsening;
- EML macro expansion;
- tensor decomposition;
- and polynomial factor splitting on an admitted coefficient domain.

The fiber is generally a groupoid or relation-valued object, not one tree.
Discriminants and branch monodromy can act on its sheets.

### 7.5 Object or group per dimension

Semantic rank, carrier dimension, rewrite dimension, chain degree, and fold
dimension remain independent.

The Work-129 rank-skip obstruction is a permanent guardrail: a nonzero
semantic skip cannot be expressed as two consecutive chain differentials,
since their composite is zero.

A colored fold may index occurrence types by semantic rank or carrier
dimension, but coloring does not make those gradings equal.

### 7.6 Work2 topology and coherence

Work2 contributes:

- intrinsic and extrinsic topological views;
- literal cochain-to-dual-cell-to-intersection comparisons;
- homology covers and deck transport;
- combined semantic and homological residuals;
- proof complexes of operation paths;
- guarded inverse and unit cells;
- compatible choices and common sinks;
- and exact open higher boundaries.

The Work2 49--50 lesson becomes a design axiom:

\[
\text{pair resolution}
\not\Rightarrow
\text{natural selected resolution}
\not\Rightarrow
\text{closed higher boundary}
\not\Rightarrow
\text{higher cell}.
\]

The semantic Cech nerve can supply a formal coherence envelope.  It cannot
set the native or geometric 3-cell flags.

---

## 8. Why metric geometry belongs in the core

The HDAG fold begins with a graph and adds chosen cells.  The primary
polyhedral theory already has stronger carrier geometry: oriented faces,
volumes, collars, attaching maps, embeddings, and versioned local surgeries.

The unified program therefore has at least two genuinely different geometries:

\[
\boxed{
\text{geometry of one carrier realization}
\qquad\text{and}\qquad
\text{geometry of the space of realizations}.
}
\]

There may also be semantic-target and machine-cost metrics.  None is inferred
from another.

### 8.1 Typed metric record

Every metric assertion should name a record of the form

    MetricRecord
      layer
      carrier_kind
      carrier_id
      presentation_version
      cell_shapes_or_edge_weights
      intrinsic_or_extrinsic
      boundary_policy
      coefficient_or_number_system
      exact_or_approximate
      evidence_scope

Initial layer names are:

    carrier_intrinsic
    carrier_extrinsic
    dual_face
    operation_path
    quotient_fiber
    native_rewrite
    semantic_target
    hodge_inner_product
    machine_cost

The word curvature is always qualified by its layer.

---

## 9. Carrier metric geometry

### 9.1 Regular-simplex baseline

For a simplicial carrier without coordinates, the cheapest intrinsic baseline
assigns every primal edge length one and gives each simplex its regular
Euclidean metric.

This creates a piecewise-Euclidean length space even when no global Euclidean
embedding exists.

In dimension two, every equilateral face angle is \(\pi/3\).  The interior
vertex deficit is

\[
K(v)=2\pi-\sum_{f\ni v}\theta_f(v),
\]

with \(\pi\) replacing \(2\pi\) at a boundary vertex under the standard
boundary convention.

In dimension three, Regge curvature is concentrated on edges:

\[
K(e)=2\pi-\sum_{\sigma\supset e}\theta_\sigma(e),
\]

where \(\theta_\sigma(e)\) is the dihedral angle of the simplex at \(e\).
For a regular tetrahedron it is \(\arccos(1/3)\).  Boundary hinges require a
separately declared convention.

This metric is canonical only relative to the chosen simplicial
presentation.  Subdivision changes it unless lengths are transferred from an
existing geometry.

### 9.2 Realized Euclidean controls

When exact coordinates exist, their induced geometry is stronger evidence
than the regular-simplex convention.

Work 55 supplies a fixed rational convex hexagon, exact triangle areas, all
fourteen triangulations, all twenty-one flips, and the exact secondary
polytope.  It is a primary metric control:

- the underlying Euclidean polygon is fixed;
- the triangulation and operation path change;
- the GKZ realization records decomposition geometry;
- and scalar signature fibers remain separately typed.

This fixture can distinguish underlying-space isometry, triangulation
distance, secondary-polytope distance, and semantic equality.

### 9.3 Non-simplicial cells and macrofaces

A polygonal or higher polyhedral cell needs explicit shape data, an admitted
triangulation, or a declared abstract metric.

A triangulation used only to measure geometry must not silently change the
semantic face decomposition.  The existing macroface, transferred-cochain,
and correction-complex remedies remain applicable.

### 9.4 Dual-face metric

Operations assigned to faces motivate a dual adjacency graph:

- dual vertices are selected semantic faces;
- a dual edge joins faces sharing an admitted interface;
- edge weight one gives a combinatorial face distance;
- geometric weights may use barycenter distance, interface area, or another
  declared local quantity.

The unit dual metric is presentation-relative but does not require an ambient
embedding.

It can measure:

- distance between active monomials;
- concentration of repeated variables;
- separation of factors;
- collar thickness;
- and the radius of a local rewrite.

### 9.5 Extrinsic geometry

An embedding supplies additional data:

- ambient distance;
- normal directions;
- crossing and linking;
- boundary curvature;
- framing or ribbon twist;
- and distortion between intrinsic and ambient metrics.

These belong to the extrinsic layer already separated by the Work2 lineage.
They are not functions of intrinsic homology or \(\Phi\).

---

## 10. Unit cubical geometry of operations

The cleanest metric on the operation space begins with certified independent
operations.

At a state \(x\):

- an admissible elementary operation is an incident edge direction;
- two operations span a square only when both orders replay and a commuting
  cell is supplied;
- \(k\) operations span a \(k\)-cube only when every required face and a
  coherent joint realization are supplied.

Give each edge length one and every \(k\)-cube the Euclidean metric on
\([0,1]^k\).

Then:

    edge length one       one elementary certified operation
    shortest path         minimum operation count in the presentation
    square                certified pairwise independence
    right angle           the angle between directions in that square
    cube                   certified joint independence/coherence
    missing square        interaction, exclusion, or absent comparison
    missing cube          pairwise compatibility without joint coherence

### 10.1 Vertex links

The link \(\operatorname{Lk}(x)\) has:

- one vertex for each incident operation direction;
- one edge for each certified square;
- one \(r\)-simplex for each common \((r+1)\)-cube.

The joint-display nerve and operation link are not automatically identical,
but a successful adapter may map witnessed joint operations into link
simplices.

Paper 1's three-way coherence obstruction has the geometric shape of three
pairwise compatible directions without a jointly witnessed triple.  If all
three pairwise squares are inserted but no cube exists, the link contains a
three-clique without its triangle.

### 10.2 Nonpositive-curvature test

For a piecewise-Euclidean cubical complex, flag vertex links are the local
nonpositive-curvature condition.  Global CAT(0) additionally requires the
appropriate global simple-connectivity condition.

Therefore:

- a non-flag link is a precise local coherence or curvature obstruction;
- a flag link is not a global coherence theorem;
- and a common endpoint without a cube cannot repair a missing link simplex.

No numerical sectional curvature is claimed merely from a missing filler.
The first executable invariant is the exact flag-link defect catalogue.

### 10.3 Weighted operation metrics

Unit length is the discovery baseline.  Later weights may represent:

- proof certificate size;
- carrier locality radius;
- EML gate count;
- arithmetic or transcendental instruction cost;
- memory traffic;
- measured latency;
- numerical condition;
- or semantic-risk penalties.

Every weighting defines a different metric.  Hardware cost and mathematical
geometry remain separate records even when one is used to guide extraction.

---

## 11. Hodge, energy, and transport geometry

A finite based chain complex becomes a Hodge object only after choosing a
positive inner product.

Possible weights include:

- unit cell weights;
- primal cell volumes;
- dual volumes;
- interface areas;
- operation costs;
- or statistically estimated confidences.

Homology is independent of this metric.  Harmonic representatives and their
energies are not.

Paper 3's generic transport formula separates a transported class from the
target harmonic representative by a target boundary-valued defect.  Its
composition law should be compared with Work2's preserved combined residual.

The likely common schema is:

> A preferred representative that is not natural produces a compositional
> defect; adjoining a compensating state can restore strict transport.

This is a candidate abstract theorem.  Branch jumps, approximation errors,
and schedule invalidations require their own typed algebra before becoming
instances.

Saturating a face set with a cycle-space basis kills the first harmonic sector
by construction.  A full semantic Cech completion is therefore not also an
informative Hodge instrument unless a relative or content-selected layer is
retained.

---

## 12. Distortion between representations

Let

\[
f:(X,d_X)\longrightarrow(Y,d_Y)
\]

be a fold, compiler, refinement, coarsening, realization, or lowering map.

### 12.1 Lipschitz stretch

Where defined,

\[
\operatorname{Lip}(f)
=
\sup_{x\ne x'}
\frac{d_Y(fx,fx')}{d_X(x,x')}.
\]

An embedding may also have a co-Lipschitz constant and multiplicative
distortion.  A quotient generally has no inverse and must not be assigned a
bilipschitz distortion.

### 12.2 Quotient collapse

For a finite frozen scope, useful quotient quantities include:

\[
\operatorname{Collapse}(f)
=
\sup_{x,x'}
\left(d_X(x,x')-d_Y(fx,fx')\right)
\]

when the subtraction convention is meaningful, and

\[
\operatorname{FiberDiam}(f)
=
\sup_{y\in Y}\operatorname{diam}f^{-1}(y).
\]

Large fiber diameter measures how much realization diversity the quotient
forgets.

### 12.3 Cell preservation

Metric distortion alone does not record coherence.  Also report:

- edges preserved, contracted, or newly adjacent;
- squares preserved or destroyed;
- higher cubes preserved or flattened;
- link maps and flag defects;
- boundary and collar preservation;
- and whether geodesics lift.

A fold may be distance-nonincreasing while creating a phantom shortcut.
Joint-display exactness is therefore independent of nonexpansiveness.

### 12.4 Macro and EML stretch

A source macrocell can refine into hundreds or thousands of EML gates.  The
relevant quantities include:

- node and edge expansion;
- critical path stretch;
- operation-space diameter;
- number and diameter of equivalent recompressions;
- and preservation of value, domain, and jet data.

EML is a microscopic chart, not a mandate to materialize the expanded metric
space.

### 12.5 Presentation relativity

Distances and curvature are generally presentation-relative.  Comparing two
metric results requires:

- matched fold keys or an explicit quotient map;
- matched carrier and presentation versions;
- a declared metric transport;
- and a distortion certificate.

This is the metric analogue of Paper 1's fold-relative agreement spectrum.

---

## 13. The partition--forest bridge

For \(m\) occurrences of one semantic coordinate, Paper 3 reports the complex

\[
P_m[q]
=
\{(\mathcal P,F):|E(F)|=q\},
\]

where \(\mathcal P\) is a partition of \([m]\) and \(F\) is an oriented forest
on the blocks, with differential

\[
\partial(\mathcal P,F)
=
\sum_i(-1)^i
\left(
(\mathcal P/e_i,F/e_i)
-
(\mathcal P,F-e_i)
\right).
\]

The two faces execute an identification or omit it.

### 13.1 Exact adapter obligations

A literal operation-fiber identification with \(P_m\) requires:

1. all \(m\) occurrences represent one normalized semantic coordinate;
2. partitions are the complete normalized quotient states;
3. every partition is admitted;
4. \(q\)-cells are exactly oriented forests with \(q\) edges;
5. the two faces are exactly contraction and deletion;
6. independent contractions commute after normalization;
7. cyclic active-identification sets contribute no additional cells;
8. deletion and contraction remain inside the admitted domain;
9. relabeling occurrences gives the full \(S_m\)-action;
10. singleton insertion intertwines if stability is transferred.

Same operation symbol is insufficient.

### 13.2 Transfer levels

An integral cubical isomorphism transfers cells, differential, symmetric-group
action, integral homology, and preferred cycles.

An integral chain-homotopy equivalence transfers integral homology but not
literal operation cells.

A rational equivalence cannot transfer the \(\mathbb Z/2\) classes.

### 13.3 First target

The first discriminating target is \(m=4\):

\[
H_2(P_4;\mathbb Z)\cong\mathbb Z/2.
\]

Recovering this from an independently built repeated-operation fiber would
show:

> Every quotient state can have the same semantic value while the topology of
> how occurrences may be shared retains integral information invisible over
> the rationals.

A mismatch is equally useful if it identifies the missing structure: typed
context, forbidden partitions, extra provenance, nonforest cells, or failed
interchange.

### 13.4 Colored extension

No colored \(P_m\) theorem is imported.

If colors are independent and merges are same-color only, the candidate is

\[
\prod_cP_{m_c}.
\]

Its integral homology must use the full Kunneth theorem, including possible
Tor terms.

If colors interact, use a new colored or decorated partition--forest complex.
Changing the compatibility graph can change the forest matroid, symmetry,
rational concentration, and torsion.  All all-arity theorems must then be
reproved.

---

## 14. Metric controls already present

The existing lineages contain unusually good controls for separating metric
layers.

### 14.1 Work 55: fixed Euclidean region, changing decomposition

The rational hexagon remains one Euclidean polygon while fourteen
triangulations and twenty-one flips change its decomposition.  It separates:

- underlying carrier metric;
- triangulation metric;
- flip-graph distance;
- secondary-polytope geometry;
- and arithmetic signature.

### 14.2 Work 134: fixed carrier, changing decoration

The shielded relabel leaves the carrier, attaching data, orientation, boundary,
collar, and complement literal while changing one center decoration.

It is an exact carrier isometry and a nontrivial operation-space edge.

### 14.3 Work 132: fixed denotation, changing sharing

The source macro, EML tree, shared DAG, and direct-five representation agree
through their common source on the named domain and jet data while having
different occurrence and copying structures.

It separates denotation from realization-space geometry.

### 14.4 Work 44: fixed semantic fiber, native higher topology

All objects evaluate to the same polynomial \(x\), yet the native
occurrence-typed 2-complex has nonzero \(H_2\).

It separates semantic Cech geometry from native rewrite geometry.

### 14.5 Work 123 and Paper 3: absolute versus relative completion

A higher cell can kill absolute homology while retaining a relative operation
class.  This separates completion from loss of operational provenance.

---

## 15. Theorem transfers worth testing

The following table records direction and current status.  A candidate
transfer remains unclaimed until its adapter and hypotheses are proved.

| Result | Direction | Status here |
|---|---|---|
| no sound node-local potential key | HDAG to operations | candidate generalization requiring a port-aware parallel-context construction |
| pairwise witness does not imply joint exactness | HDAG to operations | direct design guardrail; operation counterexample still to be built |
| self-witnessing from reachability | HDAG to operations | available for exact path folds only |
| strict-support profile injectivity | HDAG to operation DAGs | candidate direct specialization |
| saturation kills harmonic \(H^1\) | bidirectional | generic cellular linear algebra |
| interface-current dimension \(D=|B|-1+b_1\) | HDAG to open operation complexes | candidate direct specialization under connectedness and face hypotheses |
| Hodge-defect composition | HDAG to Work2 | generic chain-map theorem; adapter required |
| partition--forest homology | HDAG to operation sharing | conditional on an integral \(P_m\) adapter |
| native quotient by declared cells | poly to HDAG | existing Work-120 theorem schema |
| native fiber need not equal Cech completion | poly to HDAG | exact Work-44 counterexample pattern |
| proof-relevant reversal needs inverse bigons | poly to HDAG | existing Work-121 theorem schema |
| primitive filler survives relatively | bidirectional | immediate candidate lemma from Work 123 and Paper 3 |
| compatible choices outperform a selected natural section | Work2 to HDAG | bounded exact evidence and design pattern |
| compensated semantic/homological residual | Work2 to HDAG | candidate common defect-cocycle theorem |
| nonzero semantic rank skip is not two differentials | poly to HDAG | existing universal obstruction |
| full-collar arbitrary-exterior locality | poly to HDAG | methodology transfers; Work-134 formula remains carrier-specific |

### 15.1 Native versus formal coherence

Work 120 constructs the quotient generated by exactly the supplied typed
parallel cells.  Work 67 names the additional completeness condition needed
to identify this quotient with semantic equality.

Paper 3's full Cech completion supplies canonical formal coherence.  The
comparison

\[
\mathcal N(K)\longrightarrow\check C(Z)
\]

is an equivalence only after a native-cell completeness theorem.

### 15.2 Primitive attachment lemma

Suppose a fixed 2-skeleton has primitive rank-one \(H_2\), and one 3-cell
attaches along its primitive generator.  Then the attachment kills absolute
\(H_2\) and the corresponding relative 3-class maps to that generator under
the connecting homomorphism.

Work 123 is the rank-one executable instance.  Paper 3 supplies a rank-seven
cubical instance.  A generic integral lemma is a cheap bidirectional theorem
target.

### 15.3 Provenance-safe undo

Restoring the carrier does not restore a history-sensitive object.  Work 121's
symmetric completion retains literal forward and reverse syntax and attaches
exactly the two inverse-bigon schemas.

The HDAG transaction calculus can reuse this pattern if its operation
category supplies the required registered reverses and endpoint typing.

---

## 16. Falsifiers and no-go boundaries

The following outcomes stop or rescope a claim.

### 16.1 Fold and witness failures

- A candidate key merges equal opcodes with different ports, domains, or
  branches.
- Pairwise witnesses agree while complete display fingerprints differ.
- A claimed self-witnessing tree fold has sibling co-occurrence invisible to
  reachability.
- A quotient creates a source-to-output path with no typed source lift.
- Semantic equality is used to erase a provenance phantom.
- Source duplication changes multiplicity but the certificate still reports
  multiset exactness.

### 16.2 Higher-cell failures

- Endpoint equality inserts a native 2-cell.
- A common sink inserts a 3-cell.
- Three pairwise squares insert a cube.
- A closed chain boundary is called a geometric or replayed cell.
- A formal Cech horn is reported as a native transaction movie.
- Contractibility of semantic fibers is reported as contractibility of the
  native operation complex.

### 16.3 Metric failures

- Unit lengths are presented as intrinsic to an unversioned carrier.
- A subdivision changes the regular-simplex metric but is called an isometry
  without a transfer map.
- A dual-face graph metric is confused with primal Euclidean distance.
- A fold quotient is assigned bilipschitz distortion despite lacking an
  inverse.
- A non-flag link is called numerical positive curvature without a declared
  curvature theory.
- A flag link is promoted to global CAT(0) without global hypotheses.
- Hodge energies are treated as homology invariants.
- Torsion is assigned a nonzero real harmonic representative.
- Curvature in the carrier is identified with curvature in the operation
  space without a comparison map.

### 16.4 Partition--forest failures

- Same operation kind is substituted for same semantic coordinate.
- Some partitions are forbidden but the full \(P_m\) theorem is imported.
- Forest edges carry proof-relevant decorations that are silently forgotten.
- Contraction order changes the normalized state.
- The comparison exists only over \(\mathbb Q\) but integral torsion is claimed.
- A colored compatibility graph is assumed to preserve the uncolored
  all-arity homology.

---

## 17. Staged work campaign

The campaign is organized in batches.  Each batch can close negatively without
blocking later work on an adjacent layer.

### Batch A — witnessed operation-fold substrate

#### OFG0 — Literal operation-fold record

Implement the data contract of Sections 3--5 with:

- typed source histories;
- occurrence-rich unfolds;
- type- and incidence-preserving quotients;
- stored and candidate keys;
- display policies;
- exactness vectors;
- and versioned certificates.

Import two deliberately separate fixtures:

1. one Work-126 ETP proof-path family;
2. the Work-132 source/EML tree/DAG/copy family.

**Gate:** both fixtures are represented without changing any existing
equality, carrier, or evidence status, and no ETP-to-EML semantic arrow is
created.

#### OFG1 — Joint-display necessity

Construct two tiny typed operation ensembles with:

- the same quotient classes;
- the same pairwise witness table;
- different jointly realized triples;
- and different complete display fingerprints.

Implement the witness-labelled lineage nerve and a patch-lift verifier.

**Gate:** the pairwise layer cannot distinguish the fixtures, while a
specified higher joint-display layer and the exact fingerprint can.

#### OFG2 — Conditional self-witnessing

On the path fixture, test and prove the exact equivalence between source
co-display and terminal reachability under path-set exactness.

Add a branching tree control where siblings co-occur without comparability.

**Gate:** the witness table is derivable only on the named path scope; the
branching control fails for the expected structural reason.

### Batch B — occurrence fibers and coherence

#### OFG3 — Neutral partition--forest reconstruction

Build a semantics-neutral occurrence-fold engine for \(m=1,2,3,4\).

Independently enumerate normalized states and oriented fold histories, then
compare its integral cellular boundary with \(P_m\).

Map one repeated-subterm or explicit-copy EML fixture into the engine only
after the exact adapter obligations of Section 13 pass.

**Gate:** return either:

- an integral cubical or chain isomorphism through \(m=4\), including the
  \(\mathbb Z/2\) class; or
- an exact mismatch identifying the first failed hypothesis.

#### OFG4 — Native quotient versus Cech completion

Construct:

\[
\mathcal N(K)
\longrightarrow
\mathcal N(K)/P
\longrightarrow
\check C(Z)
\]

on one frozen finite semantic fiber.

Use Work 44 as the positive native-topology control and Work 120 as the
declared-cell quotient.

**Gate:** report native homology, declared quotient, semantic Cech homology,
and the exact comparison maps without identifying them.

#### OFG5 — Relative filler theorem

Promote the generic primitive-attachment relative-homology lemma and replay
Work 123 as its first instance.

Compare its statement with Paper 3's rank-seven cube pair without importing
the latter's evidence as a local proof.

**Gate:** the connecting homomorphism is constructed integrally and sends the
relative cell generator to the named primitive absolute class.

### Batch C — computational metrics

#### OFG6 — Unit cubical links

Give the OFG1 joint-witness fixture, the OFG3 occurrence fibers, and one Work2
compatible-choice frame their unit cubical metrics where actual cubes exist.

Enumerate:

- vertex links;
- clique and simplex inventories;
- flag defects;
- local square and cube witnesses;
- and exact open higher boundaries.

**Gate:** every link simplex points to a replayed cube.  Pairwise graph cliques
without cubes remain explicit non-flag defects.

#### OFG7 — Carrier metric controls

Implement typed intrinsic and dual-face metric records on:

1. the exact Work-55 rational hexagon triangulations;
2. one Work-134 v4 shielded relabel fixture;
3. one regular-simplex carrier without external coordinates.

Compute exact or certified:

- primal edge and face data;
- dual-face distances;
- angle and deficit records;
- isometry or nonisometry of the named operations;
- and dependence on presentation.

**Gate:** Work 134 is recognized as a carrier isometry, Work 55 separates
underlying-region and triangulation metrics, and the regular metric remains
explicitly conventional.

#### OFG8 — Representation distortion

Measure fold and compiler maps on:

- source macro to EML tree;
- EML tree to shared DAG;
- native operation fiber to semantic Cech completion;
- and one versioned primary-carrier map where a literal map exists.

Report:

- Lipschitz stretch where meaningful;
- quotient fiber diameters;
- collapsed distances;
- edge/square/cube preservation;
- and geodesic lifting failures.

**Gate:** no inverse-dependent distortion is assigned to a quotient, and every
metric comparison names its presentation and transport map.

### Batch D — cross-lineage adapters

#### OFG9 — Work2 operation-fold adapter

Import:

- one arithmetic/homological residual square;
- one guarded inverse/unit family;
- and one Work2-49/50 compatible-choice frame.

Keep relation-valued transport, selected maps, common sinks, and 3-cell flags
separate.

**Gate:** the adapter replays every source map and coefficient convention;
formal Cech completion does not alter native-cell status.

#### OFG10 — Primary v4 adapter

Treat the two promoted Work-134 paths as source histories in a versioned
operation fold.  Retain face-word displacement, carrier collar, and full move
lineage.

Test whether any safe occurrence sharing exists and compare its operation
metric with its literal carrier isometry.

**Gate:** every merged operation patch has a full source lift; equal
face-word columns alone do not authorize merging.

#### OFG11 — Colored and factorization fibers

Only after OFG3:

- add operation colors and rank tags;
- test the independent-color product case;
- introduce one coupled-color counterexample;
- and represent the ordered quadratic factorization cover as a relation-valued
  realization family.

**Gate:** a product theorem is stated only for independent colors; coupled
colors receive a new complex and new homology computation.

### Batch E — mixed geometric hypotheses

#### OFG12 — Defect cocycle

Abstract the common additive schema behind:

- Hodge harmonicization defects;
- Work2 compensating residual transport;
- and one separately typed branch or jet defect.

**Gate:** identity and composition laws are proved for each admitted instance;
approximate errors use inequalities rather than false additive equalities.

#### OFG13 — Curvature/semantics correlation screen

On frozen fixtures, compare:

- carrier deficit curvature;
- operation-link flag defects;
- Hodge energy;
- semantic or face-word defect;
- factorization depth;
- and representation distortion.

This is a discovery screen, not a theorem search by regression.

**Gate:** predeclare statistics and negative controls.  Correlation remains
finite evidence until a structural identity or counterexample-backed theorem
is constructed.

---

## 18. Suggested immediate work numbering

If this charter is adopted at the current branch head, the smallest coherent
first batch is:

    Work 135   OFG0: literal operation-fold record and two typed imports
    Work 136   OFG1: joint-display nerve and pairwise-coherence falsifier
    Work 137   OFG2: path self-witnessing and branching control
    Work 138   OFG3: neutral P_3/P_4 occurrence-fold comparison

The next batch would naturally be:

    Work 139   OFG4: native quotient versus semantic Cech completion
    Work 140   OFG5: primitive relative-filler theorem
    Work 141   OFG6: unit cubical links and flag-defect catalogue
    Work 142   OFG7: carrier metric controls
    Work 143   OFG8: representation distortion

The adopted continuation completed the remaining charter scopes as:

    Work 144   OFG11: colored occurrence and typed factorization fibers
    Work 145   OFG9/OFG10: guarded frozen/current history adapter
    Work 146   OFG12/OFG13: typed defect screen and exact counterpairs

Work 146 closes the scheduling campaign, but not by proving the provisional
global cocycle or a curvature/semantics law.  It records the strongest typed
replacement and the exact reasons the broader promotions are not licensed.

These numbers are scheduling suggestions, not theorem identifiers.  A failed
gate should retain its work number and exact negative result rather than shift
later claims backward.

---

## 19. Promotion discipline

A result is promoted only at the level its evidence supports.

### 19.1 Structural promotion

Requires:

- literal source and quotient encodings;
- typed incidence preservation;
- exact display enumeration or a proved symbolic substitute;
- and independent replay of the merge decisions.

### 19.2 Higher-cell promotion

Requires:

- exact typed boundary;
- independently constructed filler or derivation;
- whiskering and context scope;
- and replay of every attaching face.

### 19.3 Metric promotion

Requires:

- metric layer and version;
- exact weights or certified numerical precision;
- boundary convention;
- invariance or distortion map;
- and controls distinguishing presentation artifacts.

### 19.4 Cross-lineage promotion

Requires:

- source and target object maps;
- images of all used generators;
- normalization and semantic squares;
- domain, branch, coefficient, and orientation data;
- and every missing obligation recorded.

Vocabulary, identical matrices, equal scalar values, or similar homology do
not create an adapter.

### 19.5 All-arity promotion

Requires a symbolic proof, reduction, shelling, normal form, or other
all-arity argument.  Finite values calibrate but do not extrapolate.

---

## 20. Core research questions

### Occurrence and exactness

1. What is the minimal patch language for exact operation folding?
2. Which carrier classes have finite witness arity?
3. Beyond paths, when can an exact terminal reconstruct its witness presheaf?
4. Can a port-aware no-potential-key theorem be proved for binary operation
   trees or open circuits?
5. How much source multiplicity and provenance can be recovered from a
   terminal fold?

### Higher structure

6. When does the native declared-cell quotient equal the semantic Cech image?
7. Which native homology classes survive formal completion relatively?
8. Can Work2 compatible-choice spaces be described as actual fibers of the
   operation-fold realization?
9. When do locally compatible operation choices admit a contractible space of
   coherent global choices?

### Partition--forest structure

10. Which repeated-subterm or copy fibers are literally \(P_m\)?
11. What typed restrictions produce subcomplexes of \(P_m\)?
12. How does a compatibility graph change rational concentration and
    \(2\)-torsion?
13. Is there a colored singleton-stability theorem?

### Metric geometry

14. Does the joint-display nerve map naturally into operation vertex links?
15. Which missing joint witnesses appear as non-flag link defects?
16. Are any important operation complexes locally nonpositively curved?
17. What is the geometric meaning of the \(P_m\) torsion under a unit cubical
    metric?
18. How do fold quotients change geodesics and link curvature?
19. Does macro expansion have bounded metric stretch on any useful family?
20. Which carrier moves are intrinsic isometries, bounded-distortion
    surgeries, or metric refinements?

### Semantics and geometry

21. Can carrier curvature constrain factorization or circuit complexity?
22. Can operation-link curvature predict missing coherence cells?
23. Is a semantic defect a holonomy of a typed connection on the realization
    space?
24. When can Hodge transport defects, branch monodromy, and Work2 residuals
    be instances of one cocycle theorem?
25. Which geometric quantities survive semantic collection, and which live
    only in the presentation fiber?

---

## 21. Prospective global object

The mature object may be a metric, indexed, proof-relevant semantic atlas over
open interfaces.  One possible shape is a family

\[
\pi:\mathcal R\longrightarrow\mathcal S
\]

where:

- \(\mathcal S\) contains typed semantic anchors;
- a fiber \(\mathcal R_s\) contains occurrence-rich realizations of \(s\);
- witnessed folds compress families inside the fiber;
- native operation cells connect actual realizations;
- the semantic Cech nerve supplies a formal coherence envelope;
- and typed metrics live on carriers, fibers, and comparison maps.

This is not yet called a fibration, stack, higher category, or derived moduli
space as a theorem.  Each name requires composition, restriction, descent,
and coherence laws that have not been established globally.

The executable record comes first.

The target diagram is:

\[
\begin{array}{ccccc}
\text{source histories}
&\longrightarrow&
\text{witnessed operation fold}
&\longrightarrow&
\text{native realization fiber}
\\
\downarrow && \downarrow && \downarrow\\
\text{typed denotations}
&\longleftarrow&
\text{semantic atlas}
&\longrightarrow&
\text{formal Cech coherence}
\\
&&\downarrow&&\\
&&\text{carrier and operation metrics}.&&
\end{array}
\]

No arrow in this diagram is inferred merely from the layout.

---

## 22. Final governing statement

The proposed theory does not claim that geometry magically computes semantic
truth.  It claims something more precise and testable:

> A complex of mathematical operations carries the denotation of its local
> cells, the contextual constraints imposed by their incidence, the lineage of
> ways those cells assemble, the higher topology of alternative realizations,
> and metric information about independence, interaction, curvature, and
> distortion.  A witnessed fold is the mechanism that compresses occurrence
> multiplicity while retaining enough relational structure to study those
> layers.

The next works should determine how much of that structure is derivable from
an exact terminal complex, which parts require persistent witness data, and
which metric relationships are genuine theorems rather than artifacts of a
chosen presentation.

---

## 23. Post–Work-146 campaign outcome

This section is an additive outcome record.  It does not rewrite the
prospective gates above or change the status of any earlier evidence.

| scope | work | outcome |
|---|---:|---|
| OFG0 | 135 | Completed. A literal witnessed operation-fold record imports separate ETP and scalar/compiler fixtures without creating a cross-component semantic arrow. |
| OFG1 | 136 | Completed negatively at the pair-shadow converse. Even/odd parity fixtures have equal lower projections and different ternary displays. |
| OFG2 | 137 | Completed conditionally. Exact path folds self-witness under the named hypotheses; the branching sibling control blocks a general extension. |
| OFG3 | 138 | Completed through arity four. The occurrence-partition complexes recover the free P3 class and the integral P4 order-two class. |
| OFG4 | 139 | Completed. Native, declared, formal Cech, and endpoint-shadow complexes are separated by literal maps and distinct homology. |
| OFG5 | 140 | Completed. Primitive attachment gives an integral connecting isomorphism; doubled and zero controls separate saturation and rational rank. |
| OFG6 | 141 | Completed as a link/filler and Hodge catalogue. Clique defects and open shells remain noncells; P3/P4 separate free harmonic and integral torsion behavior. |
| OFG7 | 142 | Completed. Carrier, operation, intrinsic, dual, and curvature measurements are typed separately; subdivision controls preserve totals while redistributing local data. |
| OFG8 | 143 | Completed. Literal quotient/copy maps expose collapse and section distortion; EML and direct-five meet only in a safe-real value/JVP cospan. |
| OFG9 | 145 | Completed asymmetrically. Work2 is retained as an inert frozen aggregate, with guarded-history theorems but no bulk replay or current-line coefficient map. |
| OFG10 | 145 | Completed on the fresh v4 diamond. Literal sharing is stricter than structural common-sink reuse; operation distance survives constant-carrier collapse. |
| OFG11 | 144 | Completed. Independent colors yield the disjoint cubical product; coupled colors yield a different complex. Circuit, AC, compiler, and quadratic factorizations remain typed. |
| OFG12 | 146 | Rescoped successfully. No common additive global cocycle exists on the current evidence. Weighted-history naturality applies under supplied coefficient maps, and the Work-144 short exact kernel complex gives a genuine connecting obstruction \(\delta(1)=(1,-1,1)\). |
| OFG13 | 146 | Closed as an exact sparse screen. No fixture supplies a common curvature/Hodge/torsion/compiler/semantic population, so `common_population=false` and `correlation_computed=false`. |

The resulting common spine is

```text
typed occurrence
  -> history/path
  -> joint display
  -> supplied filler
  -> integral chain data
  -> comparison-map kernel/cokernel.
```

The screen is branched.  Factorization/representation, jet/domain,
Hodge/metric/curvature, and coefficient compatibility are side branches, not
further levels of one rank.

### 23.1 The positive capstone theorem

For the exact Work-144 color-forgetting map

\[
0\to K_\bullet\to C^{\mathrm{col}}_\bullet
\to C^{\mathrm{neu}}_\bullet\to0,
\]

the kernel chain ranks are \((0,3,0)\).  The neutral top generator has a
colored lift whose nonzero boundary lies in \(K_1\) with coordinates

\[
(1,-1,1).
\]

The connecting map is primitive and injective, with cokernel
\(\mathbb Z^2\).  This explains both failure of the neutral \(H_2\) class to
lift and the colored \(H_1\).  On induced homology the forgetful map has free
kernel ranks \((0,2,0)\) and cokernel ranks \((0,0,1)\); these differ from
the kernel-complex group \(H_1(K)=\mathbb Z^3\) and
\(\operatorname{coker}\delta=\mathbb Z^2\).  It is the first exact theorem in the campaign
simultaneously using occurrence color, a fold comparison, integral chains,
and a kernel obstruction.

### 23.2 Final promotion boundary

The campaign does not promote:

- the ten-panel screen to `RankRef`, occurrence degree, or ontology;
- the Work-146 connecting class to a global defect cocycle;
- Work-139 homology annihilation and Work-144 failure-to-lift to one unsigned
  defect;
- Work2 \(F_2^4\)/XOR weights and current \(\mathbb Z^3\)/addition weights to
  a common coefficient object;
- ETP, EML, polynomial, circuit, chain, or algebraic-relation factorization
  to one operation type;
- common sinks, cliques, shells, or formal horns to native fillers;
- matching saturation signatures to carrier identities; or
- sparse adjacent measurements to a correlation or causal theorem.

The successor synthesis is recorded in `theory-6.md`, with exact statement
status in `theorem-ledger-6.json`.  The governing rule remains to add a
literal adapter when new evidence supports it, not to freeze a missing arrow
as permanent metaphysics.

---

## 24. Post–Work-156 adapter continuation

The Composable Adapter Atlas campaign supplies the second-stage answer to the
operation-fold program.  A witnessed fold is one kind of release map from an
occurrence-rich representation to a retained interface.  Works 148--155 show
that the same map-first analysis applies to colored chain refinements,
analytic branch charts, factor graphs, coefficient projections, and terminal
reconstruction.

### 24.1 Faithful folds

When two representation maps

\[
q_A:A\to S,
\qquad
q_B:B\to S
\]

are bijections on a declared released fiber, the fold/interface data is enough
to reconstruct the unique adapter

\[
q_B^{-1}q_A.
\]

This occurs literally for:

- relation, cover, and local EML root records;
- factored, shared, and explicit-COPY factor assignments; and
- Work-137 path, endpoint, and hull representations.

All arrangement relations defined on the retained interface transport in both
directions.  This strengthens the earlier path self-witnessing result: exact
terminal reconstruction is one instance of a generic faithful-interface law.

### 24.2 Defective folds

An occurrence fold is often deliberately nonfaithful.  Then its fibers carry
the information that the terminal object no longer contains:

| fold/comparison | retained interface | fiber evidence |
|---|---|---|
| fine colored P4 \(\to\) coarse | coarse cells | degree-one kernel rank 10 and natural order-two connecting class |
| raw fresh factor \(\to\) named boundary | four-port traces | diagonal/COPY fiber and rank-54 excess |
| root charts \(\to\) unlabelled values | analytic values | four chart collisions and deck transition |
| Work2/current \(\to\mathbb F_2\) | parity coefficient | additive kernels with composition/reversal preserved |
| path word \(\to\) sink | final vertex | four path collisions |

These controls explain why a fold cannot be judged by terminal compactness
alone.  A useful lossy fold should retain a typed defect object or provenance
record.

### 24.3 Composition outcome

The finite atlas classifies all 169 ordered pairs of thirteen primitive
arrows.  Six compose and all six have direct exact witnesses.  No cross-sector
primitive pair composes literally.  The common theorem instead appears by
parametric instantiation in separate sectors.

This is close to the lesson of HDAG folding: the bare fold is the quotient map
plus enough interface and witness data to say what survives.  The richer
complex contributes additional structures—joint display, supplied higher
cells, integral lattices, branches, tensors, and metrics—that may either
factor through the terminal interface or remain in the fiber.

### 24.4 Next transfer questions

The following questions now connect the projects most directly:

1. Can an HDAG fold be factored into a maximal faithful released interface and
   a canonical residual witness fiber?
2. Does the Work-146/149 connecting obstruction have an HDAG analogue for a
   fold of chain-realized histories?
3. Which terminal DAG relations factor through the fold and therefore
   transport automatically under the Work-155 theorem?
4. Can the topology of alternative HDAG folds supply an actual higher
   comparison cell for the present atlas?
5. Do unit face lengths, angles, curvature, or distortion factor through a
   faithful fold, or do they measure geometry internal to its fibers?

The updated synthesis is recorded in `theory-7.md` and
`theorem-ledger-7.json`.  Theory and Ledger 6 remain immutable.

---

## 25. Post–Work-168 release fibers and complete-lineage synthesis

The Faithful Core / Typed Defect Fiber campaign sharpens what a fold carries.
For a proof-relevant realization map

\[
q:\mathcal L\longrightarrow\mathcal M,
\]

the bare semantic fold is \(q\), while the complete-lineage information is
organized by the dependent fibers \(q^{-1}(m)\).  A section chooses one
representative lineage per semantic morphism; its image is a faithful core.
The bounded HDAG model has 40 words over six semantic permutations and nine
shortest sections, but no symmetry-fixed shortest section.  Choice exists;
canonical choice does not follow.

### 25.1 Two higher structures over one release

The campaign now distinguishes two structures that can sit over the same
semantic quotient:

1. the kernel-pair Čech complex, whose edges and triangles compare histories
   with equal realization; and
2. the HDAG partition--forest complex \(P_m\), whose integral cells encode
   fold states and whose differential records historical exactness.

For the bounded lineage release, the first contains 334 kernel-pair edges and
3,118 supplied comparison triangles.  The second is not that nerve: it is an
integral chain complex with different objects and boundary maps.  This type
boundary preserves the central insight of the fold papers while making it
composable with the polyhedral line.

### 25.2 Exactness hierarchy

Three claims must remain distinct:

```text
semantic equality of two realized lineages
pairwise historical compatibility
joint support in one complete history.
```

The first supplies kernel-pair comparison cells.  The second does not imply
the third; Work 166 retains a pairwise-compatible family with no joint
witness.  The colored-\(P_4\) bridge shows a further layer: a release may
split degreewise while a nonzero connecting class obstructs a chain section.

Thus “the fold is the essence of the DAG” can be stated precisely: the fold
is the semantic release, while the fibers and state complexes record two
different kinds of information forgotten by it.

### 25.3 Geometry and metrics

The unit operation geometry can now be attached at one of three typed sites:

- geometry of realization objects inside a fiber;
- quotient geometry on the released interface; or
- geometry of paths and cells in a supplied comparison or state complex.

Work 164 derives quotient metrics, proves releases nonexpanding, and measures
section distortion and comparison-cell path excess.  The factor metric fork
shows why unit lengths, angles, curvature, and distortion must name their
carrier and transport law.  They may reveal canonical representatives or
obstructions, but no universal metric is assumed.

### 25.4 Transfer back to the HDAG project

The polyhedral results suggest four concrete tools for the fold papers:

1. state an explicit realization release whenever multiple lineages induce
   one semantic morphism;
2. use its kernel-pair nerve for formal coherence among equal realizations;
3. reserve \(P_m\) and its homology for historical state topology and
   connecting obstructions; and
4. test whether selected lineage sections are natural, metric-minimal, or
   blocked by symmetry before calling them canonical.

Conversely, complete-lineage and partition--forest constructions supply the
polyhedral program with a rich source of nontrivial state complexes whose
joint-support relations are invisible to terminal semantics.

### 25.5 Next joint experiment

The next joint object should retain all four typed layers at once:

```text
realization/history object
semantic release and dependent fibers
kernel-pair comparison cells
integral state complex with its own differential.
```

The experiment should construct composition and naturality in one HDAG
fixture and one polynomial/factor fixture, then ask whether any metric or
homological invariant transports.  A failed transport is useful evidence;
it must not be turned into a permanent separation principle.

The full synthesis appears in `theory-8.md` and `theorem-ledger-8.json`.
Theory and Ledger 7 remain immutable, and the governing rule remains to
freeze evidence, not ontology.

---

## 26. Post–Work-180 complete lineages as route geometry

The route campaign identifies a new exact structure above the bare fold.
Suppose atomic events have a finite dependency poset \(P\). Then:

\[
\begin{array}{ccl}
\text{partial lineage states} &\leftrightarrow& J(P)\text{ order ideals},\\
\text{complete lineages} &\leftrightarrow& \text{linear extensions of }P,\\
\text{independent local choices} &\leftrightarrow& \text{Boolean intervals},\\
\text{lineage exchanges} &\leftrightarrow& \text{adjacent incomparable swaps}.
\end{array}
\]

For the three-independent-event HDAG fixture, the state complex is Q3, its
six complete lineages are the six staircase routes, and their adjacent swaps
form the route-dual hexagon. The endpoint realization Čech component is
instead \(\Delta^5\). This gives one finite object in which complete lineage,
state topology, route coherence, and realization comparison coexist without
being identified.

### 26.1 The fold can collapse concurrency

The safe-real EML occurrence example makes the effect of sharing explicit.
The expanded computation has dependency profile \((5,5,1)\), two complete
lineages, and one scheduling square. Its shared DAG has profile \((3,2)\) and
one lineage. The semantic fold maps five ideals to three with fibers
\((1,1,3)\) and collapses the square.

Thus a fold can preserve terminal semantics while changing execution
geometry. The change is measurable rather than merely syntactic.

### 26.2 Integral lineage subdivision

Inside a supplied Boolean concurrency cell, every complete lineage gives one
prefix simplex. The signed sum of these simplices intertwines the cubical and
simplicial boundaries. On the polynomial occurrence carriers this extends to
an integral chain equivalence and preserves the \(P_4\) order-two class.

This suggests a tool for the HDAG papers: whenever a complete-lineage state
cell is genuinely Boolean, its lineage enumeration may be replaced by a
token-preserving staircase chain without changing integral state homology.
The transfer is conditional on an explicit state-cell and chain adapter; it
is not inferred for arbitrary realization fibers.

### 26.3 Proof and historical layers

The ETP Peiffer fixture shows that a scheduling square need not be a
proof-comparison cell. The HDAG comparison is analogous: a route-dual cell,
an endpoint kernel-pair simplex, and a partition–forest cell answer different
questions. A theorem crossing them must name a typed map.

### 26.4 New joint research target

The next valuable joint construction is a semantic state functor

\[
X:J(P)\longrightarrow\mathcal C
\]

with composition and refinement maps in one HDAG fixture and one
polynomial/factor fixture. It should test whether supplied state squares map
to semantic or proof cells and retain one missing-filler control. A
non-Boolean native cell should then test how far the route/staircase geometry
extends beyond cubes.

The complete synthesis appears in `theory-9.md` and
`theorem-ledger-9.json`. Theory and Ledger 8 remain immutable, and missing
adapters remain discovery targets rather than permanent separations.

---

## 27. Post–Work-192 semantic-state morphisms and a non-Boolean carrier

The HDAG analogy suggested looking for the bare essence of an arrangement
rather than identifying its presentations. Works 181–192 now isolate a
stronger candidate:

\[
\boxed{
\text{dependency}
+\text{guarded partial meaning}
+\text{witnessed route comparison}
+\text{integral incidence}.}
\tag{OFG.27.1}
\]

Optional proof, branch, dual, metric, and indexed structures enrich this
kernel without being inferred from it.

### 27.1 What is shared with the fold construction

Both settings begin with a finite dependency order and its ideal category.
Both retain complete lineage or route tokens after a quotient-like semantic
map forgets some history. The new semantic theorem says that exact local
diamonds are precisely what makes the partial-state assignment functorial:

\[
X:J(P)\longrightarrow\mathcal C.
\tag{OFG.27.2}
\]

This sharpens the potential theorem transfer to HDAGs. If an HDAG fold or
lineage system supplies:

1. typed state objects at dependency ideals;
2. total guarded updates on enabled covers; and
3. exact diamonds on concurrently enabled updates,

then it inherits endpoint-dependent semantic maps while retaining its lineage
words. None of these data is inferred merely from the underlying DAG.

Typed diagram morphisms also clarify what a representation comparison must
carry. A graph or fold map is not semantic until it has total state
components satisfying cover naturality. Conversely, once those components
exist, identities and composition follow.

### 27.2 Folding syntax versus retaining comparison geometry

The EML experiment gives a concrete model. Two occurrence-distinct evaluations
fold to one shared evaluation. The fold is natural and surjective but
noninjective: it preserves output semantics while collapsing a scheduling
square.

This separates two operations that should not be conflated:

\[
\begin{array}{ccl}
\text{semantic fold}&&\text{forgets redundant state distinctions},\\
\text{comparison carrier}&&\text{retains selected relations among routes}.
\end{array}
\tag{OFG.27.3}
\]

The polynomial overlap triangle supplies the second operation. Its boundary

\[
e_{27}+e_{45}-e_{29}
\tag{OFG.27.4}
\]

compares a two-step overlapping rewrite with a one-step shortcut. It is not a
commuting square. Its subdivision and integral Stokes law show that native
directed cells can carry geometry even when their semantic image is constant.

The full Work-44 insertion preserves integral homology unimodularly and gives
the new center a circular link. This is evidence that fold semantics and
carrier topology can coexist, but not yet that one determines the other.

### 27.3 Geometry is additional information

The same directed subdivision supports two exact metrics with different
center curvature. Its unit-weight Hodge traces change under integral
subdivision even though Hodge nullities and homology agree. Therefore:

\[
\text{fold/semantic equivalence}
\not\Rightarrow
\text{metric or spectral equivalence}.
\tag{OFG.27.5}
\]

This matters for both projects. A future HDAG geometry may attach lengths,
energies, curvature, or stability costs to lineages, but those quantities
require explicit transport laws. Conversely, the HDAG papers' disciplined
handling of quotient fibers and lifted structures remains a model for how
this project should compare semantic folds with occurrence-sensitive
carriers.

### 27.4 A bidirectional theorem-transfer target

The next shared test should be a small carrier-over-state construction:

* several directed cells must share actual state objects or edges;
* a semantic fold must act on that carrier by explicit components;
* one missing joint history remains an HDAG/Work2 control;
* one missing proof constructor remains an ETP control; and
* branch or metric data is transported only when separately supplied.

On the HDAG side, the guarded-diamond theorem may turn local update
commutation into a semantic functor on lineage ideals. On the poly-complex
side, the HDAG fold viewpoint may identify which quotient of an interacting
carrier is the semantic essence and which occurrence topology must remain in
the fiber.

Only after this finite interaction probe should a surviving law be lifted to
a lazy indexed family. The pointwise \(\operatorname{Map}_N\) result already
shows that finite observation and legal schedules scale symbolically; it does
not yet handle shared fibers.

The complete successor synthesis is in theory-10.md and
theorem-ledger-10.json. Theory and Ledger 9 remain byte-for-byte immutable.

---

## 28. Post–Work-204 folds as typed transitions between resolutions

The interaction-atlas campaign sharpens the fold from a general analogy into
one exact multi-layer transition and one exact warning about its topology.

### 28.1 Three levels of one fold

For an occurrence map \(H\) and typed diagonal \(\Delta\), the shared map is

\[
h=H\circ\Delta.
\tag{OFG.28.1}
\]

This gives three distinct levels:

\[
\begin{array}{c|l}
\text{semantic}&h(v)=H(\Delta v)\\
\text{differential}&T(h)=T(H)\circ T(\Delta)=L+R\\
\text{cellular}&F:C_*^{\rm occ}\to C_*^{\rm shared}.
\end{array}
\tag{OFG.28.2}
\]

The semantic and differential equations follow from the declared diagonal.
The cellular conclusion requires more: a selected integral resolution, a
degreewise-surjective chain map, and an explicit contraction of its kernel.
When those data exist, the kernel and mapping cone are acyclic.

Factor-COPY and safe-real EML supply independent exact instances.  Their
local contraction complexes are respectively a two-term \(-I_2\) complex and
the three-term EML complex with matrices

\[
A=\begin{pmatrix}1&0&-1\\0&1&1\end{pmatrix},
\qquad
B=\begin{pmatrix}1\\-1\\1\end{pmatrix}.
\tag{OFG.28.3}
\]

### 28.2 Fold loss is resolution-sensitive

The full displayed EML fold has ranks

\[
(35,35,7)\longrightarrow(21,14,0)
\tag{OFG.28.4}
\]

and an acyclic kernel of ranks \((14,21,7)\).  A factor defect star maps to an
interval with acyclic kernel \((2,2)\).  Both folds forget real occurrence
information.

The bounded HDAG realization, viewed instead as a map of discrete lineage
sets,

\[
\mathbb Z^{40}\longrightarrow\mathbb Z^6,
\tag{OFG.28.5}
\]

has cone \(H_1\cong\mathbb Z^{34}\).  Its presentation contains no edges or
faces contracting alternative lineage words.  Consequently:

\[
\boxed{
\text{fold semantics does not determine mapping-cone homology;
the cellular resolution is part of the datum}.}
\tag{OFG.28.6}
\]

This exact counterexample rejected the first Work-202 theorem formulation and
caused the successful theorem to separate semantic diagonal and chain
contraction hypotheses.

### 28.3 History is not only kernel rank

The Work2/HDAG pairwise-without-joint panel produces a different relative
object.  Three witnessed pair histories form a triangle boundary with
\(H_1\cong\mathbb Z\), while no joint source triple exists.  Adding a formal
comparison triangle kills this homology class but does not create that
history.

Thus a fold analysis may need to distinguish:

* an object-fiber collision;
* an occurrence-kernel complex;
* a mapping cone in a chosen resolution;
* a source-history nerve; and
* a formal coherence filler.

These objects can be related only by supplied maps.

### 28.4 Factor and tangent views of the fold

For fresh distributivity occurrences, the transverse coordinate
\(\delta=x_R-x_L\) factors both projection errors:

\[
p_f-x_L(y+z)=\delta z,
\qquad
p_f-x_R(y+z)=-\delta y.
\tag{OFG.28.7}
\]

On the diagonal, tangent contributions add.  In a declared seminorm,

\[
\|L+R\|\leq\|L\|+\|R\|.
\tag{OFG.28.8}
\]

Strictness records correlation/cancellation in that observer.  It does not
turn the norm into intrinsic fold geometry.  Likewise, EML sharing and factor
normalization are nonexpanding under selected unit graph metrics but have
nonzero distortion, despite acyclic cones.

### 28.5 Lazy folds and the next missing law

The diagonal value, tangent, norm, and contracted-kernel laws lift as disjoint
pointwise blocks.  Finite observation in ambient size \(10^{12}\) performs no
ambient enumeration, and bijections reindex guards, occurrence tokens, and
chain blocks together.

The next fold geometry must no longer be disjoint.  The high-value target is a
resolution square

\[
\begin{array}{ccc}
C_*^{\rm rich}&\xrightarrow{F}&C_*^{\rm shared}\\
\downarrow R&&\downarrow R'\\
D_*^{\rm rich}&\xrightarrow{G}&D_*^{\rm shared}
\end{array}
\tag{OFG.28.9}
\]

with one shared indexed boundary or state.  A base-change theorem should say
exactly when semantic diagonals, kernel contractions, cone classes, branch
transport, and finite observation commute.  Failure should identify which
adapter is missing rather than be flattened into one defect number.

This is also the most direct theorem-transfer target for the HDAG fold work:
compare a discrete lineage resolution with a transition-cell resolution by a
literal chain map, then ask which fold information survives.

The full evidence atlas is interaction-atlas.md.  The versioned synthesis is
theory-11.md and theorem-ledger-11.json.  Theory and Ledger 10 remain
byte-for-byte immutable.

---

## 29. Post–Work-453 nested analytic folds

The completed E6/A2 line now supplies a composable operation-fold theorem.
For two special deformation retracts

\[
(p,i,h):C\rightleftarrows A,\qquad
(r,s,k):A\rightleftarrows H,
\]

the composite fold has

\[
(P,I,H_{\rm tot})=(rp,is,h+ikp).
\tag{OFG.29.1}
\]

It is special, and its fiber separates canonically relative to the supplied
sections:

\[
\ker(rp)=\ker p\oplus i(\ker r).
\tag{OFG.29.2}
\]

This supplies a precise version of “fold as bare essence.”  The quotient
retains the finite semantic class, while the two contracted fibers retain
different resolution histories.  In the completed bar application those are
bar/perturbation histories and exact-form/HPL histories.

Automorphism extraction also composes:

\[
\operatorname{Split}_{rp}(T)
=\operatorname{Split}_{p}(\operatorname{Split}_{r}(T)).
\tag{OFG.29.3}
\]

If a geometric lift differs on the fibers, multiplication by the composite
homotopy contracts that difference.  The direct homotopy equals the pasted
outer and inner homotopies.  An exact fixture gives whole-carrier orders
`6 -> 6 -> 3`, explaining why one fold can expose too little contractible
geometry to realize the derived symmetry order literally.

This adds a genuine three-level geometry of transformations:

```text
maps/folds                 degree 1
homotopies between lifts   degree 2
pasting coherence          degree 3.
```

External dg-ETP constructors record the last two levels without changing the
native term-rewrite signature.  A guarded EML Euler chart reaches the
infinitesimal weighted action, but complex deck transport and the suspension
sign remain separate topological adapters.  Factorization supplies the
categorical source on the left; because its inverse is currently derived
rather than explicit, it is not falsely counted as a third split fold.

---

## 30. Post–Work-466 stable-choice and transfer folds

The dynamics campaign separates three layers that should not be conflated:

~~~text
directed convergence summary,
cellular resolution of stable alternatives,
semantic fold.
~~~

A terminal SCC sees only the first.  The second carries the comparison cells
that determine whether the alternatives can be coherently contracted.  For a
finite declared same-semantic choice complex (K), the exact rational
criterion is

\[
\epsilon:C_*(K;\mathbb Q)\to\mathbb Q
\text{ is a special fold}
\iff
\widetilde H_*(K;\mathbb Q)=0.
\tag{OFG.30.1}
\]

The graded obstruction has a direct operational reading:

~~~text
reduced H0   disconnected stable implementations,
H1           an unfilled loop of alternative paths,
H2           parallel fillers without a comparison,
Hn           unresolved coherence in degree n.
~~~

Declared ETP higher cells kill the corresponding proof-fiber classes.  Work2
compatible extensions give contractible local `V` fibers, but global descent
remains undecided because cross-frame incidence is absent.  EML compiler
arrows contract the common-source representation tree semantically, while
domain guards and backend cost retain a policy-dependent extraction atlas.

If a supplied basin retracts to (K), the fold tower is

\[
C\mathrel{\mathop{\rightleftarrows}^{q}_{j}}K
\mathrel{\mathop{\rightleftarrows}^{r}_{s}}S,
\qquad
H=H_q+j h q,
\tag{OFG.30.2}
\]

and

\[
\ker(rq)=\ker q\oplus j(\ker r).
\tag{OFG.30.3}
\]

This is the precise earned meaning of an attractor fold: transient histories
and stable-choice histories are separately contracted.  Dynamics alone does
not supply either contraction.

Weighted paths show that “choice” also depends on coefficient theory.  On
one two-route carrier, Boolean, tropical, probability, and complex folds give
existence, a minimizing route, a mixture, and destructive interference.  All
four satisfy the same nested semiring matrix fold and unit-subdivision law.

The finite symbolic control adds a second presentation-change law:

\[
A=RS,\qquad B=SR.
\tag{OFG.30.4}
\]

Here (A) is a vertex transition presentation and (B) its edge-history
presentation.  Raw state geometry changes, while periodic traces and the
tested weighted zeta determinant survive.  The rectangular interface is the
witness; equal spectra alone would not infer it.

The common operation-fold toolkit therefore gains the stable-choice
criterion, the nested basin/choice fold, coefficient-typed finite path folds,
and the `RS/SR` adapter.  SCC attractors, Conley data, Lorenz geometry, and
continuum path integration remain distinct optional or open charts.

---

## 31. Post–Work-477 history–choice release geometry

The path fold now factors through a universal finite history layer:

~~~text
choice-enriched presentations
          | p
          v
free ordered histories
          | observer
          v
coefficient-valued transfer.
~~~

For rationally acyclic choice fibers `K_h`, the first map is the direct sum
of special stable-choice retracts,

\[
p:\bigoplus_h C_*(K_h;\mathbb Q)\to\mathbb Q[H].
\tag{OFG.31.1}
\]

Every declared linear observer `omega` commutes with this contraction by

\[
W=\omega p.
\tag{OFG.31.2}
\]

The formula explains which kernel is geometric redundancy and which data is
still semantic.  Choice vertices inside one `K_h` are alternative lifts of
one history.  Different `h` remain different basis elements even when a
Boolean, tropical, or action observer identifies them.

The universal history source is

\[
\mathcal H\in\mathbb N\langle E\rangle,
\tag{OFG.31.3}
\]

so fold order and multiplicity survive until specialization.  This prevents
three false inferences:

~~~text
Boolean support does not recover multiplicity,
zero amplitude does not imply empty support,
equal scalar weight does not create a choice cell.
~~~

History refinement is a finite substitution homomorphism.  Its commuting
observer square is the exact finite form of cylindrical consistency.  A
fixed-length fold must transport its grading because subdivision changes
length.  Finite consistency by itself supplies no infinite limit.

The rectangular fold adapter has coefficient tiers:

\[
A=RS,\qquad B=SR.
\tag{OFG.31.4}
\]

It preserves cyclic closed histories over arbitrary semirings, ordinary
traces over commutative semirings, and determinant zeta denominators over
commutative rings.  It does not identify rooted noncommutative products.

Formal action weights add the finite time-slicing and gauge laws

\[
K_{m+n}=K_mK_n,
\qquad
K'_{x,y}=q^{f(y)-f(x)}K_{x,y}.
\tag{OFG.31.5}
\]

Closed histories remove the endpoint factor.  Effective branch weights can
remain polynomial, which is the precise interface to a future guarded EML
log-sum macro rather than a reason to force a scalar action.

Work2 compatible cells fit the local choice-fiber geometry.  Its global fold
is now blocked by one concrete incidence archive, not by an undefined
adapter: the consumer, generation guard, frontier partition, and provenance
contract are complete.  Counts and hashes remain decategorified shadows and
are not used to invent incidence.

The operation-fold toolkit therefore gains a persistent intermediate layer:

\[
\boxed{
\text{contract choices}\;\to\;
\text{retain histories}\;\to\;
\text{specialize coefficients}\;\to\;
\text{extract by policy}.}
\tag{OFG.31.6}
\]

Twisted choice transport, infinite completion, analytic branches, floating
error, and hardware cost remain separate next adapters.

---

## 32. Post–Work-488 twisted nested release

The previously abstract release tower now has a large exact instance:

~~~text
900 Work2 presentations
       | compatible-choice fold
       v
464 universal-history ports
       | disjoint-history fold
       v
392 component roots.
~~~

Both stages are explicit componentwise integral contractions, and their
composite is the full component projection.  The compatible-choice kernel
and the disjoint-history kernel therefore form two observed summands rather
than one undifferentiated redundancy class.

The intermediate 464-port fold retains a universal word object

\[
392\,1+\sum_{e\in E_{\mathrm{disjoint}}}e.
\tag{OFG.32.1}
\]

Consequently choice contraction does not erase history.  Coefficient
observers still occur after the universal port layer.

The new coefficient geometry replaces literal constancy by parallelism.
For unit edge transport \(g_e\), release is governed by

\[
w_t=g_ew_s.
\tag{OFG.32.2}
\]

A spanning-tree gauge turns every tree edge into identity and exposes cycle
holonomy on the remaining chords.  Parallel releases on one component are
the holonomy-fixed root values; a disconnected carrier has one independent
root per component.  Two-cells can remove chord obstructions only through
their supplied attaching-word relations.

On the actual Work2 forest,

\[
g_e=m(t)/m(s),\qquad b_v=m(v)/m(c)
\tag{OFG.32.3}
\]

gives an exact positive-rational local system and a center-normalized gauge.
The frame and its additive potential factor through both stages of the fold.
This yields three simultaneous releases from one incidence carrier:

~~~text
universal history release  retains 72 distinct edge words;
measure pushforward        sums all 182604 raw occurrences;
transported release        retains 392 covariantly normalized roots.
~~~

None replaces the others.  Measure and transported release differ on every
one of the 212 nontrivial components, while generation, family, ratio, and
schema shadows do not reflect universal history.

The fold geometry therefore gains a precise obstruction theory:

\[
\boxed{
\text{tree contraction}
+\text{ cycle holonomy}
+\text{ higher attaching relations}
}
\tag{OFG.32.4}
\]

Action coboundaries, EML branch transport, ETP proof holonomy, and
factorization gauge can enter this pattern through typed adapters.  The
frozen Work2 archive remains its complete degree-one base case; higher
fillers, infinite completion, analytic continuation, and continuum path
integration still require their own evidence.

---

## 33. Post–Work-500 relation-preserving fold geometry

The higher-incidence carrier turns the previous obstruction pattern into an
exact separation theorem.  Its choice/history edges form a face-disjoint
forest, while four loops and three relation cells remain at the main root.
For unit transport, ordered root-path frames gauge the forest to identity.
The resulting core moduli is

\[
\boxed{
\{(A,B,S):AB=BA,\ S^2=1\}/\text{simultaneous conjugacy}.}
\tag{OFG.33.1}
\]

Thus a fold may erase presentation geometry without erasing operation
relations.  The exact criterion used here has three parts:

~~~text
forest       no cycle holonomy is collapsed;
face-disjoint no attaching word is silently altered;
units        every tree transport admits a reverse frame.
~~~

The two-stage special contractions compose by

\[
h=h_0+i_{0,e}h_1p_0,
\tag{OFG.33.2}
\]

and agree with a direct contraction.  Noncommuting matrices show that the
history and choice factors cannot be reordered even though their final
forest normal form is trivial.  Fold order is therefore real intermediate
geometry, not residual semantic holonomy.

The three relation cells act as selective geometric probes:

\[
k\mapsto\text{killed loop},\qquad
[x,y]\mapsto\text{nonabelian commutation},\qquad
t^2\mapsto\text{involutive monodromy}.
\tag{OFG.33.3}
\]

Their visibility depends on the adapter.  Additive EML/action periods erase
the commutator and, over torsion-free coefficients, the involution.  ETP
permutations retain a nonabelian \(D_8\) image.  Factor units retain the
torsion sign, valuations erase it, and symmetric root functions erase sheet
order.  Consequently operation-fold geometry has three independent axes:

\[
\boxed{
\text{presentation fold}
+\text{ relation incidence}
+\text{ coefficient visibility}.}
\tag{OFG.33.4}
\]

The first genuine interaction frontier is now visible.  If a face crosses a
fold edge, contraction cannot merely leave its word untouched.  A future
relative fold should choose forest frames, transport the attaching path to
the quotient root groupoid, and prove that Fox boundaries transform
covariantly.  Adding one literal 3-cell between two transported relation
paths would then test coherence at the next dimension.  Fold cycles should
be handled separately by retaining their residual chord holonomy; nonunits
require a partial or relational geometry rather than weakening the unit
theorem silently.

---

## 34. Post–Work-512 relative relation-preserving fold geometry

The first interaction frontier is now proved on a finite 3-carrier.  A
relative fold edge `f:u->r` occurs inside both

\[
R=fxf^{-1}a^{-1}
\tag{OFG.34.1}
\]

and the whiskered shell

\[
C=R\,A\,(fXf^{-1})^{-1}.
\tag{OFG.34.2}
\]

Collapse does not erase those occurrences as untyped strings.  It is a path
functor to the root groupoid:

\[
q(R)=xa^{-1},
\qquad q(C)=RAX^{-1},
\tag{OFG.34.3}
\]

and expanded shell pushforward commutes before free reduction.  The tree
section conjugates each quotient relator back to its source relator.  Thus a
fold can cross operation relations when it transports the whole based
relation record.

The ordinary quotient admits a special contraction through degree three.
For unit local systems, tree-frame normalization extends it to right-Fox
twisted chains with

\[
d_3=(I,-F,I,0)^{\mathsf T}.
\tag{OFG.34.4}
\]

This yields the stronger fold criterion:

~~~text
forest      unique root paths and no collapsed cycle holonomy;
transport   every crossed face and shell whisker is pushed functorially;
units       tree frames are invertible;
flatness    every attached face has identity coefficient holonomy;
coherence   d3 retains the signed whisker transport and satisfies d2*d3=0.
~~~

Face disjointness has therefore been replaced by relative transport.  It is
no longer a permanent boundary.

The folded operation space has fundamental group

\[
\pi_1K=\mathbb Z/2*\mathbb Z,
\tag{OFG.34.5}
\]

and coefficient moduli

\[
\operatorname{Flat}_{\Gamma}(K)/\operatorname{Gauge}
=\{(Z,S):S^2=1\}/\Gamma.
\tag{OFG.34.6}
\]

The raw fold transport is a presentation coordinate; `Z` and the involution
`S` are residual operation holonomy.  Additive coefficients give
`A x A[2]`, proof/root permutations give nonabelian `S3`, and rational units
give `Q^x x {+1,-1}`.

Operation-fold geometry consequently has five axes rather than the earlier
three:

\[
\boxed{
\text{presentation fold}
+\text{ relation incidence}
+\text{ relation coherence}
+\text{ coefficient transport}
+\text{ observer visibility}.}
\tag{OFG.34.7}
\]

The axes interact but remain independently variable.  The shell changes
relation dependencies without changing additive character space.  The fold
unit normalizes away while remaining present in the twisted shell matrix.
Root permutations and factor units satisfy the same carrier relations but
form different coefficient groups.  Metric edge lengths can agree while
transports differ, so metric/action coupling still requires an explicit
functional rather than identification.

Two successor probes are now especially sharp.  A second crossing forest
edge and 3-cell can test fold/syzygy interchange and composition.  A
crossed-module or Peiffer identity can test nonliteral relation coherence.
Cycles should be split into maximal forest plus residual holonomy, while
nonunits should enter through spans or directed relations rather than an
invalid inverse gauge.

---

## 35. Post–Work-524 nested action-preserving fold geometry

Operation-fold geometry now composes through two relation-crossing forest
edges

\[
u\xrightarrow{f}m\xrightarrow{g}r.
\tag{OFG.35.1}
\]

The rooted presentation functor satisfies

\[
q_gq_f=q_{fg}
\tag{OFG.35.2}
\]

not only on operation paths and face equations, but on two distinct forms of
higher relation data:

1. literal ordered whiskered dependencies; and
2. Peiffer action laws in the free pre-crossed module.

For the second form, fold transport must preserve

\[
q(\partial P)=\partial q(P),
\qquad
q({}^{h}Q)={}^{q(h)}q(Q).
\tag{OFG.35.3}
\]

This is the algebraic essence of action-preserving fold geometry.  A fold is
no longer merely a contraction of an incidence graph; it is a rooted
presentation morphism acting on a relation tower.

The adjacent relations `R,S` and their direct composite `D` obey a literal
interchange.  Their special contractions compose by

\[
h_{fg}=h_f+i_fh_gq_f.
\tag{OFG.35.4}
\]

For flat unit coefficients the corresponding higher map composes by

\[
C_{direct}=C_{ab}+C_{bx}\circ F+C_{composite},
\tag{OFG.35.5}
\]

and the direct transport block is \(-GF\).  The ordering is physical
presentation geometry: \(-FG\) fails for a noncommuting panel even though the
uncoefficiented forest quotient is unchanged.

This exposes a new separation:

~~~text
incidence interchange    two forest collapses have the same rooted core;
coefficient interchange  path action must retain the ordered product GF;
typed-map interchange    the middle cell input must be transported by F.
~~~

The third condition is not reflected by the chain law.  An untyped sum can
remain a cycle while failing to be the composed higher map.  Operation-fold
geometry must therefore store interfaces of higher cells, not only their
images in homology.

The fold criterion becomes:

~~~text
forest       no collapsed cycle holonomy;
functor      product, inverse, base and whisker are preserved;
action       boundary and base-group action commute with quotient;
units        tree frames are invertible;
flatness     face holonomies are identity in the local-system lane;
typing       higher-map source and target fibers are explicit;
coherence    literal and Peiffer species remain distinct.
~~~

Cycles, nonunits and curvature remain constructive adjacent lanes.  The
preferred successor is a redundant-relator carrier whose identity among
relations survives the Peiffer quotient.  Its transport would test whether
the fold acts functorially on an actual identity module, and attaching its
3-cell would measure the first genuine change of algebraic 2-type.

---

## 36. Post–Work-537 folds on identity modules and polynomial fillers

The redundant-relator probe upgrades the rooted fold from structural
Peiffer transport to a nonzero acted identity module.  Before collapse,

\[
\partial A=fgxg^{-1}f^{-1},
\qquad
\partial B=gxg^{-1},
\qquad
\Sigma=A({}^{f}B)^{-1}.
\tag{OFG.36.1}
\]

After collapsing the forest `(f,g)`, the alternate route becomes

\[
z=[g^{-1}f^{-1}h]_r
\tag{OFG.36.2}
\]

and the identity module is

\[
\pi_2=\mathbb Z[z,z^{-1}]\Sigma.
\tag{OFG.36.3}
\]

Fold transport commutes with both the identity and its deck orbit:

\[
q_gq_f(z^k\Sigma)=q_{fg}(z^k\Sigma).
\tag{OFG.36.4}
\]

Changing the root conjugates the section, while reversing the residual edge
acts semilinearly by `z->z^-1`.  Thus the fold is a presentation morphism on
a module, not merely a map on a set of relation words.

Attaching a cell along `p(z) Sigma` gives

\[
\pi_2'=\mathbb Z[z,z^{-1}]/(p).
\tag{OFG.36.5}
\]

For a flat coefficient action `T`, this becomes the local operator `p(T)`.
Consequently factorization of a fold-equivariant attachment controls which
operation modes survive:

\[
H_3=\ker p(T),
\qquad H_2=\operatorname{coker}p(T).
\tag{OFG.36.6}
\]

This adds a sixth axis to operation-fold geometry:

\[
\boxed{
\text{presentation}
+\text{ incidence}
+\text{ coherence}
+\text{ action}
+\text{ observer}
+\text{ higher attachment ideal}.}
\tag{OFG.36.7}
\]

The new axis is not reducible to metric or action data.  Unit multiples of
`p` define the same identity-module quotient but remain different typed cell
representatives; ordinary augmentation can identify attachments whose
Laurent modules differ; root sets can forget repeated-factor depth.

A constructive attack also shows that reversing the order in which `f` and
`g` are contracted preserves the bare typed quotient.  This suggests an
order-independent theorem for contractions of one acyclic forest, provided
the order of arrows inside each path and coefficient product is never
commuted.

With several fillers, the fold acts on a presentation matrix rather than a
single polynomial.  The coefficient syzygies among its columns become the
next higher operation identities.  This is the preferred continuation:
transport a matrix-valued identity resolution through arbitrary forest
contraction orders and test a 4-cell on its first nonzero syzygy.

---

## 37. Post–Work-551 folds as semilinear resolution morphisms

The matrix-valued continuation is now complete on the first rank-two
carrier.  Let

\[
S_1=A-B,\qquad S_2=B-C,
\qquad R=\mathbb Z[z,z^{-1}].
\tag{OFG.37.1}
\]

The fold does not merely transport these generators.  It transports an
entire typed fragment

\[
C_4\xrightarrow{d_4}C_3\xrightarrow{P}
R S_1\oplus R S_2
\tag{OFG.37.2}
\]

including basis order, Laurent coefficients, a named coefficient syzygy,
and the actual (4)-cell which realizes it.

For the frozen forest, all three legal routes

\[
f\text{ then }g,\qquad g\text{ then }f,\qquad\{f,g\}\text{ directly}
\tag{OFG.37.3}
\]

agree before reduction on this full data.  The residual sections

\[
g^{-1}f^{-1}h,\quad g^{-1}h,\quad f^{-1}h,\quad h
\tag{OFG.37.4}
\]

make deck-action transport explicit.  Reversal acts semilinearly on every
matrix and syzygy entry by (z\mapsto z^{-1}); no path letters or
coefficient factors are commuted.

The principal matrix retains divisor geometry:

\[
P_p=p\begin{pmatrix}1&0&1\\0&1&1\end{pmatrix},
\qquad\operatorname{Supp}(\operatorname{coker}P_p)=V(p).
\tag{OFG.37.5}
\]

The mixed matrix reveals a genuinely new fold invariant:

\[
H=\begin{pmatrix}2&z-1&0\\0&2&z-1\end{pmatrix},
\qquad\operatorname{Supp}(\operatorname{coker}H)=V(2,z-1).
\tag{OFG.37.6}
\]

Thus operation-fold geometry now carries determinantal support, not only a
scalar attachment ideal.  Under an action (z\mapsto T), the same matrix
becomes a coupled filter (H(T)); its exceptional locus is the intersection
of arithmetic characteristic (2) and deck eigenvalue (1).

Resolving the linear syzygy with a (4)-cell exposes the next geometric
layer rather than terminating it:

\[
H_4=H_3=0
\quad\Longrightarrow\quad
\pi_3\cong\Gamma(\pi_2).
\tag{OFG.37.7}
\]

The preferred successor is therefore a quadratic fold problem: compute
(Gamma(\operatorname{coker}H)), realize its Whitehead products, and test
their semilinear transport through larger finite forests.  The disconnected
control should be developed componentwise in an additive v5 format.

---

## 38. Post–Work-565 observer-relative folds and tangent holonomy

The residual fold parameter now carries a formal neighborhood.  Put

\[
q=z-1,
\qquad
H_{a,b}=\begin{pmatrix}a&q&0\\0&b&q\end{pmatrix}.
\tag{OFG.38.1}
\]

For distinct primes \(r,s\), the folds represented by \(H_{r,s}\) and
\(H_{s,r}\) have the same ordinary homology, reduced determinantal support,
and residue-field dimension function.  Their Fitting ideals

\[
(rs,rq,q^2),
\qquad
(rs,sq,q^2)
\tag{OFG.38.2}
\]

are nevertheless incomparable.  Thus the operation-fold invariant must
retain not only which arithmetic and monodromy factors occur, but where each
factor is incident in the relation matrix.

Linearize holonomy by

\[
z=1+\varepsilon,
\qquad \varepsilon^2=0.
\tag{OFG.38.3}
\]

At characteristic \(r\), the two cokernels become \(D_r\) and
\(D_r/(\varepsilon)\); at characteristic \(s\) the roles reverse.  This is a
fold-compatible monodromy jet.  Exact reversal satisfies

\[
z^{-1}-1=-z^{-1}(z-1),
\tag{OFG.38.4}
\]

so first-order orientation sends \(\varepsilon\mapsto-\varepsilon\) and
preserves local length, while an unoriented length observer forgets the sign.

The fold comparison itself is now typed by an observer.  Two contraction or
presentation paths may be coherent after ordinary specialization but fail to
lift after a jet observer.  This gives operation-fold geometry a seventh axis:

\[
\boxed{
\text{presentation}+
\text{incidence}+
\text{coherence}+
\text{action}+
\text{observer}+
\text{attachment ideal}+
\text{formal order}.}
\tag{OFG.38.5}
\]

Formal order is not cell dimension.  The former refines a coefficient action;
the latter records relations among relations.  Their interaction, especially
after applying the Whitehead quadratic functor, is the preferred next fold
problem.  A bounded higher-jet tower should precede any claim that the
first-order observer reflects the completed operation geometry.

---

## 39. Post–Work-579 formal fold towers and quadratic visibility

The bounded tower has now been computed.  If residual fold holonomy acts by
\(T\) and \(q=T-I\), a cyclic block of nilpotence length \(m\) has profile

\[
j_m(k)=\dim\operatorname{coker}(T-I)^k
=\dim\ker(T-I)^k
=\min(m,k).
\tag{OFG.39.1}
\]

For a direct sum, these profiles add.  Their first differences count Jordan
blocks surviving to each depth, so the complete prime-labelled profile
reconstructs every finite direct sum of the elementary blocks
\(R/(p,(z-1)^m)\).  Fold geometry has therefore gained a generalized
fixed-cycle filtration, not merely the fixed quotient at \(z=1\).

The discovered modules place partitions \((4,2)\) and \((3,3)\) at opposite
prime colours.  Their fold profiles agree through order one and after every
prime-forgetting aggregation, but separate at order two.  More generally,

\[
(d+2,d)\quad\text{and}\quad(d+1,d+1)
\tag{OFG.39.2}
\]

agree through \(q^d\) and separate at \(q^{d+1}\).  No finite formal horizon
therefore reflects unbounded fold nilpotence, even though a bounded block
category has an exact finite classifier.

The Whitehead quadratic constructor acts nontrivially on visibility depth.
For the selected pair, source separation occurs at order two; full
two-primary \(\Gamma\) moves it to order one and odd-primary \(\Gamma\) to
order zero.  Reduction of the two-primary result modulo two erases the
distinction entirely, showing that the exponent-four/Bockstein lift is part
of the fold invariant.

This produces an eighth axis for operation-fold geometry:

\[
\boxed{
\text{presentation}+
\text{incidence}+
\text{coherence}+
\text{action}+
\text{observer}+
\text{attachment ideal}+
\text{formal order}+
\text{constructor depth transport}.}
\tag{OFG.39.3}
\]

The last axis is characteristic-sensitive.  A smaller partition pair has
coincident odd-primary quadratic profiles in characteristic three but
separates in characteristic five.  Quadratic transport is thus a relation
among fold, coefficient field, and observer—not a universal monotone
amplifier.

Orientation remains exact at every formal order because

\[
z^{-1}-1=-z^{-1}(z-1)
\tag{OFG.39.4}
\]

and the prefactor is a Laurent unit.  Reflective r3 records this as a
proof-carrying stability claim.  It does not infer that the same observer is
stable under \(\Gamma\).

The preferred fold successor has two coupled lanes: retain both \(p\)-adic
and \(q\)-adic thickness in blocks \(R/(p^a,q^m)\), and construct an actual
cellular realization before interpreting the deck-equivariant quadratic
module as \(\pi_3\).  Transition-sensitive nonsplit modules should be sought
in parallel so that pro-map data can become essential rather than redundant.

---

## 40. Post–Work-596 realized extension and quadratic fold

Both preferred lanes have met in one exact family. The split block observer

\[
h_M(b,k)=\log_p|M/(p^bM+(z-1)^kM)|
\tag{OFG.40.1}
\]

classifies finite direct sums of \(R/(p^a,(z-1)^m)\) by two-dimensional
Möbius inversion. It does not classify the nonsplit modules

\[
M_A=(\mathbb Z/p^2)^2,qquad z=1+pA.
\tag{OFG.40.2}
\]

For these, scalar fold depth depends only on \(\operatorname{rank}A\). The
missing transport is the normalized crossing between coefficient layers,

\[
\beta_q([x])=qx/p=A[x].
\tag{OFG.40.3}
\]

Exact reversal sends \(q\) to \(-q\) on the square-zero quotient, hence
\(A\mapsto-A\). The nilpotent class is fixed up to similarity, while a
trace-one idempotent moves to the trace-minus-one class. The scalar grid is
unchanged. Fold geometry must therefore distinguish

~~~text
observer-invariant fold data    from
the fold orbit of the full transported object.
~~~

The extension has a factorized presentation

\[
P_A=[p^2I\mid qI-pA]
\tag{OFG.40.4}
\]

and a complete syzygy

\[
S_A=\begin{bmatrix}-(qI-pA)\\p^2I\end{bmatrix}.
\tag{OFG.40.5}
\]

These are realized by four \(3\)-cells and two \(4\)-cells over the earlier
face-difference basis. The resulting finite complex has

\[
\pi_1=\mathbb Z,qquad
\pi_2=M_A,qquad
\pi_3=\Gamma(M_A).
\tag{OFG.40.6}
\]

Operation-fold geometry has consequently crossed from a formal quadratic
shadow to an actual Whitehead layer.

For odd \(p\), the normalized quadratic fold action is

\[
L_A=A\odot1+1\odot A.
\tag{OFG.40.7}
\]

Its trace resonates in characteristic three but not five. At two, the
order-eight diagonal quadratic generators amplify the nilpotent/idempotent
distinction into a scalar quotient. Quadratic fold visibility is therefore
a relation among:

\[
\boxed{
\text{extension class}+
\text{coefficient characteristic}+
\text{quadratic constructor}+
\text{observer depth}+
\text{orientation}.}
\tag{OFG.40.8}
\]

This is the ninth fold axis. It is now topologically realized, but it is not
monotone: both the original mixed separator and the two-primary quadratic
separator disappear again at deeper \(q\)-powers.

The determinant provides a complementary fold shadow. In characteristic
three the selected actions yield \(q^2\) and \(q(q-3)\) inside different
zeroth Fitting ideals, although reduced support and first Fitting data agree.
Thus factorization, extension transport, and Whitehead products are adjacent
readings of one fold rather than independent decorations.

The next fold frontier is the rank-\(d\) family

\[
[n^2I_d\mid qI_d-nA],
\tag{OFG.40.9}
\]

together with orientation-free homotopy classification. Nonlinear EML
cotangent germs and higher Postnikov data remain parallel, unfrozen lanes.

---

## 41. Post–Work-612 orientation descent and branch strata

The predicted rank-\(d\) fold family is now realized. For
\(A\in M_d(\mathbb Z/N)\),

\[
q=z-1,\qquad q|_{M_A}=NA,\qquad q^2=0,
\tag{OFG.41.1}
\]

and the presentation/syzygy pair gives a finite \(4d+4\)-cell space with

\[
\pi_1=\mathbb Z,\qquad
\pi_2=M_A,\qquad
\pi_3=\Gamma(M_A).
\tag{OFG.41.2}
\]

Fold reversal is exact at the normalized extension layer:

\[
z\mapsto z^{-1}\quad\Longrightarrow\quad A\mapsto-A.
\tag{OFG.41.3}
\]

Hence marked fold geometry is controlled by similarity of \(A\), while
unoriented fold geometry is controlled by signed similarity. When
\(N=\prod_iQ_i\), a family of local fold identifications globalizes exactly
when all component sign sets share one sign. Rigid local choices carry the
obstruction

\[
[\varepsilon]\in\widetilde H^0(\{Q_i\};\mathbb Z/2).
\tag{OFG.41.4}
\]

This is a new fold axis:

\[
\boxed{\text{local fold choices}+\text{global sign descent}
+\text{branch fibre}.}
\tag{OFG.41.5}
\]

The natural quotient from one global sign to independent local sign orbits
has fibre degree \(2^{k-1}\) over \(k\) chiral components. Self-reversing
components lower the degree. The resulting branch strata are intrinsic to
the quotient, although an algebraic ramification divisor still requires a
moduli object with inertia.

Quadratic fold transport is now exact in arbitrary rank and at composite
modulus. With \(L_A=A\odot1+1\odot A\),

\[
\Gamma(I+NA)=I+NL_A
\tag{OFG.41.6}
\]

for odd \(N\). At even \(N\), the diagonal divided-square directions have
order \(2N^2\) and retain the correction

\[
\Gamma(I+NA)=I+NL_A+N^2D_{\bar A}.
\tag{OFG.41.7}
\]

Thus fold visibility depends on characteristic parity even before an
observer is chosen.

The \(N=12\) controls show a five-layer collision/separation pattern:
module scalar profiles collide, normalized actions separate, reduced
Fitting support collides, full Fitting ideals separate, quadratic scalar
profiles collide, and full quadratic actions separate. A different
rank-two control over \(\mathbb F_3\) proves that even the full quadratic
action can merge two signed source types.

Operation-fold geometry should therefore not search for a single strongest
fold invariant. Its mature object is a diagram of nonreflecting transports:

\[
\boxed{
\text{presentation}\to\text{extension}\to\text{orientation descent}
\to\text{realization}\to\text{quadratic transport},}
\tag{OFG.41.8}
\]

with Fitting, scalar, and full-action observers attached at different
stages. The next mathematical tests are a true ramification stack,
nonrigid sign groupoids, higher Postnikov folds, and nonlinear EML branch
transport.

---

## 42. Post–Work-626 metric descent and attaching-lift fibres

Finite cyclic realization turns the Laurent fold into a block-circulant
operator. On the degree-\(m\) cover,

\[
q\longmapsto Q_m=T_m-I_m,
\tag{OFG.42.1}
\]

and the cellular Hodge operator is built from the adjacent folds

\[
\Delta_k=D_{k+1}D_{k+1}^{\mathsf T}+D_k^{\mathsf T}D_k.
\tag{OFG.42.2}
\]

Over \(\mathbb C\), Fourier transform splits this virtual cyclic geometry
into the Laurent fibres \(q=\zeta-1\). The finite cover is therefore an
exact meeting point of the polynomial coordinate, the topological deck
fold, and a declared metric realization. Its integral middle torsion remains
outside real Hodge nullity.

Orientation now has a two-step metric geometry. Reversing the cyclic deck
coordinate is an orthogonal permutation of lifted cells. Re-expressing that
reversed object in the normalized \(-A\) presentation is generally
nonorthogonal. The standard unit trace difference is

\[
4Nm(0,0,\operatorname{tr}(GA),
\operatorname{tr}(GA)+\operatorname{tr}A,\operatorname{tr}A).
\tag{OFG.42.3}
\]

Thus a fold may be geometrically isometric while its chosen normal form is
metrically distorted. Transporting the Gram through the fold restores the
isometry. The metric datum belongs to the fold chart and its transition
map, not merely to the orientation-free object.

This supplies a concrete metric reading of the CRT obstruction. The strict
rank-one formula

\[
\operatorname{tr}\Delta_4
=m(N^4+2+N^2a^2+2Na)
\tag{OFG.42.4}
\]

selects a local plus or minus chart once signed equivalence is known. The
incompatible patterns for \((1,5)\) and \((1,7)\) at \(N=12\) are the same
reduced-\(H^0\) cocycles found in Theory 42. The trace is only a gauge
reader: local transported metrics agree, while their transports cannot be
synchronized globally.

There is also an exact factorization fold. Cauchy–Binet expresses a spectral
coefficient as

\[
e_j(DD^{\mathsf T})
=\sum_{|I|=|J|=j}\det(D_{I,J})^2.
\tag{OFG.42.5}
\]

The determinantal chart remembers divisibility and thickness; the metric
chart sums squared sizes. Neither reflects the other. They are two
nonconservative folds of one minor object.

The strongest boundary appears at the top cell. For the three-skeleton,

\[
0\to\Gamma(M_A)\to\pi_3(\widetilde Y_A)
\to H_3(\widetilde Y_A)\to0,
\tag{OFG.42.6}
\]

so the possible ordered four-cell lifts form a
\(\Gamma(M_A)^d\)-torsor. Cellularization folds this entire fibre to one
boundary matrix and hence to one fixed-Gram Hodge object:

\[
\boxed{
\Gamma(M_A)^d\text{-lift fibre}
\longrightarrow \{D_4=S_A\}
\longrightarrow \{\Delta_\bullet\}.}
\tag{OFG.42.7}
\]

The fold is provably many-to-one. Cup/Hopf, Whitehead, Postnikov, or
\(\pi_4\) data is required to test whether the hidden fibre contains
distinct \(X_A\) homotopy types. The Hopf-cell comparison proves the general
possibility, not the family-specific classification.

Operation-fold geometry has therefore gained a tenth axis:

\[
\boxed{
\text{metric chart}+\text{transport cocycle}
+\text{secondary attaching fibre}.}
\tag{OFG.42.8}
\]

Its next discovery problem is not to invent a finer chain metric. It is to
construct a self-equivalence-invariant secondary fold that is demonstrably
nonconstant on an \(X_A\) attaching-lift fibre, while retaining the exact
metric and determinantal adapters already proved.

---

## 43. Post–Work-641 fold fibres, inertia, and integration

A fold now carries two complementary meanings:

\[
\boxed{
\text{fold as forgetting}
\qquad\text{and}\qquad
\text{fold as integration over the forgotten fibre}.}
\tag{OFG.43.1}
\]

For composable surjective folds

\[
E\xrightarrow f B\xrightarrow g C,
\]

their residual alternatives satisfy

\[
0\to\ker f\to\ker(gf)\to\ker g\to0.
\tag{OFG.43.2}
\]

For finite fibres, summation satisfies the parallel Fubini law

\[
(gf)_!=g_!f_!.
\tag{OFG.43.3}
\]

Thus nested fold geometry has both an exact ambiguity sequence and an exact
integration sequence.

The first secondary top-cell fold has now been constructed.  Cellularization
forgets spherical lift choices, while \(3\)-cell pinches identify the
extendable differences:

\[
\Gamma(M_A)^d
\longrightarrow
Q_A^{\rm pinch}
=\operatorname{Ext}^1_R(B_2,\Gamma(M_A))
\longrightarrow
\text{unknown full orbit}.
\tag{OFG.43.4}
\]

The middle term is the obstruction to extending a lift difference from the
homology kernel to all \(3\)-cells.  The Hopf and canceling controls show
geometrically why incidence, not the name of the secondary class, decides
whether the fold removes it.

ETP has the chain-dual pattern:

\[
\text{fixed proof boundary}
\longleftarrow
\text{fillers}
\longrightarrow
H_2=\ker d_2/\operatorname{im}d_3.
\tag{OFG.43.5}
\]

Higher proof cells fold differences between fillers.  EML jet truncation is
the one-step kernel version.  Together these form the derived-incidence
geometry of object-per-dimension.

Branching is now controlled by inertia.  In CRT descent, \(k\) chiral local
components leave \(2^{k-1}\) global choices; achiral components enlarge
stabilizers and lower the degree.  In an integral Gram fibre, signed
permutation stabilizers likewise vary between arithmetic orbits.  Both are
instances of

\[
|\operatorname{Orb}(x)|=|G|/|G_x|.
\tag{OFG.43.6}
\]

This is an intrinsic groupoid branch law.  A ramification divisor remains a
future algebraic enhancement.

Fourier analysis resolves a finite alternative fibre into character
directions:

\[
\widehat w_{o+a}(\chi)=\chi(a)\widehat w_o(\chi).
\tag{OFG.43.7}
\]

The trivial sector is the fold integral.  Nontrivial sectors measure failure
of the supplied weight to descend, but live as covariant lines unless an
origin is fixed.  Convolution diagonalizes in these sectors, supplying a
precise conditional interface to transfer operators and dynamics.

The unified operation-fold diagram is now

\[
\boxed{
\begin{array}{ccccc}
\text{operation/attachment}
&\to&\text{coarse fold}
&\to&\text{observer}\\
&&\uparrow&&\uparrow\\
&&\text{fibre}
&\to&\text{symmetry groupoid}
\to\text{character/descent data}.
\end{array}}
\tag{OFG.43.8}
\]

Its open high-value directions are a nonconstant \(X_A\) secondary fold, a
source-derived action weight, an algebraic inertia divisor, integral ETP
torsion, and natural transfer kernels.  Reflective r7 can expose composites
in that search space, but only external mathematics can turn them into new
fold laws.

---

## 44. Post–Work-656 folds with action, measure, and transfer

The secondary-fibre campaign exposed the alternatives forgotten by a fold.
The residual-duality campaign determines which operations can be performed
on those alternatives. A fold now has three distinct continuations:

\[
\boxed{
\begin{array}{rcl}
\text{quotient fold}&:&\text{identify alternatives by symmetry},\\
\text{integral fold}&:&\text{sum or integrate over alternatives},\\
\text{transfer fold}&:&\text{propagate alternatives and count return paths}.
\end{array}}
\tag{OFG.44.1}
\]

These continuations require different structure. A quotient needs an action
groupoid. An integral needs compatible measures. A transfer needs a
source-derived correspondence or kernel.

For integral ETP, coefficient change creates an inter-dimensional fold:

\[
H_2(\mathbb Z/N)
\xrightarrow{\beta}
H_1(\mathbb Z)[N].
\tag{OFG.44.2}
\]

Its kernel is the reduction of integral (H_2), so the Bockstein separates
new torsion caused by coefficient change from old integral filler classes.
This is a fold between proof degrees, not merely a relabeling of coefficients.

For an affine (X_A) torsor, folding a single point by the full translation
envelope leaves only constants. The diagonal fold on a pair cancels the
translation:

\[
(\lambda_1,\lambda_2)
\longmapsto\lambda_2-\lambda_1
\longmapsto\operatorname{ord}(\lambda_2-\lambda_1).
\tag{OFG.44.3}
\]

Relative folds can therefore retain data erased by absolute orbit folds.

The lattice route supplies an intrinsic action fold. Its quadratic phase is
not chosen by the optimizer:

\[
w_L(x)=e^{\pi i q_L(x)}.
\tag{OFG.44.4}
\]

Fourier transform changes the representation of this action without losing
it, and convolution turns it into evolution:

\[
w_L\longmapsto\widehat w_L
\longmapsto T_L,
\qquad
|A_L|^{-1/2}T_L\text{ unitary}.
\tag{OFG.44.5}
\]

The profinite route supplies the measure fold. The finite reductions

\[
C_{p^k}\to C_{p^j}
\tag{OFG.44.6}
\]

push normalized counting measure forward exactly, so all cylinder integrals
agree across refinement. Marked nearest-neighbour transfers commute with the
same pullbacks. Thus refinement, integration, and evolution coexist on one
unmaterialized inverse system.

The trace law

\[
\operatorname{tr}(A_n^k)
=\sum_r\left(2\cos\frac{2\pi r}{n}\right)^k
=\#\{\text{closed marked length-}k\text{ paths}\}
\tag{OFG.44.7}
\]

is the precise path/dynamics strengthening of the fold. It does not imply a
general analytic path integral or external hyperbolic dynamics.

Ramification gives a local multiplicity fold only after algebraic structure
is installed. For (u=t^r), the cotangent differential

\[
rt^{r-1}
\tag{OFG.44.8}
\]

measures tame multiplicity (r-1); when it vanishes in the field, an
obstruction degree survives instead. Stabilizer jumps alone cannot replace
this derived calculation.

Arithmetic reflection gives a partial inverse to a metric fold. On the
primitive rigid locus,

\[
D\longmapsto(DD^{\mathsf T},[n_D]_{\pm S_3})
\tag{OFG.44.9}
\]

is conservative for the marked integral orbit. Outside that locus the same
formula is not promoted. This is the first broad example where enriching a
fold by one source-derived factorization object makes it reversible on a
proved subcategory.

The emerging operation-fold geometry is therefore

\[
\boxed{
\text{fine computation}
\rightleftarrows
\text{residual alternatives}
\xrightarrow{\text{action/measure}}
\text{dual spectrum}
\xrightarrow{\text{transfer}}
\text{periodic semantics}.}
\tag{OFG.44.10}
\]

Its next frontiers are explicit adapters: ETP duality, the complete (X_A)
action, cross-lineage algebraic moduli, a larger arithmetic reflector,
analytic path completion, and a natural external dynamical realization.

---

## 45. Post–Work-671 orbital operation-fold geometry

Theory 46 supplies the missing representation theorem for transfer folds.
For finite $H$-sets $X,Y$, every symmetry-compatible linear operation has a
unique orbital kernel:

\[
\operatorname{Hom}_H(R[X],R[Y])
\cong R^{H\backslash(Y\times X)}.
\tag{OFG.45.1}
\]

The basic geometric unit is therefore not necessarily a scalar face or a
group element. It may be a relation class $[y,x]$ under simultaneous source
symmetry. An orbital coefficient measures how strongly the operation moves
the whole class of source placements into the whole class of target
placements.

Weighted incidence realizes this kernel. A span

\[
X\xleftarrow{}S\xrightarrow{}Y
\]

places witnesses over pairs $(y,x)$; linearization folds each such fibre by
summing its weights. Two witness complexes may have the same orbital
operator while differing geometrically. This gives a precise three-level
picture:

\[
\boxed{
\text{witness geometry}
\longrightarrow
\text{pair kernel}
\longrightarrow
\text{orbital kernel}.}
\tag{OFG.45.2}
\]

The first arrow forgets decomposition of fibre totals. The second forgets
placement within a symmetry orbit. Neither loss should be reversed without
extra data.

Composition is nested folding over the shared middle object:

\[
(L\star K)(z,x)=\sum_yL(z,y)K(y,x).
\tag{OFG.45.3}
\]

At the witness level this is a fibre product. At the orbital level its
integer structure constants count compatible middle placements. This is the
common operation behind matrix multiplication, regular convolution, the
$X_A$ relative algebra, and finite path propagation.

Closing the endpoints gives periodic geometry:

\[
\operatorname{tr}(T^m)
=\sum_{\text{closed witness paths}}\prod\text{weights}.
\tag{OFG.45.4}
\]

The formal zeta

\[
\det(I-zT)^{-1}
=\exp\left(\sum_{m\ge1}\frac{\operatorname{tr}(T^m)}m z^m\right)
\tag{OFG.45.5}
\]

is therefore a generating fold of closed orbital histories. This conclusion
is exact for finite transitions and formal series. It does not turn the
history complex into a continuum path integral or a hyperbolic flow.

The orbital construction lifts through dimensions. If $C_n=R[X_n]$, then

\[
\operatorname{End}_H^r(C)
\cong\prod_nR^{H\backslash(X_{n+r}\times X_n)}
\tag{OFG.45.6}
\]

with boundary $\delta\phi=d\phi-(-1)^r\phi d$. A degree-zero fold is valid
globally only when it commutes with incidence. A degree-one orbital kernel
is a homotopy between two such folds. Thus higher cells encode not only
evolution sequences but compatibility and deformation of transfer laws.

The geometry specializes in informative ways:

- on a torsor, an orbital is a relative displacement, so composition is
  group convolution;
- on $X_A$, affine translation disappears from a pair and unit orbits of
  the difference become the transfer basis;
- on a root cover, winding translates the deck torsor and produces a branch
  convolution algebra;
- for logarithmic EML, the deck fibre is infinite and different observers
  fold it differently: values retain it, jets erase it, and an outer
  exponential descends;
- on a discriminant module, the lattice pairing and quadratic refinement
  add a metric-like Fourier transform and Weil phase to the same regular
  orbital algebra;
- on a profinite tower, a single virtual transfer is a compatible family of
  finite orbital kernels rather than a materialized infinite matrix.

Metric geometry remains an enrichment. A Hermitian structure supplies
adjoints, orthogonal projectors, operator norms, and unitarity. The finite
Weil panel has this structure and its normalized quadratic transfer is
unitary. Bare orbital incidence does not determine edge lengths, face angles,
curvature, or an energy. Those quantities may select a preferred operator,
but are not needed to represent all equivariant linear ones.

Factorization shows the same distinction. The Weil package enriches the
Gram/discriminant object but is constant on an embedding fibre with fixed
Gram. It cannot reverse the factorization fold. A genuine arithmetic Hecke
geometry would require new correspondences between objects, not more
spectral analysis of one object.

The operation-fold diagram is now

\[
\boxed{
\begin{array}{ccccc}
\text{witness complex}
&\longrightarrow&
\text{orbital transfer}
&\longrightarrow&
\text{fold/trace}\\
\downarrow&&\downarrow&&\downarrow\\
\text{higher incidence}
&\longrightarrow&
\text{endomorphism dg algebra}
&\longrightarrow&
H^0/\text{periodic semantics}.
\end{array}}
\tag{OFG.45.7}
\]

Optional pairing, phase, measure, metric, branch, and analytic structures
decorate this diagram. Their independence is now a strength: the same
orbital carrier can compare lineages while each source retains the
mathematics that selects its meaningful folds.

## 46. Post–Work-686 effective response and residual fold geometry

Theory 47 resolves the basic metric paradox of a fold.  A nontrivial quotient
cannot preserve every source distance, but it can preserve an effective
observer while transporting the lost geometry as a residual:

\[
S\longleftrightarrow(E_q,R_q)\longrightarrow E_q.
\tag{OFG.46.1}
\]

This pattern composes at several levels.  Finite metric folds regroup labelled
distance kernels and then apply min-plus valuation.  Positive quadratic folds
compose by nested Schur elimination.  Singular folds compose modulo their
harmonic kernels.  Cellular folds compose boundary responses.  Orbital folds
compose their compressed kernels by convolution.

For a quadratic metric, fold geometry is an exact completed square:

\[
\|(h,v)\|_G^2
=\|h\|_{G_{\rm eff}}^2
+\|v+Ah\|_{G_V}^2.
\tag{OFG.46.2}
\]

The first term is the energy seen after the fold.  The second is the vertical
residual and its coupling to the retained variables.  Changing the section
leaves $G_{\rm eff}$ fixed and sends $A\mapsto A+S$; coupling is a gauge
field rather than an absolute scalar.

For a cellular Laplacian, the same operation is response geometry:

\[
u^{\mathsf T}L_{\rm eff}u
=\min_v (u,v)^{\mathsf T}L(u,v).
\tag{OFG.46.3}
\]

This explains why a Morse collapse and a metric fold are complementary.  The
first transfers incidence; the second transfers energy.  A path of $n$
unit edges collapses topologically to one edge, but its surviving conductance
is $1/n$, not one.

The fold also exposes higher-dimensional defect.  Edge lifts carry length and
transport, while a face carries

\[
H_f=T_{\rm direct}^{-1}T_{\rm path}.
\tag{OFG.46.4}
\]

Face holonomies multiply under oriented gluing.  They may cancel on an outer
boundary, so the outer loop does not reconstruct the 2-cell distribution of
defect.  Scalar triangle slack and group-valued holonomy remain independent
valuations of the same lifted path geometry.

Symmetry and elimination meet in the orbital Schur law:

\[
\boxed{
\operatorname{Orb}(\operatorname{Schur}G)
=\operatorname{Schur}_{\star}(\operatorname{Orb}G).}
\tag{OFG.46.5}
\]

The right side uses orbital convolution and can eliminate an invariant
interior without materializing the full matrix.  In the singular case it
also carries the harmonic coupling class.  This makes the higher complex a
computational geometry of response, not merely a record of rewrite order.

When an exact metric condition fails, the information need not disappear.
An attachment retains

\[
\Delta_J=J^{\mathsf T}G_{\rm cell}J-G_{\rm interface}.
\tag{OFG.46.6}
\]

The successor frontier is to derive a composition law for such defects under
nested folds, orbital compression, and face gluing.  Its vanishing should
recover the exact Theory-47 calculus; its nonzero value should quantify the
lost lengths, angles, volumes, energies, and spectra without pretending they
were preserved.

## 47. Post–Work-703 non-isometric folds on associahedral carriers

Theory 48 completes the first part of that frontier.  A typed metric map

\[
J:(A,G_A)\longrightarrow(B,G_B)
\]

carries the full symmetric distortion

\[
\Delta_J=J^{\mathsf T}G_BJ-G_A,
\]

and composable maps satisfy

\[
\boxed{\Delta_{JK}=K^{\mathsf T}\Delta_JK+\Delta_K.}
\tag{OFG.47.1}
\]

The lost metric geometry is therefore transported rather than summarized by
a norm.  With \(G_A\), the form reconstructs the target Gram geometry seen
from the source.  Its scalar length, angle, volume, spectral, and
conditioning releases are useful but strictly less conservative.

For completed-square fold coordinates, the defect has three reconstructing
parts: effective distortion, vertical distortion, and the mismatch

\[
C=R+A_1P-QA_0.
\]

The third part obeys the bi-transport law

\[
\boxed{C_{21}=Q_2C_1+C_2P_1.}
\tag{OFG.47.2}
\]

These laws give every parenthesization of an ordered fold chain one common
normal form.  The associahedron consequently organizes coherent fold
composition: square and pentagon paths have zero semantic holonomy.  This
does not erase its higher source geometry.  The \(K_5\) boundary still has a
primitive rank-one shell on all nine facets and needs a declared three-cell
to fill it.

The same carrier also exposes operations which do **not** fold coherently.
For raw

\[
E(x,y)=e^x-\log y,
\]

the ternary associator has the exact witness \(e\), and the five safe
four-input bracketings are distinct in value, first jet, and pullback Gram.
Their edge differences sum to zero only because they are a potential
coboundary.  Thus the associahedron distinguishes coherent composition from
mere telescoping.

Facet geometry has its own fold ladder:

\[
\boxed{
84\text{ combinatorial/canonical}
\supset
45\text{ affine}
\supset
15\text{ isometric products}.}
\tag{OFG.47.3}
\]

An associahedral facet always folds combinatorially to the product selected
by its diagonal in the tested panel, and its canonical coefficient residue
always factors.  A chosen Euclidean realization may fail the affine gate or
carry a nonzero metric distortion.  The fold object must therefore retain
which gate was crossed.

At the coefficient level, the two-generator Koszul fold has an oriented
adapter

\[
J=\begin{pmatrix}0&-1\\1&0\end{pmatrix},
\qquad d_2=Jg.
\]

Generator changes and their syzygies compose through

\[
JA=\operatorname{cof}(A)J,\qquad
\operatorname{cof}(BA)=\operatorname{cof}(B)\operatorname{cof}(A),
\tag{OFG.47.4}
\]

while their distortion forms are conjugate:

\[
\Delta_{\operatorname{cof}(A)}
=J\Delta_AJ^{-1}.
\tag{OFG.47.5}
\]

This makes Hodge duality an actual fold adapter between generator and
coefficient-syzygy fibres.  Orientation-preserving and reversing conformal
maps may share the same Gram defect while differing by the sign with which
they pass through \(J\); orientation is a residual invisible to metric
compression.

The operation-fold record is now relative:

\[
0:\text{state},\quad
1:\text{map and defect},\quad
2:\text{coherence or weighted boundary},\quad
3:\text{shell or obstruction}.
\tag{OFG.47.6}
\]

It is not tied to one operation per absolute dimension.  The same
associahedral geometry can compare fold coherence, EML nonassociativity,
canonical factorization, Euclidean distortion, Koszul exactness, and proof
filling without collapsing them into one equivalence.

The next fold frontier is to extend the coefficient Hodge square to longer
syzygy modules, test whether the rooted five-facet affine window has an
all-\(n\) explanation, and construct guarded analytic macro-folds whose EML
values, jets, branches, and occurrence roles genuinely admit associahedral
adapters.

## 48. Post–Work-720 amplituhedra as positive operation folds

Theory 49 supplies an actual positive map whose lost presentation data can
be followed through source, boundary, coefficient, and metric observers.
For a minimal cyclic \(k=1\) amplituhedron, the map fold has a circuit
interval as its residual fiber and an oriented source simplex as its proof
filler:

\[
\boxed{
\text{two positive triangulations}
\xrightarrow{\text{fold}}
\text{one canonical target},
\qquad
C(T_+)-C(T_-)=\partial\Delta^{m+1}.}
\tag{OFG.48.1}
\]

Every polygon flip is the boundary of its source tetrahedron.  Independent
flips cancel on an associahedral square, while an overlap pentagon retains
the oriented boundary of a source \(4\)-simplex.  The fold thus has nested
proof fibers: edges retain tetrahedra and two-dimensional overlap coherence
retains the next simplex.

The \(\mathcal A_{5,2,2}\) example separates two fold stages.  Its ambient
source circuit

\[
c_Z=(1,-4,6,-4,1)
\]

generates the two-dimensional lift chart

\[
C(a,b)=C+(a,b)^{\mathsf T}c_Z.
\tag{OFG.48.2}
\]

Positivity turns this chart into a quadrilateral.  The four active boundary
walls have their own relation

\[
c_W=(2,1,-1,-2),
\tag{OFG.48.3}
\]

which belongs to the residual boundary presentation, not the source-column
presentation.

The wall fold has two exact outputs.  First, the raw Hodge circuit gives the
canonical adjoint:

\[
300h_{01}+150h_{12}
=150h_{23}+300h_{34}
=450(1-4a).
\tag{OFG.48.4}
\]

Dividing the two halves by the wall product gives the two triangulation
forms.  Second, every positive representation of an inactive Plücker
function has the form

\[
\lambda_0+t c_W,
\qquad \lambda_0+t c_W\ge0.
\tag{OFG.48.5}
\]

Four such proof fibers are intervals and two are points.  Their endpoints
are alternative positive factorizations folded to one affine function.  The
same residual direction therefore organizes both canonical decomposition
and positive certificate decomposition.

For any positively oriented convex quadrilateral, this is a generic wall
theorem.  If \(c_i=(-1)^i\det W_{\widehat i}\), then

\[
\boxed{
N=\sum_{c_i>0}c_ih_i
=\sum_{c_i<0}(-c_i)h_i,}
\tag{OFG.48.6}
\]

with \(N\) the canonically normalized adjoint.  Positive wall rescaling and
coherent wall reordering preserve the theorem, but primitive normalization,
orientation, and positivity may not be discarded.

Metric realization is a separate fold.  For square \(J\),

\[
\det(J^{\mathsf T}GJ)=\det(G)(\det J)^2.
\tag{OFG.48.7}
\]

The metric fold maps the oriented canonical Jacobian to its absolute-value
volume shadow.  The lost sign must be carried as an orientation residual.
Nonaffine projective transformations can preserve the canonical form while
changing all local metric profiles, so projective and metric folds remain
separate arrows.

The first higher-corank obstruction is productive.  A pentagon has a
two-dimensional wall-relation space and a quadratic adjoint, so no single
linear circuit half can implement (OFG.48.6).  The next operation fold must
take a relation *space* or higher relation complex as input and output its
higher-degree adjoint.  Candidate constructions include exterior powers,
compound minors, and secondary positive fibers.

Reflection is useful here only as a search fold from a typed corpus to a
short candidate list.  Its output is not semantic equality.  In this
campaign an independent checker retained four of eight candidates, rejected
three, and deferred the untyped ETP route.  Raw EML reassociation remained
false despite sharing the associahedral carrier.  These controls ensure that
the positive fold enlarges the operation geometry without turning common
incidence into a universal equivalence.

## 49. Post–Theory-50 relation-space and Koszul operation folds

The higher-corank successor is no longer a guessed multivector analogue of
the quadrilateral circuit.  It is the exact relation-space fold

\[
\ker W^{\mathsf T}
\xrightarrow{\ \Lambda^r\ \text{and Gale complement}\ }
A_W,
\qquad r=\dim\ker W^{\mathsf T},
\tag{OFG.49.1}
\]

where

\[
\det W_I=\kappa\varepsilon(I,I^c)\det G_{I^c}.
\tag{OFG.49.2}
\]

It compresses a relation basis into the degree-\(r\) canonical numerator but
retains the determinant line \(L_W\).  Forgetting that line loses projective
scale and orientation; retaining its Gram norm gives

\[
\kappa^2\det(G^{\mathsf T}G)=\det(W^{\mathsf T}W).
\tag{OFG.49.3}
\]

This is an exact canonical/metric adapter with a visible orientation
residual, not a metric invariance claim.

The global adjoint and its local proof geometry occupy different grades.
For every polygon flip,

\[
A_{T'}-A_T
=\pm\Bigl(\prod_{s\in S}h_s\Bigr)z_{abcd},
\tag{OFG.49.4}
\]

where \(z_{abcd}\) is the rank-one four-wall cofactor cycle and the spectator
product has degree \(r-1\).  Squares and pentagons organize these contextual
cycles into proof shells.  Under a unit certificate \(d_Ka=1\), the Koszul
contraction

\[
z\longmapsto a\wedge z,
\qquad d_K(a\wedge z)=z,
\tag{OFG.49.5}
\]

turns every such equality cycle into a local filler.  This supplies an exact
ETP `constraint-syzygy:2` adapter and scoped coherence declarations without
identifying ETP globally with the Koszul complex.

Factorization and fold geometry now separate two positive objects:

\[
P_W=\{\alpha\ge0:B\alpha=\operatorname{coeff}(A_W)\}
\xrightarrow{\ \pi_{\rm sec}\ }S_W.
\tag{OFG.49.6}
\]

The tested presentation vertices map to triangulations and the secondary
associahedron, but \(P_W\) is usually much larger.  An exact pentagon pair in
one secondary fiber proves that this arrow is a genuine fold whose kernel
stores alternative positive proofs.

Deletion, canonical residue, source restriction, and physical-wall
selection compose only after their residuals are typed.  For linear rows,

\[
0\to\ker f\to\ker(gf)\xrightarrow f
\ker g\cap\operatorname{im}f\to0
\tag{OFG.49.7}
\]

is the universal residual-transfer law.  Positive inequalities, analytic
branches, and nonlinear Plücker divisors require different fibers.  In
particular, rank-\(q\) lift minors have degree at most \(q\), and the tested
\(q=2\) divisors are quadratic; no affine wall fold is silently extended to
that sector.

The EML arrow is therefore deliberately lazy and guarded: a proved
strong-real macro may be refined into uniform EML cells and transported to
finite jets, while its source proof and domain remain attached.  The fold
geometry now coordinates poly adjoints, ETP proof cells, EML macros,
factorization fibers, secondary topology, residues, and metrics without
forcing them into one carrier.

## Theory 51: folds as chart descent and retained fibers

The fold now has a universal Set-level criterion. An observer passes through a
quotient `q` iff it is constant on the kernel pair. Failure is not discarded:
the graph correspondence or another sufficient residual refines the quotient
until the requested observer descends. For chain observers an acyclic kernel
gives the familiar quasi-isomorphism case.

Metrics make the residual quantitative. For the orthogonal section of a
surjective linear fold,

\[
Q=(FG^{-1}F^{\mathsf T})^{-1};
\]

changing section by a kernel component adds exactly its positive residual
energy. Phantom-coupled Hodge data similarly survives collapse through a Schur
complement.

Nonfunctional folds now compose inside the same framework. A positive
presentation restriction is a total span whose two semantic folds commute;
branch continuation is a local-system relation; indefinite integration is an
affine fiber. Natural join and projection compose all three without choosing a
preferred lift. This strengthens fold geometry while preserving the distinct
algebraic, positive, analytic, and metric loss objects.

## Theory 52: smooth folds, rank ideals, and path residuals

The fold has acquired compatible infinitesimal observers without weakening
the kernel-pair criterion. If (F=g\circ q), then

\[
\ker J_q\subseteq\ker J_F,
\]

but the converse is only local and necessary. The control
(q(x,y)=x, F=x+y^2) passes it at the origin and still fails global descent.

For a surjective linear fold with metric (G),

\[
Q=(qG^{-1}q^{\mathsf T})^{-1},qquad
S=G^{-1}q^{\mathsf T}Q
\tag{OFG.52.1}
\]

give exact quotient-gradient transport. Arbitrary target metrics and sections
leave explicit horizontal and vertical residuals. For nonlinear folds, the
second-order loss is

\[
H_{g\circ q}-J_q^{\mathsf T}H_gJ_q=(dg)H_q;
\tag{OFG.52.2}
\]

it vanishes at the appropriate critical points but cannot otherwise be
deleted.

Rank loss is now intrinsic. Equal-dimensional Jacobians define a
determinant-line section; rectangular Jacobians define a maximal-minor ideal.
Only a regular codimension-one nonzero/nonunit case earns a ramification
divisor. The Morse ideal ((x,y)) is a frozen codimension-two near-miss.

A fold may also collapse a path or ambiguity cycle. Its sufficient residual
is then representation-dependent: a linear holonomy conjugacy class, a root
sheet permutation, or an additive branch/discriminant winding. For the pure
root cover, the last has value (d-1) while sheet monodromy has order (d).
A scalar fold cannot retain both. Theory 52 therefore upgrades “retain the
fiber” to “retain the typed path-groupoid representation needed by the
observer.”

## Theory 53: residual-complete iterative folds

A fold between operator systems is now governed by an exact local square.
For microscopic transfer `T`, quotient transfer `B`, and state-to-block map
`Q`, the gate is

\[
TQ=QB.
\tag{OFG.53.1}
\]

It preserves every iterate and, in the weighted model, the entire path
generating polynomial rather than only one evaluation. Consequently every
formal EML exponential-action jet also descends.

When the square fails, `R=TQ-QB` is a sufficient residual for every finite
iterate:

\[
T^nQ-QB^n
=\sum_{j=0}^{n-1}T^{n-1-j}RB^j.
\tag{OFG.53.2}
\]

This theorem holds in every unital associative ring. It turns “retain the
fiber” into a dynamical law: retain the local defect once, then transport it
through the outer context. The visible minimal residual may shrink after
postcomposition, so completion is context-relative.

The cellular calculus probe supplies a complementary fold. A cochain descends
to a potential precisely when its face curl and all surviving homology
periods vanish. If it does, the lift is an affine solution fiber over the
kernel. Thus functional quotients, relation spans, operator lumpings, and
integration fibers share descent syntax while retaining different witnesses.

## Theory 63: projector folds and collared operadic composition

The fold geometry now has a common positive-algebraic normal form. If `X`
denotes retained columns and `Z` denotes nuisance directions, then

\[
P_Z=Z(Z^{\mathsf T}Z)^{-1}Z^{\mathsf T},\qquad
\operatorname{Schur}_Z\operatorname{Gram}[X\ Z]
=\operatorname{Gram}((I-P_Z)X).
\tag{OFG.63.1}
\]

Three folds instantiate this one law. Observer-indicator columns remove group
means and leave within-fibre covariance. Interior incidence columns remove
graph vertices and leave the Dirichlet-to-Neumann form. The constant column in
the rational regular representation removes the non-invariant complement and
leaves the Reynolds fixed part. Their matrices coincide by substitution, but
their retained variables, minimization semantics, and invertibility guards do
not.

Nested folds become additive at the quadratic level. Conditional covariance
obeys the law of total covariance, while harmonic shell elimination obeys
completion of the square. In both cases the effective form plus a positive
vertical residual reconstructs the source, and staged elimination equals
direct elimination. The Green inverse additionally realizes harmonic folding
as a convergent killed-path sum.

Composition itself has acquired fold geometry. Fixing an operadic graft slot
embeds

\[
\operatorname{Rot}(T)\square\operatorname{Rot}(S)
\hookrightarrow\operatorname{Rot}(T\circ_i S).
\tag{OFG.63.2}
\]

Moves in the two factors commute. A rotation crossing the marked subtree seam
leaves the image, so the product chart has a transverse residual collar. The
collar is exactly what a global decomposition would lose by treating every
rewrite as factorwise. Independent local optimization may occur in the chart;
repartitioning transformations must be transported through overlaps or
retained as collar data.

The factor quotient supplies a complementary nonlinear fold. Ordered roots
descend to an orbit/action groupoid and then to symmetric coefficients. Its
intrinsic rank-loss ideal is generated by the Vandermonde; the symmetric
discriminant and metric determinant see the square. Thus the fold records
label loss, inertia, ramification multiplicity, and metric degeneration in
different observers over one locus.

These results strengthen the fold without making it universal by fiat.
Oscillatory path sums, singular projector presentations, wild ramification,
and source harmonic paths still require their own typed residuals and maps.

## Theory 97: target-relative folds and conservative completion

An operation fold must now name its observation target.  For a typed boundary
`H`, the ordered packet

\[
\mathcal R_T(H)=
(r_{\mathrm{inc}},r_{\mathrm{sem}},r_{\mathrm{desc}},r_{\mathrm{real}})
\tag{OFG.97.1}
\]

locates the first point at which the target ceases to reflect the source.
Zero incidence, semantic, and descent residuals make a horn admissible, but
do not supply a source-native realization.

Let `F` be the folded shadow and `R` retain its first separator.  A richer
target repairs reflection on a class only when

\[
(F,R)
\tag{OFG.97.2}
\]

is jointly conservative there.  This gives target change a precise fold law:
the old loss may be transported or re-expressed, but not discarded.  The law
explains why a nonlinear EML scalar germ can complete as a transition-jet
action groupoid and a rank-deficient BGP heart can complete in a derived
carrier, while an admissible Work2 boundary still lacks its native 3-cell.

The bounded multi-cluster comparison gives a stronger geometric example.
Rank-skipping changes the carrier while preserving and reflecting every pipe
flip and all 28 tested pair distances.  The fold therefore gains a metric
completion with zero distance residual on this packet.  Stable Stanley
factorization gives an algebraic example: the addressed shuffle fibre and
the external SR/ETP product preserve the proof information that ordinary
Schubert polynomials lose.

Relative dimension is consequently observer-dependent.  A Work2 seam, a
Koszul relation, an HDAG simplex-boundary class, a nonlinear transition jet,
and a derived BGP kernel occupy the rank at which their chosen shadow first
fails.  They share the conservative-completion law while retaining different
native attachment and composition rules.
