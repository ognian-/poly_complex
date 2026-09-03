import Mathlib.Tactic

set_option linter.style.header false

/-!
# Work 933: formal spine for the semantic ComparisonNerve

This file formalizes finite algebraic consequences of Theory 61: comparison
boundaries, residual bookkeeping and naturality, relative-degree repair,
observer/stabilizer shadows, signed totalization, split-cover counts, and a
derived-limit warning.  It does not formalize infinity-categories, perfectoid
spaces, solid modules, analytic EML branches, or v-hyperdescent.
-/

namespace EnvLean.SemanticComparisonNerve

section ComparisonBoundaries

variable {R : Type*} [AddCommGroup R]

def comparisonBoundary (left right : R) : R := right - left

theorem comparisonBoundary_self (value : R) :
    comparisonBoundary value value = 0 := by
  simp [comparisonBoundary]

theorem comparisonBoundary_compose (a b c : R) :
    comparisonBoundary a b + comparisonBoundary b c =
      comparisonBoundary a c := by
  simp [comparisonBoundary]

theorem comparisonBoundary_triangle (a b c : R) :
    comparisonBoundary b c - comparisonBoundary a c +
      comparisonBoundary a b = 0 := by
  simp [comparisonBoundary]

theorem equal_target_is_not_comparison_data (a b : R) (h : a = b) :
    comparisonBoundary a b = 0 := by
  simp [comparisonBoundary, h]

end ComparisonBoundaries

section CodiscreteCounts

def codiscreteSimplexCount (fibreSize degree : ℕ) : ℕ :=
  fibreSize ^ (degree + 1)

theorem codiscrete_degree_zero (fibreSize : ℕ) :
    codiscreteSimplexCount fibreSize 0 = fibreSize := by
  simp [codiscreteSimplexCount]

theorem codiscrete_degree_one (fibreSize : ℕ) :
    codiscreteSimplexCount fibreSize 1 = fibreSize ^ 2 := by
  simp [codiscreteSimplexCount]

theorem empty_fibre_has_no_simplices (degree : ℕ) :
    codiscreteSimplexCount 0 degree = 0 := by
  simp [codiscreteSimplexCount]

theorem singleton_fibre_is_degreewise_singleton (degree : ℕ) :
    codiscreteSimplexCount 1 degree = 1 := by
  simp [codiscreteSimplexCount]

theorem split_cover_degree_two (arity : ℕ) :
    codiscreteSimplexCount arity 2 = arity ^ 3 := by
  simp [codiscreteSimplexCount]

end CodiscreteCounts

section ResidualCalculus

variable {R : Type*} [AddCommGroup R]

structure ResidualPacket (R : Type*) [AddCommGroup R] where
  semantic : R
  total : R
  coverage : R

def ResidualPacket.balanced (packet : ResidualPacket R) : Prop :=
  packet.total = packet.semantic + packet.coverage

theorem total_of_balanced (packet : ResidualPacket R) (h : packet.balanced) :
    packet.total = packet.semantic + packet.coverage := h

theorem semantic_of_balanced (packet : ResidualPacket R) (h : packet.balanced) :
    packet.semantic = packet.total - packet.coverage := by
  rw [h]
  simp

theorem coverage_of_balanced (packet : ResidualPacket R) (h : packet.balanced) :
    packet.coverage = packet.total - packet.semantic := by
  rw [h]
  simp

theorem zero_coverage_identifies_total (packet : ResidualPacket R)
    (h : packet.balanced) (zeroCoverage : packet.coverage = 0) :
    packet.total = packet.semantic := by
  rw [h, zeroCoverage]
  simp

theorem zero_semantic_identifies_total (packet : ResidualPacket R)
    (h : packet.balanced) (zeroSemantic : packet.semantic = 0) :
    packet.total = packet.coverage := by
  rw [h, zeroSemantic]
  simp

end ResidualCalculus

section NaturalResidualTransport

variable {R : Type*} [CommRing R]

structure ScalarComparisonDiagram (R : Type*) [CommRing R] where
  first : R
  second : R

def ScalarComparisonDiagram.composite (diagram : ScalarComparisonDiagram R) : R :=
  diagram.second * diagram.first

structure ScalarDiagramMap (source target : ScalarComparisonDiagram R) where
  onA : R
  onB : R
  onC : R
  leftSquare : onB * source.first = target.first * onA
  rightSquare : onC * source.second = target.second * onB

