# Arithmetic Polyhedral Complexes — Faithful Interfaces and Typed Defects

## Post–Work-156 successor theory

## Abstract

This document is the versioned successor to `theory-6.md`.  It preserves the
typed-arrangement and comparison-defect theory through Work 146 and records the
Composable Adapter Atlas campaign of Works 147--156.

The campaign establishes two complementary regimes for comparing arranged
mathematical operations.

In the faithful regime, representations map bijectively to the same retained
interface.  The interface determines a unique adapter, canonical adapters
compose, and every interface-defined arrangement relation is preserved and
reflected.

In the lossy regime, a comparison map remains useful but is not injective.
Its kernel, cokernel, fiber, connecting obstruction, branch collision, or
terminal collision records the information discarded by the interface.

The main synthesis is

\[
\boxed{
\text{arranged representation}
\xrightarrow{\text{typed interface map}}
\begin{cases}
\text{canonical reconstruction},&\text{if faithful},\\
\text{typed comparison defect},&\text{if lossy}.
\end{cases}
}
\tag{7.1}
\]

This mechanism occurs literally in analytic root charts, factor graphs, tree
paths, colored integral chain complexes, and coefficient projections.  The
sectors are not identified.  The theorem is shared; the objects, domains,
branches, coefficients, arrangement relations, and defects remain typed.

The governing rule remains:

> **Freeze evidence, not ontology.**

---

## 1. Immutable predecessor boundary

The immediate predecessor surfaces are:

```text
theory-6.md
  sha256 4a3144c44dc65fadf40604a685dab062ca3c175de059b4244a6275efd3376535

theorem-ledger-6.json
  sha256 755df0228381f8afe6bc1ebc59fe89ca5e72133fa34e2ff7243355741db975e5
```

They remain immutable.  Theory 7 imports their exact claims and nonclaims.  In
particular, it does not rewrite:

- the choice-free relation-bearing localization through Work 123;
- the witnessed-operation-fold evidence through Work 145;
- the Work-146 colored-to-neutral short exact sequence;
- the primitive connecting obstruction \(\delta(1)=(1,-1,1)\); or
- the refusal to promote the Work-146 ten-panel screen to one rank or cocycle.

The new evidence begins with the executable charter in Work 147 and the first
independent second bridge in Work 148.

---

## 2. What the second-bridge campaign answered

After Work 146, the central uncertainty was whether the kernel/connecting-map
mechanism was isolated or whether independently built representations could
also admit literal adapters and compositions.

Works 148--155 answer in four stages.

1. Two nonisomorphic colored \(P_4\) refinements both produce a nonzero
   order-two connecting obstruction.
2. Fine, coarse, and neutral \(P_4\) form a composable tower whose connecting
   representatives are natural.
3. Root/EML, factorization, coefficients, and branching each acquire an honest
   map, span, cospan, conditional reconstruction theorem, or scoped
   obstruction.
4. The surviving maps form a finite atlas, and a common faithful-interface
   theorem applies with identical hypotheses in three different sectors.

The result is not one universal carrier.  It is a tested calculus of typed
interfaces.

---

## 3. The post-campaign typed arrangement record

Theory 6 used

\[
\mathsf{Arrangement}_\Gamma=(U,H,J,A,C,Z,\mathcal M).
\]

Theory 7 refines the map registry \(\mathcal M\).  A comparison entry now has
the form

\[
\mathsf{AdapterEntry}=
(R,S,q,\Gamma,\mathsf{mode},D,\mathcal E),
\tag{7.2}
\]

where:

- \(R\) is a typed representation or realization carrier;
- \(S\) is its explicitly released interface;
- \(q:R\to S\) is a literal map, or one leg of a span/cospan;
- \(\Gamma\) stores coefficient, domain, branch, orientation, and label data;
- `mode` records whether the map is faithful, lossy, relational, local, or
  only partially constructed;
- \(D\) stores a kernel, fiber, cokernel, connecting class, collision, or
  other measured defect when one has been built; and
- \(\mathcal E\) records equation evidence and separately supplied comparison
  cells.

No field is synthesized from a suggestive diagram.  In particular:

