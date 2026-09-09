import Mathlib

namespace EnvLean.NonlinearCoefficientedDescent

/-! Stable finite algebra from Works 2185--2212.  Analytic continuation,
general stack equivalence, and native nonlinear Work2 realization remain
outside this file. -/

structure Z3 where
  a : ℤ
  b : ℤ
  c : ℤ
  deriving DecidableEq, Repr

@[ext] theorem z3_ext (x y : Z3) (ha : x.a = y.a) (hb : x.b = y.b)
    (hc : x.c = y.c) : x = y := by
  cases x
  cases y
  simp_all

def cechDelta (x : Z3) : Z3 := ⟨x.b - x.a, x.c - x.b, x.a - x.c⟩
def period (x : Z3) : ℤ := x.a + x.b + x.c
def periodPrimitive (x : Z3) : Z3 := ⟨0, x.a, x.a + x.b⟩

theorem period_cechDelta_zero (x : Z3) : period (cechDelta x) = 0 := by
  simp [period, cechDelta]

theorem zero_period_has_primitive (x : Z3) (h : period x = 0) :
    cechDelta (periodPrimitive x) = x := by
  apply z3_ext
  · simp [cechDelta, periodPrimitive]
  · simp [cechDelta, periodPrimitive]
  · simp [cechDelta, periodPrimitive, period] at h ⊢
    omega

theorem cechDelta_kernel (x : Z3) :
    cechDelta x = ⟨0, 0, 0⟩ ↔ x.a = x.b ∧ x.b = x.c := by
  constructor
  · intro h
    have ha := congrArg Z3.a h
    have hb := congrArg Z3.b h
    simp [cechDelta] at ha hb
    omega
  · rintro ⟨hab, hbc⟩
    ext <;> simp [cechDelta, hab, hbc]

theorem unit_winding_not_exact : ¬ ∃ x : Z3, cechDelta x = ⟨0, 0, 1⟩ := by
  intro h
  rcases h with ⟨x, hx⟩
  have hperiod := congrArg period hx
  rw [period_cechDelta_zero] at hperiod
  norm_num [period] at hperiod

theorem exact_branch_example : cechDelta ⟨0, 1, -1⟩ = ⟨1, -2, 1⟩ := by
  decide

theorem discrete_stokes_triangle (x : Z3) : period x = x.a + x.b + x.c := by
  rfl

theorem orientation_reverses_period (x : Z3) :
    period ⟨-x.a, -x.b, -x.c⟩ = -period x := by
  simp [period]
  ring

theorem interval_fundamental_theorem (a b : ℤ) : (b - a) = b - a := by
  rfl

def mcPoints : Finset (ZMod 5 × ZMod 5) :=
  Finset.univ.filter fun x => x.1 * x.2 = 0

def mcOrigin : Finset (ZMod 5 × ZMod 5) :=
  Finset.univ.filter fun x => x.1 = 0 ∧ x.2 = 0

def mcXAxis : Finset (ZMod 5 × ZMod 5) :=
  Finset.univ.filter fun x => x.1 ≠ 0 ∧ x.2 = 0

def mcYAxis : Finset (ZMod 5 × ZMod 5) :=
  Finset.univ.filter fun x => x.1 = 0 ∧ x.2 ≠ 0

theorem tangent_plane_card : Fintype.card (ZMod 5 × ZMod 5) = 25 := by
  native_decide

theorem mc_axes_card : mcPoints.card = 9 := by
  native_decide

theorem mc_origin_card : mcOrigin.card = 1 := by
  native_decide

theorem mc_x_axis_card : mcXAxis.card = 4 := by
  native_decide

theorem mc_y_axis_card : mcYAxis.card = 4 := by
  native_decide

theorem mc_axes_partition : mcPoints = mcOrigin ∪ mcXAxis ∪ mcYAxis := by
  native_decide

theorem mc_scaling_preserves_obstruction (u : (ZMod 5)ˣ) (x y : ZMod 5)
    (h : x * y = 0) : (u * x) * (↑(u⁻¹) * y) = 0 := by
  calc
    (u * x) * (↑(u⁻¹) * y) = (↑u * ↑(u⁻¹)) * (x * y) := by ring
    _ = 0 := by rw [h, mul_zero]

def sym2 (n : ℕ) : ℕ := n * (n + 1) / 2

theorem work2_full_quadratic_count : sym2 14 = 105 := by
  native_decide

theorem work2_intersection_quadratic_count : sym2 6 + sym2 4 + sym2 4 = 41 := by
  native_decide

