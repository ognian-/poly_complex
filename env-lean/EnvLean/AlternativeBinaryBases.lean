import EnvLean.SafeEMLCompiler

set_option linter.style.header false
set_option linter.checkUnivs false

/-!
# Work 128: bounded alternative binary bases

This module compares several exact, deliberately small changes of operation
basis.  The first target has five genuinely binary primitives.  Its compiler
has the same maximal real domain and evaluator as the seven-operation source
language from Work 127.  The later sections record affine difference terms,
group division and heap terms, positive and signed logarithmic coordinates,
and a projective-matrix control.

Every statement is local to the displayed carrier and operation basis.  In
particular, projective matrix equality forgets intermediate partial domains,
and none of the representation maps below supplies carrier cells, phantoms,
or a geometric realization.
-/

namespace EnvLean.DimensionalEquational.AlternativeBinaryBases

noncomputable section

/-! ## The five-binary-operation direct target -/

/-- The exact direct target operations.  All five have arity two: difference,
multiplication, division, shifted exponential, and shifted logarithm. -/
inductive Direct5Op where
  | difference
  | multiplication
  | division
  | expShift
  | logShift
deriving DecidableEq, Repr

/-- Terms over the five binary operations, variables, and the sole constant
`1`.  There are no unary constructors and hence no hidden dummy inputs. -/
inductive Direct5Term (variableCount : ℕ) where
  | var (index : Fin variableCount)
  | one
  | apply (operation : Direct5Op)
      (left right : Direct5Term variableCount)
deriving DecidableEq, Repr

namespace Direct5Term

/-- The real evaluator of the literal five-operation target. -/
def eval {n : ℕ} (valuation : Fin n → ℝ) : Direct5Term n → ℝ
  | .var index => valuation index
  | .one => 1
  | .apply .difference left right => eval valuation left - eval valuation right
  | .apply .multiplication left right => eval valuation left * eval valuation right
  | .apply .division left right => eval valuation left / eval valuation right
  | .apply .expShift left right => eval valuation left + Real.exp (eval valuation right)
  | .apply .logShift left right => eval valuation left + Real.log (eval valuation right)

/-- Strong recursive definedness.  Division retains a nonzero right input and
shifted logarithm retains a positive right input. -/
def Dom {n : ℕ} (valuation : Fin n → ℝ) : Direct5Term n → Prop
  | .var _ => True
  | .one => True
  | .apply .difference left right => Dom valuation left ∧ Dom valuation right
  | .apply .multiplication left right => Dom valuation left ∧ Dom valuation right
  | .apply .division left right =>
      Dom valuation left ∧ Dom valuation right ∧ eval valuation right ≠ 0
  | .apply .expShift left right => Dom valuation left ∧ Dom valuation right
  | .apply .logShift left right =>
      Dom valuation left ∧ Dom valuation right ∧ 0 < eval valuation right

@[simp] theorem eval_var {n : ℕ} (valuation : Fin n → ℝ) (index : Fin n) :
    eval valuation (.var index) = valuation index := rfl

@[simp] theorem eval_one {n : ℕ} (valuation : Fin n → ℝ) :
    eval valuation (.one : Direct5Term n) = 1 := rfl

@[simp] theorem dom_var {n : ℕ} (valuation : Fin n → ℝ) (index : Fin n) :
    Dom valuation (.var index) := trivial

@[simp] theorem dom_one {n : ℕ} (valuation : Fin n → ℝ) :
    Dom valuation (.one : Direct5Term n) := trivial

end Direct5Term

/-- Apply one of the five operations.  This named constructor makes the
binary arity visible to downstream syntax checks. -/
def direct5Apply {n : ℕ} (operation : Direct5Op)
    (left right : Direct5Term n) : Direct5Term n :=
  .apply operation left right

/-- Both children are structurally recoverable: the left argument is never a
dummy argument of a direct5 primitive. -/
theorem direct5Apply_left_injective {n : ℕ} (operation : Direct5Op)
    {left₁ left₂ right : Direct5Term n}
    (equal : direct5Apply operation left₁ right =
      direct5Apply operation left₂ right) :
    left₁ = left₂ := by
  injection equal

/-- Both children are structurally recoverable: the right argument is never
a dummy argument of a direct5 primitive. -/
theorem direct5Apply_right_injective {n : ℕ} (operation : Direct5Op)
    {left right₁ right₂ : Direct5Term n}
    (equal : direct5Apply operation left right₁ =
      direct5Apply operation left right₂) :
    right₁ = right₂ := by
  injection equal

/-- The zero term uses no extra constant: `Z = D(1,1)`. -/
def direct5Zero {n : ℕ} : Direct5Term n :=
  direct5Apply .difference .one .one

@[simp] theorem direct5Zero_dom {n : ℕ} (valuation : Fin n → ℝ) :
    Direct5Term.Dom valuation (direct5Zero : Direct5Term n) := by
  simp [direct5Zero, direct5Apply, Direct5Term.Dom]

@[simp] theorem direct5Zero_eval {n : ℕ} (valuation : Fin n → ℝ) :
    Direct5Term.eval valuation (direct5Zero : Direct5Term n) = 0 := by
  simp [direct5Zero, direct5Apply, Direct5Term.eval]

