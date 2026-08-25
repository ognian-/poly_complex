# Arithmetic Polyhedral Complexes — Collared Global Extension

## Post–Work-108 contextual completion program

## Abstract

This document is a successor to `theory-2.md`.  It does not mutate the frozen
Audit-4 or Audit-5 surfaces.  The selected `v2` presentation repaired the
all-zero tetrahedron but could not act on larger all-zero semantic spheres,
because its horizontal cells matched complete closed tetrahedra and had no
context or whiskering.

Work 109 restores the richer locality interface already admitted by Work 79.
The new version

```text
M_total/post-audit5/collared-zero-pachner/v3
```

contains finite, inverse-closed, all-zero relative disk moves `Z22` and
`Z13/Z31`.  Their interfaces retain the complete oriented outer edge cycle.
Every admitted occurrence has a literal relative lift inside the Work-80
canonical cone: the changed cone sector and fixed complement meet in exactly
the cone on that outer cycle, and replacing the sector reconstructs the exact
target carrier.

The version also registers one bounded structural equation family for
orientation-preserving reindexing of all-zero tetrahedral spheres.  This is a
genuine v3 extension: the frozen v2 structural registry had only two ground
equations.  It prevents the terminal identification with `K0` from being an
undeclared "up to isomorphism" step.

Consequently every all-zero `n`-gonal bipyramid, `n>=3`, reaches `G(empty)`.
The exact shortest length is `3` at `n=3` and `n+1` for `n>=4`; the maximum
canonical-carrier tetrahedron count is `6n`.  This removes the complete
Work-104 obstruction family for `v3`.  It is not yet arbitrary-sphere
normalization or geometric-kernel completeness.

Work 110 adds the canonical defect coboundary on every category equipped with
an additive object potential, together with three inverse-closed, bounded
compound wallet families for the exact Work-54 hexagon pilot.  The raw
nonzero flips remain typed `M_debt`; only a whole flip-plus-wallet cell is
typed `M_exact`.  The path realizes the wallet profile
`0,1-b,1-a,0` in literal collared geometry and ends at the unsubdivided empty
cap.  This is a decisive strictification pilot, not a uniform wallet compiler.

Work 111 then isolates the faithful occurrence-lift boundary, and Work 112
settles the original literal category negatively.  Exhausting the selected
`v3.1` registry proves, after spectrum-blind admission and six-family
dispatch, that every path preserves the active and activity-free polygonal
semantic-face spectra.  The zero-`Phi` fibre contains a countable family
`G([+x_1^n,-x_1^n])` injected into the actual zigzag component quotient;
hence `Phi` is sound on literal components but is not injective.  The
remaining global positive route
is explicitly Morse-localized and cannot be reflected back to literal
geometry without collapsing these proved moduli.  Work 113 completes that
route: every Work-80 semantic sphere has a choice-carrying integral
tree--cotree deformation retract to the algebraic critical normal weighted by
`Phi`, and the genuine generated component quotient is equivalent to
`im(Phi)`.  Work 114 constructs the exact surjective comparison from literal
components to this quotient, identifies its kernel with equal `Phi`, and
proves that every realized target fibre contains an injected copy of `Nat`.
This is a global theorem in the new algebraic localization together with a
global residual-moduli theorem for the original category, not a repair of the
refuted literal classification.  Work 115 then returns to proof-relevant
paths at one exact scale: the fourteen all-zero hexagon triangulations in a
fixed reverse collar.  Their literal Work-109 flips admit three square and six
pentagon fillers, and a nonabelian Tietze elimination makes the bounded
path-class quotient thin.  The same two-complex has a primitive unfilled
`H2 ~= Z` shell, so this local success diagnoses rather than erases the
remaining three-dimensional and global coherence debt.

Work 116 packages these results into the exact Audit-6 completion
alternative.  The preferred literal classification is false, but the second
branch is global: the generated certified-SDR object-component quotient is
equivalent to `im(Phi)`, while the original literal quotient maps onto it
with exact equal-`Phi` kernel and decomposes into residual fibres, each of
which contains an injected copy of `Nat`.  This is the first theorem in the
lineage that simultaneously classifies the enriched global component set and
measures, in every realized fibre, the information necessarily forgotten by
the comparison.

---

## 1. Immutable version boundary

The predecessor is Work 108 at commit `ec17ef5`, with presentation

```text
M_total/post-audit4/tetra-zero/v2/candidate-0011
08c5ea34197f7db0c62c3142b412ed636c46dd532e120aed8be9ea8844b6eca1.
```

Its no-path statements remain true for that exact generator set.  Work 109
adds contextual cells under a new identifier; a new path does not
retroactively contradict the old theorem.