```text
same value             != carrier map
surjective map          != reconstruction
commuting equation      != supplied higher cell
common target           != source identification
local branch charts     != global section
terminal summary        != full witnessed history.
```

---

## 4. Faithful common-interface reconstruction

Let

\[
q_A:A\to S,
\qquad
q_B:B\to S
\]

be bijections on a declared released fiber.  Define

\[
F_{AB}=q_B^{-1}q_A.
\tag{7.3}
\]

Then:

1. \(q_BF_{AB}=q_A\);
2. any map satisfying that equation equals \(F_{AB}\);
3. \(F_{AB}\) is bijective;
4. \(F_{BA}=F_{AB}^{-1}\);
5. for a third faithful representation \(C\),

   \[
   F_{BC}F_{AB}=F_{AC};
   \tag{7.4}
   \]

6. for every relation \(R\) on \(S\),

   \[
   R(q_Aa,q_Aa')
   \iff
   R(q_BF_{AB}a,q_BF_{AB}a').
   \tag{7.5}
   \]

The Lean theorem proves these statements for arbitrary types, including
arbitrary-arity predicates on interface-indexed families.  Finiteness belongs
to the executable instances, not to the theorem.

The exact hypotheses recur in three sectors:

| sector | three representations | retained interface | size |
|---|---|---|---:|
| root/EML | algebraic roots, cover sheets, local EML macro records | patch, sample, amplitude, phase | 18 |
| factor graph | factored, shared, explicit COPY | \((x,y,z,o)\) boundary support | 27 |
| tree path | path word, complete terminals, unique-path hull | reconstructed labelled path | 8 |

Together they give 27 canonical adapters, 81 exact composition triples, 1,431
composition-point checks, and 46,773 arrangement checks with no failures.

This repeated literal instantiation—not vocabulary similarity—is why the
theorem is promoted.

---

## 5. Arrangement is transported, not merely value

An interface may expose far more than a scalar output.  In the three positive
instances it supports relations such as:

- named-chart membership and deck partnership;
- shared input and output coordinates or Hamming adjacency; and
- common path endpoints, vertex overlap, or support containment.

If such a relation lives on \(S\), equation (7.5) transports it automatically.
Thus a faithful adapter preserves the part of arrangement that has been
released to the common interface.

This gives a precise answer to one motivating question:

\[
\boxed{
\text{what arrangement carries depends on the interface it exposes.}
}
\tag{7.6}
\]

Occurrence identity, joint display, branch labels, higher attachments,
integral lattices, metrics, or histories that are not functions of \(S\) are
not reconstructed by the theorem.  They must be retained in \(R\), added to
the interface, or measured as defect.

---

## 6. Lossy comparison and typed defect

The faithful theorem has a sharp complement.  For a useful map

\[
q:R\twoheadrightarrow S
\]

that is not injective, \(S\) does not reconstruct \(R\).  The information in a
fiber of \(q\) is not noise; it is the comparison defect.

The campaign supplies six controls:

| map | source | target/image | measured loss |
|---|---:|---:|---:|
| P4 degree-one fine \(\to\) coarse | rank 70 | rank 60 | kernel rank 10 |
| erase root chart label | 18 | 14 | four collisions |
| raw fresh \(\to\) named factor boundary | 81 | 27 | 54 excess directions |
| Work2 \(\mathbb F_2^4\to\mathbb F_2\) | 16 | 2 | kernel size 8 |
| current \(\mathbb F_2^3\to\mathbb F_2\) residue map | 8 | 2 | kernel size 4 |
| path word \(\to\) final vertex | 8 | 4 | four collisions |

Every map is useful in its own lane.  None satisfies faithful reconstruction.

The appropriate defect depends on type:

```text
integral chain map       -> kernel complex, cokernel, connecting class
finite representation   -> fiber census and collision relation
analytic branch chart   -> overlap cocycle, deck transport, discriminant
coefficient projection  -> additive kernel and distinguished images
path summary             -> terminal collision and missing witness data
factor graph             -> diagonal/COPY defect and interface mismatch.
```

Theory 7 therefore does not define one universal defect group.  It predicts a
typed family of defect constructions governed by the map.

---

## 7. Colored \(P_4\): torsion as failure to lift

Work 148 constructs coarse and fine colored refinements of neutral \(P_4\).
Both colored complexes are torsion-free, while neutral \(P_4\) has

\[
H_2(P_4;\mathbb Z)=\mathbb Z/2.
\]

For each degreewise-surjective forgetting map, the connecting homomorphism
sends the displayed neutral generator isomorphically to an order-two class in
the kernel complex:

\[
\mathbb Z/2\xrightarrow{\sim}\operatorname{Tor}H_1(K).
\tag{7.7}
\]

No colored two-cycle maps to the neutral torsion generator.  The torsion is a
comparison phenomenon: it is detected by failure of a neutral cycle to lift
through the occurrence/color refinement.

Work 149 adds the tower

\[
C^{\rm fine}\to C^{\rm coarse}\to P_4
\]

and proves that the direct and composite maps agree in every degree.  The
kernel tower is short exact, and the fine order-two connecting representative
maps nontrivially to the coarse one.  This is the first nontrivial naturality
square in the atlas.

The result strengthens the Work-146 mechanism without making every defect a
connecting homomorphism.

---

## 8. Roots, EML, and local descent

Work 150 compares

\[
y^2=x
\]

with a derived EML square-root macro through the nonzero squaring cover.  Two
named slit-plane patches have local two-sheet trivializations.  On the upper
overlap the sheet transition is zero; on the lower overlap it is the deck
swap.

Relation values, cover records, and local EML values agree on all 18 released
branch points, and their first jets agree away from the discriminant:

\[
\frac{dy}{dx}=\frac{1}{2y}.
\]

At \((0,0)\), the relation persists while the étale cover, logarithm macro,
and jet fail together.  Domain and discriminant are therefore part of the
adapter, not exception handling outside the mathematics.

Work 155 shows that retaining chart labels makes the local released maps
faithful.  Erasing them collapses 18 records to 14.  This is a finite descent
lesson:

\[
\boxed{
\text{local faithful charts}
+
\text{overlap transition data}
\ne
\text{unlabelled global function}.
}
\tag{7.8}

EML remains a distinguished microscopic syntax for elementary functions.  It
does not replace relational algebraic covers, branches, jets, or calculus.

---

## 9. Factorization, COPY, and occurrence geometry

Work 151 gives the Work-144 distributivity fixture a common factor-graph
semantics over \(\mathbb F_3\).  Factored, shared, and explicit-COPY
representations have the same four-port boundary tensor and 27-element
solution carrier.  Their integral basis maps are bijective.

The raw fresh-occurrence representation has 81 solutions and a five-port
boundary.  Named-variable semantics is recovered only on the diagonal

\[
x_L=x_R.
\]

The diagonal inclusion

\[
\mathbb Z^{27}\hookrightarrow\mathbb Z^{81}
\]

has zero kernel and free cokernel of rank 54.  COPY is therefore not redundant
syntax: it is the relation that converts occurrence independence into shared
variable identity.

This binds the polynomial line, the object/occurrence-per-dimension question,
and tensor/factor-graph semantics.  Polynomial equality is the decategorified
value; the interface and diagonal record how occurrences are arranged to
realize it.

The factor lane also supplies the first associative three-arrow atlas path:

```text
factored -> shared -> explicit COPY -> boundary,
```

equal to the direct projection on all 27 basis elements under either
parenthesization.

---

## 10. Work2/current coefficients: bridge by cospan

The direct nonzero additive arrow

\[
\mathbb F_2^4\to\mathbb Z^3
\]

is impossible: the source has exponent two and the target is torsion-free.

Both sides nevertheless admit nonzero maps to \(\mathbb F_2\):

\[
\mathbb F_2^4\xrightarrow{\alpha}\mathbb F_2
\xleftarrow{\beta}\mathbb Z^3.
\tag{7.9}
\]

Exactly 32 pairs of linear/parity functionals send the selected Work2 defect
and both current operation columns to one.  The selected first-coordinate
pair preserves addition, reversal, and zero totals.

This is a genuine bridge between the strong Work2 topological reading and the
current polynomial line, but only at the coefficient interface.  It does not
identify operations, histories, carriers, Git branches, or higher cells.

The maps are deliberately nonfaithful.  Their kernels are what make the
common coefficient object small enough to exist.  Thus the Work2/current lane
belongs to the lossy-defect side of (7.1), not the faithful reconstruction
side.

---

## 11. Branching reconstruction and the role of geometry

Work 153 proves a sharp restricted converse.  If the ambient carrier is a
finite tree and a displayed patch is a nonempty connected induced subtree,
then its complete intrinsic leaves reconstruct it:

\[
P=\bigcup_{a,b\in\operatorname{Term}(P)}[a,b]_T.
\tag{7.10}
\]

Therefore labelled terminal signatures reconstruct the entire declared patch
arrangement and every joint-display relation.

The exhaustive screen covers 1,442 labelled trees through six vertices,
33,748 connected patches, and 389,394 signature pairs with no exception.
Sharp controls appear at the smallest possible orders in the declared
searches:

- a four-vertex diamond removes unique paths;
- a three-vertex path separates connectedness from endpoint hull;
- a two-vertex edge separates global sink from intrinsic terminals;
- a two-vertex edge separates complete from incomplete signatures; and
- a four-vertex star has a leaf co-display clique, a Helly intersection, and a
  common sink but no joint three-leaf patch or filler.

This directly confirms that carrier geometry can make terminal data complete.
It also confirms that sinks, pair shadows, and formal horn boundaries do not
manufacture higher cells.

---

## 12. The finite composed atlas

Work 154 assembles five sectors with 19 objects and 20 arrows.  Among 13
primitive arrows, all 169 ordered pairs are classified:

```text
composable pairs                 6
ill-typed pairs                163
cross-sector pairs             132
cross-sector composites          0.
```

Every composable pair has an exact direct witness.  Seven structural squares
commute:

- P4 connecting-class naturality;
- two root overlap transitions;
- factor projection;
- Work2 and current coefficient structurality; and
- terminal-hull reconstruction.

No equality is promoted to a semantic comparison cell.  No cross-sector pair
is made composable by renaming its middle object.

The atlas is enough to establish a local compositional calculus.  It is not
yet a category of all typed complexes, because its objects and arrow classes
are selected, restriction/gluing is incomplete, and higher coherence cells
have not been supplied.

---

## 13. Relation to ETP and object-per-dimension

The campaign does not freeze ETP, EML, or object-per-dimension as the global
ontology.  It clarifies their possible roles.

### ETP

ETP can supply a typed syntax or history representation when an interpretation
map to a released semantic interface has been built.  Work 151 retains the
ETP factorization role as interpretation-dependent; typed vocabulary alone
does not give the map.

### EML

EML supplies an exceptionally uniform microscopic generator for elementary
function syntax.  Work 150 demonstrates how an EML macro participates in a
branch-aware local adapter.  EML does not encode global branch topology,
differential operators, integration, or higher attachments without extra
structure.

### Object-per-dimension

Dimension remains capable of organizing occurrence, operation, relation,
comparison, and coherence cells.  The campaign shows why no fixed assignment
should be frozen yet: a chain degree, analytic branch sheet, tensor port,
path terminal, and rewrite-comparison cell have different types.  What is
common is the interface/adaptation law, not a universal dimension label.

Rank-skips and group-per-dimension models remain promising when they produce
literal boundary maps or comparison functors.  They are not required by the
faithful-interface theorem.

---

## 14. Relation to the main polynomial and Work2 lineages

The main polynomial lineage contributes exact value semantics, occurrence
folds, distributivity/factorization fixtures, integral occurrence topology,
and typed comparison maps.

The Work2 lineage contributes a much richer topological reading of histories,
reverses, and higher structure over \(\mathbb F_2^4\).  Work 152 supplies a
first nonzero coefficient cospan to the current line without replaying or
merging the Work2 corpus.

Theory 7 places both lineages in the same research substrate:

```text
typed representation
  -> retained semantic/arrangement interface
  -> faithful reconstruction OR measured comparison defect
  -> composition/naturality when literal interfaces match
  -> supplied higher cells when actually constructed.
```

The lineages need not have the same cells to instantiate the same theorem.
Conversely, sharing a theorem does not identify their cells.

---

## 15. Higher cells and topology of transformation space

Works 149, 154, and 155 produce many commuting equations but no new semantic
higher comparison cell.  That restraint is substantive.

A future higher theory should distinguish:

1. equality of composites;
2. a certificate or proof of equality;
3. a supplied comparison 2-cell in the represented complex;
4. relations between comparison cells; and
5. the topology of the space of alternative transformations.

Only the first two are present here.  The existing native/filler theory from
Works 139--141 remains in force: a closed boundary, clique, horn, or
commuting square does not supply its filler.

The finite atlas is therefore a 1-skeletal compositional substrate with
equation evidence.  Adding actual higher comparison cells is a next research
step, not a documentation exercise.

---

## 16. Metrics, curvature, and distortion

Theory 6 retained carrier, operation, intrinsic, dual, Hodge, and curvature
measurements as typed side branches.  Theory 7 now gives them a possible
transport question.

For a faithful adapter \(F_{AB}\), ask whether a metric or geometric observable
factors through the common interface.  If it does, it is transported exactly.
If it does not, compare its variation inside fibers or along the defect
object.

This suggests two testable regimes:

\[
\begin{aligned}
d_A(a,a')&=d_S(q_Aa,q_Aa')
&&\Rightarrow&& F_{AB}\text{ is an isometry},\\
d_A-d_S\circ(q_A\times q_A)&\ne0
&&\Rightarrow&& \text{fiber distortion is extra representation data}.
\end{aligned}
\tag{7.11}

Analogous questions apply to angles, curvature, Hodge energy, tensor width,
compiler cost, and numerical conditioning.  No invariance theorem is claimed
until a literal observable factors through the interface or a distortion
bound is proved.

---

## 17. Toward virtual indexed computational complexes

The long-term compiler and large-complex direction remains a symbolic family

\[
\pi:\mathcal K\to D
\]

over an index domain \(D\), not a materialized graph.  Theory 7 suggests that
each symbolic representation should expose typed interfaces over regions of
\(D\):

\[
q_i:\mathcal R_i|_U\to\mathcal S|_U.
\]

Where \(q_i\) is faithful, canonical adapters permit safe refinement and
coarsening while transporting interface-defined dependencies and arrangement.
Where it is lossy, a symbolic kernel/fiber record must survive extraction.

This connects the mathematical and compiler readings:

```text
faithful interface       -> reversible IR view change
lossy interface          -> lowering with retained defect/provenance
local branch interface   -> guarded regional implementation
indexed interface        -> virtual family, no scalar materialization
cost on interface        -> target-aware extraction
cost in fiber            -> representation-specific optimization.
```

No claim is made that EML expansion, e-graphs, affine scheduling, tensor
decomposition, and higher cells already share one implemented IR.

---

## 18. The post–Work-156 candidate global object

The mature object is still prospective.  The evidence now points to a typed
atlas of representations over semantic-arrangement interfaces:

\[
\left\{
q_i:\mathcal R_i\longrightarrow\mathcal S_i
\right\}_{i\in I},
\tag{7.12}
\]

with:

- occurrence-rich and optionally indexed representation carriers
  \(\mathcal R_i\);
- released interfaces \(\mathcal S_i\) carrying typed arrangement relations;
- literal maps, spans, cospans, and local charts;
- faithful regions with canonical reconstruction;
- lossy regions with typed defect objects;
- transition and restriction maps on overlaps;
- integral chain or tensor realizations when supplied;
- semantic values, branches, jets, metrics, and costs as typed decorations;
- equation evidence for compositions; and
- independently supplied higher comparison cells.

This could eventually become a fibration, stack, double category, equipment,
or higher category.  Theory 7 uses none of those names as a theorem because
global composition, descent, companions/conjoints, and coherence laws have not
been established.

The current earned phrase is:

\[
\boxed{
\text{typed representation atlas with faithful interfaces and measured defects}.
}
\tag{7.13}

---

## 19. What is proved, computed, and still open

### Proved or formally reduced

- signed colored \(P_4\) tower composition and representative connecting
  naturality;
- local relation/cover/EML compatibility and jet equality on named samples;
- exact factor-graph/COPY identities and diagonal necessity;
- global coefficient homomorphism laws and the direct torsion obstruction;
- finite-tree terminal-hull reconstruction under the declared hypotheses;
- typed composition and associativity laws for the finite atlas; and
- generic faithful common-interface reconstruction, uniqueness, composition,
  inverse, and relation transport.

### Computed exactly on frozen finite scopes

- colored \(P_4\) homology, Smith data, kernel complexes, and order-two
  connecting classes;
- root branch samples, transitions, jets, discriminant, and loop pilot;
- factor tensors, 27/81 solution carriers, and rank-54 diagonal defect;
- 32 admissible coefficient cospans;
- 1,442-tree and 33,748-patch reconstruction screen;
- complete 169-pair atlas composition census; and
- three faithful finite adapter families and 46,773 arrangement checks.

### Open

- a common theorem combining faithful reconstruction with lossy defect
  factorization;
- descent/gluing of local faithful adapters with monodromy;
- transport of defect objects through general atlas squares;
- virtual indexed versions of the interface theorem;
- actual semantic higher comparison cells and their coherence;
- metric, curvature, Hodge, and cost transport theorems;
- a richer Work2/current carrier or history bridge; and
- a global theory strong enough to deserve a categorical or sheaf-theoretic
  ontology.

---

## 20. Retained nonclaims

Theory 7 does not assert:

- that every representation has a faithful interface;
- that every useful lossy map has the same kind of kernel or defect;
- a global adapter category or groupoid;
- equality of the root, factor, branching, P4, coefficient, polynomial, ETP,
  EML, or Work2 sectors;
- a global EML square root, logarithm, sheaf, or analytic continuation theorem;
- a direct Work2/current carrier or history map;
- a terminal converse for arbitrary DAGs;
- that pairwise co-display, Helly intersection, a sink, or a horn supplies a
  higher cell;
- that a commuting equation supplies a semantic comparison cell;
- that dimension has one fixed universal operational meaning;
- a universal defect group, cocycle, rank, or scalar complexity measure; or
- that any presently absent arrow should remain absent forever.

---

## 21. High-value successor campaign

The next campaign should probe a **faithful-core / defect-fiber decomposition**.
For a typed interface map \(q:R\to S\), seek a literal diagram

\[
R_{\mathrm{faithful}}\hookrightarrow R\xrightarrow{q}S
\]

or a span/cospan analogue such that:

1. the restricted map is faithful on a declared region;
2. a typed defect object measures the remaining fibers;
3. the construction is natural under at least one nontrivial atlas square;
4. local branch transitions or coefficient changes remain explicit;
5. an actual higher comparison cell is supplied in at least one fixture; and
6. the same literal theorem is tested in at least two distinct sectors before
   promotion.

Cheap candidate fixtures are:

- the P4 fine-to-coarse kernel tower;
- raw fresh factorization and its diagonal fiber;
- root chart-label erasure and deck transition;
- coefficient projections and their additive kernels; and
- tree path summaries weakened from complete endpoints to sinks.

Negative results remain valuable.  A failed naturality square, noncanonical
faithful core, incompatible coefficient change, or non-gluable branch chart
would locate the next exact boundary.

---

## 22. Final governing statement

A complex of mathematical operations carries multiple kinds of meaning:

```text
local denotation
occurrence and wiring
released arrangement interface
history and joint display
supplied higher attachment
integral/tensor realization
domain, branch, jet, metric, and cost data
comparison fibers and obstructions.
```

Theory 7 adds one exact organizing law:

> What factors faithfully through a retained interface transports canonically;
> what does not factor through it survives as typed representation or defect
> data.

That law is broad enough to bind three lineages and sharp enough to reject six
tempting overextensions.  It is a significant step toward a global theory,
but it earns a substrate and a theorem schema—not a frozen final ontology.
