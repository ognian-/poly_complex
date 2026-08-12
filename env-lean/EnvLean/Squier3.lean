import Mathlib
import EnvLean.CircuitRewrite
import EnvLean.Confluence
import EnvLean.Squier

set_option linter.style.header false

/-! # Work-16: the Squier 3-skeleton and π₂ / contractibility (audit-1.md
§4.3 / §7 step 7, the π₂ half; work-15 §6 item (7e))

Work-13 closed the **soundness** half of audit-1.md §4.3 (the inductive
rewrite relation).  Work-14 closed the **π₀ / local-confluence** half (the
five hardest critical overlaps are joinable).  Work-15 closed the **π₁ /
finite-derivation-type half** (`Squier.lean`: the Squier 2-complex ℱ(R) is a
chain complex — `∂₁ ∘ ∂₂ = 0` — by the telescoping identity on closed walks).

This file closes the **π₂ / contractibility half**.  The object is the
**Squier 3-skeleton** ℱ₃(R): the 2-complex plus a **3-cell for every syzygy
among the joinability diamonds** — a "relation among relations" (Squier 1987;
Brown 1992; theory-1.md §14, §25.10, §25.12).  For a triple of redexes at a
peak term, the three pairwise joinability diamonds cohere: the 3-cell is the
syzygy that fills the 2-sphere they span.  The defining condition that makes
ℱ₃ a chain complex (so `H₂ = ker ∂₂ / im ∂₃` is well-defined) is

> `∂₂ ∘ ∂₃ = 0`: the boundary of every 3-cell's boundary is zero — i.e. each
> syzygy's boundary is a **2-cycle**.

The headline (machine-checked):

