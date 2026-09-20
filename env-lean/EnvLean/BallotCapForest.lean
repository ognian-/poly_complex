import Mathlib

set_option linter.style.header false

/-! # Largest-coordinate cap forests -/

namespace EnvLean.BallotCapForest

universe u

/-- The reusable kernel of an East tuple: `payload` retains the lower
coordinates while `head` is the largest coordinate and `top` is its cap root. -/
structure Node (Payload : Type u) (top : ℕ) where
  head : ℕ
  head_le_top : head ≤ top
  payload : Payload

def Node.IsRoot {Payload : Type u} {top : ℕ} (node : Node Payload top) : Prop :=
  node.head = top

def Node.depth {Payload : Type u} {top : ℕ} (node : Node Payload top) : ℕ :=
  top - node.head

def rootNode {Payload : Type u} (top : ℕ) (payload : Payload) : Node Payload top where
  head := top
  head_le_top := le_rfl
  payload := payload

/-- Raising the largest coordinate is valid whenever the node is not a root. -/
def Node.parent {Payload : Type u} {top : ℕ} (node : Node Payload top)
    (notRoot : ¬ node.IsRoot) : Node Payload top where
  head := node.head + 1
  head_le_top := by
    have strict : node.head < top := lt_of_le_of_ne node.head_le_top notRoot
    omega
  payload := node.payload

theorem rootNode_isRoot {Payload : Type u} (top : ℕ) (payload : Payload) :
    (rootNode top payload).IsRoot := rfl

theorem depth_eq_zero_iff_root {Payload : Type u} {top : ℕ}
    (node : Node Payload top) : node.depth = 0 ↔ node.IsRoot := by
  constructor
  · intro zeroDepth
    have reverse : top ≤ node.head := by
      simpa only [Node.depth, Nat.sub_eq_zero_iff_le] using zeroDepth
    exact Nat.le_antisymm node.head_le_top reverse
  · intro isRoot
    unfold Node.IsRoot at isRoot
    unfold Node.depth
    omega

theorem parent_preserves_payload {Payload : Type u} {top : ℕ}
    (node : Node Payload top) (notRoot : ¬ node.IsRoot) :
    (node.parent notRoot).payload = node.payload := rfl

/-- The depth drops by exactly one at every parent step. -/
theorem parent_depth_add_one {Payload : Type u} {top : ℕ}
    (node : Node Payload top) (notRoot : ¬ node.IsRoot) :
    (node.parent notRoot).depth + 1 = node.depth := by
  have strict : node.head < top := lt_of_le_of_ne node.head_le_top notRoot
  simp [Node.parent, Node.depth]
  omega

theorem parent_depth_lt {Payload : Type u} {top : ℕ}
    (node : Node Payload top) (notRoot : ¬ node.IsRoot) :
    (node.parent notRoot).depth < node.depth := by
  have equality := parent_depth_add_one node notRoot
  omega

/-- A root is uniquely recovered from its retained tail/payload. -/
theorem root_eq_rootNode {Payload : Type u} {top : ℕ}
    (node : Node Payload top) (isRoot : node.IsRoot) :
    node = rootNode top node.payload := by
  cases node with
  | mk head head_le payload =>
      simp [Node.IsRoot] at isRoot
      subst head
      rfl

/-- Root formation is injective: the cap operation does not identify tails. -/
theorem rootNode_injective {Payload : Type u} {top : ℕ} :
    Function.Injective (rootNode (Payload := Payload) top) := by
  intro first second equality
  have payloadEquality := congrArg Node.payload equality
  exact payloadEquality

/-- Every root lies in the image of the cap-root constructor. -/
theorem rootNode_surjective_onto_roots {Payload : Type u} {top : ℕ}
    (node : Node Payload top) (isRoot : node.IsRoot) :
    ∃ payload, rootNode top payload = node := by
  exact ⟨node.payload, (root_eq_rootNode node isRoot).symm⟩

end EnvLean.BallotCapForest

#print axioms EnvLean.BallotCapForest.parent_depth_lt
#print axioms EnvLean.BallotCapForest.root_eq_rootNode
#print axioms EnvLean.BallotCapForest.rootNode_injective