Audit 6 freezes the Work-108 theory, ledger, review, coverage, capstone, and
gate artifacts byte-for-byte.  All subsequent results are recorded in this
file and `theorem-ledger-3.json`.

---

## 2. The interface regression and its repair

Work 79's `FinitePatchPattern` permits semantic vertices, edges, faces, and
tetrahedra in one finite interface.  The later `SemanticPatch` adapter kept
only interface vertices.  Work 85 then correctly proved that its selected
patches could not meet an unchanged closed-surface complement: every patch
exposed an edge that was absent from the declared interface.

Work 109 does not weaken finite locality.  It restores the missing edge data.
For a frontier cycle

```text
a -> b -> c -> d -> a
```

the `Z22` interface alternates the four semantic vertices with the four
actual frontier edge nodes.  `Z13/Z31` analogously retains three vertices and
three actual edges.  Source and target interface nodes, labels, incidences,
and order agree literally.

The only effective guards are source-structural:

- `Z22`: the selected diagonal has exactly two incident triangles and the
  opposite diagonal is absent;
- `Z13`: the source is one triangle and the new zero vertex and two new face
  identifiers are fresh;
- `Z31`: the deleted zero vertex has complete link equal to the outer
  triangle, which is absent from the fixed complement.

No target request, `Phi` equality test, global search, or unbounded star
metavariable participates in matching.  All vertices in the changed disk are
literally labelled zero, so semantic soundness follows facewise rather than
from an evaluator oracle.

### Definition 2.1 — collared v3 presentation

The presentation has two reversible relative-disk families and four directed
schema cells.  It retains the four selected-v2 directed tetrahedral
relabellings, the Work-82 vertical family, and the structural oriented
reindexing theory as versioned predecessor inputs.  In addition it has the
single bounded structural family
`E_geom/v3/all-zero-oriented-tetrahedron-reindex`, whose ground data are an
explicit orientation-preserving vertex and face bijection.  Its bound is the
entire tetrahedral sphere `(V,E,F)=(4,6,4)` and its structural cost is zero.

---

## 3. Relative canonical-cone lift

Let `D` be an admitted selected disk in a Work-80 semantic sphere `S`.  The
record `CollaredSemanticDisk` derives:

- the selected triangular faces and their incidence;
- one oriented outer boundary cycle;
- semantic and tagged-refinement Euler-disk equations;
- the exact oriented boundary of `tau(D)`; and
- literal all-zero decoration of every changed semantic vertex.

The canonical carrier is the cone from the one inert apex to `tau(S)`.  Split
its tetrahedra by semantic face-centre owner.  The selected sector is exactly

```text
apex * tau(D),
```

and the remaining tetrahedra are the fixed complement.  Closure calculation
in every simplex dimension proves

```text
selected sector intersect fixed complement
  = apex * tau(boundary D)
```

for both endpoints.  Each sector is the literal simplicial cone on a
certified disk, has Euler value one, connected tetrahedron dual graph, and
spherical boundary.  Replacing the source-sector tetrahedra by the target
sector gives exactly—not merely up to homology or isomorphism—the Work-80
canonical target carrier.

### Theorem 3.1 — arbitrary-context zero-Pachner lift

Every ground occurrence computed by the declared `Z22`, `Z13`, or `Z31`
source guard has an inverse occurrence and a certified relative
canonical-cone lift, identity on an arbitrary literal unchanged semantic
complement.  Semantic `Phi` is preserved exactly.

The Lean theorem `relativeDiskConeReplacement` retains the common-boundary,
collar, and two exact sector/complement intersection hypotheses explicitly.
The executable certificate discharges those hypotheses for the declared
finite schemas; Lean does not manufacture a universal PL adapter.
In particular, the Lean statement is conditional packaging, not the proof
that the executable sectors are balls.  For these one-, two-, and three-face
schemas the executable layer identifies each sector literally with the cone
on its checked tagged disk and compares its complete simplicial closure.

---

## 4. Bipyramid normalization and exact distance

Let `B_n` be the all-zero `n`-gonal bipyramid.  Its exact shape is

```text
(V,E,F,tau triangles,carrier tetrahedra)
  = (n+2,3n,2n,6n,6n).
```

For `n=3`, either pole has complete triangular link.  One `Z31` deletion
produces an oriented all-zero tetrahedral sphere.

For `n>=4`, no vertex initially has degree three.  Flip one equator edge by
`Z22`; its opposite diagonal is the pole edge.  One adjacent equator vertex
now has complete triangular link and can be removed by `Z31`.  The preceding
equator vertex acquires the same link.  Repeating this recurrence performs
`n-2` deletions and leaves an all-zero tetrahedral sphere after exactly
`n-1` zero-Pachner steps.

