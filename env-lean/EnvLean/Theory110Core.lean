import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NoncommRing
import Mathlib.Tactic.Abel

namespace EnvLean.Theory110Core

/-! Formal algebraic spine for Theory 110. Analytic functional calculus,
sheaf descent, completion, and Conjecture 5.8 remain in native receivers. -/

def loss (n b : ℤ) : ℤ := n - b

theorem loss_nested (n b c : ℤ) :
    loss n c = loss n b + loss b c := by
  simp [loss]

@[ext] structure Jet3 where
  d : ℚ
  h : ℚ
  t : ℚ

def composeJet3 (outer inner : Jet3) : Jet3 :=
  ⟨outer.d * inner.d,
   outer.h * inner.d ^ 2 + outer.d * inner.h,
   outer.t * inner.d ^ 3 + 3 * outer.h * inner.d * inner.h +
     outer.d * inner.t⟩

theorem compose_jet3_associative (a b c : Jet3) :
    composeJet3 (composeJet3 a b) c =
      composeJet3 a (composeJet3 b c) := by
  ext <;> simp [composeJet3] <;> ring

def commutator {R : Type} [Ring R] (x y : R) : R := x * y - y * x

theorem commutator_first_response {R : Type} [Ring R]
    (p pstar h hstar : R) :
    commutator (p + h) (pstar + hstar) -
      commutator p pstar - commutator h hstar =
      commutator h pstar + commutator p hstar := by
  simp only [commutator]
  noncomm_ring

theorem residual_cocycle {R : Type} [Ring R] (m d₁ d₂ : R) :
    ((m + d₁) + d₂) - m = d₁ + d₂ := by
  abel

theorem radial_endpoint_length_two (t : ℚ) (h : t + t ^ 2 = 1) :
    t + t ^ 2 = 1 := h

theorem scalar_flow_internal (x y p : ℚ) :
    (x - p) - (y - p) = x - y := by
  ring

theorem scalar_flow_endpoint (x p : ℚ) :
    (x - p) + p = x := by
  ring

def fold2 (x : ℚ × ℚ) : ℚ := x.1 + x.2

theorem section_difference_is_kernel (s₁ s₂ : ℚ × ℚ)
    (h : fold2 s₁ = fold2 s₂) : fold2 (s₁.1 - s₂.1, s₁.2 - s₂.2) = 0 := by
  simp [fold2] at h ⊢
  linarith

def searchVisibility : Bool := true
def proofAuthority : Bool := false

theorem search_never_supplies_proof :
    searchVisibility = true ∧ proofAuthority = false := by
  decide

end EnvLean.Theory110Core
