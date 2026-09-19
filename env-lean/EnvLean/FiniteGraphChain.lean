import Mathlib

set_option linter.style.header false
set_option linter.checkUnivs false

/-!
# Finite graph chain spaces

This file supplies the reusable linear-algebra kernel needed by the
Theory-202 `K₇/TL₆` comparison.  Edges are addressed and oriented; parallel
edges and loops are permitted.  No topological meaning is inferred merely
from a cardinality calculation.

The central object is the two-term incidence complex

`K[Edge] --boundary--> K[Vertex]`.

`ConnectedChainCertificate` is deliberately algebraic.  It records a linear
choice of paths which fills every augmentation-zero vertex chain.  An
ordinary connected spanning tree produces such a certificate, but consumers
may also provide it directly for occurrence-typed relation graphs.
-/

namespace EnvLean.FiniteGraphChain

universe uK uV uE

/-- A finite quiver carrier.  Finiteness is supplied by typeclass arguments
when dimensions are considered. -/
structure FiniteQuiver (Vertex : Type uV) (Edge : Type uE) where
  src : Edge → Vertex
  tgt : Edge → Vertex

variable {K : Type uK} {Vertex : Type uV} {Edge : Type uE}
variable [Field K]

/-- Finite formal chains on an addressed basis. -/
abbrev Chains (Index : Type*) := Index →₀ K

/-- The oriented incidence boundary, sending an edge to target minus source. -/
noncomputable def boundary (graph : FiniteQuiver Vertex Edge) :
    Chains (K := K) Edge →ₗ[K] Chains (K := K) Vertex :=
  Finsupp.lift (Chains (K := K) Vertex) K Edge fun edge =>
    Finsupp.single (graph.tgt edge) 1 - Finsupp.single (graph.src edge) 1

@[simp] theorem boundary_single (graph : FiniteQuiver Vertex Edge)
    (edge : Edge) (coefficient : K) :
    boundary (K := K) graph (Finsupp.single edge coefficient) =
      Finsupp.single (graph.tgt edge) coefficient -
        Finsupp.single (graph.src edge) coefficient := by
  change (Finsupp.lift (Chains (K := K) Vertex) K Edge _) _ = _
  rw [Finsupp.lift_apply, Finsupp.sum_single_index]
  · simp only [smul_sub, Finsupp.smul_single, smul_eq_mul, mul_one]
  · simp

/-- The degree-one graph homology, since a graph has no declared two-cells. -/
noncomputable abbrev CycleSpace (graph : FiniteQuiver Vertex Edge) :
    Submodule K (Chains (K := K) Edge) :=
  LinearMap.ker (boundary (K := K) graph)

/-- Sum of all coefficients of a vertex chain. -/
noncomputable def augmentation :
    Chains (K := K) Vertex →ₗ[K] K :=
  Finsupp.lsum K fun _ : Vertex => LinearMap.id

@[simp] theorem augmentation_single (vertex : Vertex) (coefficient : K) :
    augmentation (K := K) (Vertex := Vertex)
        (Finsupp.single vertex coefficient) = coefficient := by
  simp [augmentation]

/-- Every incidence boundary has total coefficient zero. -/
theorem augmentation_boundary (graph : FiniteQuiver Vertex Edge)
    (chain : Chains (K := K) Edge) :
    augmentation (K := K) (Vertex := Vertex)
        (boundary (K := K) graph chain) = 0 := by
  induction chain using Finsupp.induction with
  | zero => simp
  | single_add edge coefficient rest edge_not_mem _coefficient_ne_zero inductionHypothesis =>
      rw [map_add, map_add, inductionHypothesis, add_zero]
      simp [boundary_single]

/-- Incidence boundaries lie in the augmentation kernel. -/
theorem boundary_range_le_augmentation_ker
    (graph : FiniteQuiver Vertex Edge) :
    LinearMap.range (boundary (K := K) graph) ≤
      LinearMap.ker (augmentation (K := K) (Vertex := Vertex)) := by
  rintro chain ⟨edgeChain, rfl⟩
  exact LinearMap.mem_ker.mpr (augmentation_boundary graph edgeChain)

