import Mathlib.Tactic

namespace EnvLean.Theory120Core

/-! A deliberately finite formal core.  It proves coefficient, augmentation,
incidence-dimension, lift-fiber, and authority statements.  It does not
formalize spectra, matrix-factorization categories, variations of Hodge
structure, or the Hodge conjecture. -/

abbrev F₂ := ZMod 2

theorem characteristic_two_mixed_term_is_norm
    (a₀ a₁ b₀ b₁ : F₂) :
    (a₀ + b₀) * (a₁ + b₁) + a₀ * a₁ + b₀ * b₁ =
      a₀ * b₁ + a₁ * b₀ := by
  ring_nf
  simp only [CharTwo.two_eq_zero, mul_zero, zero_add, add_zero]

def tateEdge (a : F₂ × F₂) : F₂ × F₂ := a

theorem tateEdge_additive (a b : F₂ × F₂) :
    tateEdge (a + b) = tateEdge a + tateEdge b := by
  rfl

theorem tateEdge_bijective : Function.Bijective tateEdge := by
  exact Function.bijective_id

def multiplyTate (a : F₂ × F₂) : F₂ := a.1

theorem nilpotent_tate_class_survives :
    ((0, 1) : F₂ × F₂) ≠ (0, 0) := by
  norm_num

theorem nilpotent_tate_class_dies_after_multiplication :
    multiplyTate (0, 1) = 0 := by
  rfl

theorem distinct_line_H1_dimension (n : ℕ) (h : 2 ≤ n) :
    2 * n - 3 - (n - 1) = n - 2 := by
  omega

theorem centered_exact_dimensions (d : ℕ) (h : 2 ≤ d) :
    1 + (d - 2) = d - 1 := by
  omega

def response {d : ℕ} (x : Fin d → ℚ) (r : Fin d) : ℚ :=
  d * x r - ∑ j, x j

theorem response_sum_zero {d : ℕ} (x : Fin d → ℚ) :
    ∑ r, response x r = 0 := by
  simp [response, Finset.sum_sub_distrib]
  rw [← Finset.mul_sum]
  ring

theorem response_kernel_constant {d : ℕ} (hd : 0 < d)
    (x : Fin d → ℚ) (hzero : ∀ r, response x r = 0)
    (r s : Fin d) : x r = x s := by
  have hr := hzero r
  have hs := hzero s
  simp only [response] at hr hs
  have hdq : (0 : ℚ) < d := by exact_mod_cast hd
  nlinarith

def mean {d : ℕ} (a : Fin d → ℚ) : ℚ :=
  (∑ i, a i) / d

theorem centered_sum_zero {d : ℕ} (hd : 0 < d) (a : Fin d → ℚ) :
    ∑ i, (a i - mean a) = 0 := by
  rw [Finset.sum_sub_distrib]
  simp [mean]
  have hdq : (d : ℚ) ≠ 0 := by exact_mod_cast (Nat.ne_of_gt hd)
  field_simp
  ring

def LiftFiber {A B : Type} (f : A → B) (b : B) :=
  {a : A // f a = b}

theorem liftFiber_nonempty_iff {A B : Type} (f : A → B) (b : B) :
    Nonempty (LiftFiber f b) ↔ b ∈ Set.range f := by
  constructor
  · rintro ⟨⟨a, ha⟩⟩
    exact ⟨a, ha⟩
  · rintro ⟨a, ha⟩
    exact ⟨⟨a, ha⟩⟩

theorem no_functorial_shear_complement :
    ¬ ∃ c : ℚ, ∀ a : ℚ, c + a = c := by
  rintro ⟨c, h⟩
  have := h 1
  linarith

theorem hodge_coefficient_sum :
    6 + 1161 + 4332 + 1161 + 6 = 6666 := by
  norm_num

theorem tensor_filtration_sum :
    1 + 15 + 75 + 125 = 6 ^ 3 := by
  norm_num

theorem rational_does_not_detect_integral_two_cokernel :
    (2 : ℚ) ≠ 0 ∧ ¬ ∃ z : ℤ, 2 * z = 1 := by
  constructor
  · norm_num
  · intro h
    obtain ⟨z, hz⟩ := h
    omega

inductive SearchAuthority where
  | heuristic
  | native
  | sourceBacked
  deriving DecidableEq

def reflectionAuthority : SearchAuthority := .heuristic

theorem reflection_never_proves_itself :
    reflectionAuthority ≠ .native ∧
    reflectionAuthority ≠ .sourceBacked := by
  decide

end EnvLean.Theory120Core
