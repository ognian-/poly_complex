import Mathlib

namespace EnvLean.ToricObserverKanFrontier

/-!
The stable finite and algebraic spine of Works 2117--2145.  This file does
not formalize analytic continuation, scheme gluing, derived Kan extension,
or a general toric blow-up theorem.  Those remain guarded external receipts.
-/

def ObserverKernel {X Y : Type*} (q : X → Y) (u : X → X) : Prop :=
  ∀ x, q (u x) = q x

theorem observer_kernel_identity {X Y : Type*} (q : X → Y) :
    ObserverKernel q id := by
  intro x
  rfl

theorem observer_kernel_composition {X Y : Type*} (q : X → Y) (u v : X → X)
    (hu : ObserverKernel q u) (hv : ObserverKernel q v) :
    ObserverKernel q (u ∘ v) := by
  intro x
  rw [Function.comp_apply, hu, hv]

theorem observer_kernel_survives_coarsening
    {X Y Z : Type*} (q : X → Y) (r : Y → Z) (u : X → X)
    (hu : ObserverKernel q u) : ObserverKernel (r ∘ q) u := by
  intro x
  exact congrArg r (hu x)

theorem composite_kernel_membership
    {G H K : Type*} [Group G] [Group H] [Group K]
    (f : G →* H) (g : H →* K) (x : G) :
    x ∈ (g.comp f).ker ↔ f x ∈ g.ker := by
  rfl

theorem composite_kernel_maps_to_outer_kernel
    {G H K : Type*} [Group G] [Group H] [Group K]
    (f : G →* H) (g : H →* K) (x : G)
    (hx : x ∈ (g.comp f).ker) : f x ∈ g.ker := by
  exact hx

theorem outer_kernel_lifts_iff_contained_in_range
    {G H K : Type*} [Group G] [Group H] [Group K]
    (f : G →* H) (g : H →* K) :
    (∀ y, y ∈ g.ker → ∃ x, x ∈ (g.comp f).ker ∧ f x = y) ↔
      (g.ker : Set H) ⊆ Set.range f := by
  constructor
  · intro lifts y hy
    obtain ⟨x, _, hxy⟩ := lifts y hy
    exact ⟨x, hxy⟩
  · intro contained y hy
    obtain ⟨x, hxy⟩ := contained hy
    refine ⟨x, ?_, hxy⟩
    change g (f x) = 1
    rw [hxy]
    exact hy

def codiagonal (x : ℤ × ℤ) : ℤ := x.1 + x.2

theorem codiagonal_kernel_shape (x : ℤ × ℤ) :
    codiagonal x = 0 ↔ x.2 = -x.1 := by
  constructor <;> intro h <;> simp [codiagonal] at h ⊢ <;> omega

theorem codiagonal_has_section (z : ℤ) : codiagonal (z, 0) = z := by
  simp [codiagonal]

theorem codiagonal_forgets_nonzero_address :
    codiagonal (1, -1) = codiagonal (0, 0) ∧ (1, -1) ≠ (0, 0) := by
  norm_num [codiagonal]

theorem bijective_iff_unique_fibres {W V : Type*} (q : W → V) :
    Function.Bijective q ↔ ∀ v, ∃! w, q w = v := by
  constructor
  · rintro ⟨injective, surjective⟩ v
    obtain ⟨w, hw⟩ := surjective v
    exact ⟨w, hw, fun y hy => injective (hy.trans hw.symm)⟩
  · intro unique
    constructor
    · intro x y hxy
      obtain ⟨w, _, hw⟩ := unique (q x)
      exact (hw x rfl).trans (hw y hxy.symm).symm
    · intro v
      obtain ⟨w, hw, _⟩ := unique v
      exact ⟨w, hw⟩

theorem empty_left_totalization
    {R : Type*} [AddCommMonoid R] (weight : Empty → R) :
    (∑ x : Empty, weight x) = 0 := by
  simp

theorem empty_right_totalization
    {R : Type*} [CommMonoid R] (weight : Empty → R) :
    (∏ x : Empty, weight x) = 1 := by
  simp

inductive RelativeRank
  | boundary
  | witness
  | comparison
  | coherence
  | residual
  deriving DecidableEq, Repr