/-- The literal direct5 compiler for the exact Work-127 seven-operation source
panel. -/
def compileDirect5 {n : ℕ} :
    SafeEMLCompiler.ElementaryTerm n → Direct5Term n
  | .var index => .var index
  | .identity x => compileDirect5 x
  | .negation x => direct5Apply .difference direct5Zero (compileDirect5 x)
  | .reciprocal x => direct5Apply .division .one (compileDirect5 x)
  | .addition x y =>
      direct5Apply .difference (compileDirect5 x)
        (direct5Apply .difference direct5Zero (compileDirect5 y))
  | .multiplication x y =>
      direct5Apply .multiplication (compileDirect5 x) (compileDirect5 y)
  | .exponential x => direct5Apply .expShift direct5Zero (compileDirect5 x)
  | .logarithm x => direct5Apply .logShift direct5Zero (compileDirect5 x)

/-- Exact strong-domain and evaluator square for every typed source term.
This is a theorem about the displayed real partial algebras, not arbitrary
algebras with five binary operations. -/
theorem direct5_compiler_strong_square {n : ℕ} (valuation : Fin n → ℝ)
    (term : SafeEMLCompiler.ElementaryTerm n) :
    (Direct5Term.Dom valuation (compileDirect5 term) ↔
        SafeEMLCompiler.ElementaryTerm.Dom valuation term) ∧
      (SafeEMLCompiler.ElementaryTerm.Dom valuation term →
        Direct5Term.eval valuation (compileDirect5 term) =
          SafeEMLCompiler.ElementaryTerm.eval valuation term) := by
  induction term with
  | var index => exact ⟨Iff.rfl, fun _ => rfl⟩
  | identity x ih =>
      simpa [compileDirect5, SafeEMLCompiler.ElementaryTerm.Dom,
        SafeEMLCompiler.ElementaryTerm.eval] using ih
  | negation x ih =>
      constructor
      · simpa [compileDirect5, direct5Apply, Direct5Term.Dom,
          SafeEMLCompiler.ElementaryTerm.Dom] using ih.1
      · intro defined
        simp [compileDirect5, direct5Apply, Direct5Term.eval,
          SafeEMLCompiler.ElementaryTerm.eval, ih.2 defined]
  | reciprocal x ih =>
      constructor
      · simp only [compileDirect5, direct5Apply, Direct5Term.Dom,
          SafeEMLCompiler.ElementaryTerm.Dom, true_and]
        constructor
        · rintro ⟨targetDom, targetNonzero⟩
          have sourceDom := ih.1.mp targetDom
          have valuesAgree := ih.2 sourceDom
          exact ⟨sourceDom, by rwa [valuesAgree] at targetNonzero⟩
        · rintro ⟨sourceDom, sourceNonzero⟩
          have valuesAgree := ih.2 sourceDom
          exact ⟨ih.1.mpr sourceDom, by rwa [valuesAgree]⟩
      · intro defined
        change SafeEMLCompiler.ElementaryTerm.Dom valuation x ∧
          SafeEMLCompiler.ElementaryTerm.eval valuation x ≠ 0 at defined
        have valuesAgree := ih.2 defined.1
        simp only [compileDirect5, direct5Apply, Direct5Term.eval,
          SafeEMLCompiler.ElementaryTerm.eval, valuesAgree]
  | addition x y ihx ihy =>
      constructor
      · simp only [compileDirect5, direct5Apply, Direct5Term.Dom,
          SafeEMLCompiler.ElementaryTerm.Dom, direct5Zero_dom, true_and]
        exact and_congr ihx.1 ihy.1
      · rintro ⟨xDom, yDom⟩
        simp [compileDirect5, direct5Apply, Direct5Term.eval,
          SafeEMLCompiler.ElementaryTerm.eval, ihx.2 xDom, ihy.2 yDom]
  | multiplication x y ihx ihy =>
      constructor
      · simp only [compileDirect5, direct5Apply, Direct5Term.Dom,
          SafeEMLCompiler.ElementaryTerm.Dom]
        exact and_congr ihx.1 ihy.1
      · rintro ⟨xDom, yDom⟩
        simp [compileDirect5, direct5Apply, Direct5Term.eval,
          SafeEMLCompiler.ElementaryTerm.eval, ihx.2 xDom, ihy.2 yDom]
  | exponential x ih =>
      constructor
      · simpa [compileDirect5, direct5Apply, Direct5Term.Dom,
          SafeEMLCompiler.ElementaryTerm.Dom] using ih.1
      · intro defined
        simp [compileDirect5, direct5Apply, Direct5Term.eval,
          SafeEMLCompiler.ElementaryTerm.eval, ih.2 defined]
  | logarithm x ih =>
      constructor
      · simp only [compileDirect5, direct5Apply, Direct5Term.Dom,
          SafeEMLCompiler.ElementaryTerm.Dom]
        constructor
        · rintro ⟨_zeroDom, targetDom, targetPositive⟩
          have sourceDom := ih.1.mp targetDom
          have valuesAgree := ih.2 sourceDom
          exact ⟨sourceDom, by rwa [valuesAgree] at targetPositive⟩
        · rintro ⟨sourceDom, sourcePositive⟩
          have valuesAgree := ih.2 sourceDom
          exact ⟨direct5Zero_dom valuation, ih.1.mpr sourceDom,
            by rwa [valuesAgree]⟩
      · intro defined
        change SafeEMLCompiler.ElementaryTerm.Dom valuation x ∧
          0 < SafeEMLCompiler.ElementaryTerm.eval valuation x at defined
        have valuesAgree := ih.2 defined.1
        simp [compileDirect5, direct5Apply, Direct5Term.eval,
          SafeEMLCompiler.ElementaryTerm.eval, valuesAgree]

