import Mathlib

namespace Theory312Rank

/-- Associativity is not assumed: interchange and a common two-sided unit
already force equality, commutativity, and associativity. The common carrier
must be obtained by the receiver's typed doubly based restriction. -/
theorem interchange_law_producer {A : Type*} (h v : A → A → A) (e : A)
    (hl : ∀ a, h e a = a) (hr : ∀ a, h a e = a)
    (vl : ∀ a, v e a = a) (vr : ∀ a, v a e = a)
    (exchange : ∀ a b c d, v (h a b) (h c d) = h (v a c) (v b d)) :
    (∀ a b, h a b = v a b) ∧ (∀ a b, h a b = h b a) ∧
      (∀ a b c, h (h a b) c = h a (h b c)) := by
  have eqv : ∀ a b, h a b = v a b := by
    intro a b
    have hx := exchange a e e b
    simpa only [hl, hr, vl, vr] using hx.symm
  refine ⟨eqv, ?_, ?_⟩
  · intro a b
    have hx := exchange e a b e
    simpa only [hl, hr, vl, vr, ← eqv] using hx
  · intro a b c
    have hx := exchange a b e c
    simpa only [hl, hr, vl, vr, ← eqv] using hx

inductive TransferTree (A : Type*) where
  | leaf : A → TransferTree A
  | branch : TransferTree A → TransferTree A → TransferTree A

def treeLift {A : Type*} (mul : A → A → A) (H : A → A) : TransferTree A → A
  | .leaf x => x
  | .branch l r => H (mul (treeLift mul H l) (treeLift mul H r))

def isBranch {A : Type*} : TransferTree A → Prop
  | .leaf _ => False
  | .branch _ _ => True

/-- Root-killing mechanism, independent of coefficients and sign convention.
In a linear DGA application K=ker p, H lands in K by pH=0; signed products
preserve K because it is a submodule and a two-sided ideal. -/
theorem higher_tree_root_killed {A B : Type*} (mul : A → A → A)
    (H : A → A) (p : A → B) (z : B) (K : A → Prop)
    (hH : ∀ a, K (H a)) (hp : ∀ a, K a → p a = z)
    (hleft : ∀ a b, K a → K (mul a b))
    (hright : ∀ a b, K b → K (mul a b))
    (l r : TransferTree A) (higher : isBranch l ∨ isBranch r) :
    p (mul (treeLift mul H l) (treeLift mul H r)) = z := by
  apply hp
  rcases higher with hl | hr
  · cases l with
    | leaf a => exact False.elim hl
    | branch a b => exact hleft _ _ (hH _)
  · cases r with
    | leaf a => exact False.elim hr
    | branch a b => exact hright _ _ (hH _)

/-- A separating observer excludes every point of an affine ambiguity set.
This is the logical kernel used after the receiver computes R and all lower
component ambiguity columns. It does not formalize the whole transfer. -/
theorem affine_obstruction {V W : Type*} [AddCommGroup V] [AddCommGroup W]
    (detect : V →+ W) (R : V) (S : Set V)
    (annihilates : ∀ s ∈ S, detect s = 0) (nonzero : detect R ≠ 0) :
    ∀ s ∈ S, R + s ≠ 0 := by
  intro s hs bad
  have hz := congrArg detect bad
  rw [map_add, annihilates s hs, add_zero, map_zero] at hz
  exact nonzero hz

#print axioms interchange_law_producer
#print axioms higher_tree_root_killed
#print axioms affine_obstruction
end Theory312Rank
