import Mathlib

set_option linter.style.header false
set_option maxRecDepth 5000

/-!
# Complete-dimensional K7 rank and cancellation client

The large addressed incidence matrices are reconstructed externally.  This
kernel records the reusable exact arithmetic consequences and generic signed
pair-cancellation law without pretending to kernel-check the external rank
calculation.
-/

namespace EnvLean.K7HigherClient

inductive FourFaceKind where
  | K2xK6
  | K3xK5
  | K4xK4
  deriving DecidableEq, Repr

def fourFaceKinds : List FourFaceKind :=
  List.replicate 8 .K2xK6 ++ List.replicate 8 .K3xK5 ++
    List.replicate 4 .K4xK4

def kindCount (kind : FourFaceKind) : Nat := fourFaceKinds.count kind

theorem four_face_type_counts :
    kindCount .K2xK6 = 8 ∧ kindCount .K3xK5 = 8 ∧
      kindCount .K4xK4 = 4 := by decide

def faceVector : List Nat := [132, 330, 300, 120, 20, 1]

def boundaryRanks : List Nat := [131, 199, 101, 19, 1]

def homologyRanks : List Nat := [1, 0, 0, 0, 0, 0]

theorem native_face_counts :
    Fintype.card (Fin 132) = 132 ∧ Fintype.card (Fin 330) = 330 ∧
      Fintype.card (Fin 300) = 300 ∧ Fintype.card (Fin 120) = 120 ∧
      Fintype.card (Fin 20) = 20 ∧ Fintype.card (Fin 1) = 1 := by
  decide

theorem complete_rank_profile : boundaryRanks = [131, 199, 101, 19, 1] := rfl

theorem contractible_betti_arithmetic :
    132 - 131 = 1 ∧
    330 - 131 - 199 = 0 ∧
    300 - 199 - 101 = 0 ∧
    120 - 101 - 19 = 0 ∧
    20 - 19 - 1 = 0 ∧
    1 - 1 = 0 := by norm_num

abbrev SparseChain (n : Nat) := List (Fin n × Int)

def coefficient {n : Nat} : SparseChain n → Fin n → Int
  | [], _ => 0
  | term :: rest, index =>
      (if term.1 = index then term.2 else 0) + coefficient rest index

def pairedBoundary {n : Nat} : List (Fin n) → SparseChain n
  | [] => []
  | face :: rest => (face, 1) :: (face, -1) :: pairedBoundary rest

theorem coefficient_pairedBoundary_zero {n : Nat}
    (faces : List (Fin n)) (index : Fin n) :
    coefficient (pairedBoundary faces) index = 0 := by
  induction faces with
  | nil => rfl
  | cons face rest ih =>
      by_cases same : face = index <;>
        simp [pairedBoundary, coefficient, same, ih]

/-- An externally reconstructed regular four-cell supplies a list of paired
two-face occurrences after expanding its signed three-boundary. -/
theorem four_cell_boundary_square
    (cancellationFaces : Fin 20 → List (Fin 300))
    (cell : Fin 20) (face : Fin 300) :
    coefficient (pairedBoundary (cancellationFaces cell)) face = 0 :=
  coefficient_pairedBoundary_zero (cancellationFaces cell) face

/-- The top-cell calculation has the same pair-cancellation form one degree
higher. -/
theorem top_cell_boundary_square
    (cancellationFaces : List (Fin 120)) (face : Fin 120) :
    coefficient (pairedBoundary cancellationFaces) face = 0 :=
  coefficient_pairedBoundary_zero cancellationFaces face

theorem fourth_kernel_rank : 20 - 19 = 1 := by norm_num

theorem top_boundary_rank : 1 - 0 = 1 := by norm_num

end EnvLean.K7HigherClient

#print axioms EnvLean.K7HigherClient.four_face_type_counts
#print axioms EnvLean.K7HigherClient.coefficient_pairedBoundary_zero
#print axioms EnvLean.K7HigherClient.contractible_betti_arithmetic
