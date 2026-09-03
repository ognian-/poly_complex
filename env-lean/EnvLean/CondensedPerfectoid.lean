import Mathlib.Tactic

set_option linter.style.header false

/-!
# Work 921: formal spine for higher witness descent

This file proves finite algebraic, simplicial, receipt, slope, and metric
shadows of Theory 60.  It does not formalize perfectoid spaces, condensed or
solid modules, v-hyperdescent, diamonds, Fargues--Fontaine realization, or
the categorical Kähler conjectures.
-/

namespace EnvLean.CondensedPerfectoid

section FiniteWitnessProfile

def fibreAmbiguity (count : ℕ) : ℕ := count - 1

def fibreVoid (count : ℕ) : ℕ := if count = 0 then 1 else 0

theorem fibre_ambiguity_of_positive (count : ℕ) (h : 0 < count) :
    fibreAmbiguity count + 1 = count := by
  unfold fibreAmbiguity
  omega

theorem fibre_void_of_positive (count : ℕ) (h : 0 < count) :
    fibreVoid count = 0 := by
  simp [fibreVoid, Nat.ne_of_gt h]

theorem fibre_void_of_zero : fibreVoid 0 = 1 := by
  simp [fibreVoid]

theorem zero_euler_can_hide_two_defects :
    ((1 : ℤ) - 1 = 0) ∧ fibreAmbiguity 2 = 1 ∧ fibreVoid 0 = 1 := by
  norm_num [fibreAmbiguity, fibreVoid]

theorem cylinder_euler_cancellation (a b c : ℤ) (depth : ℕ) :
    (a ^ depth - c ^ depth) - (b ^ depth - c ^ depth) =
      a ^ depth - b ^ depth := by
  ring

end FiniteWitnessProfile

section ComparisonNerve

def comparisonBoundary (left right : ℤ) : ℤ := right - left

theorem comparison_boundary_composes
    (targetLeft targetRight : ℤ) (h : targetLeft = targetRight) :
    targetRight - targetLeft = 0 := by
  omega

theorem comparison_triangle_relation (a b c : ℤ) :
    comparisonBoundary a b + comparisonBoundary b c =
      comparisonBoundary a c := by
  simp [comparisonBoundary]

theorem comparison_three_face_boundary (a b c : ℤ) :
    comparisonBoundary b c - comparisonBoundary a c +
      comparisonBoundary a b = 0 := by
  simp [comparisonBoundary]

def witnessKernelDim (fibreSize : ℕ) : ℕ := fibreSize - 1

def comparisonBoundaryRank (fibreSize : ℕ) : ℕ := fibreSize - 1

theorem comparison_rank_equals_witness_kernel_dim (fibreSize : ℕ) :
    comparisonBoundaryRank fibreSize = witnessKernelDim fibreSize := by
  rfl

theorem comparison_degree_kills_old_h1 (fibreSize : ℕ) :
    witnessKernelDim fibreSize - comparisonBoundaryRank fibreSize = 0 := by
  simp [witnessKernelDim, comparisonBoundaryRank]

theorem diagonal_comparison_is_top_cycle (value : ℤ) :
    comparisonBoundary value value = 0 := by
  simp [comparisonBoundary]

theorem target_void_survives_comparison_degree (missing : ℕ) :
    missing - 0 = missing := by
  omega

inductive RelativeWitnessDegree where
  | target
  | witness
  | comparison
  | higherCoherence
  deriving DecidableEq

theorem relative_witness_degrees_distinct :
    RelativeWitnessDegree.target ≠ RelativeWitnessDegree.witness ∧
      RelativeWitnessDegree.witness ≠ RelativeWitnessDegree.comparison ∧
      RelativeWitnessDegree.comparison ≠ RelativeWitnessDegree.higherCoherence := by
  decide

end ComparisonNerve

section CechNaturality

theorem projection_deletion_commutes
    {α β : Type*} (projection : α → β) (head : α) (tail : List α) :
    List.map projection (head :: tail).tail =
      (List.map projection (head :: tail)).tail := by
  simp

theorem projection_alternating_pair
    {α β : Type*} (projection : α → β) (left right : α) :
    List.map projection [left, right] =
      [projection left, projection right] := by
  simp

structure PullbackPoint {U V X : Type*} (u : U → X) (v : V → X) where
  left : U
  right : V
  compatible : u left = v right

theorem pullback_left_base {U V X : Type*} {u : U → X} {v : V → X}
    (point : PullbackPoint u v) : u point.left = v point.right := by
  exact point.compatible

theorem pullback_right_base {U V X : Type*} {u : U → X} {v : V → X}
    (point : PullbackPoint u v) : v point.right = u point.left := by
  exact point.compatible.symm

end CechNaturality

section AlmostReceipts

def composeReceipt (cap left right : ℕ) : ℕ := min cap (left + right)

theorem receipt_composition_commutes (cap left right : ℕ) :
    composeReceipt cap left right = composeReceipt cap right left := by
  simp [composeReceipt, Nat.add_comm]

theorem receipt_composition_bounded (cap left right : ℕ) :
    composeReceipt cap left right ≤ cap := by
  exact min_le_left _ _

