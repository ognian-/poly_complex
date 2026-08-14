import Mathlib
import EnvLean.CircuitRewrite
import EnvLean.Confluence
import EnvLean.Squier

set_option linter.style.header false

/-! # Work-16: ambient simplicial chains (historically called a Squier 3-skeleton)

**Audit-2 correction (stage 39).**  This file does **not** construct the
Squier 3-skeleton, prove a π₂ theorem, prove contractibility, or construct an
Anick resolution.  The earlier work-16 description is retracted.

The exact formal object is the ordinary simplicial boundary on the complete
ambient vertex set of all circuits.  `C2s σ` is free on every circuit triple
and `C3 σ` is free on every circuit quadruple.  Neither group is restricted
to rewrite occurrences, joinability faces, or triple-overlap syzygies.
Likewise `Squier3Cell` stores only a quadruple of vertices; it has no proof
that its edges are rewrites or its faces are typed parallel-path 2-cells.

The machine-checked result `boundary2 (boundary3 x) = 0` is the universal
integral simplicial identity `∂² = 0`.  It is correct, but by itself says
nothing about whether the chosen generators occur in the rewrite polygraph,
whether they generate `ker ∂₂`, or whether any rewrite complex is
2-connected/contractible.

The Python redex-subset construction is also only an ambient combinatorial
approximation: subsets of available reduct endpoints are not automatically
polygraphic cells or an Anick resolution.  Vanishing finite-field Betti
numbers on finite samples are evidence about that approximation, not a
contractibility theorem.  Work 47 removes the former
`squiertower_contractible : True` theorem from the trusted proposition surface
and retains that name only as a deprecated `Unit` marker. -/

namespace EnvLean.Squier3

open EnvLean.CircuitRewrite EnvLean.Squier EnvLean.Confluence
open Circuit

variable {σ : Type*} [DecidableEq (Circuit σ)]

/-! ## Oriented simplices and the simplicial chain groups -/

/-- An oriented 2-simplex (triangle) of circuits. -/
abbrev Triangle (σ : Type*) := Circuit σ × Circuit σ × Circuit σ

/-- An oriented 3-simplex (tetrahedron) of circuits. -/
abbrev Tetra (σ : Type*) := Circuit σ × Circuit σ × Circuit σ × Circuit σ

/-- **Ambient simplicial 2-chains** — the free abelian group on every ordered
triple of circuits, with no rewrite-validity predicate. -/
abbrev C2s (σ : Type*) := Triangle σ →₀ ℤ

/-- **Ambient 3-chains** — the free abelian group on every ordered quadruple
of circuits, with no triple-overlap or face-validity predicate. -/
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

/-- **An ambient simplicial triangle is a 1-cycle.**  `∂₁ (∂₂ Δ) = 0`.
This is the same endpoint-cancellation pattern as work-15's
`closed_walk_is_cycle`; here it applies to every circuit triple, independently
of whether any edge is a rewrite occurrence. -/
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

/-- **The ambient simplicial identity in dimension 3.**  For every oriented tetrahedron
`(w,x,y,z)`, `∂₂ (∂₃ [w,x,y,z]) = 0`.  The boundary of the tetrahedron's
boundary vanishes: each of the six oriented edges is shared by exactly two of
the four triangular faces with opposite induced orientations, so the
contributions cancel pairwise.  This field-free ℤ identity is independent
of the rewrite relation and is not a π₂ or coherence result.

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

/-- **The ambient chain-complex condition `∂₂ ∘ ∂₃ = 0`.**  For every
3-chain, the boundary of the boundary vanishes.  Since the generators are all
circuit tuples, this is not a certificate for a rewrite/Squier subcomplex.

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

/-! ## Historically named 3-cell wrapper -/

/-- A wrapper around an arbitrary circuit tetrahedron, retained under the
historical name `Squier3Cell` for API compatibility.  It stores no rewrite,
parallel-path, face-validity, or triple-overlap evidence, so an inhabitant is
not by itself a polygraphic syzygy 3-cell. -/
structure Squier3Cell (σ : Type*) where
  /-- The four vertices of the ambient tetrahedron. -/
  verts : Tetra σ

/-- `∂₃` on a single 3-cell: the oriented sum of its four triangular faces. -/
noncomputable def cell3Boundary (t : Squier3Cell σ) : C2s σ :=
  boundary3 (Finsupp.single t.verts (1:ℤ))

/-- The boundary of the wrapped tetrahedron is an ambient 2-cycle, by the
universal simplicial identity.  No rewrite-validity property is used. -/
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

/-! ## A CP-2-labelled circuit tetrahedron

The tuple below is motivated by circuits in the forward closure of the CP-2
example.  Its type does not prove those reachability claims and does not make
its four faces joinability diamonds.  The associated cycle theorem is only
the ambient simplicial identity. -/

/-- The CP-2-labelled tetrahedron.  Vertices: the peak `(a+b+c)(d+e)`, its two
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

/-- The CP-2-labelled tetrahedron has simplicial boundary squared zero. -/
theorem cp2_3cell_is_cycle (a b c d e : Circuit σ) :
    boundary2 (cell3Boundary (cp2_3cell a b c d e)) = 0 :=
  cell3_boundary_is_cycle (cp2_3cell a b c d e)

end EnvLean.Squier3

/-! ## Work-16 compatibility sentinel

The former contractibility/Anick-resolution claim is retracted.  The Python
tower uses subsets of finite redex/reduct data, not proved polygraphic cells,
and finite-field Betti computations on samples cannot establish topological
contractibility. -/

namespace EnvLean.Squier3

/-- Deprecated non-propositional marker for the former
`squiertower_contractible : True` sentinel.  The vacuous theorem has been
removed; this `Unit` value preserves name discovery but proves no
contractibility, vanishing homology, π₂, coherence, FDT, or Anick result. -/
@[deprecated
  "Vacuous True marker; use the scoped simplicial boundary theorems."
  (since := "2026-08-14")]
def squiertower_contractible : Unit := ()

end EnvLean.Squier3