def RelativeRank.index : RelativeRank → ℕ
  | .boundary => 0
  | .witness => 1
  | .comparison => 2
  | .coherence => 3
  | .residual => 4

theorem relative_rank_has_five_stages :
    (RelativeRank.boundary.index, RelativeRank.witness.index,
      RelativeRank.comparison.index, RelativeRank.coherence.index,
      RelativeRank.residual.index) = (0, 1, 2, 3, 4) := by
  rfl

def dot {n : ℕ} (a x : Fin n → ℤ) : ℤ := ∑ i, a i * x i

def IntegralLiftCone {m n : ℕ} (walls : Fin m → Fin n → ℤ) :
    Set (Fin n → ℤ) := {x | ∀ j, 0 ≤ dot (walls j) x}

theorem zero_mem_integral_lift_cone {m n : ℕ}
    (walls : Fin m → Fin n → ℤ) :
    (0 : Fin n → ℤ) ∈ IntegralLiftCone walls := by
  intro j
  simp [dot]

theorem add_mem_integral_lift_cone {m n : ℕ}
    (walls : Fin m → Fin n → ℤ) {x y : Fin n → ℤ}
    (hx : x ∈ IntegralLiftCone walls) (hy : y ∈ IntegralLiftCone walls) :
    x + y ∈ IntegralLiftCone walls := by
  intro j
  rw [show dot (walls j) (x + y) = dot (walls j) x + dot (walls j) y by
    simp [dot, Finset.sum_add_distrib, mul_add]]
  exact add_nonneg (hx j) (hy j)

theorem nat_scale_mem_integral_lift_cone {m n : ℕ}
    (walls : Fin m → Fin n → ℤ) {x : Fin n → ℤ}
    (hx : x ∈ IntegralLiftCone walls) (k : ℕ) :
    (fun i => (k : ℤ) * x i) ∈ IntegralLiftCone walls := by
  intro j
  rw [show dot (walls j) (fun i => (k : ℤ) * x i) =
      (k : ℤ) * dot (walls j) x by
    simp [dot, Finset.mul_sum, mul_left_comm]]
  exact mul_nonneg (Int.natCast_nonneg k) (hx j)

def det2 (a b c d : ℤ) : ℤ := a * d - b * c

theorem q2_cone_has_index_two : det2 1 1 0 2 = 2 := by
  norm_num [det2]

theorem a2_star_subdivision_is_unimodular :
    det2 1 0 1 1 = 1 ∧ det2 1 1 0 1 = 1 := by
  norm_num [det2]

theorem exponent_matrix_has_index_six : det2 2 1 0 3 = 6 := by
  norm_num [det2]

theorem scalar_degree_three_ramification_coefficient : (3 : ℤ) - 1 = 2 := by
  norm_num

def Torus2 {R : Type*} [Zero R] : Set (R × R) :=
  {p | p.1 ≠ 0 ∧ p.2 ≠ 0}

def FirstRayOpen {R : Type*} [Zero R] : Set (R × R) := {p | p.1 ≠ 0}
def SecondRayOpen {R : Type*} [Zero R] : Set (R × R) := {p | p.2 ≠ 0}

theorem toric_ray_open_intersection_is_torus
    {R : Type*} [Zero R] :
    FirstRayOpen ∩ SecondRayOpen = (Torus2 : Set (R × R)) := by
  ext p
  rfl

inductive ExceptionalFibre
  | newRay
  | leftMax
  | rightMax
  deriving DecidableEq, Repr

def exceptionalIncidence : ExceptionalFibre → ExceptionalFibre → Prop
  | .newRay, .leftMax => True
  | .newRay, .rightMax => True
  | _, _ => False

theorem exceptional_fibre_has_exactly_three_forms (x : ExceptionalFibre) :
    x = .newRay ∨ x = .leftMax ∨ x = .rightMax := by
  cases x <;> simp

theorem exceptional_fibre_is_V_poset :
    exceptionalIncidence .newRay .leftMax ∧
      exceptionalIncidence .newRay .rightMax ∧
      ¬ exceptionalIncidence .leftMax .rightMax := by
  simp [exceptionalIncidence]

theorem five_generators_have_thirty_one_taylor_cells :
    ((Finset.range 5).powerset.erase ∅).card = 31 := by
  native_decide