theorem semantic_residual_map_natural
    {source target : ScalarComparisonDiagram R}
    (morphism : ScalarDiagramMap source target) :
    morphism.onB * source.first = target.first * morphism.onA :=
  morphism.leftSquare

theorem coverage_residual_map_natural
    {source target : ScalarComparisonDiagram R}
    (morphism : ScalarDiagramMap source target) :
    morphism.onC * source.second = target.second * morphism.onB :=
  morphism.rightSquare

theorem total_residual_map_natural
    {source target : ScalarComparisonDiagram R}
    (morphism : ScalarDiagramMap source target) :
    morphism.onC * source.composite =
      target.composite * morphism.onA := by
  simp [ScalarComparisonDiagram.composite]
  calc
    morphism.onC * (source.second * source.first) =
        (morphism.onC * source.second) * source.first := by ring
    _ = (target.second * morphism.onB) * source.first := by
      rw [morphism.rightSquare]
    _ = target.second * (target.first * morphism.onA) := by
      rw [mul_assoc, morphism.leftSquare]
    _ = (target.second * target.first) * morphism.onA := by ring

end NaturalResidualTransport

section RelativeCellRepair

inductive RelativeLayer where
  | target
  | witness
  | comparison
  | relation
  | higherCoherence
  deriving DecidableEq

theorem relative_layers_are_distinct :
    RelativeLayer.target ≠ RelativeLayer.witness ∧
      RelativeLayer.witness ≠ RelativeLayer.comparison ∧
      RelativeLayer.comparison ≠ RelativeLayer.relation ∧
      RelativeLayer.relation ≠ RelativeLayer.higherCoherence := by
  decide

def repairDegree (obstructionDegree : ℕ) : ℕ := obstructionDegree + 1

theorem repair_is_one_relative_degree_higher (degree : ℕ) :
    repairDegree degree = degree + 1 := rfl

theorem repair_degree_strict (degree : ℕ) :
    degree < repairDegree degree := by
  simp [repairDegree]

variable {F : Type*} [Field F]

theorem attach_boundary_kills_one_dimensional_class
    (cycle scale : F) (scaleNonzero : scale ≠ 0) :
    ∃ coefficient : F, coefficient * (scale * cycle) = cycle := by
  refine ⟨scale⁻¹, ?_⟩
  field_simp

theorem zero_scale_cannot_hit_nonzero_class
    (cycle : F) (cycleNonzero : cycle ≠ 0) :
    ¬ ∃ coefficient : F, coefficient * (0 * cycle) = cycle := by
  rintro ⟨coefficient, equality⟩
  have cycleZero : cycle = 0 := by
    simpa using equality.symm
  exact cycleNonzero cycleZero

end RelativeCellRepair

section OntologyAndObservers

inductive ComparisonChart where
  | directedCategory
  | invertibleGroupoid
  | higherMappingSpace
  | partialIncidence
  deriving DecidableEq

theorem comparison_charts_not_definitionally_identical :
    ComparisonChart.directedCategory ≠ ComparisonChart.invertibleGroupoid ∧
      ComparisonChart.invertibleGroupoid ≠ ComparisonChart.higherMappingSpace ∧
      ComparisonChart.higherMappingSpace ≠ ComparisonChart.partialIncidence := by
  decide

inductive Observer where
  | scalarValue
  | branch
  | retainedPath
  | factorProduct
  | factorPresentation
  deriving DecidableEq

theorem observer_quotients_are_typed :
    Observer.scalarValue ≠ Observer.retainedPath ∧
      Observer.factorProduct ≠ Observer.factorPresentation := by
  decide

def discreteReducedH0 (objects : ℕ) : ℕ := objects - 1

theorem discrete_two_has_component_defect :
    discreteReducedH0 2 = 1 := by
  decide

theorem discrete_nonempty_formula (objects : ℕ) (h : 0 < objects) :
    discreteReducedH0 objects + 1 = objects := by
  simp [discreteReducedH0, Nat.sub_add_cancel h]

end OntologyAndObservers

section FactorizationShadow

variable {R : Type*} [CommRing R]

def factorPairData (left right : R) : R × R :=
  (left * right, left + right)

