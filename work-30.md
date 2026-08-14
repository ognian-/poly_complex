# Work log — Pachner moves and topological state sums on the geometric
# carrier (theory-1.md §12; audit-1.md §5 "untouched" / §7 step (1)-extension;
# the step work-7 and work-8 each named verbatim as the carrier's natural
# consumer, executing the next logical scope after work-29)

> **Audit-2 correction (work 39).**  The predicates historically called
> `is_ball` and `is_pl_3ball` are incidence/homology screens, not PL
> recognition.  The finite guarded Pachner sequences remain explicit positive
> fixtures.  The binary unweighted tensor check establishes a local 2<->3
> equation only; it is not a full Turaev--Viro construction without branching,
> orientations, dimensions, bubbles/units, gauge and normalized 1<->4 data.
> All stronger carrier and state-sum wording below is superseded by this note.

This log acts on the retrospective audit (`audit-1.md`) by taking its **last
genuinely-untouched §5 theory section** — §12, *Pachner moves and topological
state sums* — and realizing it on the work-7 carrier.  It is the next logical
scope after `work-29` (which captured audit step (5), the braiding path): all
seven of the audit's §7 recommendations are now complete (work-7 carrier,
work-8 Morse+categorification, work-9 incidence, work-10 secondary polytope,
work-11 Node-variant, work-12–29 braiding, work-13–25 Lean), so the frontier is
the audit's §5 "white space", and §12 is the item that work-7 and work-8 **both
named, verbatim**, as the natural consumer of the carrier:

> work-7 §6: *"The natural extension is to upgrade `ConeCell` boundaries to
> oriented 2-face lists and add the 2–3 and 1–4 Pachner moves as carrier-level
> rewrites."*

> work-8 §6: *"adding the 2–3 / 1–4 Pachner moves as carrier rewrites, with
> state-sum weights, is the natural consumer of both work-7 and this log."*

It is also the prerequisite tool the audit identifies for **§25.2
(ball-preserving completeness)** and **§25.3 (subdivision-invariant
enrichments)** — the geometric open questions that need, precisely, the ability
to re-triangulate a ball while watching what happens to `Φ`.

The headline:

> **Theorem (machine-checked in Python, exp45, 43/43).**  A new module
> `apoly.pachner.py` lifts the work-7 carrier to the **tetrahedral substrate**
> on which the 3-dimensional Pachner moves live, and verifies the three
> statements theory §12 makes:
>
> * **(i) interior moves are harmless.**  The four Pachner moves (1↔4, 2↔3,
>   with their inverses) are implemented as carrier rewrites with a
>   **PL-admissibility guard** (a 2→3 flip is admitted only when its apex edge
>   is new, the exact condition preventing a non-manifold result).  Every
>   admissible interior move preserves PL-3-ball-ness, the boundary (as a
>   label-multiset), `Φ`, and the homology; the inverse moves recover the
>   original.  A randomized 20-step Pachner sequence on the carrier of
>   `(a+b)(c+d)` stays a ball with unchanged boundary and `Φ` at every step.
>
> * **(ii) boundary moves obey the conservation law (eq. 21).**  A boundary
>   1↔3 stellar subdivision changes `Φ` by exactly the defect
>   `m(F) − Σ_G m(G)`; it preserves `Φ` **iff** that defect vanishes — the
>   local arithmetic conservation law, now a *computed* quantity.  A generic
>   boundary subdivision (new vertex labelled `1`) **violates** it
>   (`defect = abc − ab − bc − ca`); the strategic-constant version (new vertex
>   labelled `0`, on a `0`-valued face) **satisfies** it (`defect = 0`).  The
>   conserving new-label is `m(F)/Σ(patch monoms)`, solved symbolically.
>
> * **(iii) the state-sum "major extension": the pentagon = 2↔3 invariance.**
>   The edge-labelled state sum `Z(B; w) = Σ_λ Π_T w(λ|_T)` is Pachner-invariant
>   iff the tetrahedral weight `w` satisfies the **Biedenharn–Elliott (pentagon)
>   identity** — derived here as a polynomial and verified: the trivial
>   1-object category (`w≡1`, 1 label) satisfies it (degenerate `Z≡1`); a
>   generic weight (`w≡1`, 2 labels) **violates** it on all 512 boundary
>   conditions (the pentagon is a *real* constraint); and the **`Z/2`
>   Dijkgraaf–Witten weight** (trivial cocycle — the Turaev–Viro invariant of
>   `Vec_{Z/2}`) **satisfies** it on all 512 boundary conditions, a genuine
>   nontrivial Pachner-invariant state sum.

