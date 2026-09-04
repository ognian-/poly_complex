import Mathlib.Tactic

set_option linter.style.header false

/-!
# Work 1065: the universal crossed-fold law

This file contains only the independently reconstructed algebraic theorem.
It does not formalize analytic ramification, Cartier divisors, the blinded
search, or any source-facing conjecture.
-/

namespace EnvLean.CotangentRamificationCrossedFold

def principalCrossed {A : Type*} [AddCommGroup A] (c : A) (n : ℕ) : A :=
  n • c - c

theorem principalCrossed_law
    {A : Type*} [AddCommGroup A] (c : A) (m n : ℕ) :
    principalCrossed c (m * n) =
      principalCrossed c m + m • principalCrossed c n := by
  rw [Nat.mul_comm m n]
  simp [principalCrossed, mul_nsmul, nsmul_sub]

theorem crossedHom_classification_addCommGroup
    {A : Type*} [AddCommGroup A]
    (r : ℕ → A)
    (crossed : ∀ m n, r (m * n) = r m + m • r n)
    (n : ℕ) :
    r n = n • r 2 - r 2 := by
  have hleft := crossed 2 n
  have hright := crossed n 2
  rw [Nat.mul_comm n 2] at hright
  have compare : r 2 + 2 • r n = r n + n • r 2 := hleft.symm.trans hright
  calc
    r n = (r 2 + 2 • r n) - (r 2 + r n) := by abel
    _ = (r n + n • r 2) - (r 2 + r n) := by rw [compare]
    _ = n • r 2 - r 2 := by abel

theorem crossedHom_iff_principal
    {A : Type*} [AddCommGroup A]
    (r : ℕ → A) :
    (∀ m n, r (m * n) = r m + m • r n) ↔
      (∀ n, r n = principalCrossed (r 2) n) := by
  constructor
  · intro crossed n
    exact crossedHom_classification_addCommGroup r crossed n
  · intro principal m n
    rw [principal (m * n), principal m, principal n]
    exact principalCrossed_law (r 2) m n

def ramificationOrder (n : ℕ) : ℤ := (n : ℤ) - 1

theorem ramificationOrder_two : ramificationOrder 2 = 1 := by
  norm_num [ramificationOrder]

theorem ramificationOrder_crossed (m n : ℕ) :
    ramificationOrder (m * n) =
      ramificationOrder m + (m : ℤ) * ramificationOrder n := by
  simp [ramificationOrder]
  ring

theorem crossedHom_classification
    (r : ℕ → ℤ)
    (crossed : ∀ m n, r (m * n) = r m + (m : ℤ) * r n)
    (n : ℕ) :
    r n = ((n : ℤ) - 1) * r 2 := by
  have hleft := crossed 2 n
  have hright := crossed n 2
  rw [Nat.mul_comm n 2] at hright
  norm_num at hleft hright
  linarith

theorem crossedHom_normalized_unique
    (r : ℕ → ℤ)
    (crossed : ∀ m n, r (m * n) = r m + (m : ℤ) * r n)
    (normalized : r 2 = 1)
    (n : ℕ) :
    r n = ramificationOrder n := by
  rw [crossedHom_classification r crossed n, normalized]
  simp [ramificationOrder]

theorem nestedCrossedFold (a b c : ℤ) :
    (a - 1) + a * ((b - 1) + b * (c - 1)) =
      ((a - 1) + a * (b - 1)) + a * b * (c - 1) := by
  ring

theorem crossedFold_isProductResidual (a b : ℤ) :
    (a - 1) + a * (b - 1) = a * b - 1 := by
  ring

theorem unweightedLossFactorizes (a b : ℤ) :
    (a * b - 1) - ((a - 1) + (b - 1)) = (a - 1) * (b - 1) := by
  ring

theorem doubledMetricCrossedFold (a b : ℤ) :
    2 * (a * b - 1) = 2 * (a - 1) + a * (2 * (b - 1)) := by
  ring

end EnvLean.CotangentRamificationCrossedFold
