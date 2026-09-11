import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Linarith

namespace EnvLean.Theory119Core

/-! A deliberately small formal core.  It proves the finite sign, curvature,
copy-typing, and scaling identities only; it does not formalize matrix
factorization categories, Tate spectra, or general incidence descent. -/

def rankOneD {R : Type} [Mul R] (x : R) (p : R × R) : R × R :=
  (x * p.2, x * p.1)

theorem rank_one_curvature {R : Type} [Semiring R]
    (x : R) (p : R × R) :
    rankOneD x (rankOneD x p) = (x ^ 2 * p.1, x ^ 2 * p.2) := by
  ext <;> simp [rankOneD, pow_two, mul_assoc]

theorem koszul_cross_cancellation {R : Type} [CommRing R] (a b : R) :
    a * b + -(b * a) = 0 := by
  ring

theorem unsigned_cross_survives : (1 : ℤ) * 1 + 1 * 1 = 2 := by
  norm_num

theorem potential_mismatch (t u v : ℤ) :
    (t ^ 2 + u ^ 2 + v ^ 2) - (t ^ 2 + u ^ 2) = v ^ 2 := by
  ring

def cartesianCopy {A : Type} (a : A) : A × A := (a, a)

theorem cartesian_copy_left {A : Type} (a : A) :
    (cartesianCopy a).1 = a := by rfl

theorem cartesian_copy_right {A : Type} (a : A) :
    (cartesianCopy a).2 = a := by rfl

theorem rational_scaling_diagonal_zero (c : ℚ)
    (naturality_at_two : 2 * c = 2 ^ 2 * c) : c = 0 := by
  norm_num at naturality_at_two
  linarith

def noncoordinateDimensions : List (List ℕ) :=
  [[3, 6, 3, 1], [6, 9, 3, 1], [9, 12, 3, 1]]

def noncoordinateRanks : List (List ℕ) :=
  [[3, 2, 1], [6, 2, 1], [9, 2, 1]]

def noncoordinateHomology : List (List ℕ) :=
  [[0, 1, 0, 0], [0, 1, 0, 0], [0, 1, 0, 0]]

theorem finite_noncoordinate_profiles :
    noncoordinateDimensions = [[3, 6, 3, 1], [6, 9, 3, 1], [9, 12, 3, 1]] ∧
    noncoordinateRanks = [[3, 2, 1], [6, 2, 1], [9, 2, 1]] ∧
    noncoordinateHomology = [[0, 1, 0, 0], [0, 1, 0, 0], [0, 1, 0, 0]] := by
  decide

def word13 : List ℕ := [1, 1, 1, 2]
def word22 : List ℕ := [2, 2, 2, 2]

theorem hostile_coefficient_words_separate : word13 ≠ word22 := by
  decide

inductive SearchAuthority where
  | heuristic
  | native
  deriving DecidableEq

def reflectionAuthority : SearchAuthority := .heuristic

theorem reflection_never_proves_itself : reflectionAuthority ≠ .native := by
  decide

end EnvLean.Theory119Core