A ground instance of the registered bounded tetrahedral reindex family
identifies the terminal tetrahedron with exact `K0` at structural cost zero.
The inherited shortest Work-105 suffix then changes two zero labels to the
two one labels of `G(empty)` in exactly two steps.  Therefore, with distance
measured modulo the declared structural equations,

```text
distance_v3(B_3,G(empty)) = 3,
distance_v3(B_n,G(empty)) = n+1  for n>=4.
```

The lower bound is exact.  Net vertex count forces at least `n-2` more
`Z31` deletions than `Z13` births.  For `n>=4`, absence of a degree-three
initial vertex forces at least one prior nondeleting topology step.  Zero
Pachner and structural steps preserve zero labels, while the Work-105
one-count argument forces two inherited relabellings.  The constructed path
attains all three bounds.  `Z22` preserves size and each `Z31` drops
`(V,E,F,tau,tetrahedra)` by `(1,3,2,6,6)`, so the maximum carrier size is the
input value `6n`.

### Theorem 4.1 — all-zero bipyramid family

For every integer `n>=3`, the Work-104 all-zero bipyramid has a certified
shortest v3 path to `G(empty)` with the formulas above.  Thus the v2 shape
detector is not invariant under v3 and the entire previous scalable
counterexample family is repaired.

This theorem quantifies over the bipyramid family, not all all-zero spheres
and not all equal-`Phi` objects.

---

## 5. Defect grading and strict Work-54 wallet pilot

Let `C` be any category and let `Phi : Ob(C) -> A`, where `A` is an additive
commutative group.  Work 110 defines the canonical defect coboundary

```text
D(f) = Phi(source(f)) - Phi(target(f)).
```

The Lean layer proves

```text
D(id)=0,
D(f;g)=D(f)+D(g),
D(f^-1)=-D(f) for an isomorphism,
transport_g(transport_f(w))=transport_(f;g)(w),
Phi(target(f))+transport_f(w)=Phi(source(f))+w.
```

Thus this is a genuine category-level additive grading and wallet transport
law whenever an underlying category and object potential are supplied.  It
does not independently construct a Lean instance of the geometric Pachner
category; the executable layer below registers the admitted geometric cells.

### Definition 5.1 — bounded compound wallet cells

The geometric presentation

```text
M_total/post-audit5/defect-wallet-pilot/v3.1
```

has three reversible families, for the Work-54 edges `e01`, `e13`, and
`e39`, hence six directed cells.  Every endpoint is a closed Work-79
`FinitePatchPattern`: at most thirteen selected faces and a six-node
interface alternating the vertices and actual edges of the oriented collar

```text
0 -> 10 -> 5 -> 0.
```

The source matcher replays this bounded incidence AST with semantic `Phi`
disabled.  It accepts no requested target and no unbounded star variable.
The unchanged side is an explicit certified disk with the reverse collar;
certification reserves all selected identifiers and verifies that gluing the
disk to the fixed selected endpoint satisfies the complete Work-80 semantic
sphere axioms.  The construction is therefore parametric in every such
disjoint literal context rather than in a finite sample table.

Each Work-54 hexagon is capped by the zero-labelled vertex `10`.  A stellar
subdivision of cap face `i` by a vertex labelled `s in {-1,1}` changes `Phi`
by the signed product of the two non-apex edge labels.  The fixed atoms are

```text
cap edge 3--4, vertex 20, label +1:  +1,
cap edge 2--3, vertex 21, label -1:  -b,
cap edge 0--1, vertex 22, label -1:  -a.
```

Consequently the four augmented states have wallet profile

```text
0, 1-b, 1-a, 0
```

and common augmented value in every certified context.  Empty selected disks
have semantic counts `(7,15,9)` and tagged-cone sector size `27`; nonempty
wallet disks have counts `(9,21,13)` and sector size `39`.

The raw two-to-two hexagon flips have defects `1-b`, `b-a`, and `a-1` and
remain typed `M_debt`.  A registered compound cell simultaneously performs
the raw flip and changes the two bounded wallet sectors; only this complete
cell is typed `M_exact`.  These compound cells are primitives of `v3.1`, not
claims that their individual stellar descriptions form paths of exact
elementary moves.

### Theorem 5.2 — exact empty-wallet pilot

The exact path

```text
T0 -> T1 -> T3 -> T9
```

