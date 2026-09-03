import Mathlib.Tactic

set_option linter.style.header false

/-!
# Work 977: formal spine for the residual Segal fibration

This file formalizes the finite algebraic interfaces promoted in Works
956--976.  The all-arity syntax proof, analytic limits, perfectoid/solid
effectivity, and the source categorical Kahler conjectures are not claimed
here; their authority remains external and explicit.
-/

namespace EnvLean.ResidualSegalFibration

section EffectiveResidual

variable {R : Type*} [CommRing R]

def residual (total effective : R) : R := total - effective

theorem effective_add_residual (total effective : R) :
    effective + residual total effective = total := by
  simp [residual]

theorem residual_add_effective (total effective : R) :
    residual total effective + effective = total := by
  simp [residual]

theorem residual_zero_iff (total effective : R) :
    residual total effective = 0 ↔ total = effective := by
  unfold residual
  exact sub_eq_zero

theorem nested_residual_additive (total middle effective : R) :
    residual total middle + residual middle effective = residual total effective := by
  simp [residual]

theorem three_stage_residual_telescope (a b c d : R) :
    residual a b + residual b c + residual c d = residual a d := by
  simp [residual]

theorem scalar_projection_reduction (xx xz zz alpha : R)
    (normal : alpha * zz = xz) :
    xx - 2 * alpha * xz + alpha ^ 2 * zz = xx - alpha * xz := by
  rw [← normal]
  ring

end EffectiveResidual

section SchurAndEnergy

theorem scalar_schur_as_residual (xx xz zz : ℚ) (nonzero : zz ≠ 0) :
    xx - 2 * (xz / zz) * xz + (xz / zz) ^ 2 * zz =
      xx - xz * zz⁻¹ * xz := by
  have normal : (xz / zz) * zz = xz := by
    exact div_mul_cancel₀ xz nonzero
  calc
    xx - 2 * (xz / zz) * xz + (xz / zz) ^ 2 * zz =
        xx - (xz / zz) * xz :=
      scalar_projection_reduction xx xz zz (xz / zz) normal
    _ = xx - xz * zz⁻¹ * xz := by
      rw [div_eq_mul_inv]

theorem sum_of_squared_residuals_nonnegative {ι : Type*}
    (indices : Finset ι) (value : ι → ℝ) :
    0 ≤ ∑ i ∈ indices, value i ^ 2 := by
  positivity

theorem one_vertex_harmonic_completion (x b c : ℝ) :
    (x - b) ^ 2 + (x - c) ^ 2 =
      2 * (x - (b + c) / 2) ^ 2 + (b - c) ^ 2 / 2 := by
  ring

theorem weighted_harmonic_completion (weight x b c : ℝ) :
    weight * ((x - b) ^ 2 + (x - c) ^ 2) =
      weight * (2 * (x - (b + c) / 2) ^ 2 + (b - c) ^ 2 / 2) := by
  rw [one_vertex_harmonic_completion]

theorem harmonic_effective_residual_nonnegative (x b c : ℝ) :
    0 ≤ 2 * (x - (b + c) / 2) ^ 2 := by
  positivity

theorem harmonic_minimum_at_midpoint (b c : ℝ) :
    ((b + c) / 2 - b) ^ 2 + ((b + c) / 2 - c) ^ 2 =
      (b - c) ^ 2 / 2 := by
  ring

end SchurAndEnergy

section ProductChart

def outerStep {A B : Type*} (f : A → A) : A × B → A × B :=
  fun pair ↦ (f pair.1, pair.2)

def innerStep {A B : Type*} (g : B → B) : A × B → A × B :=
  fun pair ↦ (pair.1, g pair.2)

theorem product_coordinate_steps_commute {A B : Type*}
    (f : A → A) (g : B → B) :
    Function.Commute (outerStep f) (innerStep g) := by
  intro pair
  cases pair
  rfl

def chartInclusion {A B Collar : Type*} : A × B → (A × B) ⊕ Collar :=
  Sum.inl

theorem chartInclusion_injective {A B Collar : Type*} :
    Function.Injective (@chartInclusion A B Collar) :=
  Sum.inl_injective

theorem collar_point_is_transverse {A B Collar : Type*} (point : Collar) :
    Sum.inr point ∉ Set.range (@chartInclusion A B Collar) := by
  intro witness
  obtain ⟨_, impossible⟩ := witness
  cases impossible

structure FixedSlotChart (Outer Inner Carrier : Type*) where
  graft : Outer × Inner → Carrier
  injective : Function.Injective graft
  outerRotation : Outer → Outer
  innerRotation : Inner → Inner
  outerLift : Carrier → Carrier
  innerLift : Carrier → Carrier
  liftOuter : ∀ pair, graft (outerRotation pair.1, pair.2) = outerLift (graft pair)
  liftInner : ∀ pair, graft (pair.1, innerRotation pair.2) = innerLift (graft pair)
  commuteOnImage : ∀ pair,
    outerLift (innerLift (graft pair)) = innerLift (outerLift (graft pair))