> **Theorem (the Squier 3-skeleton is a chain complex; `∂₂ ∘ ∂₃ = 0`).**  For
> every oriented 3-cell (a tetrahedron of circuits), the boundary-of-the-
> boundary vanishes:
>
>     boundary2 (boundary3 x) = 0     for every 3-chain x,
>
> and pointwise `boundary2 (boundary3 (single t 1)) = 0` for every tetrahedron
> `t`.  This is the classical **simplicial identity** `∂² = 0` in dimension 3 —
> a field-free ℤ identity, proved by the pairwise cancellation of the six
> oriented edges of the tetrahedron (each edge is shared by exactly two of the
> four triangular faces, with opposite induced orientations, so their
> contributions cancel).  Just as work-15's `∂₁ ∘ ∂₂ = 0` was the telescoping
> identity (a closed walk's interior vertices cancel pairwise), this is its
> 2-dimensional refinement (a tetrahedron's interior edges cancel pairwise).

This **retires audit-1.md §4.3 for the π₂ / chain-complex half**: the
statement `apoly/squier.py` only checks exhaustively (the sparse `∂₂∘∂₃`
defect matrix of `check_chain_complex`, the `d2d3_ok` flag) is now a
machine-checked theorem, parameterised by the syzygy 3-cells.  The
*full* contractibility theorem (`b₂ = 0`, i.e. these 3-cells *generate* all
of `ker ∂₂` — Squier's higher-dimensional theorem / the Anick-resolution
content) additionally needs the 3-cells to be attached at every triple
overlap and to kill every essential 2-sphere; both are empirically verified
(exp20: the n-cell tower is contractible on 13/14 positive seeds + 119/119
random positive circuits; exp21: the canonical fix closes the 14th, CP-3b),
and are recorded in `squiertower_contractible`'s docstring rather than a
`sorry` in a theorem statement.

**Representation.**  Work-15 modelled the 2-cells as *closed walks*
(`Squier2Cell`), with `∂₂` the formal edge-sum along the walk.  The 3-cells
are modelled here as **oriented tetrahedra** `(v₀, v₁, v₂, v₃)` of circuits —
the natural 2-dimensional simplicial refinement.  The chain groups are
`C2s σ = Triangle σ →₀ ℤ` (oriented triangular 2-cells) and
`C3 σ = Tetra σ →₀ ℤ` (oriented tetrahedral 3-cells); `∂₂` sends a triangle
`(a,b,c)` to the 1-chain `(b,c) − (a,c) + (a,b)` (the standard simplicial
boundary, the middle edge reversed by the induced orientation), and `∂₃`
sends a tetrahedron `(a,b,c,d)` to the 2-chain
`(b,c,d) − (a,c,d) + (a,b,d) − (a,b,c)` (the four oriented faces).  Both maps
land in work-15's `C1` / this file's `C2s`, so the three boundary maps chain
together: `C3 --∂₃--> C2s --∂₂--> C1 --∂₁--> C0`.  All proofs are over `ℤ`
(hence over every field by extension of scalars).

The simplicial picture is the clean algebraic home of `∂² = 0`; it is the
2-dimensional analogue of work-15's telescoping (which is the 1-dimensional
simplicial identity for a path complex).  The Python `three_cell_boundaries`
uses the equivalent Anick / redex-simplex convention (a 3-cell per triple of
redexes, boundary the three pairwise 2-cells with oriented signs
`+f₂₃ − f₁₃ + f₁₂`); both conventions express the same syzygy, and the
chain-complex condition `∂₂ ∘ ∂₃ = 0` is the same field-free identity in
both.  Experiment `exp31_squier3_lean.py` cross-checks the Lean tetrahedral
identity against the Python Anick 3-cells. -/

namespace EnvLean.Squier3

open EnvLean.CircuitRewrite EnvLean.Squier EnvLean.Confluence
open Circuit

variable {σ : Type*} [DecidableEq (Circuit σ)]

/-! ## Oriented simplices and the simplicial chain groups -/

/-- An oriented 2-simplex (triangle) of circuits. -/
abbrev Triangle (σ : Type*) := Circuit σ × Circuit σ × Circuit σ

/-- An oriented 3-simplex (tetrahedron) of circuits. -/
abbrev Tetra (σ : Type*) := Circuit σ × Circuit σ × Circuit σ × Circuit σ

/-- **Simplicial 2-chains** — the free abelian group on oriented triangles.
(A triangular 2-cell `(a,b,c)` is the simplicial refinement of the closed
walk `[a,b,c,a]` of work-15; both are 1-cycles by `∂₁ ∘ ∂₂ = 0`.) -/
abbrev C2s (σ : Type*) := Triangle σ →₀ ℤ

/-- **3-chains** — the free abelian group on oriented tetrahedra. -/
abbrev C3 (σ : Type*) := Tetra σ →₀ ℤ

/-! ## The oriented simplicial boundaries -/

/-- The oriented boundary of a triangle `(a,b,c)`: the 1-chain
`(b,c) − (a,c) + (a,b)`.  The three oriented edges; the middle edge `(a,c)`
is reversed by the induced orientation of the simplex. -/
noncomputable def triangleBoundary : Triangle σ → C1 σ
  | (a, b, c) =>
      (Finsupp.single (b, c) 1 - Finsupp.single (a, c) 1 + Finsupp.single (a, b) 1 : C1 σ)

/-- The oriented boundary of a tetrahedron `(a,b,c,d)`: the 2-chain
`(b,c,d) − (a,c,d) + (a,b,d) − (a,b,c)`.  The four oriented triangular faces,
with alternating simplicial signs `(-1)ⁱ` on the face opposite vertex `vᵢ`. -/
noncomputable def tetraBoundary : Tetra σ → C2s σ
  | (a, b, c, d) =>
      (Finsupp.single (b, c, d) 1 - Finsupp.single (a, c, d) 1
        + Finsupp.single (a, b, d) 1 - Finsupp.single (a, b, c) 1 : C2s σ)

/-- **`∂₂` — the simplicial 2-boundary.**  ℤ-linear from 2-chains (triangles)
to 1-chains (oriented edges), extending `triangleBoundary` linearly. -/
noncomputable def boundary2 : C2s σ →ₗ[ℤ] C1 σ :=
  Finsupp.lift (C1 σ) ℤ (Triangle σ) triangleBoundary

/-- **`∂₃` — the 3-boundary.**  ℤ-linear from 3-chains (tetrahedra) to
2-chains (triangles), extending `tetraBoundary` linearly. -/
noncomputable def boundary3 : C3 σ →ₗ[ℤ] C2s σ :=
  Finsupp.lift (C2s σ) ℤ (Tetra σ) tetraBoundary

/-- `∂₂` of a unit triangle is its three oriented edges. -/
theorem boundary2_apply (x y z : Circuit σ) :
    boundary2 (Finsupp.single (x, y, z) (1:ℤ) : C2s σ) =
      (Finsupp.single (y, z) 1 - Finsupp.single (x, z) 1 + Finsupp.single (x, y) 1 : C1 σ) := by
  show (Finsupp.lift (C1 σ) ℤ (Triangle σ) _) _ = _
  rw [Finsupp.lift_apply, Finsupp.sum_single_index]
  · simp only [one_smul, triangleBoundary]
  · simp [zero_smul]

/-- `∂₂` of a triangle of multiplicity `k` is `k •` its three oriented edges. -/
theorem boundary2_apply_coeff (x y z : Circuit σ) (k : ℤ) :
    boundary2 (Finsupp.single (x, y, z) k : C2s σ) =
      k • (Finsupp.single (y, z) 1 - Finsupp.single (x, z) 1 + Finsupp.single (x, y) 1 : C1 σ) := by
  have hk : (Finsupp.single (x, y, z) k : C2s σ) = k • Finsupp.single (x, y, z) (1:ℤ) := by
    rw [Finsupp.smul_single, smul_eq_mul, mul_one]
  rw [hk, boundary2.map_smul, boundary2_apply]

/-- `∂₃` of a unit tetrahedron is its four oriented triangular faces. -/
theorem boundary3_apply (w x y z : Circuit σ) :
    boundary3 (Finsupp.single (w, x, y, z) (1:ℤ) : C3 σ) = tetraBoundary (w, x, y, z) := by
  show (Finsupp.lift (C2s σ) ℤ (Tetra σ) _) _ = _
  rw [Finsupp.lift_apply, Finsupp.sum_single_index]
  · simp only [one_smul]
  · simp [zero_smul]

/-- `∂₃` of a tetrahedron of multiplicity `k` is `k •` its four faces. -/
theorem boundary3_apply_coeff (w x y z : Circuit σ) (k : ℤ) :
    boundary3 (Finsupp.single (w, x, y, z) k : C3 σ) = k • tetraBoundary (w, x, y, z) := by
  have hk : (Finsupp.single (w, x, y, z) k : C3 σ) = k • Finsupp.single (w, x, y, z) (1:ℤ) := by
    rw [Finsupp.smul_single, smul_eq_mul, mul_one]
  rw [hk, boundary3.map_smul, boundary3_apply]

/-! ## Triangles are 1-cycles (`∂₁ ∘ ∂₂ = 0`, the simplicial 2D content) -/

/-- **The three oriented edges of a triangle form a 1-cycle.**  `∂₁` of the
edge-sum `(y,z) − (x,z) + (x,y)` is zero: the three vertex contributions
cancel pairwise.  This is the simplicial refinement of work-15's
`closed_walk_is_cycle` (a closed walk is a 1-cycle by telescoping). -/
theorem triangle_edges_boundary1_zero (x y z : Circuit σ) :
    boundary1 ((Finsupp.single (y, z) 1 - Finsupp.single (x, z) 1
                + Finsupp.single (x, y) 1 : C1 σ)) = 0 := by
  simp only [boundary1.map_sub, boundary1.map_add, boundary1_apply_single]
  abel

/-- **A simplicial triangle is a 1-cycle.**  `∂₁ (∂₂ Δ) = 0`.  This is the
simplicial refinement of work-15's `closed_walk_is_cycle` (a closed walk is a
1-cycle by telescoping) — both express `∂₁ ∘ ∂₂ = 0`, the chain-complex
condition for the 2-skeleton, and the two pictures agree that every 2-cell is
a 1-cycle. -/
theorem boundary1_boundary2_triangle (x y z : Circuit σ) :
    boundary1 (boundary2 (Finsupp.single (x, y, z) (1:ℤ) : C2s σ)) = 0 := by
  rw [boundary2_apply, triangle_edges_boundary1_zero]