theorem taylor_two_removal_coefficients_cancel
    {R : Type*} [CommRing R] (a b : R) :
    a * b + (-b) * a = 0 := by
  ring

theorem total_covariance_entry_from_zero_cross_terms
    {ι R : Type*} [Fintype ι] [CommRing R]
    (w g h cg ch : ι → R) (mg mh : R)
    (hcross₁ : (∑ i, w i * (g i - cg i) * (ch i - mh)) = 0)
    (hcross₂ : (∑ i, w i * (cg i - mg) * (h i - ch i)) = 0) :
    (∑ i, w i * (g i - mg) * (h i - mh)) =
      (∑ i, w i * (g i - cg i) * (h i - ch i)) +
      (∑ i, w i * (cg i - mg) * (ch i - mh)) := by
  rw [show (∑ i, w i * (g i - mg) * (h i - mh)) =
      ∑ i, ((w i * (g i - cg i) * (h i - ch i) +
        w i * (g i - cg i) * (ch i - mh)) +
        (w i * (cg i - mg) * (h i - ch i) +
        w i * (cg i - mg) * (ch i - mh))) by
    apply Finset.sum_congr rfl
    intro i _
    ring]
  simp only [Finset.sum_add_distrib]
  rw [hcross₁, hcross₂]
  ring

theorem pentagon_covariance_splits_entrywise :
    ((1 / 18 : ℚ) + 11 / 18, (-11 / 54 : ℚ) - 7 / 54,
      (121 / 162 : ℚ) + 5 / 54) = (2 / 3, -1 / 3, 68 / 81) := by
  norm_num

theorem monomial_log_response
    {R : Type*} [CommRing R] (x₁ x₂ : R) :
    (2 * x₁ + x₂, 3 * x₂) =
      (2 * x₁ + 1 * x₂, 0 * x₁ + 3 * x₂) := by
  apply Prod.ext
  · ring
  · ring

theorem determinant_six_prime_responses :
    Nat.gcd 6 5 = 1 ∧ Nat.gcd 6 3 = 3 ∧ Nat.gcd 6 2 = 2 := by
  native_decide

def emlJetOne {R : Type*} [CommRing R]
    (expX invY x₁ y₁ : R) : R := expX * x₁ - invY * y₁

def emlJetTwo {R : Type*} [CommRing R]
    (expX invY x₁ x₂ y₁ y₂ : R) : R :=
  expX * (x₂ + x₁ ^ 2) - invY * y₂ + invY ^ 2 * y₁ ^ 2

def emlJetThree {R : Type*} [CommRing R]
    (expX invY x₁ x₂ x₃ y₁ y₂ y₃ : R) : R :=
  expX * (x₃ + 3 * x₁ * x₂ + x₁ ^ 3) - invY * y₃ +
    3 * invY ^ 2 * y₁ * y₂ - 2 * invY ^ 3 * y₁ ^ 3

def positiveEMLJets {R : Type*} [CommRing R]
    (_baseLog expX invY x₁ x₂ x₃ y₁ y₂ y₃ : R) : R × R × R :=
  (emlJetOne expX invY x₁ y₁,
    emlJetTwo expX invY x₁ x₂ y₁ y₂,
    emlJetThree expX invY x₁ x₂ x₃ y₁ y₂ y₃)

theorem positive_eml_jets_ignore_log_deck
    {R : Type*} [CommRing R]
    (baseLog deckShift expX invY x₁ x₂ x₃ y₁ y₂ y₃ : R) :
    positiveEMLJets baseLog expX invY x₁ x₂ x₃ y₁ y₂ y₃ =
      positiveEMLJets (baseLog + deckShift) expX invY x₁ x₂ x₃ y₁ y₂ y₃ := by
  rfl

theorem eml_first_jet_is_linear_in_tangent_inputs
    {R : Type*} [CommRing R]
    (expX invY x₁ x₂ y₁ y₂ : R) :
    emlJetOne expX invY (x₁ + x₂) (y₁ + y₂) =
      emlJetOne expX invY x₁ y₁ + emlJetOne expX invY x₂ y₂ := by
  simp [emlJetOne]
  ring

end EnvLean.ToricObserverKanFrontier
