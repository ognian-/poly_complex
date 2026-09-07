import Mathlib.Data.Finset.Basic
import Mathlib.Data.Matrix.Basic
import Mathlib.Data.ZMod.Basic
import Mathlib.Tactic

set_option linter.style.header false

/-!
# Work 1820: Krasner residual geometry formal spine

This file formalizes only stable finite and algebraic claims from Works
1775--1819.  It does not formalize the imported Berkovich/perfectoid results,
the analytic functional-calculus Lyapunov theorem, Bing shrinking, or search
completeness.
-/

namespace EnvLean.KrasnerResidualGeometry

section RelationalDescent

def pushBinary {A B : Type*} (q : A → B) (op : A → A → A)
    (x y z : B) : Prop :=
  ∃ a b, q a = x ∧ q b = y ∧ q (op a b) = z

theorem sourceOperation_is_pushWitness {A B : Type*}
    (q : A → B) (op : A → A → A) (a b : A) :
    pushBinary q op (q a) (q b) (q (op a b)) := by
  exact ⟨a, b, rfl, rfl, rfl⟩

theorem pushBinary_comp_forward {A B C : Type*}
    (q : A → B) (r : B → C) (op : A → A → A) (x y z : C)
    (h : pushBinary (r ∘ q) op x y z) :
    ∃ x' y' z', r x' = x ∧ r y' = y ∧ r z' = z ∧
      pushBinary q op x' y' z' := by
  rcases h with ⟨a, b, ha, hb, hab⟩
  exact ⟨q a, q b, q (op a b), ha, hb, hab,
    sourceOperation_is_pushWitness q op a b⟩