and all three reverse cells have literal Work-109 cone-sector lifts.  The
source and target sector meet the unchanged carrier in exactly the cone on
the common collar; replacing only that sector reconstructs the literal target
carrier.  The final `e39` cell deletes wallet vertices `22` and `20` and
restores the five unsubdivided cap faces `100,...,104`.  Its wallet is
geometrically empty, not merely zero-valued.

The theorem covers exactly these three Work-54 cells, their reverses, and
every certified disjoint unchanged context.  It proves neither a uniform
arbitrary-defect wallet compiler nor reduction of every collection-zero
wallet.

---

## 6. Occurrence-wallet lifting boundary

Work 111 closes the next obstruction audit at a more informative boundary
than a missing gadget.  It first separates two
section semantics which earlier parallel evidence did not identify:

- executable Python `G` sorts the atom tuple in every occurrence and sorts
  the occurrence bag before constructing geometry; and
- the conditional Lean raw section constructs from the literal factor list
  and literal occurrence list, and proves exact decoding only after receiving
  the named `FormalZeroPortSectionImplementation`.

Thus Python factor and occurrence swaps have equal section images and admit
zero-length *quotient identities*.  They are not faithful lifts of the
ordered Work-86 syntax.  In the faithful raw encoding a factor swap really
changes the cyclic order of one active polygon, while an occurrence swap
still needs an ordered port-spine construction.

### Theorem 6.1 — noncircular conditional adapter

Let `R(c,w)` be a wallet realization with an exact decoder

```text
decode(c,R(c,w))=w
```

and literal `R(c,empty)=canonicalEmpty(c)`.  If every one of the four
Work-86 `OccurrenceStep` constructors is supplied with a path in an actual
wallet relation, then every Work-86 occurrence path maps to a wallet path.
Combining this map with the already proved
`zeroCollected_connected_empty` theorem gives

```text
collectCoefficients(w)=0
  => R(c,w) reaches canonicalEmpty(c).
```

This implication uses occurrence normalization only.  It invokes neither
`B ~ G(U(B))` nor geometric-kernel completeness.  The decoder prevents the
vacuous realization sending every word to one constant empty object.  The
theorem is conditional: it exposes rather than supplies the four geometric
lifts.

### Theorem 6.2 — conditional face-persistence no-go

A Work-80 degree-`n` monomial component has one active base macroface with
exact valence

```text
n+4.
```

Assume the additional `BoundedFacePersistence` contract: a changed semantic face
carries its complete finite incidence in the selected patch; interface
labels and the unchanged complement are literal; structural reindexing
preserves active-face valence and lineage; and vertical moves preserve the
semantic boundary.  Let a finite schema registry have maximum changed-
incidence bound `B`, and choose

```text
n=B+1.
```

The collection-zero source `G([+x^n,-x^n])` has two distinct active faces,
each of valence `B+5`, while `G(empty)` has no active face.  In any proposed
path, take the first step which changes, deletes, subdivides, or redecorates
one tracked source face.  Closed-face selection forces at least `B+5`
vertex--face incidences into that step, contradicting its bound.  Earlier
steps and structural reindexings preserve the tracked face.  Hence no one
uniformly bounded registry satisfying this stronger premise can discharge
opposite pairs in every degree through the present face-atomic section.

The executable certificate diagnoses the ten registered Work-109/110
contextual schemas, whose maximum closed-AST bound is `124`, at degree `125`.
The two source active faces then have valence `129`; both endpoints have
exact semantic value zero, but their semantic digests differ and the target
is literally occurrence-empty.  The value `124` is not claimed to bound the
whole inherited presentation.  The Lean theorem takes protected-face
persistence as a premise and proves the symbolic all-`B` diagonal, not merely
this instance.

The premise is strictly stronger than executable Work-79 well-formedness.
Indeed, Work 111 constructs an exact accepted Work-79 `LocalSchema` with one
opaque `FACE` node, no recorded incidence to it, and an after patch deleting
that face while preserving the interface vertex.  Thus Work-79's finite AST
does not derive complete ambient face incidence or
`BoundedFacePersistence`.  No adapter instantiates the premise for the full
v3.1 relation.

### Disposition 6.3 — Work-111 boundary

The requested all-four faithful lift and universal collection-zero wallet
discharge are not promoted.  Opposite-pair cancellation is ruled out only
conditionally on `BoundedFacePersistence`; faithful factor swap, ordered
occurrence swap, and birth remain open for the concrete Work-79/v3.1
relation.  No `v3.2` occurrence extension is registered.  In particular, the
conditional theorem must not be reported as a concrete original-category
no-path theorem.

