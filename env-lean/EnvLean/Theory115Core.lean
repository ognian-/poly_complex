import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

namespace EnvLean.Theory115Core

/-! Finite algebraic spine only. Formal gluing, relative Tate categories,
Hochschild comparison, pro-excision, and matrix-factorization source theorems
remain external. -/

theorem transfer_coordinate_one (t x y : ℚ) :
    (x - t * y) * (-y) = -(x * y - t * y ^ 2) := by
  ring

theorem transfer_coordinate_two (t x y : ℚ) :
    t ^ 2 * y ^ 2 + (x - t * y) * (x + t * y) = x ^ 2 := by
  ring

theorem transfer_coordinate_three (t x y : ℚ) :
    t ^ 2 * (t * y - x) + (x - t * y) * t ^ 2 = 0 := by
  ring

theorem generic_two_equation_identity (t x y : ℚ) :
    (x + t * y) * (x * y - t * y ^ 2) = x ^ 2 * y - t ^ 2 * y ^ 3 := by
  ring

def indexLength (m : ℕ) : ℕ := m

theorem relative_index_recovers_exponent (m : ℕ) : indexLength m = m := by
  rfl

def genericCokernelDimension (_m : ℕ) : ℕ := 0

def reducedSpecialCokernelDimension (m : ℕ) : ℕ :=
  if m = 0 then 0 else 1

theorem positive_generic_fibre_blind (m : ℕ) :
    genericCokernelDimension m = 0 := by
  rfl

theorem positive_special_fibre_blind (m : ℕ) (hm : m ≠ 0) :
    reducedSpecialCokernelDimension m = 1 := by
  simp [reducedSpecialCokernelDimension, hm]

def compositionHistory (m : ℕ) : List Unit := List.replicate m ()

theorem exact_history_has_m_layers (m : ℕ) :
    (compositionHistory m).length = m := by
  simp [compositionHistory]

abbrev DualLayer := ℚ × ℚ

def middleTAction (v : DualLayer) : DualLayer := (0, v.1)
def splitTAction (_v : DualLayer) : DualLayer := (0, 0)

theorem nonsplit_action_witness :
    middleTAction (1, 0) ≠ splitTAction (1, 0) := by
  norm_num [middleTAction, splitTAction]

def nodalSourceQuotientDimension (r : ℕ) : ℕ := 2 * r - 1
def nodalNormalizationQuotientDimension (r : ℕ) : ℕ := 2 * r

theorem nodal_quotient_dimension_gap (r : ℕ) (hr : r > 0) :
    nodalSourceQuotientDimension r + 1 =
      nodalNormalizationQuotientDimension r := by
  cases r with
  | zero => simp at hr
  | succ n => simp [nodalSourceQuotientDimension,
      nodalNormalizationQuotientDimension, Nat.mul_succ]

def trivialLineEulerClass : ℤ := 1 - 1

theorem trivial_excess_line_Euler_zero : trivialLineEulerClass = 0 := by
  norm_num [trivialLineEulerClass]

inductive Attachment where
  | lattice
  | koszul
  deriving DecidableEq

theorem attachment_types_distinct :
    Attachment.lattice ≠ Attachment.koszul := by
  decide

inductive Authority where
  | heuristic
  | native
  deriving DecidableEq

def searchAuthority : Authority := .heuristic

theorem search_never_promotes_itself : searchAuthority ≠ .native := by
  decide

end EnvLean.Theory115Core
