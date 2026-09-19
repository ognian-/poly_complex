import EnvLean.FiniteGraphChain

set_option linter.style.header false

/-!
# Rooted path certificates for finite quiver chains

`FiniteGraphChain.ConnectedChainCertificate` is deliberately algebraic.  This
module gives it a concrete combinatorial constructor: one oriented edge-chain
from a fixed root to every vertex.  The construction is valid for quivers
with loops and parallel addressed edge occurrences and never infers
connectedness from cardinalities.
-/

namespace EnvLean.RootedPathCertificate

open EnvLean.FiniteGraphChain

universe uK uV uE

variable {K : Type uK} [Field K]
variable {Vertex : Type uV} {Edge : Type uE}

/-- A chosen edge-chain from one root to every vertex, certified by its
boundary.  Paths may use either orientation and need not be simple. -/
structure RootedPathData (graph : FiniteQuiver Vertex Edge) where
  root : Vertex
  path : Vertex → Chains (K := K) Edge
  boundary_path : ∀ vertex,
    boundary (K := K) graph (path vertex) =
      Finsupp.single vertex 1 - Finsupp.single root 1

namespace RootedPathData

variable {graph : FiniteQuiver Vertex Edge}

/-- Linear extension of the selected vertex paths. -/
noncomputable def pathLinear (data : RootedPathData (K := K) graph) :
    Chains (K := K) Vertex →ₗ[K] Chains (K := K) Edge :=
  Finsupp.lift (Chains (K := K) Edge) K Vertex data.path

/-- Boundary of a linear combination of rooted paths. -/
theorem boundary_pathLinear (data : RootedPathData (K := K) graph)
    (chain : Chains (K := K) Vertex) :
    boundary (K := K) graph (data.pathLinear chain) =
      chain - Finsupp.single data.root
        (augmentation (K := K) (Vertex := Vertex) chain) := by
  induction chain using Finsupp.induction with
  | zero => simp [pathLinear]
  | single_add vertex coefficient rest vertex_not_mem coefficient_ne_zero inductionHypothesis =>
      rw [map_add, map_add, inductionHypothesis]
      rw [show data.pathLinear (Finsupp.single vertex coefficient) =
          coefficient • data.path vertex by simp [pathLinear]]
      rw [map_smul, data.boundary_path]
      rw [map_add]
      simp only [augmentation_single, smul_sub, Finsupp.smul_single,
        smul_eq_mul, mul_one, Finsupp.single_add]
      module

/-- A rooted path family supplies the algebraic connected-chain certificate
used by the graph-rank and mapping-cone kernels. -/
noncomputable def connectedChainCertificate
    (data : RootedPathData (K := K) graph) :
    ConnectedChainCertificate (K := K) graph where
  root := data.root
  lift := data.pathLinear.comp
    (LinearMap.ker (augmentation (K := K) (Vertex := Vertex))).subtype
  boundary_lift := by
    apply LinearMap.ext
    intro chain
    simp only [LinearMap.comp_apply]
    rw [data.boundary_pathLinear]
    have zeroAugmentation :
        augmentation (K := K) (Vertex := Vertex)
            ((LinearMap.ker (augmentation (K := K) (Vertex := Vertex))).subtype chain) = 0 :=
      chain.property
    rw [zeroAugmentation]
    simp

end RootedPathData

end EnvLean.RootedPathCertificate