The narrow creative escape changes category explicitly: factorize a
monomial into bounded sign/factor/seam/port tiles and cancel it by a
degree-linear zipper, or transfer its polynomial weight to the sole critical
two-cell of a tree-cotree Morse reduction.  Either route needs a separate
comparison from the literal high-valence `G` face.  Until that comparison is
proved, the resulting path belongs only to the enriched or Morse-localized
category.

---

## 7. Literal v3.1 disposition and polygonal moduli

Work 112 recursively expands the exact selected presentation

```text
v3.1 -> v3 -> v2 -> Work85
```

into a six-variant typed one-step relation with exactly `21` registered
slots: four Work-82 vertical schemas, four retained v2 ground horizontal
cells, two retained Work-85 structural equations, four Work-109 zero-Pachner
schemas, one Work-109 tetrahedral structural family, and six Work-110 wallet
compound cells.  Arbitrary Work-79 schemas, raw defect edges, unlifted
Work-86 rules, the unpromoted `v3.2` extension, and tagged-refinement
triangles do not enter this relation.

Define two multisets from the original semantic macrofaces:

```text
H(S) = { |f| : f active and |f|>=4 },
P(S) = { |f| : |f|>=4 }.
```

Multiplicity is retained; opposite signs are not coefficient-cancelled.
Every one of the ten contextual schema ASTs has only triangular changed
faces.  The typed Work-109 and Work-110 occurrences additionally partition
both endpoints into those triangular selected faces and a literal complete
complement with common labels.  The retained v2 horizontal cells are ground
tetrahedra with no context closure, vertical steps fix the semantic base, and
both structural variants preserve whole face cycles and labels.  Wrapper
admission adds only typed-payload and exact-endpoint binding, never cached
`H/P` equality; inherited exact-`Phi` payload contracts remain unchanged.
Lean defines the matching six constructors and proves preservation of both
spectra by cases, followed by closure under arbitrary finite paths.

### Theorem 7.1 — exact selected-presentation invariant

Every finite literal path in

```text
M_total/post-audit5/defect-wallet-pilot/v3.1
```

preserves `(Phi,H,P)`.  This is not an inference from generic Work-79
well-formedness and does not use `BoundedFacePersistence`; it is an exhaustive
theorem about the selected typed registry.  A forged spectrum wrapper remains
raw-admitted but fails invariant certification, demonstrating that
preservation is a conclusion rather than an admission guard.  A nonvacuous
Work-110 polygonal context has `H=(4)` and `P=(4,4,4)` through all four wallet
states, while its active triangular faces change as intended.

### Theorem 7.2 — countable cancellation components

For every integer `n>=0`, let

```text
K_n = G([+x_1^n,-x_1^n]).
```

Then

```text
Phi(K_n)=0,
H(K_n)=(n+4,n+4),
H(G(empty))=().
```

No `K_n` reaches literal empty, and `K_m` does not reach `K_n` for `m!=n`.
Lean constructs the quotient by `Relation.EqvGen` and transports `H` through
the full equivalence closure.  Thus `Nat` injects into the literal zigzag
component set of the zero-`Phi` fibre.
This is an at-least-countable lower bound, not an enumeration of all
components.  Degree zero already yields two active quadrilateral faces; the
Work-111 degree-125 example becomes one audited member rather than a
finite-bound diagonal.

### Theorem 7.3 — independent all-zero prism components

For every `n>=4`, the oriented all-zero `n`-gonal prism has

```text
(V,E,F)=(2n,3n,n+2),
semantic triangles=0,
tau triangles=carrier tetrahedra=6n,
Phi=0,
U=empty,
P(P_n)=sort(replicate(n,4) ++ [n,n]).
```

The activity-filtered invariant `H` is empty here and is not used.  The
cardinality of `P(P_n)` is `n+2`, so these prisms are pairwise separated and
none reaches `G(empty)`.  The restriction `n>=4` is genuine: the triangular
prism has semantic triangles and admits `Z13`, while a split cube side admits
`Z22`.

### Disposition 7.4 — original literal category

The first non-unconditional reverse arrow remains Work 82's carrier-fibre
counit, conditional on its named external PL adapters.  The first false arrow
is now the universal semantic section reduction

```text
C(S) -> G(U(S)).
```

The all-zero prism family refutes this arrow because `U(P_n)=empty` but
`P(P_n)` is nonempty.  The cancellation family is not evidence for this
particular arrow: its raw `U` retains the opposite pair, so rebuilding it gives
the same `K_n`.

The requested all-four cartesian occurrence lift is also false because a
faithful opposite-pair cancellation path would violate `H`; faithful factor
swap, ordered occurrence swap, and birth remain individually open.  Finally,
classification of literal components by `Phi` is refuted: `Phi` is sound on
components but not injective, and its zero fibre has at least countably many
polygon-spectrum moduli.

