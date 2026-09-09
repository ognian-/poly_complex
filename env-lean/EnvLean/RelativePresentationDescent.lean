import Mathlib.Data.ZMod.Basic
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

namespace EnvLean.RelativePresentationDescent

/-! Warning-free algebraic core for Works 2471--2527.  Root-star homotopy,
general relative GIT, condensed representability, native Work2 provenance,
analytic EML, and probabilistic calibration remain outside this module. -/

theorem block_base_change {R S : Type} [CommRing R] [CommRing S]
    (f : R →+* S) (a b c : R) :
    f (a * b + c) = f a * f b + f c := by
  simp

theorem determinant_base_change {R S : Type} [CommRing R] [CommRing S]
    (f : R →+* S) (a b c d : R) :
    f (a * d - b * c) = f a * f d - f b * f c := by
  simp

def scalarDifferential (d x : ℤ) : ℤ := d * x

theorem scalar_two_injective (x : ℤ) (h : scalarDifferential 2 x = 0) : x = 0 := by
  norm_num [scalarDifferential] at h
  exact h

theorem scalar_two_zero_mod_two (x : ZMod 2) : (2 : ZMod 2) * x = 0 := by
  rw [show (2 : ZMod 2) = 0 by decide]
  simp

theorem three_term_chain_square (x : ℤ) :
    2 * (-4 * x) + 4 * (2 * x) = 0 := by
  ring

theorem three_term_left_zero_mod_two (x : ZMod 2) : (-4 : ZMod 2) * x = 0 := by
  rw [show (-4 : ZMod 2) = 0 by decide]
  simp

theorem three_term_right_zero_mod_two (x y : ZMod 2) :
    (2 : ZMod 2) * x + 4 * y = 0 := by
  rw [show (2 : ZMod 2) = 0 by decide]
  rw [show (4 : ZMod 2) = 0 by decide]
  simp

def occurrenceFold3 (x y z : ℤ) : ℤ × ℤ := (x + y, z)

theorem occurrence_difference_kernel (x : ℤ) :
    occurrenceFold3 x (-x) 0 = (0, 0) := by
  simp [occurrenceFold3]

theorem occurrence_fold3_surjective (a b : ℤ) :
    ∃ x y z, occurrenceFold3 x y z = (a, b) := by
  exact ⟨a, 0, b, by simp [occurrenceFold3]⟩

theorem occurrence_fold_commutes_with_scalar (t x y z : ℤ) :
    occurrenceFold3 (t * x) (t * y) (t * z) =
      (t * (x + y), t * z) := by
  simp [occurrenceFold3]
  ring

theorem two_occurrence_quotient_energy (a : ℚ) :
    a ^ 2 + a ^ 2 = (1 / 2 : ℚ) * (a + a) ^ 2 := by
  ring

theorem two_occurrence_variance (x y : ℚ) :
    x ^ 2 + y ^ 2 - (1 / 2 : ℚ) * (x + y) ^ 2 =
      (1 / 2 : ℚ) * (x - y) ^ 2 := by
  ring

def metricResidual (a sourceMetric targetMetric : ℚ) : ℚ :=
  a ^ 2 * targetMetric - sourceMetric

theorem metric_residual_cocycle (a b g h k : ℚ) :
    metricResidual (b * a) g k =
      metricResidual a g h + a ^ 2 * metricResidual b h k := by
  simp [metricResidual]
  ring

theorem rotation_residual_control : metricResidual 1 1 1 = 0 := by
  norm_num [metricResidual]

theorem marked_spectrum_not_classifier : (2 : ℚ) ^ 2 ≠ (1 : ℚ) ^ 2 := by
  norm_num

def emlBaseJet (dx dy : ℤ) : ℤ := dx - dy

theorem eml_base_jet_surjective (z : ℤ) : ∃ dx dy, emlBaseJet dx dy = z := by
  exact ⟨z, 0, by simp [emlBaseJet]⟩

theorem eml_nested_cancellation : emlBaseJet 1 1 = 0 := by
  norm_num [emlBaseJet]

theorem square_face_boundary (a b c d : ℤ) :
    (b - a) + (d - b) - (d - c) - (c - a) = 0 := by
  ring

def prismObserver (i j : Fin 14) : ℤ := if i = j then 1 else 0

theorem prism_observer_self (i : Fin 14) : prismObserver i i = 1 := by
  simp [prismObserver]

theorem prism_observer_other (i j : Fin 14) (h : i ≠ j) :
    prismObserver i j = 0 := by
  simp [prismObserver, h]

theorem split_unit_determinant (t : ℤ) : 1 * t ^ 2 = t ^ 2 := by
  simp

theorem fitting_specializes_at_zero (ell : ℕ) (h : 0 < ell) :
    (0 : ℤ) ^ ell = 0 := by
  exact zero_pow (Nat.ne_of_gt h)

def zeroDifferential {n : ℕ} (_x : Fin n → ℤ) : Fin n → ℤ := fun _ => 0

theorem zero_fibre_all_cycles {n : ℕ} (x : Fin n → ℤ) :
    zeroDifferential x = 0 := by
  funext i
  simp [zeroDifferential]

def searchVisibility : Bool := true
def proofAuthority : Bool := false

theorem visibility_is_not_proof :
    searchVisibility = true ∧ proofAuthority = false := by
  decide

end EnvLean.RelativePresentationDescent
