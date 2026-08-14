import Mathlib

/-!
# Work 48: finite-variable polynomial normal forms

This file formalizes the algebraic first cut behind `apoly.lawvere`.  For each
finite input arity `n`, `ScalarExpr n` has variables, nullary zero and one,
addition, multiplication, and additive antipode.  Its evaluator lands in
`MvPolynomial (Fin n) ℤ`.

`exists_reification` is a genuine induction on multivariate polynomials.  It
gives a (noncomputable) reifier and proves evaluator-after-reifier for every
integer polynomial.  The result is lifted pointwise to every finite output
tuple, and `SemanticQuotient` is the explicit quotient by evaluator equality.

This is not a formal presentation-completeness theorem for the Python wiring
syntax, a braided/Frobenius/ribbon PROP, or the displayed finite equation panel.
-/

namespace EnvLean.Lawvere

inductive ScalarExpr (n : Nat) where
  | var : Fin n → ScalarExpr n
  | zero : ScalarExpr n
  | one : ScalarExpr n
  | add : ScalarExpr n → ScalarExpr n → ScalarExpr n
  | mul : ScalarExpr n → ScalarExpr n → ScalarExpr n
  | neg : ScalarExpr n → ScalarExpr n

noncomputable def eval : ScalarExpr n → MvPolynomial (Fin n) ℤ
  | .var i => MvPolynomial.X i
  | .zero => 0
  | .one => 1
  | .add p q => eval p + eval q
  | .mul p q => eval p * eval q
  | .neg p => -eval p

def natConst : Nat → ScalarExpr n
  | 0 => .zero
  | k + 1 => .add .one (natConst k)

theorem eval_natConst (k : Nat) :
    eval (natConst (n := n) k) = MvPolynomial.C (Int.ofNat k) := by
  induction k with
  | zero => simp [natConst, eval]
  | succ k ih =>
      simp only [natConst, eval, ih]
      calc
        1 + MvPolynomial.C (Int.ofNat k) =
            MvPolynomial.C 1 + MvPolynomial.C (Int.ofNat k) := by rw [map_one]
        _ = MvPolynomial.C (1 + Int.ofNat k) := by rw [map_add]
        _ = MvPolynomial.C (Int.ofNat (k + 1)) := by
          congr 1
          simp [add_comm]

def intConst : ℤ → ScalarExpr n
  | .ofNat k => natConst k
  | .negSucc k => .neg (natConst (k + 1))

theorem eval_intConst (z : ℤ) :
    eval (intConst (n := n) z) = MvPolynomial.C z := by
  cases z with
  | ofNat k => exact eval_natConst k
  | negSucc k =>
      simp only [intConst, eval, eval_natConst]
      change -MvPolynomial.C (Int.ofNat (k + 1)) =
        MvPolynomial.C (-(Int.ofNat (k + 1)))
      rw [map_neg]

theorem exists_reification (p : MvPolynomial (Fin n) ℤ) :
    ∃ e : ScalarExpr n, eval e = p := by
  induction p using MvPolynomial.induction_on with
  | C coefficient => exact ⟨intConst coefficient, eval_intConst coefficient⟩
  | add p q hp hq =>
      obtain ⟨ep, hep⟩ := hp
      obtain ⟨eq, heq⟩ := hq
      exact ⟨.add ep eq, by simp [eval, hep, heq]⟩
  | mul_X p i hp =>
      obtain ⟨ep, hep⟩ := hp
      exact ⟨.mul ep (.var i), by simp [eval, hep]⟩

noncomputable def reify (p : MvPolynomial (Fin n) ℤ) : ScalarExpr n :=
  (exists_reification p).choose

theorem eval_reify (p : MvPolynomial (Fin n) ℤ) : eval (reify p) = p :=
  (exists_reification p).choose_spec

abbrev TupleExpr (n m : Nat) := Fin m → ScalarExpr n

noncomputable def evalTuple (e : TupleExpr n m) :
    Fin m → MvPolynomial (Fin n) ℤ := fun j => eval (e j)

noncomputable def reifyTuple
    (p : Fin m → MvPolynomial (Fin n) ℤ) : TupleExpr n m :=
  fun j => reify (p j)

theorem eval_reifyTuple (p : Fin m → MvPolynomial (Fin n) ℤ) :
    evalTuple (reifyTuple p) = p := by
  funext j
  exact eval_reify (p j)

noncomputable def KernelEq (left right : TupleExpr n m) : Prop :=
  evalTuple left = evalTuple right

theorem reify_eval_kernel (e : TupleExpr n m) :
    KernelEq (reifyTuple (evalTuple e)) e := by
  unfold KernelEq
  rw [eval_reifyTuple]

noncomputable def kernelSetoid (n m : Nat) : Setoid (TupleExpr n m) where
  r := KernelEq
  iseqv := {
    refl := fun _ => by rfl
    symm := fun h => h.symm
    trans := fun h₁ h₂ => h₁.trans h₂
  }

noncomputable abbrev SemanticQuotient (n m : Nat) :=
  Quotient (kernelSetoid n m)

noncomputable def quotientClass (e : TupleExpr n m) : SemanticQuotient n m :=
  Quotient.mk (kernelSetoid n m) e

theorem quotient_reify_eval (e : TupleExpr n m) :
    quotientClass (reifyTuple (evalTuple e)) = quotientClass e := by
  apply Quotient.sound
  exact reify_eval_kernel e

end EnvLean.Lawvere