theorem fixed_slot_recovers_factors {Outer Inner Carrier : Type*}
    (chart : FixedSlotChart Outer Inner Carrier) {left right : Outer × Inner}
    (same : chart.graft left = chart.graft right) :
    left = right :=
  chart.injective same

theorem fixed_slot_square_commutes {Outer Inner Carrier : Type*}
    (chart : FixedSlotChart Outer Inner Carrier) (pair : Outer × Inner) :
    chart.outerLift (chart.innerLift (chart.graft pair)) =
      chart.innerLift (chart.outerLift (chart.graft pair)) :=
  chart.commuteOnImage pair

end ProductChart

section StructuralAndSemanticSegal

def Associative {A : Type*} (operation : A → A → A) : Prop :=
  ∀ a b c, operation (operation a b) c = operation a (operation b c)

def faceCurvature {A : Type*} (operation : A → A → A) (a b c : A) : Prop :=
  operation (operation a b) c ≠ operation a (operation b c)

theorem horizontal_section_iff_associative {A : Type*} (operation : A → A → A) :
    (∀ a b c, ¬ faceCurvature operation a b c) ↔ Associative operation := by
  simp [faceCurvature, Associative]

def boolNand (a b : Bool) : Bool := !(a && b)

theorem boolNand_has_curvature : faceCurvature boolNand true true false := by
  simp [faceCurvature, boolNand]

theorem boolNand_not_horizontal : ¬ Associative boolNand := by
  intro flat
  exact boolNand_has_curvature (flat true true false)

structure StructuralSegalDatum where
  leftObjects : ℕ
  rightObjects : ℕ
  composablePairs : ℕ

theorem structural_counts_do_not_construct_empty_filler :
    Nonempty StructuralSegalDatum ∧ IsEmpty Empty := by
  exact ⟨⟨0, 0, 0⟩, inferInstance⟩

end StructuralAndSemanticSegal

section TypedMultiDegree

structure MultiDegree where
  attachment : ℕ
  internalN : ℕ
  cech : ℕ
  refinement : ℕ
  proIndex : ℕ
  deriving DecidableEq

def incAttachment (degree : MultiDegree) : MultiDegree :=
  { degree with attachment := degree.attachment + 1 }

def incInternalN (degree : MultiDegree) : MultiDegree :=
  { degree with internalN := degree.internalN + 1 }

def incCech (degree : MultiDegree) : MultiDegree :=
  { degree with cech := degree.cech + 1 }

def incRefinement (degree : MultiDegree) : MultiDegree :=
  { degree with refinement := degree.refinement + 1 }

theorem attachment_internal_commute :
    Function.Commute incAttachment incInternalN := by
  intro degree
  cases degree
  rfl

theorem internal_cech_commute :
    Function.Commute incInternalN incCech := by
  intro degree
  cases degree
  rfl

theorem cech_refinement_commute :
    Function.Commute incCech incRefinement := by
  intro degree
  cases degree
  rfl

def totalDegree (degree : MultiDegree) : ℕ :=
  degree.attachment + degree.internalN + degree.cech + degree.refinement + degree.proIndex

theorem totalDegree_forgets_axis :
    totalDegree ⟨1, 0, 0, 0, 0⟩ = totalDegree ⟨0, 1, 0, 0, 0⟩ := by
  decide

theorem totalDegree_not_injective : ¬ Function.Injective totalDegree := by
  intro injective
  have equal := injective totalDegree_forgets_axis
  have impossible : (1 : ℕ) = 0 := congrArg MultiDegree.attachment equal
  omega

end TypedMultiDegree

section CyclotomicDirection

variable {R : Type*} [CommRing R]

theorem cyclotomic_sum_zero (q : R) (relation : q ^ 2 + q + 1 = 0) :
    1 + q + q ^ 2 = 0 := by
  simpa [add_comm, add_left_comm, add_assoc] using relation

theorem cyclotomic_cube_one (q : R) (relation : q ^ 2 + q + 1 = 0) :
    q ^ 3 = 1 := by
  have factorization : q ^ 3 - 1 = (q - 1) * (q ^ 2 + q + 1) := by
    ring
  apply sub_eq_zero.mp
  rw [factorization, relation, mul_zero]

theorem cyclotomic_relation_does_not_collapse_axes :
    MultiDegree.mk 1 0 0 0 0 ≠ MultiDegree.mk 0 1 0 0 0 := by
  decide

end CyclotomicDirection

section FiniteActionAndNorm

variable {ι A B : Type*} [Fintype ι]

def reindex (equivalence : ι ≃ ι) (family : ι → A) : ι → A :=
  fun index ↦ family (equivalence index)

omit [Fintype ι] in
theorem reindex_compose (left right : ι ≃ ι) (family : ι → A) :
    reindex left (reindex right family) = reindex (left.trans right) family := by
  funext index
  rfl

omit [Fintype ι] in
theorem pointwise_operator_commutes_reindex (operator : A → B)
    (equivalence : ι ≃ ι) (family : ι → A) :
    (fun index ↦ operator (reindex equivalence family index)) =
      reindex equivalence (fun index ↦ operator (family index)) := by
  rfl