theorem direct5_compiler_domain_square {n : ℕ} (valuation : Fin n → ℝ)
    (term : SafeEMLCompiler.ElementaryTerm n) :
    Direct5Term.Dom valuation (compileDirect5 term) ↔
      SafeEMLCompiler.ElementaryTerm.Dom valuation term :=
  (direct5_compiler_strong_square valuation term).1

theorem direct5_compiler_evaluator_square {n : ℕ} (valuation : Fin n → ℝ)
    (term : SafeEMLCompiler.ElementaryTerm n)
    (defined : SafeEMLCompiler.ElementaryTerm.Dom valuation term) :
    Direct5Term.eval valuation (compileDirect5 term) =
      SafeEMLCompiler.ElementaryTerm.eval valuation term :=
  (direct5_compiler_strong_square valuation term).2 defined

/-- Raw evaluator of one direct5 primitive, used only to certify that neither
of its two displayed inputs is semantically dummy. -/
def Direct5Op.eval : Direct5Op → ℝ → ℝ → ℝ
  | .difference, left, right => left - right
  | .multiplication, left, right => left * right
  | .division, left, right => left / right
  | .expShift, left, right => left + Real.exp right
  | .logShift, left, right => left + Real.log right

/-- Primitive-level domain, before recursive child domains are added. -/
def Direct5Op.Dom : Direct5Op → ℝ → ℝ → Prop
  | .difference, _, _ => True
  | .multiplication, _, _ => True
  | .division, _, right => right ≠ 0
  | .expShift, _, _ => True
  | .logShift, _, right => 0 < right

/-- Every direct5 primitive has a domain-valid witness on which changing the
left input changes its value. -/
theorem direct5_primitive_depends_on_left (operation : Direct5Op) :
    ∃ (right left₁ left₂ : ℝ),
      operation.Dom left₁ right ∧ operation.Dom left₂ right ∧
        operation.eval left₁ right ≠ operation.eval left₂ right := by
  cases operation
  · exact ⟨1, 0, 1, by trivial, by trivial, by norm_num [Direct5Op.eval]⟩
  · exact ⟨1, 0, 1, by trivial, by trivial, by norm_num [Direct5Op.eval]⟩
  · exact ⟨1, 0, 1, by norm_num [Direct5Op.Dom],
      by norm_num [Direct5Op.Dom], by norm_num [Direct5Op.eval]⟩
  · refine ⟨1, 0, 1, by trivial, by trivial, ?_⟩
    norm_num [Direct5Op.eval]
  · exact ⟨1, 0, 1, by norm_num [Direct5Op.Dom],
      by norm_num [Direct5Op.Dom], by norm_num [Direct5Op.eval]⟩

/-- Every direct5 primitive also has a domain-valid witness on which changing
the right input changes its value. -/
theorem direct5_primitive_depends_on_right (operation : Direct5Op) :
    ∃ (left right₁ right₂ : ℝ),
      operation.Dom left right₁ ∧ operation.Dom left right₂ ∧
        operation.eval left right₁ ≠ operation.eval left right₂ := by
  cases operation
  · exact ⟨0, 0, 1, by trivial, by trivial, by norm_num [Direct5Op.eval]⟩
  · exact ⟨1, 0, 1, by trivial, by trivial, by norm_num [Direct5Op.eval]⟩
  · exact ⟨1, 1, 2, by norm_num [Direct5Op.Dom],
      by norm_num [Direct5Op.Dom], by norm_num [Direct5Op.eval]⟩
  · refine ⟨0, 0, 1, by trivial, by trivial, ?_⟩
    simpa [Direct5Op.eval] using ne_of_lt (Real.exp_lt_exp.mpr zero_lt_one)
  · exact ⟨0, 1, Real.exp 1, by norm_num [Direct5Op.Dom],
      Real.exp_pos 1, by simp [Direct5Op.eval]⟩

/-! ## Difference terms and exact affine normal forms -/

/-- A binary-difference language with variables and the constant `1`. -/
inductive DifferenceTerm (variableCount : ℕ) where
  | var (index : Fin variableCount)
  | one
  | sub (left right : DifferenceTerm variableCount)
deriving DecidableEq, Repr

namespace DifferenceTerm

def eval {n : ℕ} (valuation : Fin n → ℝ) : DifferenceTerm n → ℝ
  | .var index => valuation index
  | .one => 1
  | .sub left right => eval valuation left - eval valuation right

end DifferenceTerm

/-- Exact integer-affine coordinates of a difference term. -/
structure AffineNormalForm (variableCount : ℕ) where
  constant : ℤ
  coefficient : Fin variableCount → ℤ

namespace AffineNormalForm

def eval {n : ℕ} (form : AffineNormalForm n) (valuation : Fin n → ℝ) : ℝ :=
  (form.constant : ℝ) + ∑ index, (form.coefficient index : ℝ) * valuation index