---

## 8. Parallel Morse-localized route

Work 113 completes a separate global route.  For every exact Work-80 finite
regular oriented semantic `S^2`, choose a rooted primal spanning tree `T` and
a root face `q`.  Euler gives `|E\T|=F-1`.  If the complementary dual graph
were disconnected, the boundary of a nontrivial union of dual components
would be a nonzero mod-two cycle contained in the primal tree, a
contradiction.  Thus `E\T` is the complementary dual tree.

Pair every nonroot vertex with its primal parent edge and every nonroot face
with its dual parent edge.  The edge partition exhausts all one-cells and
gives critical vector `(1,0,1)`.  The executable certificate stores both
parent/depth tables and a complete strict topological order of the directed
Hasse graph; the frozen Work-8 checker independently accepts the matching.

This matching is upgraded to an integral strong deformation retract.  With
`z=(1,...,1)^t`, root vertex `r`, and root face `q`, set

```text
p0=1^t,  i0=e_r,  p2=e_q^t,  i2=z.
```

Let `h0` contain signed primal-tree paths from `r`, let
`B=I-h0*d1`, and put

```text
A=d2[E\T,F\{q}],
h1[F\{q},:]=A^(-1)B[E\T,:],
h1[q,:]=0.
```

The reduced dual-tree incidence `A` is unimodular.  Exact integral replay
proves

```text
p*i=id,                 id-i*p=d*h+h*d.
```

For the complete arithmetic cochain `mu`,

```text
p2*z=1,
mu_M=mu*i2=Phi(S),
mu-(mu*i2)*p2=(mu*h1)*d2.
```

Thus the target is the algebraic complex with one generator in degrees zero
and two, zero differential, and polynomial weight `Phi(S)`.  It is not a
regular vertex-product semantic sphere.  Work 86's exact coefficient table
of `U(S)` is its canonical weight key.

The explicit generated localization

```text
M_poly/generated-certified-tree-cotree-sdr/v1
```

has admitted semantic originals and their realized coefficient-table normals
as vertices, certified SDR contractions as Type-valued choice-carrying
generators, and a separate free Type-valued zigzag syntax carrying contraction,
expansion, and composition terms.  Lean proves that existence of such a
zigzag is equivalent to the proof-irrelevant `Relation.EqvGen` component
relation.  No category laws, path quotient, or hom-set construction are
asserted.  Every generator preserves the coefficient key, while every object
reaches its normal.  Hence, at the object-component level,

```text
X ~Morse Y  iff  coeff(X)=coeff(Y),
S ~Morse S' iff  Phi(S)=Phi(S')        for semantic originals S,S',
pi0(M_poly_generated) ~= im(Phi).
```

Lean constructs the equivalence on the actual quotient, proves Work-86
polynomial replay injective, transports the realized coefficient image to the
literal `Set.range spherePhi`, and composes these equivalences.  It also proves
coefficient equality iff semantic-`Phi` equality and derives original-object
classification with `Quotient.exact`; component separation is not an input.

Choices remain visible in the free syntax.  Two reductions retain the typed
zigzag representative
`rho_q^(-1);rho_q'` at the common normal, with no identity or coherence cell
asserted.  The canonical zero tetrahedron has a fixed-point-free
orientation- and label-preserving vertex automorphism `(0 1)(2 3)`, so an
automorphism-natural vertex root cannot exist.  The theorem therefore remains
distinct from literal geometric connectivity, natural normalization,
discrete hom-sets, or a reflection back to `v3.1`.  Indeed Work 112's
countable literal zero-fibre family collapses to the one zero normal under
this localization, proving that any induced component comparison is
noninjective.

---

## 9. Comparison and residual moduli

Let `L` be the exact selected-`v3.1` literal `EqvGen` component quotient and
let `M` be the generated Morse component quotient.  The executable literal
endpoint type and Work 113's `SemanticSphere` are deliberately distinct, so
Work 114 supplies an explicit semantic projection, a canonical literal
representative of every semantic sphere, and one-step `Phi` preservation.
These data induce a genuine quotient-set map

```text
c : L -> M,
E o c = Phi_bar,
```

where `E : M ~= im(Phi)` is Work 113's classification.  Lean proves

```text
c is surjective,
c(l)=c(l') iff Phi_bar(l)=Phi_bar(l').
```

For each `p : im(Phi)`, let

```text
R_p = {l : L // Phi_bar(l)=p}.
```

Then there are literal set equivalences

```text
L ~= Sigma (p : im(Phi)), R_p,
c^{-1}(m) ~= R_(E(m)).
```

