import Mathlib

set_option linter.style.header false

/-! # Two-colour full ternary-tree kernel -/

namespace EnvLean.FussOperad218

inductive Color where
  | red | blue
  deriving DecidableEq, Repr

def Color.flip : Color → Color
  | .red => .blue
  | .blue => .red

theorem flip_involutive (c : Color) : c.flip.flip = c := by cases c <;> rfl
theorem flip_ne (c : Color) : c.flip ≠ c := by cases c <;> decide

inductive TernaryTree where
  | leaf
  | node (left middle right : TernaryTree)
  deriving DecidableEq, Repr

def TernaryTree.internalNodes : TernaryTree → ℕ
  | .leaf => 0
  | .node l m r => 1 + l.internalNodes + m.internalNodes + r.internalNodes

def TernaryTree.leaves : TernaryTree → ℕ
  | .leaf => 1
  | .node l m r => l.leaves + m.leaves + r.leaves

theorem leaves_eq_two_internal_add_one (tree : TernaryTree) :
    tree.leaves = 2 * tree.internalNodes + 1 := by
  induction tree with
  | leaf => rfl
  | node l m r hl hm hr =>
      simp [TernaryTree.leaves, TernaryTree.internalNodes, hl, hm, hr]
      omega

def colorAt : Color → ℕ → Color
  | color, 0 => color
  | color, n + 1 => (colorAt color n).flip

theorem colorAt_succ (color : Color) (n : ℕ) :
    colorAt color (n + 1) = (colorAt color n).flip := by rfl

theorem alternating_adjacent (color : Color) (n : ℕ) :
    colorAt color (n + 1) ≠ colorAt color n := by
  rw [colorAt_succ]
  exact flip_ne _

def fussCatalanPrefix : List ℕ := [1, 1, 3, 12, 55, 273]

theorem fuss_prefix_length : fussCatalanPrefix.length = 6 := rfl
theorem fourth_fuss_count : fussCatalanPrefix[4]? = some 55 := rfl

end EnvLean.FussOperad218

#print axioms EnvLean.FussOperad218.flip_involutive
#print axioms EnvLean.FussOperad218.leaves_eq_two_internal_add_one
#print axioms EnvLean.FussOperad218.alternating_adjacent
#print axioms EnvLean.FussOperad218.fuss_prefix_length
#print axioms EnvLean.FussOperad218.fourth_fuss_count
