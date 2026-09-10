import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum

namespace EnvLean.Theory113Core

/-! Finite algebraic spine only.  Bott periodicity, ordinary and stable
Postnikov classification, unbounded operators, JLO analysis, dg quotient
invariance, and Connes reconstruction remain in their native receivers. -/

def idBoundary (i j : Fin 14) : ℤ := if i = j then 1 else 0
def zeroBoundary (_i _j : Fin 14) : ℤ := 0

theorem addressed_chain_defect_diagonal (i : Fin 14) :
    idBoundary i i - zeroBoundary i i = 1 := by
  simp [idBoundary, zeroBoundary]

theorem no_boundary_preserving_chain_map
    (h : ∀ i : Fin 14, idBoundary i i = zeroBoundary i i) : False := by
  have bad := h ⟨0, by norm_num⟩
  simp [idBoundary, zeroBoundary] at bad

def etaJ (v : ℚ × ℚ) : ℚ × ℚ := (-v.2, v.1)

theorem eta_clifford_square (v : ℚ × ℚ) :
    etaJ (etaJ v) = (-v.1, -v.2) := by
  rcases v with ⟨x, y⟩
  rfl

structure V4 where
  a : ℚ
  b : ℚ
  c : ℚ
  d : ℚ
  deriving DecidableEq

def negV4 (v : V4) : V4 := ⟨-v.a, -v.b, -v.c, -v.d⟩
def quatI (v : V4) : V4 := ⟨-v.b, v.a, -v.d, v.c⟩
def quatJ (v : V4) : V4 := ⟨-v.c, v.d, v.a, -v.b⟩

theorem quaternion_generators_anticommute (v : V4) :
    quatI (quatJ v) = negV4 (quatJ (quatI v)) := by
  rcases v with ⟨x, y, z, w⟩
  simp [quatI, quatJ, negV4]

theorem rank_four_generic_redundancy (t x y : ℚ) :
    (x * y - t * y ^ 2) * (x + t * y) - x ^ 2 * y = -t ^ 2 * y ^ 3 := by
  ring

theorem rank_three_generic_elimination (t x y : ℚ) :
    x * (x ^ 2 - t * y) + t * (x * y) = x ^ 3 := by
  ring

theorem rank_three_first_S_pair (t x y : ℚ) :
    y * (x ^ 2 - t * y) - x * (x * y) = -t * y ^ 2 := by
  ring

def hodgeMoment₂ (t : ℚ) : ℚ := 40 + 32 * t ^ 2
def hodgeMoment₄ (t : ℚ) : ℚ := 80 + 160 * t ^ 2 + 88 * t ^ 4

theorem hodge_response_is_even (t : ℚ) :
    hodgeMoment₂ (-t) = hodgeMoment₂ t ∧
      hodgeMoment₄ (-t) = hodgeMoment₄ t := by
  constructor
  · unfold hodgeMoment₂
    ring
  · unfold hodgeMoment₄
    ring

theorem flat_wall_betti_diverges :
    (3 : ℕ) ≠ 2 ^ 2 ∧ (4 : ℕ) = 2 ^ 2 := by
  norm_num

theorem rank_three_wall_betti_diverges :
    (1 : ℕ) ≠ 2 ^ 2 := by
  norm_num

theorem jointlyFaithful_of_residual_injective
    {X Y Z : Type} (coarse : X → Y) (residual : X → Z)
    (h : Function.Injective residual) :
    Function.Injective (fun x => (coarse x, residual x)) := by
  intro a b hab
  exact h (congrArg Prod.snd hab)

theorem jointlyFaithful_from_two_fields
    {X Y Z : Type} (coarse : X → Y) (residual : X → Z)
    (h : ∀ {a b}, coarse a = coarse b → residual a = residual b → a = b) :
    Function.Injective (fun x => (coarse x, residual x)) := by
  intro a b hab
  exact h (congrArg Prod.fst hab) (congrArg Prod.snd hab)

inductive Authority where
  | heuristic
  | native
  deriving DecidableEq

def searchAuthority : Authority := .heuristic

theorem search_never_promotes_itself : searchAuthority ≠ .native := by
  decide

end EnvLean.Theory113Core