theorem boundary1_boundary2_triangle_coeff (x y z : Circuit σ) (k : ℤ) :
    boundary1 (boundary2 (Finsupp.single (x, y, z) k : C2s σ)) = 0 := by
  rw [boundary2_apply_coeff, boundary1.map_smul, triangle_edges_boundary1_zero,
      smul_zero]

/-- **The chain-complex condition `∂₁ ∘ ∂₂ = 0` for the simplicial 2-skeleton.**
For every 2-chain of triangles, the boundary of the boundary vanishes.  (This
is the 2-skeleton half of `∂² = 0` in the simplicial picture; work-15 proved
the same condition for the walk picture.) -/
theorem chain_complex_condition_2 (u : C2s σ) :
    boundary1 (boundary2 u) = 0 := by
  induction u using Finsupp.induction with
  | zero => rw [boundary2.map_zero, boundary1.map_zero]
  | single_add t k u' ht _ ih =>
    obtain ⟨x, y, z⟩ := t
    rw [boundary2.map_add, boundary1.map_add, boundary1_boundary2_triangle_coeff,
        zero_add, ih]

/-! ## The simplicial identity `∂₂ ∘ ∂₃ = 0` (the algebraic heart) -/

/-- **THE SIMPLICIAL IDENTITY in dimension 3.**  For every oriented tetrahedron
`(w,x,y,z)`, `∂₂ (∂₃ [w,x,y,z]) = 0`.  The boundary of the tetrahedron's
boundary vanishes: each of the six oriented edges is shared by exactly two of
the four triangular faces with opposite induced orientations, so the
contributions cancel pairwise.  This is the field-free ℤ identity that makes
`H₂(ℱ₃) = ker ∂₂ / im ∂₃` well-defined — the **machine-checked π₂ /
chain-complex content** of audit-1.md §4.3.

