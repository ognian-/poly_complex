import Mathlib

namespace EnvLean.ValuationCosetResidual

/-! Stable finite algebra from Works 2223--2254.  Global apartment topology,
CAT(0), tame/wild classification, and analytic branch claims remain outside
this module. -/

def clip (r : ℕ) : ℕ := min 1 r
def excess (r : ℕ) : ℕ := r - 1

theorem clip_zero : clip 0 = 0 := by decide

theorem clip_one : clip 1 = 1 := by decide

theorem clip_add_excess (r : ℕ) : clip r + excess r = r := by
  simp [clip, excess]
  omega

theorem clip_le_original (r : ℕ) : clip r ≤ r := by
  simp [clip]

theorem excess_le_original (r : ℕ) : excess r ≤ r := by
  simp [excess]

theorem clip_idempotent (r : ℕ) : clip (clip r) = clip r := by
  simp [clip]

theorem excess_zero_below_wall (r : ℕ) (h : r ≤ 1) : excess r = 0 := by
  simp [excess]
  omega

theorem clip_saturated_above_wall (r : ℕ) (h : 1 ≤ r) : clip r = 1 := by
  simp [clip, h]

theorem clip_monotone {r s : ℕ} (h : r ≤ s) : clip r ≤ clip s := by
  exact min_le_min_left 1 h

theorem excess_monotone {r s : ℕ} (h : r ≤ s) : excess r ≤ excess s := by
  simp [excess]
  omega

structure Split2 where
  visible : ℕ
  residual : ℕ
  deriving DecidableEq, Repr

def split (r : ℕ) : Split2 := ⟨clip r, excess r⟩

theorem split_reconstructs (r : ℕ) : (split r).visible + (split r).residual = r := by
  exact clip_add_excess r

theorem split_injective : Function.Injective split := by
  intro r s h
  have hv := congrArg (fun x : Split2 => x.visible + x.residual) h
  simpa [split, clip_add_excess] using hv

theorem scalar_path_split (r s : ℕ) (h : r ≤ s) :
    (s - r) = (clip s - clip r) + (excess s - excess r) := by
  have hc := clip_monotone h
  have he := excess_monotone h
  have hr := clip_add_excess r
  have hs := clip_add_excess s
  omega

def normalize3 (a b c : ℤ) : ℤ × ℤ × ℤ :=
  (3 * a - (a + b + c), 3 * b - (a + b + c),
   3 * c - (a + b + c))

theorem normalize3_sum_zero (a b c : ℤ) :
    (normalize3 a b c).1 + (normalize3 a b c).2.1 +
      (normalize3 a b c).2.2 = 0 := by
  simp [normalize3]
  ring

def fanDivergence : Fin 7 → ℤ
  | 0 => -6
  | _ => 1

theorem fan_divergence_sum_zero : ∑ i, fanDivergence i = 0 := by
  native_decide

theorem corrected_positive_center_zero : (6 : ℤ) + fanDivergence 0 = 0 := by
  decide

theorem reversed_center_correction : (6 : ℤ) - fanDivergence 0 = 12 := by
  decide

theorem typed_angles_sum_to_pi :
    (1 / 6 : ℚ) + 1 / 2 + 1 / 3 = 1 := by
  norm_num

theorem six_fan_center_defect : (2 : ℚ) - 6 * (1 / 6) = 1 := by
  norm_num

theorem twelve_fan_center_flat : (2 : ℚ) - 12 * (1 / 6) = 0 := by
  norm_num

theorem eighteen_fan_center_negative : (2 : ℚ) - 18 * (1 / 6) = -1 := by
  norm_num

theorem cancellation_witness :
    max (2 : ℤ) 1 = 2 ∧ (0 : ℤ) > -2 := by
  norm_num

theorem polynomial_factor_P {R : Type*} [CommRing R] (y z : R) :
    y ^ 2 + y * z = y * (y + z) := by
  ring

theorem polynomial_factor_Q {R : Type*} [CommRing R] (z : R) :
    z ^ 2 = z * z := by
  ring

theorem shifted_factorization_identity {R : Type*} [CommRing R]
    (y q z : R) (P : R → R → R) :
    P ((y + q) - q) z = P y z := by
  congr 1
  ring

theorem relation_loop_identity {G : Type*} [Group G] (left right : G)
    (h : left = right) : right⁻¹ * left = 1 := by
  rw [h]
  simp

def henonDegreeStep (d : ℕ × ℕ) : ℕ × ℕ := (d.2, 2 * d.2)

theorem henon_first_degree : henonDegreeStep (1, 1) = (1, 2) := by
  decide

theorem henon_second_degree : henonDegreeStep (henonDegreeStep (1, 1)) = (2, 4) := by
  decide

theorem henon_step_preserves_doubling (a b : ℕ) (_h : b = 2 * a) :
    (henonDegreeStep (a, b)).2 = 2 * (henonDegreeStep (a, b)).1 := by
  simp [henonDegreeStep]

def bgpAdmissible (leftInto rightInto : Bool) : Bool := leftInto == rightInto

theorem bgp_four_orientations : (Finset.univ : Finset (Bool × Bool)).card = 4 := by
  native_decide

theorem bgp_two_admissible :
    ((Finset.univ : Finset (Bool × Bool)).filter fun x =>
      bgpAdmissible x.1 x.2).card = 2 := by
  native_decide

theorem bgp_mixed_is_not_admissible : bgpAdmissible true false = false := by
  decide

def sym2 (n : ℕ) : ℕ := n * (n + 1) / 2

theorem work2_full_envelope : sym2 14 = 105 := by native_decide

theorem work2_envelope_order : 14 < 17 ∧ 17 < 41 ∧ 41 < 105 := by omega

abbrev P3 := Fin 3 → Fin 3

def pcomp (p q : P3) : P3 := fun i => p (q i)

def s1 : P3
  | 0 => 1
  | 1 => 0
  | 2 => 2

def s2 : P3
  | 0 => 0
  | 1 => 2
  | 2 => 1

theorem s1_involution : pcomp s1 s1 = id := by
  funext i
  fin_cases i <;> rfl

theorem s2_involution : pcomp s2 s2 = id := by
  funext i
  fin_cases i <;> rfl

theorem A2_braid : pcomp s1 (pcomp s2 s1) = pcomp s2 (pcomp s1 s2) := by
  funext i
  fin_cases i <;> rfl

theorem finite_rank_skip_factorization {A B C : Type*}
    (I₁₂ : A → B → Prop) (I₂₃ : B → C → Prop)
    (a : A) (c : C) (witness : B)
    (h₁ : I₁₂ a witness) (h₂ : I₂₃ witness c) :
    ∃ b, I₁₂ a b ∧ I₂₃ b c := by
  exact ⟨witness, h₁, h₂⟩

end EnvLean.ValuationCosetResidual