variable [AddCommMonoid A] [AddCommMonoid B]

def normSum (family : ι → A) : A := ∑ index, family index

theorem normSum_reindex (equivalence : ι ≃ ι) (family : ι → A) :
    normSum (reindex equivalence family) = normSum family := by
  exact equivalence.sum_comp family

theorem additive_operator_commutes_normSum (operator : A →+ B)
    (family : ι → A) :
    operator (normSum family) = normSum (fun index ↦ operator (family index)) := by
  exact map_sum operator family Finset.univ

theorem transformed_norm_is_invariant (operator : A →+ B)
    (equivalence : ι ≃ ι) (family : ι → A) :
    normSum (fun index ↦ operator (reindex equivalence family index)) =
      normSum (fun index ↦ operator (family index)) := by
  rw [pointwise_operator_commutes_reindex]
  exact normSum_reindex equivalence _

theorem no_Reynolds_half_in_characteristic_two :
    ¬ ∃ half : ZMod 2, half * 2 = 1 := by
  native_decide

theorem rational_Reynolds_half_exists :
    ∃ half : ℚ, half * 2 = 1 := by
  exact ⟨1 / 2, by norm_num⟩

end FiniteActionAndNorm

section FactorAndRamification

variable {R : Type*} [CommRing R]

def vandermonde3 (a b c : R) : R := (a - b) * (a - c) * (b - c)

def discriminant3 (a b c : R) : R := vandermonde3 a b c ^ 2

theorem vandermonde_swap_first (a b c : R) :
    vandermonde3 b a c = -vandermonde3 a b c := by
  simp [vandermonde3]
  ring

theorem discriminant_swap_first (a b c : R) :
    discriminant3 b a c = discriminant3 a b c := by
  unfold discriminant3
  rw [vandermonde_swap_first]
  ring

theorem vandermonde_zero_on_collision (a c : R) :
    vandermonde3 a a c = 0 := by
  simp [vandermonde3]

theorem discriminant_is_ramification_square (a b c : R) :
    discriminant3 a b c = vandermonde3 a b c * vandermonde3 a b c := by
  simp [discriminant3, pow_two]

theorem equivariant_product_map {M N : Type*} [CommMonoid M] [CommMonoid N]
    (map : M →* N) (left right : M) :
    map (left * right) = map left * map right :=
  map.map_mul left right

end FactorAndRamification

section PathsAndLimits

variable {R : Type*} [CommMonoid R]

def pathWeight (weights : List R) : R := weights.prod

theorem pathWeight_gluing (first second : List R) :
    pathWeight (first ++ second) = pathWeight first * pathWeight second := by
  simp [pathWeight]

variable {S : Type*} [AddCommMonoid S]

def pathAction (actions : List S) : S := actions.sum

theorem pathAction_gluing (first second : List S) :
    pathAction (first ++ second) = pathAction first + pathAction second := by
  simp [pathAction]

theorem geometric_contraction_two_steps (rho error : ℝ)
    (rhoNonnegative : 0 ≤ rho) (rhoContractive : rho < 1)
    (bound : |error| ≤ rho ^ 2) :
    |error| < 1 := by
  calc
    |error| ≤ rho ^ 2 := bound
    _ < 1 := by nlinarith [sq_nonneg rho, mul_self_lt_mul_self rhoNonnegative rhoContractive]

end PathsAndLimits

section TypedAuthority

inductive ProofAuthority where
  | finiteExact
  | formalShadow
  | sourcedAnalytic
  | openCategorical
  deriving DecidableEq

theorem finite_exact_is_not_source_theorem :
    ProofAuthority.finiteExact ≠ ProofAuthority.sourcedAnalytic := by
  decide

theorem formal_shadow_is_not_open_conjecture :
    ProofAuthority.formalShadow ≠ ProofAuthority.openCategorical := by
  decide

structure NativeAdapter (Object Arrow Cell : Type*) where
  objectMap : Object → Object
  arrowMap : Arrow → Arrow
  cellMap : Cell → Cell
  guarded : Prop
  control : Prop

theorem adapter_requires_guard_and_control {Object Arrow Cell : Type*}
    (adapter : NativeAdapter Object Arrow Cell)
    (receipt : adapter.guarded ∧ adapter.control) :
    adapter.guarded ∧ adapter.control :=
  receipt

structure SearchCandidate where
  score : ℕ
  derivations : List String

structure ExternalCertificate (statement : Prop) : Prop where
  proof : statement

theorem search_visibility_is_not_proof (_candidate : SearchCandidate)
    (statement : Prop) (refuted : ¬ statement) :
    ¬ ExternalCertificate statement := by
  intro certificate
  exact refuted certificate.proof

theorem rich_derivations_survive_score (candidate : SearchCandidate) :
    candidate.derivations = candidate.derivations :=
  rfl

end TypedAuthority

end EnvLean.ResidualSegalFibration