/--
An algebraic connectedness certificate: every augmentation-zero vertex chain
has a chosen edge-chain lift.  A rooted spanning tree gives this data.
-/
structure ConnectedChainCertificate (graph : FiniteQuiver Vertex Edge) where
  root : Vertex
  lift : LinearMap.ker (augmentation (K := K) (Vertex := Vertex)) →ₗ[K]
    Chains (K := K) Edge
  boundary_lift :
    (boundary (K := K) graph).comp lift =
      (LinearMap.ker (augmentation (K := K) (Vertex := Vertex))).subtype

/-- A connectedness certificate identifies incidence boundaries with the
augmentation-zero hyperplane. -/
theorem boundary_range_eq_augmentation_ker
    (graph : FiniteQuiver Vertex Edge)
    (certificate : ConnectedChainCertificate (K := K) graph) :
    LinearMap.range (boundary (K := K) graph) =
      LinearMap.ker (augmentation (K := K) (Vertex := Vertex)) := by
  apply le_antisymm
  · exact boundary_range_le_augmentation_ker graph
  · intro chain chain_mem
    refine LinearMap.mem_range.mpr ⟨certificate.lift ⟨chain, chain_mem⟩, ?_⟩
    have equality := LinearMap.congr_fun certificate.boundary_lift ⟨chain, chain_mem⟩
    exact equality

/-- The augmentation is onto as soon as a vertex is exhibited. -/
theorem augmentation_surjective (root : Vertex) :
    Function.Surjective (augmentation (K := K) (Vertex := Vertex)) := by
  intro coefficient
  exact ⟨Finsupp.single root coefficient, augmentation_single root coefficient⟩

/-- Dimension of a finite addressed chain space. -/
theorem finrank_chains (Index : Type*) [Fintype Index] :
    Module.finrank K (Chains (K := K) Index) = Fintype.card Index := by
  change Module.finrank K (Index →₀ K) = Fintype.card Index
  exact Module.finrank_finsupp_self K

/-- Rank-nullity for an arbitrary finite graph incidence map, in an additive
form which avoids truncated subtraction. -/
theorem boundary_rank_add_cycle_rank
    (graph : FiniteQuiver Vertex Edge) [Fintype Edge] :
    Module.finrank K (LinearMap.range (boundary (K := K) graph)) +
        Module.finrank K (CycleSpace (K := K) graph) =
      Fintype.card Edge := by
  simpa [CycleSpace, finrank_chains] using
    (boundary (K := K) graph).finrank_range_add_finrank_ker

/-- The augmentation-zero hyperplane has codimension one. -/
theorem augmentation_ker_add_one
    [Fintype Vertex] (root : Vertex) :
    1 + Module.finrank K
        (LinearMap.ker (augmentation (K := K) (Vertex := Vertex))) =
      Fintype.card Vertex := by
  have rankNullity :=
    (augmentation (K := K) (Vertex := Vertex)).finrank_range_add_finrank_ker
  have range_top :
      LinearMap.range (augmentation (K := K) (Vertex := Vertex)) = ⊤ :=
    LinearMap.range_eq_top.mpr (augmentation_surjective (K := K) root)
  rw [range_top, finrank_top, Module.finrank_self] at rankNullity
  simpa [finrank_chains, add_comm] using rankNullity

/-- The connected graph cycle-rank formula, stated without natural-number
subtraction:

`|Vertex| + b₁ = |Edge| + 1`.
-/
theorem connected_cycle_rank_additive
    (graph : FiniteQuiver Vertex Edge)
    [Fintype Vertex] [Fintype Edge]
    (certificate : ConnectedChainCertificate (K := K) graph) :
    Fintype.card Vertex + Module.finrank K (CycleSpace (K := K) graph) =
      Fintype.card Edge + 1 := by
  have boundaryRank := boundary_rank_add_cycle_rank (K := K) graph
  have augmentationRank := augmentation_ker_add_one (K := K) certificate.root
  rw [boundary_range_eq_augmentation_ker graph certificate] at boundaryRank
  omega

/-- Familiar subtraction form of the connected cycle-rank formula. -/
theorem connected_cycle_rank
    (graph : FiniteQuiver Vertex Edge)
    [Fintype Vertex] [Fintype Edge]
    (certificate : ConnectedChainCertificate (K := K) graph) :
    Module.finrank K (CycleSpace (K := K) graph) =
      Fintype.card Edge + 1 - Fintype.card Vertex := by
  have additive := connected_cycle_rank_additive (K := K) graph certificate
  omega

end EnvLean.FiniteGraphChain
