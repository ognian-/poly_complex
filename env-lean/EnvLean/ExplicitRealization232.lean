import EnvLean.NativeCompanion231
import Mathlib

set_option linter.style.header false

/-! # Stable algebraic kernels extracted from Theory 232 -/

namespace EnvLean.ExplicitRealization232

/-- The one-coordinate augmentation Gram matrix. -/
def baseGram (i j : Fin 7) : ℚ := if i = j then 2 else 1

theorem baseGram_diagonal (i : Fin 7) : baseGram i i = 2 := by
  simp [baseGram]

theorem baseGram_off_diagonal {i j : Fin 7} (h : i ≠ j) : baseGram i j = 1 := by
  simp [baseGram, h]

/-- A vector orthogonal to every row of `I+J` is zero. -/
theorem baseGram_nondegenerate
    (x : Fin 7 → ℚ)
    (h : ∀ i, x i + ∑ j, x j = 0) : ∀ i, x i = 0 := by
  let S : ℚ := ∑ j, x j
  have hsum : S + 7 * S = 0 := by
    calc
      S + 7 * S = ∑ i, (x i + S) := by simp [S, Finset.sum_add_distrib]
      _ = 0 := by simp [h, S]
  have hS : S = 0 := by linarith
  intro i
  have hi := h i
  simp [S, hS] at hi
  exact hi

/-- The geometric three-coordinate pairing reconstructed in Theory 232. -/
def fermatGram (left right : Fin 7 × Fin 7 × Fin 7) : ℚ :=
  64 * baseGram left.1 right.1 * baseGram left.2.1 right.2.1 *
    baseGram left.2.2 right.2.2

theorem fermatGram_diagonal (index : Fin 7 × Fin 7 × Fin 7) :
    fermatGram index index = 512 := by
  simp [fermatGram, baseGram]
  norm_num

theorem fermatGram_ne_zero (left right : Fin 7 × Fin 7 × Fin 7) :
    fermatGram left right ≠ 0 := by
  simp only [fermatGram, baseGram]
  split_ifs <;> norm_num

/-- Self-intersection of a plane in the degree-eight fourfold. -/
theorem plane_self_intersection : (64 : ℤ) - 24 + 3 = 43 := by norm_num

/-- Excess intersection along a common line. -/
theorem plane_line_excess : (-5 : ℤ) - 1 = -6 := by norm_num

section CentralSplit

variable {A : Type*} [CommRing A] [Algebra ℚ A]

def ePlus (h : A) : A := (1 / 2 : ℚ) • (1 + h)
def eMinus (h : A) : A := (1 / 2 : ℚ) • (1 - h)

/-- The rational `C₂` projectors add to the unit. -/
theorem ePlus_add_eMinus (h : A) : ePlus h + eMinus h = 1 := by
  let c : A := algebraMap ℚ A (1 / 2)
  have hc : c + c = 1 := by
    dsimp [c]
    rw [← map_add]
    norm_num
  simp only [ePlus, eMinus, Algebra.smul_def]
  change c * (1 + h) + c * (1 - h) = 1
  linear_combination hc

/-- The rational `C₂` projectors split an involution. -/
theorem ePlus_sub_eMinus (h : A) : ePlus h - eMinus h = h := by
  let c : A := algebraMap ℚ A (1 / 2)
  have hc : c + c = 1 := by
    dsimp [c]
    rw [← map_add]
    norm_num
  simp only [ePlus, eMinus, Algebra.smul_def]
  change c * (1 + h) - c * (1 - h) = h
  linear_combination h * hc

theorem ePlus_idempotent (h : A) (hh : h * h = 1) :
    ePlus h * ePlus h = ePlus h := by
  let c : A := algebraMap ℚ A (1 / 2)
  have hc : c + c = 1 := by
    dsimp [c]
    rw [← map_add]
    norm_num
  simp only [ePlus, Algebra.smul_def]
  change (c * (1 + h)) * (c * (1 + h)) = c * (1 + h)
  linear_combination c * (1 + h) * hc + c ^ 2 * hh

theorem eMinus_idempotent (h : A) (hh : h * h = 1) :
    eMinus h * eMinus h = eMinus h := by
  let c : A := algebraMap ℚ A (1 / 2)
  have hc : c + c = 1 := by
    dsimp [c]
    rw [← map_add]
    norm_num
  simp only [eMinus, Algebra.smul_def]
  change (c * (1 - h)) * (c * (1 - h)) = c * (1 - h)
  linear_combination c * (1 - h) * hc + c ^ 2 * hh

theorem ePlus_mul_eMinus (h : A) (hh : h * h = 1) :
    ePlus h * eMinus h = 0 := by
  let c : A := algebraMap ℚ A (1 / 2)
  simp only [ePlus, eMinus, Algebra.smul_def]
  change (c * (1 + h)) * (c * (1 - h)) = 0
  linear_combination -(c ^ 2) * hh

end CentralSplit

/-- The reflection-square sign of the dicyclic coherence is not a rational square. -/
theorem rational_square_ne_neg_one (q : ℚ) : q * q ≠ -1 := by
  nlinarith [sq_nonneg q]

/-- An additive two-cocycle supplies the scalar pentagon equation. -/
theorem cocycle_is_pentagon
    {G C : Type*} [Mul G] [AddCommMonoid C]
    (c : G → G → C)
    (hc : ∀ g h k, c g h + c (g * h) k = c h k + c g (h * k))
    (g h k : G) :
    c g h + c (g * h) k = c h k + c g (h * k) := hc g h k

end EnvLean.ExplicitRealization232

#print axioms EnvLean.ExplicitRealization232.baseGram_nondegenerate
#print axioms EnvLean.ExplicitRealization232.fermatGram_diagonal
#print axioms EnvLean.ExplicitRealization232.fermatGram_ne_zero
#print axioms EnvLean.ExplicitRealization232.ePlus_add_eMinus
#print axioms EnvLean.ExplicitRealization232.ePlus_idempotent
#print axioms EnvLean.ExplicitRealization232.eMinus_idempotent
#print axioms EnvLean.ExplicitRealization232.ePlus_mul_eMinus
#print axioms EnvLean.ExplicitRealization232.rational_square_ne_neg_one
#print axioms EnvLean.ExplicitRealization232.cocycle_is_pentagon