def one {n : ℕ} : AffineNormalForm n where
  constant := 1
  coefficient := fun _ => 0

def basisVector {n : ℕ} (index : Fin n) : AffineNormalForm n where
  constant := 0
  coefficient := fun candidate => if candidate = index then 1 else 0

def sub {n : ℕ} (left right : AffineNormalForm n) : AffineNormalForm n where
  constant := left.constant - right.constant
  coefficient := fun index => left.coefficient index - right.coefficient index

theorem eval_one {n : ℕ} (valuation : Fin n → ℝ) :
    eval (one : AffineNormalForm n) valuation = 1 := by
  simp [eval, one]

theorem eval_basisVector {n : ℕ} (valuation : Fin n → ℝ) (index : Fin n) :
    eval (basisVector index) valuation = valuation index := by
  simp [eval, basisVector]

theorem eval_sub {n : ℕ} (left right : AffineNormalForm n)
    (valuation : Fin n → ℝ) :
    eval (sub left right) valuation = eval left valuation - eval right valuation := by
  simp only [eval, sub, Int.cast_sub]
  simp_rw [sub_mul]
  rw [Finset.sum_sub_distrib]
  ring

end AffineNormalForm

/-- Structural normalization into exact affine integer coordinates. -/
def normalizeDifference {n : ℕ} : DifferenceTerm n → AffineNormalForm n
  | .var index => .basisVector index
  | .one => .one
  | .sub left right =>
      .sub (normalizeDifference left) (normalizeDifference right)

theorem normalizeDifference_sound {n : ℕ} (valuation : Fin n → ℝ)
    (term : DifferenceTerm n) :
    (normalizeDifference term).eval valuation = DifferenceTerm.eval valuation term := by
  induction term with
  | var index => exact AffineNormalForm.eval_basisVector valuation index
  | one => exact AffineNormalForm.eval_one valuation
  | sub left right ihLeft ihRight =>
      rw [normalizeDifference, AffineNormalForm.eval_sub, ihLeft, ihRight]
      rfl

/-- The `id/neg/add` source fragment used for the difference-basis check. -/
inductive AdditiveSourceTerm (variableCount : ℕ) where
  | var (index : Fin variableCount)
  | identity (term : AdditiveSourceTerm variableCount)
  | negation (term : AdditiveSourceTerm variableCount)
  | addition (left right : AdditiveSourceTerm variableCount)
deriving DecidableEq, Repr

namespace AdditiveSourceTerm

def eval {n : ℕ} (valuation : Fin n → ℝ) : AdditiveSourceTerm n → ℝ
  | .var index => valuation index
  | .identity term => eval valuation term
  | .negation term => -eval valuation term
  | .addition left right => eval valuation left + eval valuation right

end AdditiveSourceTerm

def differenceZero {n : ℕ} : DifferenceTerm n := .sub .one .one

/-- Identity is erased, negation is `0-x`, and addition is `x-(0-y)`. -/
def compileDifference {n : ℕ} : AdditiveSourceTerm n → DifferenceTerm n
  | .var index => .var index
  | .identity term => compileDifference term
  | .negation term => .sub differenceZero (compileDifference term)
  | .addition left right =>
      .sub (compileDifference left) (.sub differenceZero (compileDifference right))

theorem compileDifference_evaluator_square {n : ℕ} (valuation : Fin n → ℝ)
    (term : AdditiveSourceTerm n) :
    DifferenceTerm.eval valuation (compileDifference term) =
      AdditiveSourceTerm.eval valuation term := by
  induction term with
  | var index => rfl
  | identity term ih => simpa [compileDifference, AdditiveSourceTerm.eval] using ih
  | negation term ih =>
      simp [compileDifference, differenceZero, DifferenceTerm.eval,
        AdditiveSourceTerm.eval, ih]
  | addition left right ihLeft ihRight =>
      simp [compileDifference, differenceZero, DifferenceTerm.eval,
        AdditiveSourceTerm.eval, ihLeft, ihRight]

/-- A finite tuple of difference terms, viewed as an affine matrix with a
constant column. -/
abbrev DifferenceProgram (rowCount variableCount : ℕ) :=
  Fin rowCount → DifferenceTerm variableCount

abbrev AffineMatrix (rowCount variableCount : ℕ) :=
  Fin rowCount → AffineNormalForm variableCount

def normalizeDifferenceMatrix {rows columnCount : ℕ}
    (program : DifferenceProgram rows columnCount) : AffineMatrix rows columnCount :=
  fun row => normalizeDifference (program row)

def evalDifferenceProgram {rows columnCount : ℕ}
    (program : DifferenceProgram rows columnCount)
    (valuation : Fin columnCount → ℝ) : Fin rows → ℝ :=
  fun row => DifferenceTerm.eval valuation (program row)

def evalAffineMatrix {rows columnCount : ℕ}
    (matrix : AffineMatrix rows columnCount)
    (valuation : Fin columnCount → ℝ) : Fin rows → ℝ :=
  fun row => (matrix row).eval valuation

/-- Rowwise affine-matrix evaluation is exactly the original difference
program evaluation. -/
theorem normalizeDifferenceMatrix_sound {rows columnCount : ℕ}
    (program : DifferenceProgram rows columnCount)
    (valuation : Fin columnCount → ℝ) :
    evalAffineMatrix (normalizeDifferenceMatrix program) valuation =
      evalDifferenceProgram program valuation := by
  funext row
  exact normalizeDifference_sound valuation (program row)