theorem factor_pair_swap_invariant (left right : R) :
    factorPairData left right = factorPairData right left := by
  simp [factorPairData, mul_comm, add_comm]

omit [CommRing R] in
theorem repeated_pair_fixed_by_swap (root : R) :
    (root, root) = ((root, root).2, (root, root).1) := by
  rfl

omit [CommRing R] in
theorem distinct_pair_not_fixed_by_swap (left right : R) (h : left ≠ right) :
    (left, right) ≠ (right, left) := by
  intro equality
  exact h (congrArg Prod.fst equality)

end FactorizationShadow

section BranchIndexShadow

def branchShift (branch : ℤ) : ℤ := -2 * branch

theorem branch_shift_zero : branchShift 0 = 0 := by
  norm_num [branchShift]

theorem branch_shift_additive (left right : ℤ) :
    branchShift (left + right) = branchShift left + branchShift right := by
  simp [branchShift]
  ring

theorem adjacent_branch_shift (branch : ℤ) :
    branchShift (branch + 1) - branchShift branch = -2 := by
  simp [branchShift]
  ring

end BranchIndexShadow

section SignedTotalization

variable {R : Type*} [Ring R]

theorem koszul_mixed_terms_cancel (horizontalVertical : R) :
    horizontalVertical - horizontalVertical = 0 := by
  simp

theorem unsigned_mixed_terms_double (horizontalVertical : R) :
    horizontalVertical + horizontalVertical = 2 * horizontalVertical := by
  exact (two_mul horizontalVertical).symm

theorem characteristic_two_can_hide_missing_sign :
    (1 : ZMod 2) + 1 = 0 := by
  decide

theorem odd_characteristic_detects_missing_sign :
    (1 : ZMod 3) + 1 ≠ 0 := by
  decide

end SignedTotalization

section BaseChange

structure PullbackWitness {W S T : Type*} (w : W → T) (s : S → T) where
  witness : W
  base : S
  compatible : w witness = s base

theorem pullback_witness_has_common_target
    {W S T : Type*} {w : W → T} {s : S → T}
    (point : PullbackWitness w s) :
    w point.witness = s point.base := point.compatible

theorem tuple_projection_commutes_with_deletion
    {W V : Type*} (mapWitness : W → V) (head : W) (tail : List W) :
    List.map mapWitness (head :: tail).tail =
      (List.map mapWitness (head :: tail)).tail := by
  simp

end BaseChange

section DerivedLimitWarning

def tail (depth : ℕ) : Set ℕ := {index | depth ≤ index}

theorem every_tail_nonempty (depth : ℕ) : (tail depth).Nonempty := by
  exact ⟨depth, by simp [tail]⟩

theorem tails_are_nested (left right : ℕ) (h : left ≤ right) :
    tail right ⊆ tail left := by
  intro index membership
  exact le_trans h membership

theorem no_finite_index_lies_in_every_tail :
    ¬ ∃ index : ℕ, ∀ depth : ℕ, index ∈ tail depth := by
  rintro ⟨index, membership⟩
  have impossible := membership (index + 1)
  simp [tail] at impossible

def finiteTailSupport (horizon : ℕ) : Finset ℕ := Finset.range (horizon + 1)

theorem finite_tail_support_cardinality (horizon : ℕ) :
    (finiteTailSupport horizon).card = horizon + 1 := by
  simp [finiteTailSupport]

theorem finite_support_sizes_unbounded (bound : ℕ) :
    ∃ horizon : ℕ, bound < (finiteTailSupport horizon).card := by
  refine ⟨bound, ?_⟩
  simp [finiteTailSupport]

end DerivedLimitWarning

section SourceBoundaries

inductive ProofAuthority where
  | localFiniteProof
  | formalLeanShadow
  | sourcedStableTheorem
  | sourcedPerfectoidTheorem
  | openSemanticRealization
  deriving DecidableEq

theorem proof_authorities_remain_distinct :
    ProofAuthority.localFiniteProof ≠ ProofAuthority.sourcedStableTheorem ∧
      ProofAuthority.formalLeanShadow ≠ ProofAuthority.sourcedPerfectoidTheorem ∧
      ProofAuthority.sourcedPerfectoidTheorem ≠ ProofAuthority.openSemanticRealization := by
  decide

end SourceBoundaries

end EnvLean.SemanticComparisonNerve