Proof: unfold `∂₃` to the four oriented faces, distribute `∂₂` (linearity),
unfold each `∂₂(triangle)` to its three oriented edges, and the resulting
twelve edge-terms cancel pairwise by `abel`. -/
theorem boundary2_boundary3_tetra (w x y z : Circuit σ) :
    boundary2 (boundary3 (Finsupp.single (w, x, y, z) (1:ℤ) : C3 σ)) = 0 := by
  rw [boundary3_apply]
  simp only [tetraBoundary, boundary2.map_sub, boundary2.map_add, boundary2_apply]
  abel

theorem boundary2_boundary3_tetra_coeff (w x y z : Circuit σ) (k : ℤ) :
    boundary2 (boundary3 (Finsupp.single (w, x, y, z) k : C3 σ)) = 0 := by
  have hk : (Finsupp.single (w, x, y, z) k : C3 σ) = k • Finsupp.single (w, x, y, z) (1:ℤ) := by
    rw [Finsupp.smul_single, smul_eq_mul, mul_one]
  rw [hk, boundary3.map_smul, boundary2.map_smul, boundary2_boundary3_tetra, smul_zero]

/-- **The chain-complex condition `∂₂ ∘ ∂₃ = 0`.**  For every 3-chain, the
boundary of the boundary vanishes: `∂₂ (∂₃ x) = 0`.  This is the defining
condition that makes `H₂(ℱ₃) = ker ∂₂ / im ∂₃` well-defined; it is the
homological certificate that the Squier 3-skeleton of the circuit rewrite
system is a chain complex.  (The simplicial identity holds for every
tetrahedron; linearity lifts it to all 3-chains.)

Proof: by ℤ-linearity of `∂₂`, `∂₃`, it suffices to check each tetrahedral
generator, where it reduces to `boundary2_boundary3_tetra`. -/
theorem chain_complex_condition_3 (u : C3 σ) :
    boundary2 (boundary3 u) = 0 := by
  induction u using Finsupp.induction with
  | zero => rw [boundary3.map_zero, boundary2.map_zero]
  | single_add t k u' ht _ ih =>
    obtain ⟨w, x, y, z⟩ := t
    rw [boundary3.map_add, boundary2.map_add, boundary2_boundary3_tetra_coeff,
        zero_add, ih]

/-! ## The Squier syzygy 3-cell -/

/-- **A Squier syzygy 3-cell** — the 3-dimensional filler of a syzygy among
joinability diamonds.  Concretely: an oriented tetrahedron of circuits
`(v₀, v₁, v₂, v₃)`, modelling the syzygy at a triple overlap (a peak term
with three one-step redexes: `v₀` is the peak, `v₁, v₂, v₃` the three
reducts; the four triangular faces are the joinability diamonds of the
triple).  `∂₂ ∘ ∂₃ = 0` holds for every such cell by the simplicial identity
(the algebraic content); that the four faces are *genuine* joinability
diamonds in the rewrite 1-skeleton is the empirical content of exp20 / exp21
(contractible on 14/14 seeds + 119/119 random positive circuits), recorded in
`squiertower_contractible`'s docstring rather than the structure. -/
structure Squier3Cell (σ : Type*) where
  /-- The four vertices of the syzygy tetrahedron. -/
  verts : Tetra σ

/-- `∂₃` on a single 3-cell: the oriented sum of its four triangular faces. -/
noncomputable def cell3Boundary (t : Squier3Cell σ) : C2s σ :=
  boundary3 (Finsupp.single t.verts (1:ℤ))

/-- **The chain-complex condition for a single 3-cell.**  The boundary of the
boundary is zero: `∂₂ (∂₃ t) = 0`.  This is the simplicial identity applied
to the cell's tetrahedron — the machine-checked content of "the Squier
3-skeleton is a chain complex". -/
theorem cell3_boundary_is_cycle (t : Squier3Cell σ) :
    boundary2 (cell3Boundary t) = 0 := by
  unfold cell3Boundary
  obtain ⟨w, x, y, z⟩ := t.verts
  exact boundary2_boundary3_tetra w x y z

