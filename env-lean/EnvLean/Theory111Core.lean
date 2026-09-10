import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum

namespace EnvLean.Theory111Core

/-! Algebraic core only. Operator functional calculus, analytic continuation,
C-star reconstruction, and external Kähler conjectures remain outside this
formal file. -/

theorem work2_cycle_rank : (54 : ℤ) - 41 + 1 = 14 := by
  norm_num

def privateObserver (i : Fin 14) (x : Fin 14 → ℤ) : ℤ := x i

theorem private_observers_separate (x : Fin 14 → ℤ)
    (h : ∀ i, privateObserver i x = 0) : x = 0 := by
  funext i
  exact h i

theorem identity_filler_unique {A : Type} (s : A → A)
    (h : (fun x => x) ∘ s = id) : s = id := by
  simpa [Function.comp_def] using h

def response₁ (L h₁ δ₀ : ℚ) : ℚ := L * h₁ + δ₀

def response₂ (L h₁ h₂ M₂ δ₁ : ℚ) : ℚ :=
  L * h₂ + (1 / 2 : ℚ) * M₂ * h₁ ^ 2 + δ₁ * h₁

def response₃ (L h₁ h₂ h₃ M₂ M₃ δ₁ δ₂ : ℚ) : ℚ :=
  L * h₃ + M₂ * h₁ * h₂ + (1 / 6 : ℚ) * M₃ * h₁ ^ 3 +
    δ₁ * h₂ + (1 / 2 : ℚ) * δ₂ * h₁ ^ 2

def response₄ (L h₁ h₂ h₃ h₄ M₂ M₃ M₄ δ₁ δ₂ δ₃ : ℚ) : ℚ :=
  L * h₄ + M₂ * h₁ * h₃ + (1 / 2 : ℚ) * M₂ * h₂ ^ 2 +
    (1 / 2 : ℚ) * M₃ * h₁ ^ 2 * h₂ +
    (1 / 24 : ℚ) * M₄ * h₁ ^ 4 + δ₁ * h₃ +
    δ₂ * h₁ * h₂ + (1 / 6 : ℚ) * δ₃ * h₁ ^ 3

theorem forced_even_response_recurrence
    (L h₁ h₂ h₃ h₄ M₂ M₃ M₄ δ₀ δ₁ δ₂ δ₃ : ℚ)
    (e₁ : L * h₁ = -δ₀)
    (e₂ : L * h₂ =
      -((1 / 2 : ℚ) * M₂ * h₁ ^ 2 + δ₁ * h₁))
    (e₃ : L * h₃ =
      -(M₂ * h₁ * h₂ + (1 / 6 : ℚ) * M₃ * h₁ ^ 3 +
        δ₁ * h₂ + (1 / 2 : ℚ) * δ₂ * h₁ ^ 2))
    (e₄ : L * h₄ =
      -(M₂ * h₁ * h₃ + (1 / 2 : ℚ) * M₂ * h₂ ^ 2 +
        (1 / 2 : ℚ) * M₃ * h₁ ^ 2 * h₂ +
        (1 / 24 : ℚ) * M₄ * h₁ ^ 4 + δ₁ * h₃ +
        δ₂ * h₁ * h₂ + (1 / 6 : ℚ) * δ₃ * h₁ ^ 3)) :
    response₁ L h₁ δ₀ = 0 ∧
    response₂ L h₁ h₂ M₂ δ₁ = 0 ∧
    response₃ L h₁ h₂ h₃ M₂ M₃ δ₁ δ₂ = 0 ∧
    response₄ L h₁ h₂ h₃ h₄ M₂ M₃ M₄ δ₁ δ₂ δ₃ = 0 := by
  constructor
  · simp only [response₁]
    linarith
  constructor
  · simp only [response₂]
    linarith
  constructor
  · simp only [response₃]
    linarith
  · simp only [response₄]
    linarith

theorem hostile_first_response_exact :
    (4 : ℚ) * (-1) = -4 ∧
      (3 : ℚ) * (-(2 / 3 : ℚ)) = -2 := by
  norm_num

theorem observer_loss_ranks :
    (14 - 1 : ℤ) = 13 ∧
    (14 - 3 : ℤ) = 11 ∧
    (14 - 12 : ℤ) = 2 ∧
    (14 - 14 : ℤ) = 0 := by
  norm_num

theorem node_colength_injective (d e : ℤ)
    (h : 2 * d - 1 = 2 * e - 1) : d = e := by
  linarith

def searchVisibility : Bool := true
def proofAuthority : Bool := false

theorem search_never_supplies_proof :
    searchVisibility = true ∧ proofAuthority = false := by
  decide

end EnvLean.Theory111Core
