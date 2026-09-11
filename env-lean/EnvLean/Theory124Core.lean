import Mathlib.Tactic

namespace EnvLean.Theory124Core

/-! A finite formal core for Theory 124. It certifies arithmetic shadows,
small chain identities, receiver distinctions, and authority distinctions. It
does not formalize Grassmannian cycle existence, Bloch globalization,
semiregularity or Beltrami--Maurer--Cartan comparison, geometric circle or
cyclotomic structure, global nearby cycles, or any form of the unrestricted
Hodge conjecture. -/

theorem structured_chart_size : 6400 = 6308 + 72 + 8 + 12 := by norm_num
theorem plane_library_size : 15 * 7 ^ 3 = 5145 := by norm_num
theorem plane_gram_rank : 1 + 216 = 217 := by norm_num
theorem primitive_plane_rank : 217 - 1 = 216 := by norm_num
theorem colon_complete_intersection_length : 1 * 1 * 2 * 5 * 6 * 6 = 360 := by norm_num

theorem polarized_pair_count : 348 * 349 / 2 = 60726 := by norm_num
theorem obstruction_quotient_rank : 555 - 108 = 447 := by norm_num
theorem off_diagonal_gain : 447 - 108 = 339 := by norm_num
theorem bilinear_radical_dimension : 348 - 252 = 96 := by norm_num
theorem formal_slice_length : 6 = 1 + 1 + 1 + 1 + 1 + 1 := by norm_num

def compactBoundary (n : ℤ) : ℤ × ℤ := (n, -n)
def boundaryDegree (z : ℤ × ℤ) : ℤ := z.1 + z.2

theorem compact_boundary_is_closed_after_augmentation (n : ℤ) :
    boundaryDegree (compactBoundary n) = 0 := by
  simp [boundaryDegree, compactBoundary]

theorem marked_sign_split : 36 + 150 = 186 := by norm_num
theorem triple_marked_sign_split : 216 + 6450 = 6666 := by norm_num
theorem triple_milnor_number : 6 ^ 6 = 46656 := by norm_num
theorem permutohedral_euler_number : 1 + 4 + 1 = 6 := by norm_num

def tripleFold (c000 c001 c010 c011 c100 c101 c110 c111 : ℤ) : ℤ :=
  -c000 + c001 + c010 - c011 + c100 - c101 - c110 + c111

theorem triple_fold_constant : tripleFold 1 1 1 1 1 1 1 1 = 0 := by
  norm_num [tripleFold]
theorem triple_fold_x : tripleFold (-1) (-1) (-1) (-1) 1 1 1 1 = 0 := by
  norm_num [tripleFold]
theorem triple_fold_xyz : tripleFold (-1) 1 1 (-1) 1 (-1) (-1) 1 = 8 := by
  norm_num [tripleFold]

abbrev V3Z := Fin 3 → ℤ

def gerstenBoundary (v : V3Z) : V3Z := fun i ↦
  if i = 0 then -v 0 + v 1
  else if i = 1 then -v 1 + v 2
  else v 0 - v 2

def augmentation (v : V3Z) : ℤ := v 0 + v 1 + v 2

theorem gersten_boundary_squared_shadow (v : V3Z) :
    augmentation (gerstenBoundary v) = 0 := by
  simp [augmentation, gerstenBoundary]

abbrev V4F2 := Fin 4 → ZMod 2

def upperB (v : V4F2) : V4F2 := fun i ↦ if i = 3 then v 0 else 0

theorem upper_B_squared (v : V4F2) : upperB (upperB v) = 0 := by
  funext i
  fin_cases i <;> simp [upperB]

inductive ChowReceiver where
  | openCubical
  | compactBloch
  | normalFunction
  deriving DecidableEq

theorem open_cycle_is_not_compact_receiver :
    ChowReceiver.openCubical ≠ ChowReceiver.compactBloch := by decide
theorem decomposable_class_is_not_normal_function_receiver :
    ChowReceiver.openCubical ≠ ChowReceiver.normalFunction := by decide

inductive CircleLevel where
  | mixedOperator
  | geometricAction
  | cyclotomicFrobenius
  deriving DecidableEq

theorem mixed_operator_is_not_geometric_circle :
    CircleLevel.mixedOperator ≠ CircleLevel.geometricAction := by decide
theorem geometric_circle_is_not_frobenius :
    CircleLevel.geometricAction ≠ CircleLevel.cyclotomicFrobenius := by decide

inductive MarkingLevel where | factorizationMarked | monodromyOnly | unmarked
  deriving DecidableEq

theorem factorization_marking_is_extra_structure :
    MarkingLevel.factorizationMarked ≠ MarkingLevel.monodromyOnly ∧
    MarkingLevel.factorizationMarked ≠ MarkingLevel.unmarked := by decide

inductive SearchAuthority where | visibility | native | sourceBacked | formal
  deriving DecidableEq

def hypergraphSearchAuthority : SearchAuthority := .visibility

theorem search_cannot_supply_proof_authority :
    hypergraphSearchAuthority ≠ .native ∧
    hypergraphSearchAuthority ≠ .sourceBacked ∧
    hypergraphSearchAuthority ≠ .formal := by decide

end EnvLean.Theory124Core