theorem receipt_zero_right (cap left : ℕ) (h : left ≤ cap) :
    composeReceipt cap left 0 = left := by
  simp [composeReceipt, min_eq_right h]

theorem receipt_strict_growth_example :
    composeReceipt 3 1 1 = 2 ∧ 1 < composeReceipt 3 1 1 := by
  norm_num [composeReceipt]

inductive EquivalenceStrength where
  | exact
  | almost
  deriving DecidableEq

theorem almost_is_not_exact :
    EquivalenceStrength.almost ≠ EquivalenceStrength.exact := by
  decide

inductive CompletionOperation where
  | localize
  | adicComplete
  | solidify
  deriving DecidableEq

theorem completion_operations_distinct :
    CompletionOperation.localize ≠ CompletionOperation.adicComplete ∧
      CompletionOperation.adicComplete ≠ CompletionOperation.solidify := by
  decide

end AlmostReceipts

section ObserverTransport

inductive TransportObserver where
  | topology
  | multiplication
  | addition
  | structureRing
  | untiltChoice
  deriving DecidableEq

theorem observer_species_distinct :
    TransportObserver.topology ≠ TransportObserver.addition ∧
      TransportObserver.multiplication ≠ TransportObserver.structureRing ∧
      TransportObserver.structureRing ≠ TransportObserver.untiltChoice := by
  decide

theorem teichmueller_nonadditive_mod_nine :
    (1 + 1) % 9 ≠ 8 % 9 := by
  norm_num

theorem teichmueller_product_control_mod_nine :
    (8 * 8) % 9 = 1 := by
  norm_num

end ObserverTransport

section HNBalancing

theorem balancing_preserves_sum (high low : ℤ) :
    (high - 1) + (low + 1) = high + low := by
  ring

theorem balancing_energy_identity (high low : ℤ) :
    high ^ 2 + low ^ 2 - ((high - 1) ^ 2 + (low + 1) ^ 2) =
      2 * (high - low - 1) := by
  ring

theorem balancing_energy_strict (high low : ℤ) (h : low + 2 ≤ high) :
    (high - 1) ^ 2 + (low + 1) ^ 2 < high ^ 2 + low ^ 2 := by
  nlinarith

def endpointMinus (center separation : ℚ) : ℚ := center - separation

def endpointPlus (center separation : ℚ) : ℚ := center + separation

theorem center_separation_difference (center separation : ℚ) :
    endpointPlus center separation - endpointMinus center separation =
      2 * separation := by
  simp [endpointPlus, endpointMinus]
  ring

theorem center_separation_roundtrip (lower upper : ℚ) :
    endpointMinus ((upper + lower) / 2) ((upper - lower) / 2) = lower ∧
      endpointPlus ((upper + lower) / 2) ((upper - lower) / 2) = upper := by
  constructor <;> simp [endpointMinus, endpointPlus] <;> ring

theorem rank_two_separation_contraction
    (source target : ℚ) :
    target ≤ source ↔ source - target ≥ 0 := by
  constructor <;> intro hst <;> linarith

end HNBalancing

section CompletionAndSphericalWitnesses

def tail (depth : ℕ) : Set ℕ := {point | depth ≤ point}

theorem tails_nonempty (depth : ℕ) : (tail depth).Nonempty := by
  refine ⟨depth, ?_⟩
  simp [tail]

theorem tails_nested (left right : ℕ) (h : left ≤ right) :
    tail right ⊆ tail left := by
  intro point hp
  simp only [tail, Set.mem_ofPred_eq] at hp ⊢
  exact le_trans h hp

theorem tails_have_empty_global_intersection :
    ¬ ∃ point : ℕ, ∀ depth : ℕ, point ∈ tail depth := by
  rintro ⟨point, hp⟩
  have impossible := hp (point + 1)
  simp [tail] at impossible

inductive WitnessAmbient where
  | finiteStage
  | proFamily
  | metricCompletion
  | sphericalExtension
  | originalObject
  deriving DecidableEq

theorem completion_witness_not_definitionally_original :
    WitnessAmbient.metricCompletion ≠ WitnessAmbient.originalObject := by
  decide

theorem spherical_extension_not_metric_completion :
    WitnessAmbient.sphericalExtension ≠ WitnessAmbient.metricCompletion := by
  decide

theorem pro_family_not_global_witness :
    WitnessAmbient.proFamily ≠ WitnessAmbient.originalObject := by
  decide

end CompletionAndSphericalWitnesses

section TypedSourceBoundaries

inductive InfiniteFrontier where
  | solidMeasureComparison
  | completedVHyperdescent
  | diamondPresentation
  | additiveTiltReconstruction
  | harmonicHNRealization
  | sphericalReplacement
  deriving DecidableEq

theorem infinite_frontiers_remain_distinct :
    InfiniteFrontier.solidMeasureComparison ≠ InfiniteFrontier.completedVHyperdescent ∧
      InfiniteFrontier.diamondPresentation ≠ InfiniteFrontier.additiveTiltReconstruction ∧
      InfiniteFrontier.harmonicHNRealization ≠ InfiniteFrontier.sphericalReplacement := by
  decide

end TypedSourceBoundaries

end EnvLean.CondensedPerfectoid