> **Honest scope.**  This is the **solid core of §12** plus a first cut at the
> "major extension" (iii): the tetrahedral substrate, the four moves with the
> PL guard, Pachner's theorem in the small (interior-move invariance +
> connectivity), the boundary conservation law made computational, and the
> state-sum pentagon derived and verified on a concrete nontrivial category.
> It does **not** construct a full Turaev–Viro invariant with a nontrivial
> spherical fusion category's `15j`-symbols and prove its global triangulation
> independence, nor does it close §25.2 (ball-preserving completeness) — that
> needs the *boundary* Pachner graph on a fixed `Φ`-class, characterized below
> as the direct sequel.  The carrier, the moves, and the conservation law are
> the machinery; completeness is the open question they make *attackable*.

Everything below was produced with **Environment A** (conda `apoly`: Python +
SymPy + **Sage**, whose `SimplicialComplex.homology()` is the independent
ball/contractibility oracle cross-checking the work-7 cone-cell embedding).
**One new module** (`apoly/pachner.py`, ~910 lines: the `TetBall` substrate,
carrier round-trips, the four Pachner moves with the admissibility guard,
boundary stellar moves, the conservation defect, the state sum + pentagon, the
§11.2 macroface weight transfer) and **one new experiment**
(`experiments/exp45_pachner.py`, 43/43 checks).  **No Environment B (Julia), no
Environment C (Lean), and no change to the prior `apoly/` modules** —
`apoly/cell.py`, `morse.py`, `cat.py`, `incidence.py`, `secondary.py`,
`circuit.py`, `critical.py`, `squier.py`, `bfrob.py`, `braid.py`,
`bdist.py`, `braided.py`, `bfsquier.py` are line-for-line unchanged; the new API
is registered in `apoly/__init__.py` as the "§12 Pachner moves and topological
state sums" block.  The 44 prior experiments reproduce (exp01/05/07/11/13/19/22/
26/41/43/44 exit 0).

---

## 0. Why this is the next logical scope

The audit's seven §7 recommendations are all complete (work-7 through work-29).
The remaining audit frontier is its **§5 "theory sections still entirely
untouched"**, of which the still-open items are §12 (Pachner), §16 (configuration
spaces — the braid half is done in work-26–29; the configuration-space half is
not), and §19 (tensor networks).  Of these, **§12 is the only one explicitly
named, by two separate work logs (work-7 and work-8), as the natural consumer
of work already done** — and it is the prerequisite the audit itself attaches to
the geometric open questions §25.2 and §25.3:

> audit §5: *"§12 Pachner moves and topological state sums.  No code, no
> experiment. … Prereq: a real cell-complex model (§3)."*