/-! ## Group division and heap coordinates -/

section GroupDivision

variable {G : Type*} [Group G]

/-- The single group-division operation `Q(x,y)=x*y⁻¹`. -/
def groupDivision (x y : G) : G := x * y⁻¹

/-- Inverse derived from `Q` and the group unit. -/
def groupInverseFromDivision (x : G) : G := groupDivision 1 x

/-- Product derived from two `Q` nodes and the group unit. -/
def groupProductFromDivision (x y : G) : G :=
  groupDivision x (groupDivision 1 y)

/-- The heap word `x*y⁻¹*z`, expressed entirely through `Q` and `1`. -/
def groupHeap (x y z : G) : G :=
  groupProductFromDivision (groupDivision x y) z

theorem groupInverseFromDivision_eq (x : G) :
    groupInverseFromDivision x = x⁻¹ := by
  simp [groupInverseFromDivision, groupDivision]

theorem groupProductFromDivision_eq (x y : G) :
    groupProductFromDivision x y = x * y := by
  simp [groupProductFromDivision, groupDivision]

theorem groupHeap_eq (x y z : G) :
    groupHeap x y z = x * y⁻¹ * z := by
  simp [groupHeap, groupProductFromDivision, groupDivision]

/-- First Mal'cev identity of the derived heap. -/
theorem groupHeap_malcev_left (x y : G) : groupHeap x y y = x := by
  simp [groupHeap_eq]

/-- Second Mal'cev identity of the derived heap. -/
theorem groupHeap_malcev_right (x y : G) : groupHeap x x y = y := by
  simp [groupHeap_eq]

/-- Para-associativity of the group-derived heap. -/
theorem groupHeap_para_associative (x y z u v : G) :
    groupHeap (groupHeap x y z) u v = groupHeap x y (groupHeap z u v) := by
  simp only [groupHeap_eq]
  group

end GroupDivision

/-! ## Positive-real logarithmic division coordinates -/

