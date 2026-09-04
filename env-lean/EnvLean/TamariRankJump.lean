import Mathlib.Combinatorics.Enumerative.Catalan.Basic
import Mathlib.Tactic

set_option linter.style.header false
set_option linter.ambiguousOpen false

/-!
# Work 1137: formal core of the Tamari rank-jump theorem

The native bijection and enumeration remain in the independently reconstructed
certificate.  This module verifies the local length calculation and the
generic Catalan/coefficient identity used by its all-size proof.
-/

namespace EnvLean.TamariRankJump

inductive BinaryTree where
  | leaf : BinaryTree
  | node : BinaryTree → BinaryTree → BinaryTree
deriving DecidableEq, Repr

open BinaryTree

def internalVertices : BinaryTree → ℕ
  | leaf => 0
  | node left right => 1 + internalVertices left + internalVertices right

/-- The inversion-length recursion of the Catalan word attached to a tree. -/
def catalanWordLength : BinaryTree → ℕ
  | leaf => 0
  | node left right =>
      catalanWordLength left + catalanWordLength right + internalVertices right

/-- A root Tamari rotation raises length by one plus the size of `third`. -/
theorem root_rotation_length_jump (first second third : BinaryTree) :
    catalanWordLength (node first (node second third)) =
      catalanWordLength (node (node first second) third) +
        (internalVertices third + 1) := by
  simp only [catalanWordLength, internalVertices]
  omega

/-- The neighboring central-binomial coefficient is `m * Catalan m`. -/
theorem mul_catalan_eq_choose_neighbor {m : ℕ} (hm : 0 < m) :
    m * catalan m = Nat.choose (2 * m) (m - 1) := by
  have hchoose := Nat.choose_succ_right_eq (2 * m) (m - 1)
  have hcat := succ_mul_catalan_eq_centralBinom m
  rw [Nat.centralBinom] at hcat
  have hpred : m - 1 + 1 = m := Nat.sub_add_cancel (Nat.one_le_iff_ne_zero.mpr hm.ne')
  have hsub : 2 * m - (m - 1) = m + 1 := by omega
  rw [hpred, hsub] at hchoose
  rw [← hcat] at hchoose
  nlinarith

def predictedRankJumps (n j : ℕ) : ℕ :=
  catalan (j - 1) * Nat.choose (2 * (n - j)) (n - j - 1)

/-- The marked-context derivative coefficient gives the advertised formula. -/
theorem marked_context_factorization {n j : ℕ} (hj : j < n) :
    catalan (j - 1) * ((n - j) * catalan (n - j)) =
      predictedRankJumps n j := by
  have hm : 0 < n - j := Nat.sub_pos_of_lt hj
  rw [mul_catalan_eq_choose_neighbor hm]
  rfl

theorem first_jump_count (n : ℕ) (hn : 1 < n) :
    predictedRankJumps n 1 = Nat.choose (2 * (n - 1)) (n - 2) := by
  have hindex : n - 1 - 1 = n - 2 := by omega
  simp [predictedRankJumps, catalan_zero, hindex]

/-- Reversing an oriented positive jump cannot preserve its sign. -/
theorem reverse_orientation_is_not_positive {source target jump : ℤ}
    (h : target = source + jump) (positive : 0 < jump) :
    ¬ source = target + jump := by
  omega

end EnvLean.TamariRankJump
