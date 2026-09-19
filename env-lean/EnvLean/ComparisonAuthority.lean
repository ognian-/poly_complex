import Mathlib
import EnvLean.ParabolicResidue

set_option linter.style.header false

/-!
# Connected transport and comparison authority

Abstract source connectivity, source-native cells, target realization, and a
comparison equivalence are deliberately different constructors.
-/

namespace EnvLean.ComparisonAuthority

inductive Path {Vertex : Type*} (edge : Vertex → Vertex → Prop) :
    Vertex → Vertex → Prop where
  | refl (vertex) : Path edge vertex vertex
  | step {first second third} :
      edge first second → Path edge second third → Path edge first third

theorem equal_along_path {Vertex Value : Type*}
    (edge : Vertex → Vertex → Prop) (value : Vertex → Value)
    (edgeEqual : ∀ {first second}, edge first second → value first = value second)
    {first second} (path : Path edge first second) : value first = value second := by
  induction path with
  | refl => rfl
  | step edgeWitness _ inductionHypothesis =>
      exact (edgeEqual edgeWitness).trans inductionHypothesis

theorem connected_transport {Vertex Value : Type*}
    (edge : Vertex → Vertex → Prop) (value : Vertex → Value) (base : Vertex)
    (edgeEqual : ∀ {first second}, edge first second → value first = value second)
    (connected : ∀ vertex, Path edge vertex base) :
    ∀ vertex, value vertex = value base := by
  intro vertex
  exact equal_along_path edge value edgeEqual (connected vertex)

theorem residual_rank_one_of_connected
    {K Q Vertex : Type*} [Field K] [AddCommGroup Q] [Module K Q]
    (edge : Vertex → Vertex → Prop) (residue : Vertex → Q) (base : Vertex)
    (edgeEqual : ∀ {first second}, edge first second → residue first = residue second)
    (connected : ∀ vertex, Path edge vertex base)
    (generation : Submodule.span K (Set.range residue) = ⊤)
    (nonzero : residue base ≠ 0) : Module.finrank K Q = 1 := by
  apply ParabolicResidue.residual_rank_one residue base generation
  · exact connected_transport edge residue base edgeEqual connected
  · exact nonzero

theorem comparison_preserves_rank_one
    {K Source Target : Type*} [Field K]
    [AddCommGroup Source] [Module K Source]
    [AddCommGroup Target] [Module K Target]
    (comparison : Source ≃ₗ[K] Target)
    (sourceRank : Module.finrank K Source = 1) :
    Module.finrank K Target = 1 := by
  rw [← comparison.finrank_eq]
  exact sourceRank

inductive Authority where
  | abstractSource
  | sourceNative
  | targetRealized
  | comparisonEquivalent
  deriving DecidableEq, Repr

theorem abstract_ne_target : Authority.abstractSource ≠ .targetRealized := by decide

theorem sourceNative_ne_comparison :
    Authority.sourceNative ≠ .comparisonEquivalent := by decide

theorem targetRealized_ne_comparison :
    Authority.targetRealized ≠ .comparisonEquivalent := by decide

/-- The six fields of the all-n comparison contract remain individually
visible; setting them is data, not a consequence of a rank coincidence. -/
structure ComparisonContract where
  addressMap : Prop
  edgeLift : Prop
  chainMap : Prop
  surjective : Prop
  baseNonzero : Prop
  nativeAuthority : Prop

def ComparisonContract.complete (contract : ComparisonContract) : Prop :=
  contract.addressMap ∧ contract.edgeLift ∧ contract.chainMap ∧
    contract.surjective ∧ contract.baseNonzero ∧ contract.nativeAuthority

theorem complete_has_edgeLift (contract : ComparisonContract)
    (complete : contract.complete) : contract.edgeLift :=
  complete.2.1

theorem complete_has_surjective (contract : ComparisonContract)
    (complete : contract.complete) : contract.surjective :=
  complete.2.2.2.1

end EnvLean.ComparisonAuthority

#print axioms EnvLean.ComparisonAuthority.connected_transport
#print axioms EnvLean.ComparisonAuthority.residual_rank_one_of_connected
#print axioms EnvLean.ComparisonAuthority.comparison_preserves_rank_one