The comparison is injective exactly when equal `Phi` implies literal
connectivity, equivalently when every `R_p` is a subsingleton.  The comparison
has a classical noncomputable section because it is surjective, but no
canonical or natural section is obtained.

The residual fibres are uniformly large.  For a realized coefficient table
`p`, let `a_p` be its canonical Work-86 normal occurrence bag and define

```text
S(p,n)=G(a_p ++ [+x_1^n,-x_1^n]).
```

Collection cancels the appended pair, while Work 112's long-active spectrum
is

```text
H(S(p,n))
  = sort(map (degree+4) a_p ++ [n+4,n+4]).
```

Multiset cancellation and the injectivity of the two-entry cancellation
spectrum show that different `n` give different literal components.  All of
them map to `p`.  Hence

```text
forall p : im(Phi), Nat embeds in R_p,
forall m : M,       Nat embeds in c^{-1}(m).
```

The formal module proves this consequence from a supplied
`UniformResidualStabilization` and separately proves the fixed-base multiset
cancellation formula.  The selected `G` construction and the bridge from
Python certificates to those hypotheses remain the explicitly named
`FormalZeroPortSectionImplementation` seam.  No cross-language definitional
equality is claimed.  The theorem is an at-least-countable lower bound; it
does not enumerate or exactly count any fibre.

---

## 10. Bounded contextual coherence and the surviving shell

Work 69 computed the cellular hexagonal associahedron but explicitly did not
identify its combinatorial faces with polygraphic coherence cells.  Work 115
closes that gap at one exact contextual scale.  The fresh higher presentation

```text
Coh_poly/contextual-Z22-hexagon/v1
```

has the fourteen triangulations of a labelled all-zero hexagonal disk inside
one fixed literal reverse collar as objects.  Its 21 undirected edges give 42
actual Work-109 `Z22` arrows, in exact inverse pairs.  Global triangle-to-face
naming makes every shared triangle literal, so the nine associahedral facets
become closed composites of certified arrows rather than loops inferred from
equal endpoint snapshots.  The attached primitive cells are exactly

```text
3 independent-flip Peiffer squares,
6 overlapping-flip pentagons,
21 declared inverse bigon pairs.
```

A primal spanning tree uses 13 edges and leaves eight chord generators.  The
same eight edges form a dual tree on the nine facets.  Leaf-to-root elimination
uses the actual signed noncommutative facet words: after tree edges and earlier
killed generators are removed, each selected relator leaves one letter
`g_e^(+-1)`.  Eight Tietze steps kill all chord generators and the root
relator becomes empty.  Thus, for this bounded filled presentation, every two
parallel paths represent the same path class.

Lean separates the general consequence from the executable witness.  Given a
`BoundedTietzeEliminationCertificate` whose fields are typed two-cell
derivations built from category laws, inverse bigons, and declared faces, it
normalizes every free path to a canonical tree path and proves

```text
cost(normalize(p)) <= (localBound+2) nodeCount(p),
cost(compare(p,q)) <= (localBound+2)(nodeCount(p)+nodeCount(q))+1.
```

Hence each filled-path quotient is a subsingleton.  Python replays the exact
eight nonabelian word eliminations; it is not definitionally a Lean instance
of the supplied certificate.  This is bounded path-class thinness, not
uniqueness of derivations or a globally constructed quotient groupoid.

The nine face boundaries have rank eight and one primitive relation, in the
frozen orientation,

```text
(1,-1,1,-1,1,-1,1,1,-1).
```

No three-cell is attached.  Consequently the bounded two-complex has
`H2 ~= Z`: parallel paths are identified, but parallel identifications retain
a primitive unfilled two-shell.  There is no globular coherence conclusion.

Tree--cotree choice becomes canonical only after object-component truncation.
For any two Work-113 choice families, the equivalence through the common
`im(Phi)` coordinate is uniquely characterized there and satisfies identity,
inverse, and composition equations.  It carries semantic originals to the
same originals and commutes with Work 114's literal component comparison.
It does not identify proof-relevant SDR paths or construct a natural
transformation.

Finally, the exact Work-112 recursive manifest gives 4 vertical, 14
horizontal, and 3 structural slots.  Work 115 records 649 separately typed
schema-pair obligations across vertical, horizontal, structural, Peiffer, and
equation-coherence families.  The nine bounded fillers are not global
occurrence-complete schemas; the selected `v3.1` presentation still has zero
globally admitted higher fillers.  In particular, `Z13/Z31`, zero/wallet,
wallet/wallet, vertical/contextual, structural-action, equation, arbitrary-
context occurrence, and Morse path-choice coherence remain open.