theorem pushBinary_comp_backward {A B C : Type*}
    (q : A → B) (r : B → C) (op : A → A → A) (x y z : C)
    (h : ∃ x' y' z', r x' = x ∧ r y' = y ∧ r z' = z ∧
      pushBinary q op x' y' z') :
    pushBinary (r ∘ q) op x y z := by
  rcases h with ⟨x', y', z', hx, hy, hz, a, b, ha, hb, hab⟩
  exact ⟨a, b, by simpa [Function.comp_apply, ha] using hx,
    by simpa [Function.comp_apply, hb] using hy,
    by simpa [Function.comp_apply, hab] using hz⟩

theorem pushBinary_nested_iff {A B C : Type*}
    (q : A → B) (r : B → C) (op : A → A → A) (x y z : C) :
    pushBinary (r ∘ q) op x y z ↔
      ∃ x' y' z', r x' = x ∧ r y' = y ∧ r z' = z ∧
        pushBinary q op x' y' z' := by
  exact ⟨pushBinary_comp_forward q r op x y z,
    pushBinary_comp_backward q r op x y z⟩

end RelationalDescent

section Hyperaddition

inductive Sign where
  | zero | pos | neg
  deriving DecidableEq

open Sign

def allSigns : Finset Sign := {zero, pos, neg}

def signAdd : Sign → Sign → Finset Sign
  | zero, b => {b}
  | a, zero => {a}
  | pos, pos => {pos}
  | neg, neg => {neg}
  | pos, neg => allSigns
  | neg, pos => allSigns

def signAddSets (A B : Finset Sign) : Finset Sign :=
  allSigns.filter fun z => ∃ a ∈ A, ∃ b ∈ B, z ∈ signAdd a b

theorem signHyperaddition_commutative (a b : Sign) :
    signAdd a b = signAdd b a := by
  cases a <;> cases b <;> decide

theorem signHyperaddition_associative (a b c : Sign) :
    signAddSets (signAdd a b) {c} =
      signAddSets {a} (signAdd b c) := by
  cases a <;> cases b <;> cases c <;> decide

inductive QClass where
  | zero | one | two | three
  deriving DecidableEq

open QClass

def selectedQuotientSum : QClass → QClass → QClass
  | QClass.zero, b => b
  | a, QClass.zero => a
  | QClass.one, QClass.one => QClass.zero
  | QClass.one, QClass.two => QClass.one
  | QClass.one, QClass.three => QClass.two
  | QClass.two, QClass.one => QClass.one
  | QClass.two, QClass.two => QClass.zero
  | QClass.two, QClass.three => QClass.one
  | QClass.three, QClass.one => QClass.two
  | QClass.three, QClass.two => QClass.one
  | QClass.three, QClass.three => QClass.zero

theorem selectedQuotientSum_notAssociative :
    selectedQuotientSum (selectedQuotientSum QClass.one QClass.one) QClass.two ≠
      selectedQuotientSum QClass.one
        (selectedQuotientSum QClass.one QClass.two) := by
  simp [selectedQuotientSum]

end Hyperaddition

section CommonRefinement

def leftHistory {A : Type*} (op : A → A → A)
    (a b c middle output : A) : Prop :=
  middle = op a b ∧ output = op middle c

def rightHistory {A : Type*} (op : A → A → A)
    (a b c middle output : A) : Prop :=
  middle = op b c ∧ output = op a middle

theorem associativeSource_refinesBoth {A : Type*} (op : A → A → A)
    (associative : ∀ a b c, op (op a b) c = op a (op b c))
    (a b c : A) :
    leftHistory op a b c (op a b) (op (op a b) c) ∧
      rightHistory op a b c (op b c) (op (op a b) c) := by
  constructor
  · exact ⟨rfl, rfl⟩
  · exact ⟨rfl, associative a b c⟩

end CommonRefinement

section PolynomialAndMatroidControls

theorem F7_minusOne_notSquare :
    ¬ ∃ x : ZMod 7, x * x = -1 := by
  native_decide

theorem exactPlueckerCircuit :
    (1 : ℤ) + 1 - 2 = 0 := by
  norm_num

theorem negativeDiscriminantControl :
    (1 : ℤ) ^ 2 - 4 < 0 := by
  norm_num

end PolynomialAndMatroidControls

section CollisionBlock

open Matrix
abbrev Mat2 (R : Type*) := Matrix (Fin 2) (Fin 2) R

def diagonalResidue : Mat2 ℚ := fun i j =>
  if i = 0 ∧ j = 0 then 1 else if i = 1 ∧ j = 1 then -1 else 0

def offDiagonalResidue : Mat2 ℚ := fun i j =>
  if i = 0 ∧ j = 1 then 1 else if i = 1 ∧ j = 0 then 1 else 0

def diagonalProjector : Mat2 ℚ := fun i j =>
  if i = 0 ∧ j = 0 then 1 else 0

def offDiagonalProjector : Mat2 ℚ := fun _ _ => 1 / 2

def trace2 (A : Mat2 ℚ) : ℚ := A 0 0 + A 1 1
def det2 (A : Mat2 ℚ) : ℚ := A 0 0 * A 1 1 - A 0 1 * A 1 0

theorem collisionResidues_sameCharacteristicData :
    trace2 diagonalResidue = trace2 offDiagonalResidue ∧
      det2 diagonalResidue = det2 offDiagonalResidue := by
  norm_num [trace2, det2, diagonalResidue, offDiagonalResidue]

theorem collisionProjectors_distinct :
    diagonalProjector ≠ offDiagonalProjector := by
  intro h
  have entry := congrFun (congrFun h (0 : Fin 2)) (1 : Fin 2)
  norm_num [diagonalProjector, offDiagonalProjector] at entry

theorem diagonalProjector_idempotent :
    diagonalProjector * diagonalProjector = diagonalProjector := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    norm_num [Matrix.mul_apply, diagonalProjector, Fin.sum_univ_two]

theorem offDiagonalProjector_idempotent :
    offDiagonalProjector * offDiagonalProjector = offDiagonalProjector := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    norm_num [Matrix.mul_apply, offDiagonalProjector, Fin.sum_univ_two]

end CollisionBlock

section BGPParameterConnection

variable {G : Type*} [AddCommGroup G]

theorem BGP_parameterShift_preservesMoment (z p c : G) :
    (z - p) + (c + p) = z + c := by
  abel

theorem BGP_parameterShift_isInvolutive (z p : G) :
    (z - p) + p = z := by
  abel

theorem noFixedParameterAbsorbsEveryShift [Nontrivial G] :
    ¬ ∃ c : G, ∀ p : G, c + p = c := by
  rintro ⟨c, h⟩
  obtain ⟨p, q, hpq⟩ := exists_pair_ne G
  have hshift := h (p - q)
  have hzero : p - q = 0 := by
    apply add_left_cancel (a := c)
    simpa using hshift
  exact hpq (sub_eq_zero.mp hzero)

end BGPParameterConnection

section ValuedPrecision

theorem nine_eq_thirtySix_mod27 :
    (9 : ZMod 27) = 36 := by
  native_decide

theorem nine_ne_thirtySix_mod81 :
    (9 : ZMod 81) ≠ 36 := by
  native_decide

theorem one_ne_ten_mod27 :
    (1 : ZMod 27) ≠ 10 := by
  native_decide

theorem diagonalPrecisionBudget_example :
    (2 : ℕ) + 2 = 4 := by
  norm_num

end ValuedPrecision

section SearchAuthority

inductive RuleAuthority where
  | nativeProof | sourcedTransport | obstruction | residual | heuristic
  deriving DecidableEq

def promotable : RuleAuthority → Bool
  | .nativeProof | .sourcedTransport | .obstruction | .residual => true
  | .heuristic => false

theorem heuristic_notPromotable :
    promotable .heuristic = false := by
  rfl

inductive ShellDisposition where
  | commonSourceCell | unresolvedIncidence
  deriving DecidableEq

theorem incidenceShell_notCommonSource :
    ShellDisposition.unresolvedIncidence ≠ .commonSourceCell := by
  decide

end SearchAuthority

end EnvLean.KrasnerResidualGeometry