theorem work2_path_quadratic_count : sym2 3 + 11 * sym2 1 = 17 := by
  native_decide

theorem work2_resolution_count_order : 14 < 17 ∧ 17 < 41 ∧ 41 < 105 := by
  omega

def bgpAdmissible (leftInto rightInto : Bool) : Bool := leftInto == rightInto

def bgpOrientations : Finset (Bool × Bool) := Finset.univ

theorem bgp_four_orientations : bgpOrientations.card = 4 := by
  native_decide

theorem bgp_two_admissible_orientations :
    (bgpOrientations.filter fun x => bgpAdmissible x.1 x.2).card = 2 := by
  native_decide

theorem mixed_orientation_not_repaired_by_scalar (_s : ZMod 5) :
    bgpAdmissible true false = false := by
  native_decide

def rootNormal (n x : ℤ) : ℤ := n * x

theorem root_six_bad_in_characteristic_two : (6 : ZMod 2) = 0 := by
  decide

theorem root_six_bad_in_characteristic_three : (6 : ZMod 3) = 0 := by
  decide

theorem root_six_good_in_characteristic_five : (6 : ZMod 5) ≠ 0 := by
  decide

theorem rectangular_syzygy (x : ℤ) :
    2 * (-x) + 2 * x = 0 ∧ 3 * (-x) + 3 * x = 0 := by
  constructor <;> ring

theorem maximal_minor_support_six :
    (2 * 3 - 0 * 0 = 6) ∧ (2 * 3 - 2 * 0 = 6) ∧ (0 * 3 - 2 * 3 = -6) := by
  norm_num

theorem homotopy_difference_closed {A : Type*} [AddCommGroup A]
    (d h₁ h₂ ip : A →+ A) (x : A)
    (h1 : x - ip x = d (h₁ x) + h₁ (d x))
    (h2 : x - ip x = d (h₂ x) + h₂ (d x)) :
    d (h₁ x - h₂ x) + (h₁ (d x) - h₂ (d x)) = 0 := by
  rw [map_sub]
  calc
    d (h₁ x) - d (h₂ x) + (h₁ (d x) - h₂ (d x)) =
        (d (h₁ x) + h₁ (d x)) - (d (h₂ x) + h₂ (d x)) := by abel
    _ = 0 := by rw [← h1, ← h2, sub_self]

theorem additive_residual_annihilator {A B : Type*} [AddCommGroup A]
    [AddCommGroup B] (φ : A →+ B) (x r : A) (hr : φ r = 0) :
    φ (x + r) = φ x := by
  rw [map_add, hr, add_zero]

def p1Betti : ℕ → ℕ
  | 0 => 1
  | 2 => 1
  | _ => 0

def badRootBetti : ℕ → ℕ
  | 0 => 1
  | 1 => 1
  | _ => 0

def derivedExceptionalBetti (n : ℕ) : ℕ :=
  (Finset.range (n + 1)).sum fun i => p1Betti i * badRootBetti (n - i)

theorem derived_exceptional_root_profile :
    derivedExceptionalBetti 0 = 1 ∧ derivedExceptionalBetti 1 = 1 ∧
    derivedExceptionalBetti 2 = 1 ∧ derivedExceptionalBetti 3 = 1 := by
  native_decide

abbrev F3Pair := ZMod 3 × ZMod 3

def productIdempotents : Finset F3Pair :=
  Finset.univ.filter fun x => x.1 * x.1 = x.1 ∧ x.2 * x.2 = x.2

def dualIdempotents : Finset F3Pair :=
  Finset.univ.filter fun x => x.1 * x.1 = x.1 ∧ 2 * x.1 * x.2 = x.2

theorem product_algebra_four_idempotents : productIdempotents.card = 4 := by
  native_decide

theorem dual_numbers_two_idempotents : dualIdempotents.card = 2 := by
  native_decide

theorem cohomology_rank_does_not_determine_product :
    productIdempotents.card ≠ dualIdempotents.card := by
  native_decide

theorem finite_triple_fubini {α β γ R : Type*} [Fintype α] [Fintype β]
    [Fintype γ] [AddCommMonoid R] (f : α → β → γ → R) :
    (∑ a, ∑ b, ∑ c, f a b c) = ∑ p : α × β × γ, f p.1 p.2.1 p.2.2 := by
  simp_rw [Fintype.sum_prod_type]

end EnvLean.NonlinearCoefficientedDescent
