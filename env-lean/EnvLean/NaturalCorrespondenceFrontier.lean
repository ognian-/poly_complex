import Mathlib

namespace EnvLean.NaturalCorrespondenceFrontier

/-! Stable finite mechanisms from Works 2095--2113.  Exhaustive panels,
analytic branch calculations, and source-registry claims remain in external
receipts. -/

def triangleCurvature {G : Type*} [Group G] (tᵢₖ tⱼₖ tᵢⱼ : G) : G :=
  tᵢₖ⁻¹ * tⱼₖ * tᵢⱼ

theorem triangle_curvature_gauge
    {G : Type*} [Group G]
    (tᵢⱼ tⱼₖ tᵢₖ uᵢ uⱼ uₖ : G) :
    triangleCurvature (uₖ * tᵢₖ * uᵢ⁻¹) (uₖ * tⱼₖ * uⱼ⁻¹)
        (uⱼ * tᵢⱼ * uᵢ⁻¹) =
      uᵢ * triangleCurvature tᵢₖ tⱼₖ tᵢⱼ * uᵢ⁻¹ := by
  simp [triangleCurvature]
  group

theorem curvature_bianchi
    {G : Type*} [Group G]
    (tᵢⱼ tᵢₖ tᵢₗ tⱼₖ tⱼₗ tₖₗ : G) :
    triangleCurvature tᵢₗ tₖₗ tᵢₖ *
        triangleCurvature tᵢₖ tⱼₖ tᵢⱼ =
      triangleCurvature tᵢₗ tⱼₗ tᵢⱼ *
        (tᵢⱼ⁻¹ * triangleCurvature tⱼₗ tₖₗ tⱼₖ * tᵢⱼ) := by
  simp [triangleCurvature]
  group

def dependentTransport
    {B : Type*} {A : B → Type*}
    (β : B → B) (α : (b : B) → A b → A (β b)) :
    Sigma A → Sigma A
  | ⟨b, a⟩ => ⟨β b, α b a⟩

theorem dependent_transport_composes
    {B : Type*} {A : B → Type*}
    (β₁ β₂ : B → B)
    (α₁ : (b : B) → A b → A (β₁ b))
    (α₂ : (b : B) → A b → A (β₂ b))
    (x : Sigma A) :
    dependentTransport β₂ α₂ (dependentTransport β₁ α₁ x) =
      dependentTransport (β₂ ∘ β₁)
        (fun b a => α₂ (β₁ b) (α₁ b a)) x := by
  cases x
  rfl