/-- Strictly positive real numbers with their ordinary subtype topology. -/
abbrev PositiveReal := {value : ℝ // 0 < value}

def positiveDivision (x y : PositiveReal) : PositiveReal :=
  ⟨x.1 / y.1, div_pos x.2 y.2⟩

def positiveMultiplication (x y : PositiveReal) : PositiveReal :=
  ⟨x.1 * y.1, mul_pos x.2 y.2⟩

def positiveAddition (x y : PositiveReal) : PositiveReal :=
  ⟨x.1 + y.1, add_pos x.2 y.2⟩

def positiveLog (x : PositiveReal) : ℝ := Real.log x.1

def positiveExp (x : ℝ) : PositiveReal := ⟨Real.exp x, Real.exp_pos x⟩

/-- The exact log/exp equivalence between the positive component and the
affine real line. -/
def positiveLogEquiv : PositiveReal ≃ ℝ where
  toFun := positiveLog
  invFun := positiveExp
  left_inv := fun x => by
    apply Subtype.ext
    exact Real.exp_log x.2
  right_inv := Real.log_exp

/-- The equivalence is genuinely topological for the ordinary subtype
topology; this is stronger than merely naming an evaluator bijection. -/
def positiveLogHomeomorph : PositiveReal ≃ₜ ℝ where
  toEquiv := positiveLogEquiv
  continuous_toFun := Real.continuous_log'
  continuous_invFun := Real.continuous_exp.subtype_mk fun x => Real.exp_pos x

/-- Division is subtraction in positive logarithmic coordinates. -/
theorem positive_log_division_square (x y : PositiveReal) :
    positiveLog (positiveDivision x y) = positiveLog x - positiveLog y := by
  rw [positiveLog, positiveDivision, positiveLog, positiveLog]
  exact Real.log_div x.2.ne' y.2.ne'

/-- Exponentiation is the inverse square: subtraction exponentiates to
positive division. -/
theorem positive_exp_subtraction_square (x y : ℝ) :
    positiveExp (x - y) = positiveDivision (positiveExp x) (positiveExp y) := by
  apply Subtype.ext
  exact Real.exp_sub x y

/-! ## Nonzero-real sign/log coordinates -/

/-- The two real signs, retained as an honest subspace of the reals. -/
abbrev SignReal := {value : ℝ // value = 1 ∨ value = -1}

/-- Nonzero reals with their ordinary subtype topology. -/
abbrev NonzeroReal := {value : ℝ // value ≠ 0}

def signMultiplication (left right : SignReal) : SignReal := by
  refine ⟨left.1 * right.1, ?_⟩
  rcases left.2 with leftPositive | leftNegative <;>
    rcases right.2 with rightPositive | rightNegative
  · left
    rw [leftPositive, rightPositive]
    norm_num
  · right
    rw [leftPositive, rightNegative]
    norm_num
  · right
    rw [leftNegative, rightPositive]
    norm_num
  · left
    rw [leftNegative, rightNegative]
    norm_num

def signInverse (sign : SignReal) : SignReal := sign

/-- Boolean presentation of the two signs: `false` is `+1`, `true` is `-1`. -/
def signBit (sign : SignReal) : Bool :=
  if sign.1 = 1 then false else true

/-- Sign multiplication is XOR-like under the explicit Boolean coding. -/
theorem signBit_multiplication_xor (left right : SignReal) :
    signBit (signMultiplication left right) =
      Bool.xor (signBit left) (signBit right) := by
  rcases left.2 with leftPositive | leftNegative
  · rcases right.2 with rightPositive | rightNegative
    · simp [signBit, signMultiplication, leftPositive, rightPositive]
    · simp [signBit, signMultiplication, leftPositive, rightNegative]
  · rcases right.2 with rightPositive | rightNegative
    · simp [signBit, signMultiplication, leftNegative, rightPositive]
    · simp [signBit, signMultiplication, leftNegative, rightNegative]

/-- The sign as `x/|x|`; this formula is continuous on the punctured line. -/
def realSign (x : NonzeroReal) : SignReal := by
  refine ⟨x.1 / |x.1|, ?_⟩
  by_cases positive : 0 < x.1
  · left
    rw [abs_of_pos positive]
    exact div_self x.2
  · right
    have negative : x.1 < 0 := by
      exact lt_of_le_of_ne (le_of_not_gt positive) x.2
    rw [abs_of_neg negative]
    rw [div_neg, div_self x.2]

def logMagnitude (x : NonzeroReal) : ℝ := Real.log |x.1|

def signLogForward (x : NonzeroReal) : SignReal × ℝ :=
  (realSign x, logMagnitude x)

def signLogInverse (coordinate : SignReal × ℝ) : NonzeroReal := by
  refine ⟨coordinate.1.1 * Real.exp coordinate.2, ?_⟩
  exact mul_ne_zero
    (by rcases coordinate.1.2 with h | h <;> rw [h] <;> norm_num)
    (Real.exp_ne_zero coordinate.2)

theorem sign_abs_eq_one (sign : SignReal) : |sign.1| = 1 := by
  rcases sign.2 with h | h <;> rw [h] <;> norm_num

theorem sign_ne_zero (sign : SignReal) : sign.1 ≠ 0 := by
  rcases sign.2 with h | h <;> rw [h] <;> norm_num

/-- Reconstructing after taking sign/log coordinates returns the original
nonzero real exactly. -/
theorem signLogInverse_forward (x : NonzeroReal) :
    signLogInverse (signLogForward x) = x := by
  apply Subtype.ext
  change (x.1 / |x.1|) * Real.exp (Real.log |x.1|) = x.1
  rw [Real.exp_log (abs_pos.mpr x.2)]
  exact div_mul_cancel₀ x.1 (abs_ne_zero.mpr x.2)

/-- Taking sign/log coordinates after reconstruction returns both coordinates
exactly. -/
theorem signLogForward_inverse (coordinate : SignReal × ℝ) :
    signLogForward (signLogInverse coordinate) = coordinate := by
  rcases coordinate with ⟨sign, magnitude⟩
  apply Prod.ext
  · apply Subtype.ext
    simp only [signLogForward, signLogInverse, realSign]
    rw [abs_mul, sign_abs_eq_one]
    simp only [one_mul, abs_of_pos (Real.exp_pos magnitude)]
    field_simp
  · simp only [signLogForward, signLogInverse, logMagnitude]
    rw [abs_mul, sign_abs_eq_one]
    simp [abs_of_pos (Real.exp_pos magnitude), Real.log_exp]

/-- The global algebraic sign/log coordinate equivalence. -/
def signLogEquiv : NonzeroReal ≃ (SignReal × ℝ) where
  toFun := signLogForward
  invFun := signLogInverse
  left_inv := signLogInverse_forward
  right_inv := signLogForward_inverse

theorem continuous_realSign : Continuous realSign := by
  apply Continuous.subtype_mk
  exact continuous_subtype_val.div continuous_subtype_val.abs
    (fun x => abs_ne_zero.mpr x.2)

theorem continuous_logMagnitude : Continuous logMagnitude := by
  convert Real.continuous_log using 1
  funext x
  exact Real.log_abs x.1

theorem continuous_signLogInverse : Continuous signLogInverse := by
  apply Continuous.subtype_mk
  exact (continuous_subtype_val.comp continuous_fst).mul
    (Real.continuous_exp.comp continuous_snd)

/-- The sign/log equivalence is an actual homeomorphism for the ordinary
subspace/product topologies, not a topology transported by declaration. -/
def signLogHomeomorph : NonzeroReal ≃ₜ (SignReal × ℝ) where
  toEquiv := signLogEquiv
  continuous_toFun := continuous_realSign.prodMk continuous_logMagnitude
  continuous_invFun := continuous_signLogInverse

def nonzeroDivision (x y : NonzeroReal) : NonzeroReal :=
  ⟨x.1 / y.1, div_ne_zero x.2 y.2⟩

theorem realSign_eq_one_of_pos (x : NonzeroReal) (positive : 0 < x.1) :
    (realSign x).1 = 1 := by
  simp [realSign, abs_of_pos positive, div_self x.2]

theorem realSign_eq_neg_one_of_neg (x : NonzeroReal) (negative : x.1 < 0) :
    (realSign x).1 = -1 := by
  simp only [realSign, abs_of_neg negative]
  rw [div_neg, div_self x.2]

/-- Sign/log division is XOR-like sign multiplication together with magnitude
subtraction. -/
theorem signLog_division_square (x y : NonzeroReal) :
    signLogForward (nonzeroDivision x y) =
      (signMultiplication (realSign x) (realSign y),
        logMagnitude x - logMagnitude y) := by
  apply Prod.ext
  · apply Subtype.ext
    change (realSign (nonzeroDivision x y)).1 =
      (realSign x).1 * (realSign y).1
    by_cases xPositive : 0 < x.1
    · by_cases yPositive : 0 < y.1
      · rw [realSign_eq_one_of_pos (nonzeroDivision x y)
            (div_pos xPositive yPositive),
          realSign_eq_one_of_pos x xPositive, realSign_eq_one_of_pos y yPositive]
        norm_num [signMultiplication]
      · have yNegative : y.1 < 0 := by
          exact lt_of_le_of_ne (le_of_not_gt yPositive) y.2
        rw [realSign_eq_neg_one_of_neg (nonzeroDivision x y)
            (div_neg_of_pos_of_neg xPositive yNegative),
          realSign_eq_one_of_pos x xPositive,
          realSign_eq_neg_one_of_neg y yNegative]
        norm_num [signMultiplication]
    · have xNegative : x.1 < 0 := by
        exact lt_of_le_of_ne (le_of_not_gt xPositive) x.2
      by_cases yPositive : 0 < y.1
      · rw [realSign_eq_neg_one_of_neg (nonzeroDivision x y)
            (div_neg_of_neg_of_pos xNegative yPositive),
          realSign_eq_neg_one_of_neg x xNegative,
          realSign_eq_one_of_pos y yPositive]
        norm_num [signMultiplication]
      · have yNegative : y.1 < 0 := by
          exact lt_of_le_of_ne (le_of_not_gt yPositive) y.2
        rw [realSign_eq_one_of_pos (nonzeroDivision x y)
            (div_pos_of_neg_of_neg xNegative yNegative),
          realSign_eq_neg_one_of_neg x xNegative,
          realSign_eq_neg_one_of_neg y yNegative]
        norm_num [signMultiplication]
  · simp only [signLogForward, nonzeroDivision, logMagnitude]
    rw [abs_div, Real.log_div (abs_pos.mpr x.2).ne' (abs_pos.mpr y.2).ne']

/-! ## Log-sum-exp coordinates for positive addition -/

/-- The binary log-coordinate operation
`J(a,b)=log(exp(a)+exp(b))`. -/
def logAddJ (left right : ℝ) : ℝ :=
  Real.log (Real.exp left + Real.exp right)

/-- The evaluator square from `J` to ordinary addition of positive reals. -/
theorem logAddJ_exp_square (left right : ℝ) :
    Real.exp (logAddJ left right) = Real.exp left + Real.exp right := by
  rw [logAddJ, Real.exp_log]
  exact add_pos (Real.exp_pos left) (Real.exp_pos right)

/-- Transporting positive addition through the log homeomorphism gives `J`. -/
theorem positive_log_addition_square (left right : PositiveReal) :
    positiveLog (positiveAddition left right) =
      logAddJ (positiveLog left) (positiveLog right) := by
  simp only [positiveLog, positiveAddition, logAddJ]
  rw [Real.exp_log left.2, Real.exp_log right.2]

/-! ## Möbius matrices and the strong-domain composition control -/

/-- A literal real `2 × 2` Möbius matrix.  No quotient by nonzero scalar is
taken in the data structure, so exact equality is stronger than projective
equality. -/
structure MobiusMatrix where
  a : ℝ
  b : ℝ
  c : ℝ
  d : ℝ
deriving DecidableEq

namespace MobiusMatrix

/-- The ordinary partial fractional-linear evaluator. -/
def eval (matrix : MobiusMatrix) (x : ℝ) : ℝ :=
  (matrix.a * x + matrix.b) / (matrix.c * x + matrix.d)

def Dom (matrix : MobiusMatrix) (x : ℝ) : Prop :=
  matrix.c * x + matrix.d ≠ 0

/-- Matrix product representing `outer ∘ inner`. -/
def compose (outer inner : MobiusMatrix) : MobiusMatrix where
  a := outer.a * inner.a + outer.b * inner.c
  b := outer.a * inner.b + outer.b * inner.d
  c := outer.c * inner.a + outer.d * inner.c
  d := outer.c * inner.b + outer.d * inner.d

def identity : MobiusMatrix where
  a := 1
  b := 0
  c := 0
  d := 1

def reciprocal : MobiusMatrix where
  a := 0
  b := 1
  c := 1
  d := 0

/-- Strong sequential domain retains both the inner and outer denominator
checks instead of normalizing only the composite matrix. -/
def SequentialDom (outer inner : MobiusMatrix) (x : ℝ) : Prop :=
  inner.Dom x ∧ outer.Dom (inner.eval x)

theorem compose_denominator (outer inner : MobiusMatrix) (x : ℝ)
    (innerDefined : inner.Dom x) :
    (compose outer inner).c * x + (compose outer inner).d =
      (inner.c * x + inner.d) *
        (outer.c * inner.eval x + outer.d) := by
  unfold Dom at innerDefined
  simp only [compose, eval]
  field_simp
  ring

/-- Matrix composition evaluates as sequential application whenever the full
strong sequential domain is retained. -/
theorem compose_evaluator_square (outer inner : MobiusMatrix) (x : ℝ)
    (defined : SequentialDom outer inner x) :
    (compose outer inner).eval x = outer.eval (inner.eval x) := by
  rcases defined with ⟨innerDefined, outerDefined⟩
  have composedDefined : (compose outer inner).Dom x := by
    unfold Dom
    rw [compose_denominator outer inner x innerDefined]
    exact mul_ne_zero innerDefined outerDefined
  unfold Dom at innerDefined outerDefined composedDefined
  simp only [eval, compose]
  field_simp
  ring

@[simp] theorem reciprocal_dom_iff (x : ℝ) :
    reciprocal.Dom x ↔ x ≠ 0 := by
  simp [Dom, reciprocal]

@[simp] theorem identity_dom (x : ℝ) : identity.Dom x := by
  simp [Dom, identity]

theorem reciprocal_eval (x : ℝ) : reciprocal.eval x = 1 / x := by
  simp [eval, reciprocal]

/-- Two reciprocal matrices multiply to the exact identity matrix, hence in
particular to the identity projective class. -/
theorem reciprocal_compose_reciprocal_matrix :
    compose reciprocal reciprocal = identity := by
  norm_num [compose, reciprocal, identity]

/-- The retained domain of the two-step reciprocal path is exactly `x ≠ 0`. -/
theorem reciprocal_squared_sequential_domain_iff (x : ℝ) :
    SequentialDom reciprocal reciprocal x ↔ x ≠ 0 := by
  rw [SequentialDom, reciprocal_dom_iff, reciprocal_dom_iff, reciprocal_eval]
  constructor
  · exact fun defined => defined.1
  · intro nonzero
    exact ⟨nonzero, one_div_ne_zero nonzero⟩

/-- On its strong domain, the two-step reciprocal evaluator is identity. -/
theorem reciprocal_squared_evaluator (x : ℝ) (nonzero : x ≠ 0) :
    reciprocal.eval (reciprocal.eval x) = x := by
  rw [reciprocal_eval, reciprocal_eval]
  field_simp [nonzero]

/-- Sharp control: the identity matrix is defined at zero, while the
two-reciprocal path with that same composite matrix is not.  Projective
matrix equality therefore does not imply strong partial-map equality. -/
theorem reciprocal_squared_not_affine_identity_domain :
    ¬ (SequentialDom reciprocal reciprocal 0 ↔ identity.Dom 0) := by
  rw [reciprocal_squared_sequential_domain_iff]
  norm_num

end MobiusMatrix

/-! ## Literal representation rank and deliberately absent geometry -/

/-- The direct5 compiler changes operation representation once. -/
def direct5CompilerRank : LiteralRank where
  kind := .representation
  degree := 1

/-- The alternative-coordinate comparisons are also representation arrows,
not rewrite, chain-linearization, or geometric ranks. -/
def alternativeCoordinateRank : LiteralRank where
  kind := .representation
  degree := 1

theorem direct5CompilerRank_is_representation :
    direct5CompilerRank.kind = .representation := rfl

theorem alternativeCoordinateRank_is_representation :
    alternativeCoordinateRank.kind = .representation := rfl

theorem direct5CompilerRank_not_geometric :
    direct5CompilerRank.kind ≠ .geometric := by decide

/-- No carrier-cell implementation of an alternative primitive is present. -/
def carrierRealization : Option Unit := none

/-- No phantom repair or phantom-count certificate is present. -/
def phantomCount : Option ℕ := none

/-- No geometric attaching-map realization is present. -/
def geometricRealization : Option Unit := none

/-- No rank-skip geometric repair cost is inferred from direct compilation. -/
def rankSkipCost : Option ℕ := none

theorem carrierRealization_is_absent : carrierRealization = none := rfl
theorem phantomCount_is_absent : phantomCount = none := rfl
theorem geometricRealization_is_absent : geometricRealization = none := rfl
theorem rankSkipCost_is_absent : rankSkipCost = none := rfl

/-! ## Focused release-surface axiom audit -/

#print axioms direct5_primitive_depends_on_left
#print axioms direct5_primitive_depends_on_right
#print axioms direct5_compiler_domain_square
#print axioms direct5_compiler_evaluator_square
#print axioms normalizeDifferenceMatrix_sound
#print axioms groupHeap_malcev_left
#print axioms groupHeap_para_associative
#print axioms positive_log_division_square
#print axioms positiveLogHomeomorph
#print axioms signBit_multiplication_xor
#print axioms signLog_division_square
#print axioms signLogHomeomorph
#print axioms logAddJ_exp_square
#print axioms MobiusMatrix.compose_evaluator_square
#print axioms MobiusMatrix.reciprocal_compose_reciprocal_matrix
#print axioms MobiusMatrix.reciprocal_squared_not_affine_identity_domain
#print axioms direct5CompilerRank_is_representation
#print axioms direct5CompilerRank_not_geometric
#print axioms carrierRealization_is_absent
#print axioms phantomCount_is_absent
#print axioms geometricRealization_is_absent
#print axioms rankSkipCost_is_absent

end

end EnvLean.DimensionalEquational.AlternativeBinaryBases