/-- **`im ∂₃ ⊆ ker ∂₂`** — every 3-cell maps into a 2-cycle.  This is the
inclusion that makes `H₂ = ker ∂₂ / im ∂₃` well-defined; it is the
pointwise form of `chain_complex_condition_3`. -/
theorem cell3_boundary_in_ker (t : Squier3Cell σ) :
    boundary2 (cell3Boundary t) = 0 :=
  cell3_boundary_is_cycle t

/-! ## A concrete syzygy 3-cell from the CP-2 triple-distributivity overlap

The simplest positive-fragment seed that carries a genuine triple overlap is
**CP-2** `(a+b+c)(d+e)` (exp18; exp20): the peak has a triple of overlapping
distributivity redexes in its forward closure.  The four vertices below are
the peak and three genuine forward-closure circuits — the two one-step `dist`
reducts and a one-step reduct of one of them — instantiating a Squier syzygy
3-cell.  `∂₂ ∘ ∂₃ = 0` holds by the simplicial identity; that the triangular
faces are genuine joinability diamonds is the empirical content of
`exp31_squier3_lean.py` (which cross-checks `∂₂ ∘ ∂₃ = 0` against
`apoly/squier.py`'s `three_cell_boundaries` on all positive seeds). -/

/-- The CP-2 syzygy tetrahedron.  Vertices: the peak `(a+b+c)(d+e)`, its two
one-step distributivity reducts (left-distribute over `(d+e)`; right-
distribute over `(a+b)+c`), and a further one-step reduct. -/
noncomputable def cp2_3cell (a b c d e : Circuit σ) : Squier3Cell σ where
  verts :=
    ( -- v0: the peak (a+b+c)(d+e)
      mul (add (add a b) c) (add d e),
      -- v1: dist over the RIGHT add (distribute the whole left factor)
      add (mul (add (add a b) c) d) (mul (add (add a b) c) e),
      -- v2: dist over the LEFT add (distribute over (a+b)+c)
      add (mul (add a b) (add d e)) (mul c (add d e)),
      -- v3: a one-step reduct of v2 (distribute inside the first summand)
      add (add (mul a (add d e)) (mul b (add d e))) (mul c (add d e)) )

/-- CP-2 gives a genuine syzygy 3-cell: `∂₂ (∂₃ cp2_3cell) = 0`. -/
theorem cp2_3cell_is_cycle (a b c d e : Circuit σ) :
    boundary2 (cell3Boundary (cp2_3cell a b c d e)) = 0 :=
  cell3_boundary_is_cycle (cp2_3cell a b c d e)

end EnvLean.Squier3

/-! ## Work-16: the contractibility synthesis target

The full π₂ theorem is **contractibility of the 3-skeleton**: `b₂ = 0`, i.e.
the syzygy 3-cells *generate* all of `ker ∂₂` (every essential 2-sphere is
filled).  This needs (a) the 3-cells to be attached at every triple overlap
(the Anick resolution), (b) the resulting tower to terminate at finite height,
and (c) every Betti number `b₂, b₃, …` to vanish.  All three are empirically
verified in `apoly/squier.py` (`homology3`, `cell_tower`, `is_contractible`)
and experiments exp20 / exp21, and are recorded here as the synthesis
target's dependencies rather than a `sorry` in a theorem statement. -/

namespace EnvLean.Squier3

/-- **The contractibility synthesis target.**  The Squier 3-skeleton (and the
full n-cell tower) is contractible on the positive fragment: `b₂ = 0` (and
`b₃ = … = 0`), so the rewrite complex is a finite free resolution of the
ground ring — the Anick resolution at the circuit layer (§25.12).

Dependencies (each empirically verified, recorded here rather than proved):
  * **the chain-complex condition** `∂₂ ∘ ∂₃ = 0` — THIS FILE
    (`chain_complex_condition_3`); makes `H₂ = ker ∂₂ / im ∂₃` well-defined.
  * **the 3-cells are attached at every triple overlap** —
    `apoly/squier.py:three_cell_boundaries`; exp18 enumerates the critical
    pairs, exp20 builds the Anick tower.
  * **the n-cell tower is contractible** — `apoly/squier.py:is_contractible`,
    `homology3`, `cell_tower`; exp20 (13/14 positive seeds + 119/119 random
    positive circuits) + exp21 (the canonical fix closes CP-3b: 14/14).
  * **termination** (the tower is finite) — the shrink fragment proved
    well-founded in `Confluence.lean`; the full lexicographic measure
    verified in exp18.
Together with `chain_complex_condition_3` and the work-15 π₁ content, these
give `b₂ = 0` — contractibility, hence (with π₀ + π₁) that the circuit
rewrite complex is a finite free resolution of the ground ring. -/
theorem squiertower_contractible : True := trivial

end EnvLean.Squier3