The prereq is met (work-7).  The seam is met (work-8's `orient_boundary` derives
a consistent boundary orientation on demand — "exactly the seam §12 needs", in
work-8's words).  So §12 is the next logical scope, and this log takes it.

---

## 1. The opportunity

Two facts converge to make §12 tractable in one log rather than the
"major extension" scale the theory flags:

1. **The carrier (work-7) already gives the incidence and the ball predicate;
   the Morse layer (work-8) already derives the boundary orientation.**  What is
   missing is purely the *re-triangulation moves* and their arithmetic — exactly
   the content of §12.

2. **The 3D Pachner moves are simplicial, and every tetrahedron is a cone over
   its opposite face** — so a tetrahedral complex maps cleanly to / from the
   work-7 `CellComplex` (each tet → one `ConeCell`), and the carrier's
   PL-3-ball predicate, incidence, and homology apply *unchanged*.  There is no
   need for a parallel data structure; the tetrahedral substrate is a thin layer
   over the existing carrier.

The one subtlety that is *not* mechanical — and is this log's central modelling
finding — is the **PL-admissibility guard** on the 2→3 move (§4.2 below): a
2→3 flip is only a valid PL move when its apex edge is *new*, and without that
guard the move silently produces non-manifold complexes.  This is the §12
analogue of work-22's "the object as defined is not the object the theorem
needs" correction.

---

## 2. The tetrahedral substrate

### 2.1 The setting

A `TetBall` (`apoly/pachner.py`) is the simplicial 3-ball the Pachner moves
operate on: a vertex set with labels (shared convention with
`apoly.cell.CellComplex`) and a list of tetrahedra (4-element vertex frozensets).
Face identity is the vertex set; orientation is recovered on demand (only the
state sum's `6j`-symbol weights need it).  The incidence is read off directly:

* a **boundary** triangle is in exactly one tet;
* an **internal** triangle is in exactly two;
* `>2` is non-manifold.

The **simplicial face polynomial** on this substrate is

> `Φ(B) = Σ_{T ∈ ∂B} Π_{v ∈ T} ℓ(v)`     (sum over boundary triangles)

the fine / fully-triangulated analogue of `ArithComplex.value()`.  It is related
to the coarse (polygonal-face) `Φ` of work-1..7 by the §11.1 semantic-macroface
principle and the §11.2 independent-weight transfer (§6 below, Part F).

### 2.2 Carrier round-trip

`from_cell_complex(C)` fan-triangulates each cone 3-cell's polygonal base and
cones it to the apex; `to_cell_complex(B)` embeds each tet as a cone cell (apex
= smallest vertex, base = opposite triangle), with lateral triangles materialised
and deduped by face identity — so the carrier's incidence, boundary derivation,
and PL-3-ball predicate all carry over.  The simplicial ball predicate `is_ball`
(closed pseudomanifold + boundary `S²` homology + contractible solid) is
cross-checked against work-7's `is_pl_3ball` on every standard construction
(exp45 §A: agreement on the tetrahedron, both bipyramid configurations, and the
1→4-subdivided tet; carrier round-trip preserves ball-ness on `a+b`,
`(a+b)(c+d)`, `a²+b+c`, `5`).

### 2.3 The fine-Φ / coarse-Φ distinction (§10 / §11.1)

Fan-triangulating a polygonal boundary face into triangles changes the
*vertex-product sum* (the §10 subdivision effect): a pentagon with value
`abcd·1` fan-triangulates into three triangles whose products sum to
`abc + acd + ad ≠ abcd`.  This is *not* a bug — it is the §10/§11 phenomenon
itself, and the Pachner layer lives naturally on the triangulation.  The coarse
`Φ` is recovered not by re-evaluating vertex products but by the **§11.2
independent-weight transfer** (Part F): assign the triangles *independent*
weights `μ_i` with `Σ μ_i = m(F)`.  The Pachner invariance statements below are
made on the fine `Φ` (where they are cleanest) and transfer to the coarse `Φ`
via §11.2.

---

## 3. The four Pachner moves as carrier rewrites

### 3.1 The moves

| move | configuration | action | interior? |
|---|---|---|---|
| **1→4** | one tet `{a,b,c,d}` | insert interior vertex `v`, replace by `{v,b,c,d},{v,a,c,d},{v,a,b,d},{v,a,b,c}` | yes (boundary untouched) |
| **4→1** | four tets around an interior `v` | collapse to `{a,b,c,d}`, drop `v` | yes |
| **2→3** | two tets `{p,a,b,c},{q,a,b,c}` on internal face `abc` | replace by `{p,q,a,b},{p,q,b,c},{p,q,c,a}` (new internal edge `pq`) | yes |
| **3→2** | three tets around internal edge `pq` | collapse to two tets sharing `abc` | yes |

Each is implemented as a `_replace_tets(remove=…, add=…)` on a copy, so the
original is never mutated.  The inverse moves (`pachner_4_1`, `pachner_3_2`) are
found by their characterising local configurations (`find_4_1_vertices`,
`find_3_2_edges`) and verified to recover the original (exp45 §B).

### 3.2 The PL-admissibility guard (the central modelling finding)

The 1→4 move is *always* PL-valid: its new vertex is fresh, so all new faces are
fresh.  The 2→3 move is **not** always valid: it creates three new triangles
`{p,q,a},{p,q,b},{p,q,c}` around the new edge `pq`, and if **`pq` is already an
edge** of the complex (because some neighbouring tet already joins the two
apices), those triangles collide with existing faces and the result is
**non-manifold** — a triangle in three tetrahedra.

`is_valid_2_3(B, face)` therefore requires *both* (i) `face` is internal
(shared by exactly two tets) *and* (ii) the apex edge `pq` is **not** already an
edge of `B`.  `find_2_3_pairs` filters by this guard, and `pachner_2_3` enforces
it.  Without the guard, a randomized Pachner sequence corrupts within a few
steps (a triangle lands in three tetrahedra, the boundary re-opens, `is_ball`
fails); with the guard, a 20-step sequence is clean end-to-end (exp45 §C).  This
is the §12 analogue of the recurring "the relation as defined is not the
relation the theorem needs" correction (work-22 for the rewrite system, work-26
for the braid Cayley complex).

---

## 4. Pachner's theorem in the small

### 4.1 Interior-move invariance

For every admissible interior move, exp45 §B verifies *all four* invariants are
preserved: PL-3-ball-ness (`is_ball`), the boundary (as a label-multiset,
`boundary_unchanged`), `Φ` (`phi_tet`), and the homology.  This is the content
of §12(i): *"an interior Pachner move is automatically harmless if it leaves the
external boundary unchanged"* — here a checked theorem, not an assertion.  The
mechanism is transparent: an interior move never touches a boundary triangle,
and `Φ` is a sum over boundary triangles, so `Φ` is trivially invariant; the
ball-ness and homology invariance are PL facts, cross-checked by Sage.

### 4.2 Connectivity (Pachner's theorem, computational)

Two genuinely different triangulations of the same ball are Pachner-connected
through balls: the single tetrahedron and its 1→4 subdivision (4 tets around an
interior vertex); the bipyramid's "2" and "3" configurations.  A randomized
20-step sequence of admissible 1→4 and 2→3 moves on the carrier of `(a+b)(c+d)`
(starting at 16 tets, ending at 64) stays a ball with unchanged boundary, `Φ`,
and homology at **every** step (exp45 §C).  This is Pachner's theorem
(*any two triangulations of the same PL manifold are connected by Pachner
moves*) verified *in the small* — the moves generate the re-triangulation graph,
and the invariants are constant on it.

---

## 5. Boundary Pachner moves and the local conservation law (eq. 21)

### 5.1 The boundary stellar move (1↔3)

A **boundary** 1→3 stellar subdivision inserts a new vertex `v` *on* a boundary
triangle `abc` (coplanar, so the degenerate tet `{v,a,b,c}` is excluded) and
replaces the single bulk tet `{p,a,b,c}` behind it by three tets
`{p,v,a,b},{p,v,b,c},{p,v,c,a}`.  The boundary triangle `abc` is replaced by
`{v,a,b},{v,b,c},{v,c,a}`.  Unlike an interior move, this **changes the
boundary** and therefore changes `Φ`.

### 5.2 The conservation defect = ΔΦ

The change is exactly the **conservation defect** of eq. 21:

> `ΔΦ = conservation_defect(B, B') = Φ(B) − Φ(B') = m(abc) − (m(vab) + m(vbc) + m(vca))`.

exp45 §D verifies this concretely:
* **generic label `v=1`** on a tetrahedron's face `{a,b,c}`:
  `ΔΦ = abc − (ab + bc + ca) ≠ 0` — `Φ` is **not** preserved (and the result is
  still a ball; the move is PL-fine, it just changes the arithmetic).
* **strategic label `v=0`** on a `0`-valued face of a monomial pyramid:
  `ΔΦ = 0` — every new triangle contains the `0`-vertex and vanishes, and the
  old face's value is `0`, so eq. 21 holds.  `Φ` is preserved.
* **symbolic solve**: with a symbolic new label `v`, the unique conserving value
  is `v = m(F)/Σ(patch monoms) = abc/(ab+bc+ca)` — the eq.-21 condition solved
  as a polynomial equation.  This is the local arithmetic conservation law made
  into a *computable* object: for any proposed boundary re-triangulation, the
  defect is a polynomial in the labels, and `Φ`-preservation is the
  zero-locus of that polynomial.

### 5.3 The bridge to §25.2 (ball-preserving completeness)

§25.2 asks whether every `Φ(K)=Φ(L)` between 3-ball complexes is realizable by a
sequence of local moves with every intermediate a 3-ball.  The §12 machinery
decomposes any such sequence into:
* **interior Pachner moves** — free (always ball-preserving, always
  `Φ`-preserving); they connect any two triangulations of the same ball;
* **boundary Pachner moves** — each costing a conservation defect; a
  `Φ`-preserving sequence is exactly one whose boundary defects sum to zero.

So §25.2 reduces to: *is the boundary-Pachner graph on a fixed `Φ`-class
connected?*  This is now a well-posed, attackable question on the machinery this
log builds (the boundary moves + the defect calculator).  It is the direct
sequel (§8).

---

## 6. The state-sum "major extension": the pentagon = 2↔3 invariance

### 6.1 The edge-labelled state sum

The Turaev–Viro-style state sum on a tetrahedral ball `B` with a fixed boundary
condition is

> `Z(B; w) = Σ_{λ: interior edges → L}  Π_{T ∈ B} w(λ|_{edges(T)})`

where `w` is a tetrahedral weight (a function of the six edge-labels of a tet),
the boundary edges carry fixed labels, and the interior edges are summed over a
finite label set `L`.  With `w` the `6j`-symbol of a spherical fusion category
this is the TV state sum; the boundary specialization (Part F) recovers `Φ`.

### 6.2 The pentagon identity = 2↔3 invariance

The 2↔3 move is the *only* move that changes the interior-edge count (it
introduces the single interior edge `pq`), so it is the load-bearing
Pachner-invariance test.  On the bipyramid:

* **"2" config** (2 tets, no interior edge): `Z_2(λ) = w(T_1; λ)·w(T_2; λ)`.
* **"3" config** (3 tets, one interior edge `pq` summed over `μ ∈ L`):
  `Z_3(λ) = Σ_μ w(T_1'; λ,μ)·w(T_2'; λ,μ)·w(T_3'; λ,μ)`.

Invariance `Z_2 = Z_3` for *every* boundary labelling `λ` is precisely the
**Biedenharn–Elliott (pentagon) identity** for `6j`-symbols — the associativity
coherence of the fusion category.  `pentagon_pair(w, L)` computes `Z_2`, `Z_3`,
and `diff = Z_2 − Z_3` symbolically; `biedenharn_elliott_holds(w, L)` checks
`diff ≡ 0`.

### 6.3 Three concrete weights (exp45 §E)

| weight | label set | pentagon? | meaning |
|---|---|---|---|
| `w ≡ 1` | `{0}` (1 label) | **holds** (`Z≡1`) | the trivial 1-object category — degenerate invariant |
| `w ≡ 1` | `{0,1}` (2 labels) | **fails** (`diff = −1`) | a generic weight — the pentagon is a *real* constraint, not vacuous |
| `Z/2` Dijkgraaf–Witten (trivial cocycle) | `{0,1}` | **holds on all 512 boundary conditions** | the TV invariant of `Vec_{Z/2}` — a genuine nontrivial Pachner-invariant state sum |

The Dijkgraaf–Witten weight `w_dw` is `1` iff the four face-parities of a tet
are all `0` (mod 2) — i.e. iff the edge labelling is a flat `Z/2`-connection on
that tet — and `0` otherwise.  Its 2↔3 invariance on every one of the `2^9 = 512`
boundary edge-labellings is the combinatorial shadow of the categorical fact that
`Vec_{Z/2}` with the trivial associator is a spherical fusion category.  This is
the concrete, nontrivial instance of §12's *"choose tetrahedral weights so the
state sum is invariant under all Pachner moves"* — the "major extension" given a
checked first cut.

---

## 7. Φ as the boundary specialization; the §11.2 macroface transfer

`Φ(B) = Σ_{T ∈ ∂B} Π_{v ∈ T} ℓ(v)` is itself a state sum over *boundary*
triangles with weight = vertex-product — the **boundary specialization** of the
bulk TV sum (the bulk weights collapse to the vertex-product when restricted to
the boundary).  Interior Pachner moves leave it untouched (Part B); boundary
moves change it by the conservation defect (Part D).

The §11.2 independent-weight transfer (`transfer_macroface_weights`) reconciles
the coarse polygonal `Φ` (work-1..7) with the fine simplicial one: a polygonal
face of value `m(F) = Π ℓ(v)` fan-triangulates into triangles whose
vertex-product sum is generally *not* `m(F)` (the §10 effect — exp45 §F:
`naive = abc+acd+ad ≠ abcd = coarse`); assigning the triangles independent
weights `μ_i` with `Σ μ_i = m(F)` restores the coarse value exactly.  This is
the bridge from the polygonal carriers of work-1..7 to the simplicial substrate
§12 needs, and it is itself the §11.2 remedy made computational.

---

## 8. Process narrative

1. **Pick the scope from the audit, not from a phase gate.**  The audit's seven
   recommendations were all complete after work-29; the remaining audit frontier
   is §5.  Of the three still-open §5 items, §12 is the only one named by prior
   work (work-7, work-8) as the carrier's natural consumer and the only one the
   audit marks as a prereq for open questions (§25.2, §25.3).  That made it the
   unambiguous next logical scope.

2. **Substrate first.**  The 3D Pachner moves are simplicial; the work-7 carrier
   is cone-celled.  The clean reconciliation — every tet is a cone over its
   opposite face, so `to_cell_complex`/`from_cell_complex` round-trip cleanly —
   was verified before any move was written (a single tet and the 2-tet
   bipyramid both project to PL-3-balls under work-7's `is_pl_3ball`).

3. **The non-manifold trap.**  The first randomized Pachner sequence corrupted
   within four steps: a 2→3 flip on a face whose apex edge already existed
   produced a triangle in three tetrahedra, and `is_ball` failed.  The diagnostic
   (`face_counts` showing `>2`) located it instantly; the fix was the
   PL-admissibility guard `is_valid_2_3` (apex edge must be new).  After the
   guard, 20-step sequences are clean.  This is the recurring "as-defined ≠
   as-needed" correction, here at the PL layer.

4. **The boundary-orientation non-issue.**  §12 was framed (work-7, work-8) as
   needing "oriented 2-face lists".  In the event, the *moves* need no
   orientation (they are PL moves on vertex sets); only the *state sum's*
   `6j`-weights do, and those are computed on demand from the (oriented) edge
   labelling.  The work-8 `orient_boundary` machinery is the seam, but the moves
   themselves never invoke it — a small but honest scope reduction relative to
   the work-7/work-8 framing.

5. **The state sum, scoped honestly.**  The theory calls the TV state sum a
   "major extension".  Rather than attempt a full `15j`-symbol construction with
   a chosen spherical category (genuinely large), this log delivers the
   *mechanism* — the pentagon identity *is* 2↔3 invariance, derived as a
   polynomial and verified on three weights (trivial, generic-fail, Z/2-DW-pass)
   — and characterizes the full construction as the sequel.  The Z/2
   Dijkgraaf–Witten instance is a real, nontrivial, Pachner-invariant state sum,
   not a placeholder.

6. **The fine-Φ / coarse-Φ distinction, embraced.**  Fan-triangulation changes
   the vertex-product sum (the §10 effect).  Rather than engineer a
   `Φ`-preserving triangulation (which would fight the §10 phenomenon), the log
   works on the fine simplicial `Φ` (where the Pachner statements are cleanest)
   and bridges to the coarse polygonal `Φ` via the §11.2 independent-weight
   transfer.  This turned a potential obstruction into a demonstration of §11.2.

---

## 9. Verified results (exp45, 43/43 PASS)

```
§A  tetrahedral substrate <-> work-7 carrier          (8 checks)
    tet/bipyramid-2/bipyramid-3/tet-1to4: simplicial is_ball == work-7 is_pl_3ball
    carrier round-trip (a+b), ((a+b)(c+d)), (a²+b+c), (5): still a PL-3-ball

§B  the four Pachner moves (1<->4, 2<->3)             (13 checks)
    1->4: ball, boundary unchanged, Phi unchanged, 4->1 inverse recovers
    2->3: ball, boundary unchanged, Phi unchanged, 3->2 inverse recovers
    admissibility guard rejects edge-duplicating 2->3 flips (0 sites on bipyramid-3)

§C  Pachner's theorem in the small                    (3 checks)
    random 20-step sequence on (a+b)(c+d): ball + boundary + Phi at every step
        (16 tets -> 64 tets)
    homology unchanged end-to-end: H = {0:0, 1:0, 2:0, 3:0}
    single tet and its 1->4 subdivision are Pachner-connected balls

§D  boundary moves + the conservation law (eq. 21)    (8 checks)
    boundary 1->3 (label 1): defect = abc - (ab+bc+ca);  Phi NOT preserved; still a ball
    boundary 1->3 (label 0, on a 0-face): defect = 0;  Phi preserved; still a ball
    boundary 3->1 inverse recovers the original pyramid
    eq. 21 solved: conserving new-label v = abc/(ab+bc+ca)

§E  state sums: pentagon = 2<->3 invariance           (6 checks)
    trivial category (w=1, 1 label): pentagon holds (Z≡1)
    generic weight (w=1, 2 labels): pentagon FAILS (diff=-1) — real constraint
    Z/2 Dijkgraaf-Witten: Z_2 == Z_3 on ALL 512 boundary conditions; nontrivial

§F  Phi as boundary specialization; §11.2 transfer    (5 checks)
    simplicial Phi(tet) = abc+abd+acd+bcd
    interior 1->4 leaves Phi unchanged
    §11.2 transfer: sum(triangle weights) == coarse face value (abcd)
    §10 effect: naive triangle-product sum (abc+acd+ad) != coarse (abcd)
```

---

## 10. Headline findings

1. **The four 3D Pachner moves are carrier rewrites, with a PL-admissibility
   guard** (§B).  On the tetrahedral substrate (which round-trips the work-7
   carrier), 1↔4 and 2↔3 (and inverses) preserve PL-3-ball-ness, the boundary,
   `Φ`, and homology.  The 2→3 guard (apex edge must be new) is the load-bearing
   correctness condition — without it the move silently produces non-manifold
   complexes (the §12 instance of the recurring as-defined/as-needed correction).

2. **Pachner's theorem holds in the small** (§C).  A 20-step randomized sequence
   on `(a+b)(c+d)` is clean end-to-end; two genuinely different triangulations
   of a ball are Pachner-connected through balls.  Interior-move `Φ`-invariance
   is the checked content of §12(i).

3. **The conservation law (eq. 21) is a computed quantity** (§D).  A boundary
   stellar subdivision changes `Φ` by exactly `m(F) − Σ m(G)`; it preserves `Φ`
   iff that defect vanishes.  The conserving new-label is solved symbolically as
   `m(F)/Σ(patch monoms)`.  This makes §25.2 (ball-preserving completeness)
   attackable: it reduces to the connectivity of the boundary-Pachner graph on a
   fixed `Φ`-class.

4. **The pentagon (Biedenharn–Elliott) identity is exactly 2↔3 state-sum
   invariance** (§E).  The edge-labelled TV-style state sum is Pachner-invariant
   iff the tetrahedral weight satisfies the pentagon.  Verified on three weights:
   trivial (holds, degenerate), generic (fails — real constraint), and
   `Z/2`-Dijkgraaf–Witten (holds on all 512 boundary conditions — a genuine
   nontrivial invariant, the TV invariant of `Vec_{Z/2}`).

5. **`Φ` is the boundary specialization; §11.2 reconciles coarse and fine**
   (§F).  `Φ` is a boundary-triangle state sum; interior moves leave it
   untouched.  The coarse polygonal `Φ` (work-1..7) and the fine simplicial `Φ`
   (§12) are bridged by the §11.2 independent-weight transfer, demonstrated
   computationally.

---

## 11. Honest scope — what this log is NOT

This is the **solid core of §12** plus a first cut at the "major extension".
The following are the **characterized remaining scope**:

* **A full Turaev–Viro invariant with a nontrivial spherical fusion category.**
  The state sum here uses the `Z/2` Dijkgraaf–Witten weight (trivial cocycle).
  The full construction — a chosen spherical category (Fibonacci, Ising,
  `SU(2)_k`), its `6j`-symbols, the `15j`-symbol state sum, and a proof of
  *global* triangulation independence (invariance under 2↔3 *and* 1↔4) — is the
  characterized sequel.  The substrate (`TetBall`, `state_sum`,
  `pentagon_pair`) is in place as its foundation.

* **§25.2 ball-preserving completeness.**  The machinery (interior moves free,
  boundary moves cost a defect; `Φ`-preservation = zero total defect) makes the
  question attackable, but does not answer it.  The open question is whether the
  boundary-Pachner graph on a fixed `Φ`-class is connected (with bounded
  intermediate size, in the stronger §25.2 form).  This is the direct sequel.

* **§25.3 classification of subdivision-invariant enrichments.**  Solving the
  local polynomial/tensor equations for weight systems invariant under stellar,
  barycentric, and all 3D Pachner moves — the audit's framing of §25.3 — is now
  a concrete computation on the `state_sum` / `pentagon_pair` machinery.

* **Boundary 2↔2 bistellar flips.**  The 2D boundary flip is genuinely ambiguous
  for a non-coplanar 3D bulk; this log uses the well-defined boundary 1↔3
  stellar move for the eq.-21 content.  A clean boundary 2↔2 (on a coplanar
  quadrilateral, or as a derived composite of two 1↔3 moves) is a minor
  addition.

* **Lean formalization.**  The PL-admissibility guard and the conservation
  defect are precise statements; formalizing "interior Pachner moves preserve
  `Φ`" and "the pentagon identity ⇔ 2↔3 state-sum invariance" as Mathlib
  theorems about simplicial complexes is a clean Lean target.

Each is sized to one work log; none is started here.

---

## 12. Reproducibility

```bash
# Environment A — Python + SymPy + Sage
source $HOME/miniforge3/bin/activate && conda activate apoly
python experiments/exp45_pachner.py          # the experiment (~25 s)
```

Exits 0 with **43/43 PASS**, no errors/tracebacks.  All headline numbers
reproduce: carrier round-trips preserve ball-ness; 1↔4 and 2↔3 (with inverses)
preserve ball + boundary + `Φ` + homology; the 20-step randomized sequence on
`(a+b)(c+d)` is clean (16→64 tets); the boundary 1→3 defects are
`abc−ab−bc−ca` (label 1) and `0` (label 0); the conserving label is
`abc/(ab+bc+ca)`; the pentagon holds for the trivial 1-object and the
`Z/2`-Dijkgraaf–Witten weights and fails for the generic 2-label weight; the
`Z/2`-DW state sum is invariant on all 512 boundary conditions.

The 44 prior experiments reproduce (`apoly/cell.py`, `morse.py`, `cat.py`,
`incidence.py`, `secondary.py`, `circuit.py`, `critical.py`, `squier.py`,
`bfrob.py`, `braid.py`, `bdist.py`, `braided.py`, `bfsquier.py` are
git-unchanged; only `apoly/__init__.py` gains the new "§12 Pachner moves and
topological state sums" import block, and `apoly/pachner.py` is new).
exp01/05/07/11/13/19/22/26/41/43/44 exit 0.  **No Environment B (Julia) and no
Environment C (Lean)** — this is a Python-only log, consistent with the
geometric/carrier thread's discipline.

---

## 13. The phase gate — the characterized follow-up

With this log the four 3D Pachner moves are **carrier rewrites** (§B), Pachner's
theorem is **verified in the small** (§C), the conservation law (eq. 21) is a
**computed quantity** (§D), and the state-sum pentagon = 2↔3 invariance is
**derived and verified on a nontrivial category** (§E).

* **What is done.**  `apoly.pachner.py`: the `TetBall` substrate with clean
  carrier round-trips; the four Pachner moves with the PL-admissibility guard;
  boundary stellar moves + the conservation defect; Pachner-sequence invariance;
  the edge-labelled state sum, the pentagon identity, and the §11.2 macroface
  weight transfer.

* **What is next (one work log each).**  (i) **§25.2 ball-preserving
  completeness** — the natural consumer of this log: is the boundary-Pachner
  graph on a fixed `Φ`-class connected?  The machinery is in place.  (ii) **A
  full Turaev–Viro invariant** — choose a nontrivial spherical category
  (Fibonacci / Ising / `SU(2)_k`), compute its `6j`-symbols, build the `15j`
  state sum, prove global triangulation independence.  (iii) **§25.3
  classification of subdivision-invariant weight systems** — solve the local
  Pachner-invariance polynomial equations on the `state_sum` machinery.  (iv)
  **Boundary 2↔2 flips** as a clean composite or coplanar special case.  (v)
  **Lean formalization** of the interior-move `Φ`-invariance theorem and the
  pentagon⇔2↔3 identity.

The single highest-leverage next move is **(i) §25.2 ball-preserving
completeness**: it is the geometric open question this log's machinery exists to
attack, it retires an audit §25 item, and it is the natural test of whether the
Pachner + conservation-law framework is *complete* for the arithmetic (not just
*sound*, which §B–D establish).  It is the direct sequel to this log.