def compositeFibreEquiv
    {X S B : Type*} (p : X → S) (r : S → B) (b : B) :
    {x : X // r (p x) = b} ≃
      Sigma fun s : {s : S // r s = b} => {x : X // p x = s.1} where
  toFun x := ⟨⟨p x.1, x.2⟩, ⟨x.1, rfl⟩⟩
  invFun z := ⟨z.2.1, by simpa [z.2.2] using z.1.2⟩
  left_inv x := by
    cases x
    rfl
  right_inv z := by
    rcases z with ⟨⟨s, hs⟩, ⟨x, hx⟩⟩
    cases hx
    rfl

theorem finite_fubini
    {X S B R : Type*} [Fintype X] [Fintype S]
    [DecidableEq S] [DecidableEq B] [AddCommMonoid R]
    (p : X → S) (r : S → B) (b : B) (weight : X → R) :
    (∑ x : {x : X // r (p x) = b}, weight x.1) =
      ∑ s : {s : S // r s = b},
        ∑ x : {x : X // p x = s.1}, weight x.1 := by
  let e := compositeFibreEquiv p r b
  calc
    (∑ x : {x : X // r (p x) = b}, weight x.1) =
        ∑ z : Sigma fun s : {s : S // r s = b} => {x : X // p x = s.1},
          weight (e.symm z).1 := by
            apply Fintype.sum_equiv e
            intro x
            simp [e]
    _ = ∑ s : {s : S // r s = b},
          ∑ x : {x : X // p x = s.1}, weight x.1 := by
            rw [Fintype.sum_sigma]
            rfl

def fibreTransportEquiv
    {X S : Type*} (p : X → S) (e : X ≃ X) (d : S ≃ S)
    (commutes : ∀ x, p (e x) = d (p x)) (s : S) :
    {x : X // p x = s} ≃ {x : X // p x = d s} where
  toFun x := ⟨e x.1, by rw [commutes, x.2]⟩
  invFun y := ⟨e.symm y.1, by
    apply d.injective
    rw [← commutes]
    simpa using y.2⟩
  left_inv x := by
    apply Subtype.ext
    simp
  right_inv y := by
    apply Subtype.ext
    simp

theorem transport_trace
    {X S R : Type*} [Fintype X] [DecidableEq S] [AddCommMonoid R]
    (p : X → S) (e : X ≃ X) (d : S ≃ S)
    (commutes : ∀ x, p (e x) = d (p x))
    (weight : X → R) (s : S) :
    (∑ x : {x : X // p x = s}, weight x.1) =
      ∑ y : {x : X // p x = d s}, weight (e.symm y.1) := by
  apply Fintype.sum_equiv (fibreTransportEquiv p e d commutes s)
  intro x
  simp [fibreTransportEquiv]

theorem fibre_projection_formula
    {X S R : Type*} [Fintype X] [DecidableEq S] [CommSemiring R]
    (p : X → S) (weight : X → R) (coefficient : S → R) (s : S) :
    (∑ x : {x : X // p x = s}, coefficient s * weight x.1) =
      coefficient s * ∑ x : {x : X // p x = s}, weight x.1 := by
  rw [Finset.mul_sum]

theorem vertical_transport_preserves_fibre
    {X S : Type*} (p : X → S) (u : X → X)
    (vertical : ∀ x, p (u x) = p x) {x y : X}
    (sameFibre : p x = p y) : p (u x) = p (u y) := by
  simpa [vertical] using sameFibre

def ObserverKernel {X Y : Type*} (observer : X → Y) (u : X → X) : Prop :=
  ∀ x, observer (u x) = observer x

theorem observer_kernel_identity
    {X Y : Type*} (observer : X → Y) :
    ObserverKernel observer id := by
  intro x
  rfl

theorem observer_kernel_composes
    {X Y : Type*} (observer : X → Y) (u v : X → X)
    (hu : ObserverKernel observer u) (hv : ObserverKernel observer v) :
    ObserverKernel observer (u ∘ v) := by
  intro x
  rw [Function.comp_apply, hu, hv]

theorem graph_span_comparison_iff
    {A B : Type*} (f g : A → B) (apexMap : A → A)
    (leftLeg : ∀ a, apexMap a = a) :
    (∀ a, g (apexMap a) = f a) ↔ g = f := by
  constructor
  · intro rightLeg
    funext a
    simpa [leftLeg] using rightLeg a
  · intro equality a
    simp [leftLeg, equality]

def reverseRelation {A B : Type*} (relation : A → B → Prop) : B → A → Prop :=
  fun b a => relation a b

theorem relation_dual_involutive
    {A B : Type*} (relation : A → B → Prop) :
    reverseRelation (reverseRelation relation) = relation := by
  rfl

theorem codiagonal_is_not_conservative :
    ¬ Function.Injective (fun address : ℤ × ℤ => address.1 + address.2) := by
  intro injective
  have collision :
      (fun address : ℤ × ℤ => address.1 + address.2) (1, -1) =
        (fun address : ℤ × ℤ => address.1 + address.2) (0, 0) := by
    norm_num
  have falseEquality := injective collision
  norm_num at falseEquality

theorem principal_units_not_additively_closed :
    4 % 3 = 1 ∧ 7 % 3 = 1 ∧ (4 + 7) % 3 ≠ 1 := by
  norm_num

theorem valuation_zero_not_separating :
    1 % 3 ≠ 0 ∧ 2 % 3 ≠ 0 ∧ (1 : ℕ) ≠ 2 := by
  norm_num

theorem bgp_q1_natural
    {R : Type*} [CommRing R] (f f' u v a c : R)
    (square : v * f = f' * u) :
    v * (f * a + c) = f' * (u * a) + v * c := by
  calc
    v * (f * a + c) = (v * f) * a + v * c := by ring
    _ = (f' * u) * a + v * c := by rw [square]
    _ = f' * (u * a) + v * c := by ring

theorem bgp_s2_natural
    {R : Type*} [CommRing R] (f f' u v a : R)
    (square : v * f = f' * u) :
    (v * (f * a), (0 : R), u * a) =
      (f' * (u * a), (0 : R), u * a) := by
  apply Prod.ext
  · simpa [mul_assoc] using congrArg (fun q => q * a) square
  · rfl

theorem central_even_shift_has_trivial_euler_sign :
    (-1 : ℤ) ^ 2 = 1 := by
  norm_num

inductive RelativeRank
  | boundary
  | correspondence
  | comparison
  | coherence
  deriving DecidableEq, Repr

def RelativeRank.index : RelativeRank → ℕ
  | .boundary => 0
  | .correspondence => 1
  | .comparison => 2
  | .coherence => 3

theorem relative_rank_has_four_stages :
    (RelativeRank.boundary.index, RelativeRank.correspondence.index,
      RelativeRank.comparison.index, RelativeRank.coherence.index) =
      (0, 1, 2, 3) := by
  rfl

end EnvLean.NaturalCorrespondenceFrontier
