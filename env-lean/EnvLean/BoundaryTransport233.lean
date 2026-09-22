import EnvLean.ExplicitRealization232
import Mathlib

set_option linter.style.header false

/-! # Stable finite kernels extracted from Theory 233 -/

namespace EnvLean.BoundaryTransport233

/-- Normalized root evaluation of the binary boundary--bulk class. -/
def qEval (j r : Fin 8) : ℤ := if j = r then 7 else -1

theorem qEval_diagonal (r : Fin 8) : qEval r r = 7 := by simp [qEval]

theorem qEval_off_diagonal {j r : Fin 8} (h : j ≠ r) : qEval j r = -1 := by
  simp [qEval, h]

theorem qEval_column_sum : ∀ r : Fin 8, ∑ j, qEval j r = 0 := by decide

/-- The seven displayed augmentation directions use root 7 as basepoint. -/
def lift7 (i : Fin 7) : Fin 8 := Fin.castSucc i

def augEval (j : Fin 8) (i : Fin 7) : ℤ := qEval j (lift7 i) - qEval j 7

theorem augEval_formula : ∀ (j : Fin 8) (i : Fin 7),
    augEval j i = 8 * ((if j = lift7 i then 1 else 0) - (if j = 7 then 1 else 0)) := by
  decide

/-- Exact one-factor Gram matrix `64 (I+J)`. -/
theorem binary_augmentation_Gram : ∀ i k : Fin 7,
    ∑ j : Fin 8, augEval j i * augEval j k = 64 * (if i = k then 2 else 1) := by
  decide

def baseGram (i j : Fin 7) : ℤ := if i = j then 2 else 1

def geometricGram (left right : Fin 7 × Fin 7 × Fin 7) : ℤ :=
  64 * baseGram left.1 right.1 * baseGram left.2.1 right.2.1 *
    baseGram left.2.2 right.2.2

def boundaryBulkGram (left right : Fin 7 × Fin 7 × Fin 7) : ℤ :=
  8 ^ 6 * baseGram left.1 right.1 * baseGram left.2.1 right.2.1 *
    baseGram left.2.2 right.2.2

theorem boundaryBulk_geometric_ratio (left right : Fin 7 × Fin 7 × Fin 7) :
    boundaryBulkGram left right = 4096 * geometricGram left right := by
  simp [boundaryBulkGram, geometricGram]
  ring

theorem geometricGram_diagonal (index : Fin 7 × Fin 7 × Fin 7) :
    geometricGram index index = 512 := by simp [geometricGram, baseGram]

/-- Numerical K0 action of the elliptic spherical twist. -/
def twist (x : ℤ × ℤ) : ℤ × ℤ := (x.1, x.2 + x.1)
def twistInv (x : ℤ × ℤ) : ℤ × ℤ := (x.1, x.2 - x.1)
def duality (x : ℤ × ℤ) : ℤ × ℤ := (x.1, -x.2)
def twistPow (n : ℕ) (x : ℤ × ℤ) : ℤ × ℤ := (x.1, x.2 + n * x.1)

theorem twist_left_inverse (x : ℤ × ℤ) : twistInv (twist x) = x := by
  rcases x with ⟨r, d⟩
  simp [twist, twistInv]

theorem twist_right_inverse (x : ℤ × ℤ) : twist (twistInv x) = x := by
  rcases x with ⟨r, d⟩
  simp [twist, twistInv]

theorem duality_involution (x : ℤ × ℤ) : duality (duality x) = x := by
  rcases x with ⟨r, d⟩
  simp [duality]

theorem duality_twist_duality (x : ℤ × ℤ) :
    duality (twist (duality x)) = twistInv x := by
  rcases x with ⟨r, d⟩
  simp [duality, twist, twistInv]
  ring

theorem twistPow_zero (x : ℤ × ℤ) : twistPow 0 x = x := by
  rcases x with ⟨r, d⟩
  simp [twistPow]

theorem twistPow_succ (n : ℕ) (x : ℤ × ℤ) :
    twistPow (n + 1) x = twist (twistPow n x) := by
  rcases x with ⟨r, d⟩
  simp [twistPow, twist]
  ring

theorem twist_twenty_four_not_identity : twistPow 24 (1, 0) ≠ (1, 0) := by
  norm_num [twistPow]

/-- The selected elliptic curve has nonzero discriminant. -/
theorem elliptic_discriminant : (-16 : ℤ) * (4 * (-1) ^ 3 + 27 * 0 ^ 2) = 64 := by
  norm_num

end EnvLean.BoundaryTransport233

#print axioms EnvLean.BoundaryTransport233.qEval_column_sum
#print axioms EnvLean.BoundaryTransport233.binary_augmentation_Gram
#print axioms EnvLean.BoundaryTransport233.boundaryBulk_geometric_ratio
#print axioms EnvLean.BoundaryTransport233.duality_twist_duality
#print axioms EnvLean.BoundaryTransport233.twist_twenty_four_not_identity
