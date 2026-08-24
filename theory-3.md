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

## 6. Next literal-geometric obligation

Work 111 must lift the four Work-86 occurrence rules—factor swap, occurrence
swap, opposite-pair cancellation, and birth—through the same finite
wallet/collar interface.  It must then reduce every collection-zero wallet to
the canonical literal empty wallet without using the desired global kernel
theorem.  Work 110 supplies the category arithmetic and a strict geometric
pilot; it does not supply that occurrence compiler.

---

## 7. Parallel Morse-localized route

A separate global route remains available.  For every finite regular
oriented semantic `S^2`, a primal spanning tree and the complementary dual
tree determine a perfect discrete Morse matching with critical vector
`(1,0,1)`.  Algebraic transfer should place all of semantic `Phi` on the sole
critical two-cell.  Combining this with occurrence normalization would
classify objects by `Phi` after localization at certified Morse contractions.

That theorem is not yet promoted here.  Its normal object is polynomially
weighted and algebraic, and no automorphism-natural root exists on symmetric
unrooted spheres.  It must therefore remain distinct from literal geometric
connectivity and from a claim that the whole localized category is discrete.

---

## 8. Exact retained boundary

Works 109--110 establish a contextual carrier architecture, remove one
infinite obstruction family, and prove one exact nonzero wallet pilot.  They
do not establish:

- normalization of every all-zero triangulated sphere;
- `B ~ G(U(B))` for every Work-80 macroball;
- geometric lifts of the four Work-86 occurrence rules;
- a uniform arbitrary-defect wallet compiler or collection-zero discharge;
- geometric-kernel completeness or injectivity of the global component map;
- double/globular coherence or finite derivation type; or
- equivalence between literal geometry and the proposed Morse localization.