---

## 11. Exact retained boundary

Works 109--112 establish a contextual carrier architecture, remove the old
bipyramid obstruction family, prove one exact nonzero wallet pilot, and then
refute the global literal-geometric classification by two exact
selected-presentation invariants.  Work 113 independently establishes the
global `im(Phi)` classification of the generated algebraic Morse
object-component relation.  It gives a free typed zigzag presentation, not a
category or quotient-groupoid construction.  Work 114 identifies the exact
component comparison and proves countable lower bounds in every residual
fibre.  Work 115 proves path-class thinness only for the fixed contextual
hexagon, while its primitive two-shell and exact debt matrix prevent any
global or globular promotion.  These works do not establish:

- normalization of every all-zero triangulated sphere;
- `B ~ G(U(B))` for every Work-80 macroball;
- faithful geometric lifts of factor swap, ordered occurrence swap, or birth;
- a uniform arbitrary-defect wallet compiler or collection-zero discharge
  in the original face-atomic category;
- an enumeration of all residual literal components or moduli;
- a faithful, conservative, or component-injective reflection from the
  Morse localization to literal geometry;
- a canonical tree--cotree choice, discrete localized hom-sets, contractible
  localized fibres, or coherent proof-relevant choice comparisons;
- double/globular coherence or finite derivation type; or
- equivalence between literal geometry and the Morse localization.

---

## 12. Audit-6 global component and residual-moduli theorem

Fix the exact selected `v3.1` literal relation and write

```text
L = LiteralObject / Relation.EqvGen(v3.1),
I = im(Phi),
M = GeneratedCertifiedSDRObject / Relation.EqvGen.
```

Here `M` is the object-component quotient of Work 113's generated multigraph;
it is not being promoted to a category or groupoid.  Let

```text
Phi_bar : L -> I
E       : M ~= I
c       = E^(-1) o Phi_bar : L -> M.
```

Works 112--114, assembled by Work 116, prove the right-hand Audit-6
alternative:

```text
not LiteralClass_v3.1,
E : M ~= I,
c is surjective,
c(l)=c(l') iff Phi_bar(l)=Phi_bar(l'),
L ~= Sigma (p : I), R_p,
c^(-1)(m) ~= R_(E(m)),
forall p : I, Nat embeds in R_p,
forall m : M, Nat embeds in c^(-1)(m).
```

The residual type is

```text
R_p = {l : L // Phi_bar(l)=p}.
```

In particular, `c` is globally noninjective, not merely noninjective over the
zero polynomial.  The literal quotient is therefore not classified by
`Phi`; instead it is a globally stratified moduli set over `im(Phi)`, with an
at-least-countable residual stratum above every realized polynomial.  This
does not enumerate any stratum or prove it countable.

The formal capstone packages the quotient equivalence, comparison
surjectivity and kernel, sigma decomposition, every-fibre embeddings, and
the resulting failure of literal completeness under the explicit
`LiteralSemanticPresentation` and `UniformResidualStabilization` data.  The
executable Work-114 construction supplies the selected canonical-`G`
stabilization evidence; it is not definitionally identified with the Lean
record.  The capstone separately packages Work 115's generic consequence of
a supplied bounded Tietze certificate and the `pi0` choice-family laws.  It
does not use the bounded hexagon as evidence for the global component
theorem.

Thus the strongest global result is an object-component classification of
the generated Morse localization together with an exact residual-moduli
theorem for the original literal relation.  It is not a global literal path
theory, a literal-to-Morse functor or reflection, a hom-set classification,
or a global/globular coherence theorem.

---

## 13. Next coherent frontier

The capstone changes the natural next question.  Since literal
component-injectivity is now refuted, trying to recover it by adding unnamed
cells would erase proved moduli.  A coherent successor should instead make
that loss of information structural:

1. construct a proof-relevant Morse category (or explicitly presented free
   groupoid quotient) and an arrow-level, deliberately nonconservative
   literal-to-Morse comparison whose object truncation is `c`;
2. construct coherent change-of-tree--cotree two-cells and state precisely
   which residual literal information the arrow map forgets;
3. independently replace the seven Work-115 schema-Cartesian budgets by an
   occurrence-complete overlap census and fillers across all 21 selected
   slots; and
4. treat the primitive bounded two-shell by an explicit three-cell, without
   inferring a globular filler from path-class thinness.

These are separate fronts.  The first develops the global proof-relevant
localization justified by the component theorem; the second and third test
global double coherence in the literal presentation; the fourth addresses
the already isolated three-dimensional obstruction.  Success on one front
must not be reported as success on the others.
