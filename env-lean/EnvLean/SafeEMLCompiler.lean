import EnvLean.DimensionalEquational

set_option linter.style.header false
set_option linter.checkUnivs false

/-!
# Work 127: a strict real-domain EML compiler

This file studies the single operation `E(a,b) = exp(a) - log(b)` on the
ordinary real numbers.  Although `Real.log` is total in Lean, an EML node is
declared defined only when its right argument is strictly positive.  The
recursive domain predicate also retains the domains of both children.  This
prevents the extended-real `log(0) = -infinity` convention used by some EML
chains from entering the real semantics silently.

The seven-operation source panel is deliberately small: identity, negation,
reciprocal, addition, multiplication, exponential, and logarithm.  Its
compiler is proof-producing at the level needed here: target syntax agrees
with a helper-expanded compiler, maximal domains agree exactly, and
evaluation commutes on that domain.

Representation rank is recorded literally.  No geometric cells, attaching
maps, or geometric costs are manufactured by this formalization.
-/

namespace EnvLean.DimensionalEquational.SafeEMLCompiler

noncomputable section

/-! ## Pure EML syntax and strict semantics -/

/-- Pure EML terms have variables, the sole constant `1`, and the sole
binary operation `E`. -/
inductive EMLTerm (variableCount : ℕ) where
  | var (index : Fin variableCount)
  | one
  | eml (left right : EMLTerm variableCount)
deriving DecidableEq, Repr

namespace EMLTerm

/-- The totalized ambient evaluator supplied by Mathlib's real `log`.  The
meaningful partial semantics is obtained by pairing this with `Dom`. -/
def eval {variableCount : ℕ} (valuation : Fin variableCount → ℝ) :
    EMLTerm variableCount → ℝ
  | .var index => valuation index
  | .one => 1
  | .eml left right => Real.exp (eval valuation left) - Real.log (eval valuation right)

/-- Strong recursive definedness: both children must be defined and the
evaluated right child of every EML node must be strictly positive. -/
def Dom {variableCount : ℕ} (valuation : Fin variableCount → ℝ) :
    EMLTerm variableCount → Prop
  | .var _ => True
  | .one => True
  | .eml left right =>
      Dom valuation left ∧ Dom valuation right ∧ 0 < eval valuation right

@[simp] theorem eval_var {n : ℕ} (valuation : Fin n → ℝ) (index : Fin n) :
    eval valuation (.var index) = valuation index := rfl

@[simp] theorem eval_one {n : ℕ} (valuation : Fin n → ℝ) :
    eval valuation (.one : EMLTerm n) = 1 := rfl

@[simp] theorem eval_eml {n : ℕ} (valuation : Fin n → ℝ)
    (left right : EMLTerm n) :
    eval valuation (.eml left right) =
      Real.exp (eval valuation left) - Real.log (eval valuation right) := rfl

@[simp] theorem dom_var {n : ℕ} (valuation : Fin n → ℝ) (index : Fin n) :
    Dom valuation (.var index) := trivial

@[simp] theorem dom_one {n : ℕ} (valuation : Fin n → ℝ) :
    Dom valuation (.one : EMLTerm n) := trivial

@[simp] theorem dom_eml_iff {n : ℕ} (valuation : Fin n → ℝ)
    (left right : EMLTerm n) :
    Dom valuation (.eml left right) ↔
      Dom valuation left ∧ Dom valuation right ∧ 0 < eval valuation right :=
  Iff.rfl

end EMLTerm

open EMLTerm

/-! ## Safe helper library -/

/-- The primitive EML constructor, named to match the mathematical notation. -/
abbrev E {n : ℕ} (left right : EMLTerm n) : EMLTerm n := .eml left right

/-- `X(x) = E(x,1)`. -/
def X {n : ℕ} (x : EMLTerm n) : EMLTerm n := E x .one

/-- The safe positive-real logarithm chain. -/
def L {n : ℕ} (x : EMLTerm n) : EMLTerm n := E .one (X (E .one x))

/-- Safe subtraction.  Its first argument must be positive. -/
def S {n : ℕ} (a b : EMLTerm n) : EMLTerm n := E (L a) (X b)

/-- A total positive guard value `exp(x) - x`. -/
def G {n : ℕ} (x : EMLTerm n) : EMLTerm n := S (X x) x

/-- Safe negation, avoiding `L(0)`. -/
def N {n : ℕ} (x : EMLTerm n) : EMLTerm n := S (G x) (X x)

/-- Safe addition. -/
def A {n : ℕ} (x y : EMLTerm n) : EMLTerm n := S (X x) (S (G x) y)

/-- Multiplication of two positive values. -/
def P {n : ℕ} (u v : EMLTerm n) : EMLTerm n := X (A (L u) (L v))

/-- The frozen 1,097-node four-positive-products baseline multiplication. -/
def M_base {n : ℕ} (x y : EMLTerm n) : EMLTerm n :=
  A (A (P (X x) (X y)) (P (G x) (G y)))
    (N (A (P (X x) (G y)) (P (G x) (X y))))

/-- The frozen 361-node multiplication refactor.  It subtracts the two
positive-product sums directly, avoiding safe addition followed by negation. -/
def M_opt {n : ℕ} (x y : EMLTerm n) : EMLTerm n :=
  S (A (P (X x) (X y)) (P (G x) (G y)))
    (A (P (X x) (G y)) (P (G x) (X y)))

/-- Square through the optimized total multiplication chain. -/
def Sq {n : ℕ} (x : EMLTerm n) : EMLTerm n := M_opt x x

/-- Positive reciprocal. -/
def R {n : ℕ} (u : EMLTerm n) : EMLTerm n := X (N (L u))

/-- The frozen positive-right multiplication refactor: subtract the two
positive products directly. -/
def Q {n : ℕ} (x u : EMLTerm n) : EMLTerm n :=
  S (P (X x) u) (P (G x) u)

/-- An optional intermediate reciprocal using optimized multiplication on
both sides of the positive reciprocal. -/
def Inv_mul {n : ℕ} (x : EMLTerm n) : EMLTerm n := M_opt x (R (Sq x))

/-- The exact frozen 120,365-node baseline reciprocal. -/
def Inv_base {n : ℕ} (x : EMLTerm n) : EMLTerm n :=
  M_base x (R (M_base x x))

/-- Optimized total-domain reciprocal via positive-right multiplication. -/
def Inv_opt {n : ℕ} (x : EMLTerm n) : EMLTerm n := Q x (R (Sq x))

/-- Reciprocal on the positive branch. -/
def Inv_positive {n : ℕ} (x : EMLTerm n) : EMLTerm n := R x

/-- Reciprocal on the negative branch. -/
def Inv_negative {n : ℕ} (x : EMLTerm n) : EMLTerm n := N (R (N x))

theorem dom_X_iff {n : ℕ} (valuation : Fin n → ℝ) (x : EMLTerm n) :
    Dom valuation (X x) ↔ Dom valuation x := by
  simp [X, EMLTerm.Dom]

theorem eval_X {n : ℕ} (valuation : Fin n → ℝ) (x : EMLTerm n) :
    eval valuation (X x) = Real.exp (eval valuation x) := by
  simp [X, EMLTerm.eval]

theorem dom_L_iff {n : ℕ} (valuation : Fin n → ℝ) (x : EMLTerm n) :
    Dom valuation (L x) ↔ Dom valuation x ∧ 0 < eval valuation x := by
  simp [L, X, EMLTerm.Dom, EMLTerm.eval, Real.exp_pos]

theorem eval_L {n : ℕ} (valuation : Fin n → ℝ) (x : EMLTerm n) :
    eval valuation (L x) = Real.log (eval valuation x) := by
  simp [L, X, EMLTerm.eval, Real.log_exp]

theorem eval_X_pos {n : ℕ} (valuation : Fin n → ℝ) (x : EMLTerm n) :
    0 < eval valuation (X x) := by
  rw [eval_X]
  exact Real.exp_pos _

theorem dom_S_iff {n : ℕ} (valuation : Fin n → ℝ)
    (a b : EMLTerm n) :
    Dom valuation (S a b) ↔
      Dom valuation a ∧ Dom valuation b ∧ 0 < eval valuation a := by
  rw [show S a b = E (L a) (X b) by rfl, dom_eml_iff, dom_L_iff,
    dom_X_iff]
  simp only [eval_X, Real.exp_pos, and_true]
  aesop

theorem eval_S {n : ℕ} (valuation : Fin n → ℝ) (a b : EMLTerm n)
    (positive : 0 < eval valuation a) :
    eval valuation (S a b) = eval valuation a - eval valuation b := by
  rw [show S a b = E (L a) (X b) by rfl, eval_eml, eval_L, eval_X,
    Real.log_exp, Real.exp_log positive]

theorem dom_G_iff {n : ℕ} (valuation : Fin n → ℝ) (x : EMLTerm n) :
    Dom valuation (G x) ↔ Dom valuation x := by
  rw [show G x = S (X x) x by rfl, dom_S_iff, dom_X_iff, eval_X]
  simp [Real.exp_pos]

theorem eval_G {n : ℕ} (valuation : Fin n → ℝ) (x : EMLTerm n) :
    eval valuation (G x) = Real.exp (eval valuation x) - eval valuation x := by
  rw [show G x = S (X x) x by rfl,
    eval_S valuation (X x) x (eval_X_pos valuation x), eval_X]

theorem one_le_eval_G {n : ℕ} (valuation : Fin n → ℝ) (x : EMLTerm n) :
    1 ≤ eval valuation (G x) := by
  rw [eval_G]
  have bound := Real.add_one_le_exp (eval valuation x)
  linarith

theorem eval_G_pos {n : ℕ} (valuation : Fin n → ℝ) (x : EMLTerm n) :
    0 < eval valuation (G x) := lt_of_lt_of_le zero_lt_one (one_le_eval_G valuation x)

theorem dom_N_iff {n : ℕ} (valuation : Fin n → ℝ) (x : EMLTerm n) :
    Dom valuation (N x) ↔ Dom valuation x := by
  rw [show N x = S (G x) (X x) by rfl, dom_S_iff, dom_G_iff, dom_X_iff]
  simp [eval_G_pos]

theorem eval_N {n : ℕ} (valuation : Fin n → ℝ) (x : EMLTerm n) :
    eval valuation (N x) = -eval valuation x := by
  rw [show N x = S (G x) (X x) by rfl,
    eval_S valuation (G x) (X x) (eval_G_pos valuation x), eval_G, eval_X]
  ring

theorem dom_A_iff {n : ℕ} (valuation : Fin n → ℝ)
    (x y : EMLTerm n) :
    Dom valuation (A x y) ↔ Dom valuation x ∧ Dom valuation y := by
  rw [show A x y = S (X x) (S (G x) y) by rfl, dom_S_iff,
    dom_X_iff, dom_S_iff, dom_G_iff]
  simp [eval_X, eval_G_pos, Real.exp_pos]

theorem eval_A {n : ℕ} (valuation : Fin n → ℝ) (x y : EMLTerm n) :
    eval valuation (A x y) = eval valuation x + eval valuation y := by
  rw [show A x y = S (X x) (S (G x) y) by rfl,
    eval_S valuation (X x) (S (G x) y) (eval_X_pos valuation x),
    eval_S valuation (G x) y (eval_G_pos valuation x), eval_X, eval_G]
  ring

theorem dom_P_iff {n : ℕ} (valuation : Fin n → ℝ)
    (u v : EMLTerm n) :
    Dom valuation (P u v) ↔
      Dom valuation u ∧ Dom valuation v ∧
        0 < eval valuation u ∧ 0 < eval valuation v := by
  rw [show P u v = X (A (L u) (L v)) by rfl, dom_X_iff, dom_A_iff,
    dom_L_iff, dom_L_iff]
  aesop

theorem eval_P {n : ℕ} (valuation : Fin n → ℝ) (u v : EMLTerm n)
    (uPositive : 0 < eval valuation u) (vPositive : 0 < eval valuation v) :
    eval valuation (P u v) = eval valuation u * eval valuation v := by
  rw [show P u v = X (A (L u) (L v)) by rfl, eval_X, eval_A,
    eval_L valuation u, eval_L valuation v,
    Real.exp_add, Real.exp_log uPositive, Real.exp_log vPositive]

theorem eval_P_pos {n : ℕ} (valuation : Fin n → ℝ) (u v : EMLTerm n)
    (uPositive : 0 < eval valuation u) (vPositive : 0 < eval valuation v) :
    0 < eval valuation (P u v) := by
  rw [eval_P valuation u v uPositive vPositive]
  positivity

/-! The following witnesses make the totality of every positive-product
subcall in `M_opt` explicit rather than relying on simplification alone. -/
theorem mOpt_positive_witnesses {n : ℕ} (valuation : Fin n → ℝ)
    (x y : EMLTerm n) :
    0 < eval valuation (X x) ∧ 0 < eval valuation (G x) ∧
      0 < eval valuation (X y) ∧ 0 < eval valuation (G y) := by
  exact ⟨eval_X_pos valuation x, eval_G_pos valuation x,
    eval_X_pos valuation y, eval_G_pos valuation y⟩

/-- The first argument of the outer safe subtraction in `M_opt` is
strictly positive, which is the nontrivial domain witness of the refactor. -/
theorem mOpt_left_positive {n : ℕ} (valuation : Fin n → ℝ)
    (x y : EMLTerm n) :
    0 < eval valuation
      (A (P (X x) (X y)) (P (G x) (G y))) := by
  rw [eval_A]
  exact add_pos
    (eval_P_pos valuation (X x) (X y)
      (eval_X_pos valuation x) (eval_X_pos valuation y))
    (eval_P_pos valuation (G x) (G y)
      (eval_G_pos valuation x) (eval_G_pos valuation y))

theorem dom_M_base_iff {n : ℕ} (valuation : Fin n → ℝ)
    (x y : EMLTerm n) :
    Dom valuation (M_base x y) ↔ Dom valuation x ∧ Dom valuation y := by
  simp only [M_base, dom_A_iff, dom_N_iff, dom_P_iff, dom_X_iff, dom_G_iff,
    eval_X, eval_G_pos, Real.exp_pos, and_true]
  aesop

theorem eval_M_base {n : ℕ} (valuation : Fin n → ℝ)
    (x y : EMLTerm n) :
    eval valuation (M_base x y) = eval valuation x * eval valuation y := by
  simp only [M_base, eval_A, eval_N]
  rw [eval_P valuation (X x) (X y) (eval_X_pos valuation x) (eval_X_pos valuation y),
    eval_P valuation (X x) (G y) (eval_X_pos valuation x) (eval_G_pos valuation y),
    eval_P valuation (G x) (X y) (eval_G_pos valuation x) (eval_X_pos valuation y),
    eval_P valuation (G x) (G y) (eval_G_pos valuation x) (eval_G_pos valuation y),
    eval_X, eval_X, eval_G, eval_G]
  ring

theorem dom_M_opt_iff {n : ℕ} (valuation : Fin n → ℝ)
    (x y : EMLTerm n) :
    Dom valuation (M_opt x y) ↔ Dom valuation x ∧ Dom valuation y := by
  simp only [M_opt, dom_S_iff, dom_A_iff, dom_P_iff, dom_X_iff, dom_G_iff,
    eval_X, eval_G_pos, Real.exp_pos, mOpt_left_positive, and_true]
  aesop

theorem eval_M_opt {n : ℕ} (valuation : Fin n → ℝ)
    (x y : EMLTerm n) :
    eval valuation (M_opt x y) = eval valuation x * eval valuation y := by
  rw [show M_opt x y =
      S (A (P (X x) (X y)) (P (G x) (G y)))
        (A (P (X x) (G y)) (P (G x) (X y))) by rfl,
    eval_S valuation _ _ (mOpt_left_positive valuation x y)]
  simp only [eval_A]
  rw [eval_P valuation (X x) (X y) (eval_X_pos valuation x) (eval_X_pos valuation y),
    eval_P valuation (G x) (G y) (eval_G_pos valuation x) (eval_G_pos valuation y),
    eval_P valuation (X x) (G y) (eval_X_pos valuation x) (eval_G_pos valuation y),
    eval_P valuation (G x) (X y) (eval_G_pos valuation x) (eval_X_pos valuation y),
    eval_X, eval_X, eval_G, eval_G]
  ring

theorem multiplication_chains_agree {n : ℕ} (valuation : Fin n → ℝ)
    (x y : EMLTerm n) :
    eval valuation (M_base x y) = eval valuation (M_opt x y) := by
  rw [eval_M_base, eval_M_opt]

theorem multiplication_domains_agree {n : ℕ} (valuation : Fin n → ℝ)
    (x y : EMLTerm n) :
    Dom valuation (M_base x y) ↔ Dom valuation (M_opt x y) := by
  rw [dom_M_base_iff, dom_M_opt_iff]

theorem dom_Sq_iff {n : ℕ} (valuation : Fin n → ℝ) (x : EMLTerm n) :
    Dom valuation (Sq x) ↔ Dom valuation x := by
  simp [Sq, dom_M_opt_iff]

theorem eval_Sq {n : ℕ} (valuation : Fin n → ℝ) (x : EMLTerm n) :
    eval valuation (Sq x) = (eval valuation x) ^ 2 := by
  rw [Sq, eval_M_opt]
  ring

theorem eval_Sq_pos_iff {n : ℕ} (valuation : Fin n → ℝ)
    (x : EMLTerm n) :
    0 < eval valuation (Sq x) ↔ eval valuation x ≠ 0 := by
  rw [eval_Sq]
  exact sq_pos_iff

theorem dom_R_iff {n : ℕ} (valuation : Fin n → ℝ) (u : EMLTerm n) :
    Dom valuation (R u) ↔ Dom valuation u ∧ 0 < eval valuation u := by
  simp only [R, dom_X_iff, dom_N_iff, dom_L_iff]

theorem eval_R {n : ℕ} (valuation : Fin n → ℝ) (u : EMLTerm n)
    (positive : 0 < eval valuation u) :
    eval valuation (R u) = 1 / eval valuation u := by
  rw [show R u = X (N (L u)) by rfl, eval_X, eval_N,
    eval_L valuation u, Real.exp_neg, Real.exp_log positive]
  simp only [one_div]

theorem eval_R_pos {n : ℕ} (valuation : Fin n → ℝ) (u : EMLTerm n)
    (positive : 0 < eval valuation u) :
    0 < eval valuation (R u) := by
  rw [eval_R valuation u positive]
  positivity

theorem q_left_positive {n : ℕ} (valuation : Fin n → ℝ)
    (x u : EMLTerm n) (uPositive : 0 < eval valuation u) :
    0 < eval valuation (P (X x) u) :=
  eval_P_pos valuation (X x) u (eval_X_pos valuation x) uPositive

theorem dom_Q_iff {n : ℕ} (valuation : Fin n → ℝ)
    (x u : EMLTerm n) :
    Dom valuation (Q x u) ↔
      Dom valuation x ∧ Dom valuation u ∧ 0 < eval valuation u := by
  rw [show Q x u = S (P (X x) u) (P (G x) u) by rfl, dom_S_iff]
  simp only [dom_P_iff, dom_X_iff, dom_G_iff, eval_X, eval_G_pos,
    Real.exp_pos, true_and]
  constructor
  · rintro ⟨⟨xDom, uDom, uPositive⟩, _rightDom, _leftPositive⟩
    exact ⟨xDom, uDom, uPositive⟩
  · rintro ⟨xDom, uDom, uPositive⟩
    exact ⟨⟨xDom, uDom, uPositive⟩, ⟨xDom, uDom, uPositive⟩,
      q_left_positive valuation x u uPositive⟩

theorem eval_Q {n : ℕ} (valuation : Fin n → ℝ) (x u : EMLTerm n)
    (uPositive : 0 < eval valuation u) :
    eval valuation (Q x u) = eval valuation x * eval valuation u := by
  rw [show Q x u = S (P (X x) u) (P (G x) u) by rfl,
    eval_S valuation _ _ (q_left_positive valuation x u uPositive)]
  rw [eval_P valuation (X x) u (eval_X_pos valuation x) uPositive,
    eval_P valuation (G x) u (eval_G_pos valuation x) uPositive,
    eval_X, eval_G]
  ring

theorem dom_Inv_opt_iff {n : ℕ} (valuation : Fin n → ℝ)
    (x : EMLTerm n) :
    Dom valuation (Inv_opt x) ↔ Dom valuation x ∧ eval valuation x ≠ 0 := by
  rw [show Inv_opt x = Q x (R (Sq x)) by rfl, dom_Q_iff, dom_R_iff,
    dom_Sq_iff]
  simp only [eval_Sq_pos_iff]
  constructor
  · rintro ⟨xDom, ⟨_squareDom, nonzero⟩, _reciprocalPositive⟩
    exact ⟨xDom, nonzero⟩
  · rintro ⟨xDom, nonzero⟩
    have squarePositive : 0 < eval valuation (Sq x) :=
      (eval_Sq_pos_iff valuation x).2 nonzero
    exact ⟨xDom, ⟨xDom, nonzero⟩,
      eval_R_pos valuation (Sq x) squarePositive⟩

theorem eval_Inv_opt {n : ℕ} (valuation : Fin n → ℝ) (x : EMLTerm n)
    (nonzero : eval valuation x ≠ 0) :
    eval valuation (Inv_opt x) = 1 / eval valuation x := by
  have squarePositive : 0 < eval valuation (Sq x) :=
    (eval_Sq_pos_iff valuation x).2 nonzero
  rw [show Inv_opt x = Q x (R (Sq x)) by rfl,
    eval_Q valuation x (R (Sq x)) (eval_R_pos valuation (Sq x) squarePositive),
    eval_R valuation (Sq x) squarePositive, eval_Sq]
  field_simp

theorem dom_Inv_mul_iff {n : ℕ} (valuation : Fin n → ℝ)
    (x : EMLTerm n) :
    Dom valuation (Inv_mul x) ↔ Dom valuation x ∧ eval valuation x ≠ 0 := by
  rw [show Inv_mul x = M_opt x (R (Sq x)) by rfl, dom_M_opt_iff,
    dom_R_iff, dom_Sq_iff]
  simp only [eval_Sq_pos_iff]
  aesop

theorem eval_Inv_mul {n : ℕ} (valuation : Fin n → ℝ) (x : EMLTerm n)
    (nonzero : eval valuation x ≠ 0) :
    eval valuation (Inv_mul x) = 1 / eval valuation x := by
  have squarePositive : 0 < eval valuation (Sq x) :=
    (eval_Sq_pos_iff valuation x).2 nonzero
  rw [show Inv_mul x = M_opt x (R (Sq x)) by rfl, eval_M_opt,
    eval_R valuation (Sq x) squarePositive, eval_Sq]
  field_simp

/-- The optional multiplication-based intermediate and selected optimized
reciprocal have exactly the same domain and value. -/
theorem reciprocal_intermediate_strongly_agrees {n : ℕ}
    (valuation : Fin n → ℝ) (x : EMLTerm n) :
    (Dom valuation (Inv_mul x) ↔ Dom valuation (Inv_opt x)) ∧
      (eval valuation x ≠ 0 →
        eval valuation (Inv_mul x) = eval valuation (Inv_opt x)) := by
  constructor
  · rw [dom_Inv_mul_iff, dom_Inv_opt_iff]
  · intro nonzero
    rw [eval_Inv_mul valuation x nonzero, eval_Inv_opt valuation x nonzero]

theorem eval_M_base_self_pos_iff {n : ℕ} (valuation : Fin n → ℝ)
    (x : EMLTerm n) :
    0 < eval valuation (M_base x x) ↔ eval valuation x ≠ 0 := by
  rw [eval_M_base]
  exact mul_self_pos

theorem dom_Inv_base_iff {n : ℕ} (valuation : Fin n → ℝ)
    (x : EMLTerm n) :
    Dom valuation (Inv_base x) ↔ Dom valuation x ∧ eval valuation x ≠ 0 := by
  rw [show Inv_base x = M_base x (R (M_base x x)) by rfl,
    dom_M_base_iff, dom_R_iff, dom_M_base_iff, eval_M_base_self_pos_iff]
  aesop

theorem eval_Inv_base {n : ℕ} (valuation : Fin n → ℝ) (x : EMLTerm n)
    (nonzero : eval valuation x ≠ 0) :
    eval valuation (Inv_base x) = 1 / eval valuation x := by
  have baselineSquarePositive : 0 < eval valuation (M_base x x) :=
    (eval_M_base_self_pos_iff valuation x).2 nonzero
  rw [show Inv_base x = M_base x (R (M_base x x)) by rfl, eval_M_base,
    eval_R valuation (M_base x x) baselineSquarePositive, eval_M_base]
  field_simp

/-- The exact frozen 120,365-node baseline and selected optimized reciprocal
have the same maximal domain and evaluator on it. -/
theorem reciprocal_chains_strongly_agree {n : ℕ} (valuation : Fin n → ℝ)
    (x : EMLTerm n) :
    (Dom valuation (Inv_base x) ↔ Dom valuation (Inv_opt x)) ∧
      (eval valuation x ≠ 0 →
        eval valuation (Inv_base x) = eval valuation (Inv_opt x)) := by
  constructor
  · rw [dom_Inv_base_iff, dom_Inv_opt_iff]
  · intro nonzero
    rw [eval_Inv_base valuation x nonzero, eval_Inv_opt valuation x nonzero]

/-! ## Sign branches for reciprocal -/

def PositiveGuard (x : ℝ) : Prop := 0 < x
def NegativeGuard (x : ℝ) : Prop := x < 0

theorem dom_Inv_positive_iff {n : ℕ} (valuation : Fin n → ℝ)
    (x : EMLTerm n) :
    Dom valuation (Inv_positive x) ↔
      Dom valuation x ∧ PositiveGuard (eval valuation x) := by
  exact dom_R_iff valuation x

theorem eval_Inv_positive {n : ℕ} (valuation : Fin n → ℝ)
    (x : EMLTerm n) (guard : PositiveGuard (eval valuation x)) :
    eval valuation (Inv_positive x) = 1 / eval valuation x :=
  eval_R valuation x guard

theorem dom_Inv_negative_iff {n : ℕ} (valuation : Fin n → ℝ)
    (x : EMLTerm n) :
    Dom valuation (Inv_negative x) ↔
      Dom valuation x ∧ NegativeGuard (eval valuation x) := by
  rw [show Inv_negative x = N (R (N x)) by rfl, dom_N_iff, dom_R_iff,
    dom_N_iff, eval_N]
  constructor <;> rintro ⟨defined, sign⟩
  · exact ⟨defined, neg_pos.mp sign⟩
  · exact ⟨defined, neg_pos.mpr sign⟩

theorem eval_Inv_negative {n : ℕ} (valuation : Fin n → ℝ)
    (x : EMLTerm n) (guard : NegativeGuard (eval valuation x)) :
    eval valuation (Inv_negative x) = 1 / eval valuation x := by
  have negPositive : 0 < eval valuation (N x) := by
    rw [eval_N]
    exact neg_pos.mpr guard
  rw [show Inv_negative x = N (R (N x)) by rfl, eval_N,
    eval_R valuation (N x) negPositive, eval_N]
  field_simp

theorem branch_guards_disjoint (x : ℝ) : ¬ (PositiveGuard x ∧ NegativeGuard x) := by
  rintro ⟨positive, negative⟩
  exact lt_asymm positive negative

theorem branch_guards_exhaust (x : ℝ) (nonzero : x ≠ 0) :
    PositiveGuard x ∨ NegativeGuard x := by
  rcases lt_or_gt_of_ne nonzero with negative | positive
  · exact Or.inr negative
  · exact Or.inl positive

/-! ## The strict-domain failure of the upstream zero/negation route -/

/-- A safe EML expression whose value is zero. -/
def Z {n : ℕ} : EMLTerm n := L .one

/-- The tempting upstream route `S(0,x)`.  It passes through `L(0)`. -/
def upstreamNeg {n : ℕ} (x : EMLTerm n) : EMLTerm n := S Z x

theorem dom_Z {n : ℕ} (valuation : Fin n → ℝ) : Dom valuation (Z : EMLTerm n) := by
  rw [Z, dom_L_iff]
  norm_num

theorem eval_Z {n : ℕ} (valuation : Fin n → ℝ) :
    eval valuation (Z : EMLTerm n) = 0 := by
  rw [Z, eval_L valuation .one]
  norm_num

theorem eml_one_zero_not_dom :
    ¬ Dom ![(0 : ℝ)] (E (.one : EMLTerm 1) (.var 0)) := by
  simp [EMLTerm.Dom, EMLTerm.eval]

theorem upstreamNeg_uses_undefined_L_zero {n : ℕ} (valuation : Fin n → ℝ)
    (x : EMLTerm n) : ¬ Dom valuation (upstreamNeg x) := by
  rw [upstreamNeg, dom_S_iff]
  simp [dom_Z, eval_Z]

theorem upstreamNeg_totalized_value {n : ℕ} (valuation : Fin n → ℝ)
    (x : EMLTerm n) :
    eval valuation (upstreamNeg x) = 1 - eval valuation x := by
  simp [upstreamNeg, S, L, X, Z, EMLTerm.eval, Real.log_exp]

theorem upstreamNeg_totalized_wrong_at_two :
    eval ![(2 : ℝ)] (upstreamNeg (.var 0)) = -1 ∧
      eval ![(2 : ℝ)] (upstreamNeg (.var 0)) ≠ -(2 : ℝ) := by
  rw [upstreamNeg_totalized_value]
  norm_num

theorem L_negative_one_undefined :
    ¬ Dom ![(-1 : ℝ)] (L (.var 0)) := by
  rw [dom_L_iff]
  norm_num

theorem R_zero_undefined {n : ℕ} (valuation : Fin n → ℝ) :
    ¬ Dom valuation (R (Z : EMLTerm n)) := by
  rw [dom_R_iff]
  simp [dom_Z, eval_Z]

theorem Inv_zero_undefined {n : ℕ} (valuation : Fin n → ℝ) :
    ¬ Dom valuation (Inv_opt (Z : EMLTerm n)) := by
  rw [dom_Inv_opt_iff]
  simp [dom_Z, eval_Z]

/-! ## Typed seven-operation source language and compiler square -/

/-- The frozen source operation names.  Constructor arities are enforced by
the term constructors below. -/
inductive ElementaryOp where
  | identity
  | negation
  | reciprocal
  | addition
  | multiplication
  | exponential
  | logarithm
deriving DecidableEq, Repr

/-- Intrinsically one-sorted terms for the exact seven-operation panel. -/
inductive ElementaryTerm (variableCount : ℕ) where
  | var (index : Fin variableCount)
  | identity (x : ElementaryTerm variableCount)
  | negation (x : ElementaryTerm variableCount)
  | reciprocal (x : ElementaryTerm variableCount)
  | addition (x y : ElementaryTerm variableCount)
  | multiplication (x y : ElementaryTerm variableCount)
  | exponential (x : ElementaryTerm variableCount)
  | logarithm (x : ElementaryTerm variableCount)
deriving Repr

namespace ElementaryTerm

def eval {n : ℕ} (valuation : Fin n → ℝ) : ElementaryTerm n → ℝ
  | .var index => valuation index
  | .identity x => eval valuation x
  | .negation x => -eval valuation x
  | .reciprocal x => 1 / eval valuation x
  | .addition x y => eval valuation x + eval valuation y
  | .multiplication x y => eval valuation x * eval valuation y
  | .exponential x => Real.exp (eval valuation x)
  | .logarithm x => Real.log (eval valuation x)

/-- The source maximal real domain, including all child domains. -/
def Dom {n : ℕ} (valuation : Fin n → ℝ) : ElementaryTerm n → Prop
  | .var _ => True
  | .identity x => Dom valuation x
  | .negation x => Dom valuation x
  | .reciprocal x => Dom valuation x ∧ eval valuation x ≠ 0
  | .addition x y => Dom valuation x ∧ Dom valuation y
  | .multiplication x y => Dom valuation x ∧ Dom valuation y
  | .exponential x => Dom valuation x
  | .logarithm x => Dom valuation x ∧ 0 < eval valuation x

end ElementaryTerm

/-- Compiler written using the named safe helper library. -/
def compileExpanded {n : ℕ} : ElementaryTerm n → EMLTerm n
  | .var index => .var index
  | .identity x => compileExpanded x
  | .negation x => N (compileExpanded x)
  | .reciprocal x => Inv_opt (compileExpanded x)
  | .addition x y => A (compileExpanded x) (compileExpanded y)
  | .multiplication x y => M_opt (compileExpanded x) (compileExpanded y)
  | .exponential x => X (compileExpanded x)
  | .logarithm x => L (compileExpanded x)

/-- Direct compiler.  The target trees are definitionally expanded rather
than treated as opaque source primitives. -/
def compileDirect {n : ℕ} : ElementaryTerm n → EMLTerm n
  | .var index => .var index
  | .identity x => compileDirect x
  | .negation x => S (G (compileDirect x)) (X (compileDirect x))
  | .reciprocal x => Q (compileDirect x) (R (Sq (compileDirect x)))
  | .addition x y => S (X (compileDirect x)) (S (G (compileDirect x)) (compileDirect y))
  | .multiplication x y =>
      S
        (A (P (X (compileDirect x)) (X (compileDirect y)))
          (P (G (compileDirect x)) (G (compileDirect y))))
        (A (P (X (compileDirect x)) (G (compileDirect y)))
          (P (G (compileDirect x)) (X (compileDirect y))))
  | .exponential x => E (compileDirect x) .one
  | .logarithm x => E .one (X (E .one (compileDirect x)))

theorem compileDirect_eq_compileExpanded {n : ℕ} (term : ElementaryTerm n) :
    compileDirect term = compileExpanded term := by
  induction term <;> simp_all [compileDirect, compileExpanded, N, Inv_opt, A, M_opt, X, L]

/-- A bundled exact square, proved simultaneously because operation guards
mention evaluator values as well as child domains. -/
theorem compiler_strong_square {n : ℕ} (valuation : Fin n → ℝ)
    (term : ElementaryTerm n) :
    (Dom valuation (compileExpanded term) ↔ ElementaryTerm.Dom valuation term) ∧
      (ElementaryTerm.Dom valuation term →
        eval valuation (compileExpanded term) = ElementaryTerm.eval valuation term) := by
  induction term with
  | var index => exact ⟨Iff.rfl, fun _ => rfl⟩
  | identity x ih =>
      simpa [compileExpanded, ElementaryTerm.Dom, ElementaryTerm.eval] using ih
  | negation x ih =>
      constructor
      · simpa [compileExpanded, ElementaryTerm.Dom, dom_N_iff] using ih.1
      · intro defined
        rw [compileExpanded, eval_N, ElementaryTerm.eval, ih.2 defined]
  | reciprocal x ih =>
      constructor
      · rw [compileExpanded, dom_Inv_opt_iff, ElementaryTerm.Dom]
        constructor
        · rintro ⟨targetDom, targetNonzero⟩
          have sourceDom := ih.1.mp targetDom
          have valuesAgree := ih.2 sourceDom
          exact ⟨sourceDom, by rwa [valuesAgree] at targetNonzero⟩
        · rintro ⟨sourceDom, sourceNonzero⟩
          have valuesAgree := ih.2 sourceDom
          exact ⟨ih.1.mpr sourceDom, by rwa [valuesAgree]⟩
      · intro defined
        change ElementaryTerm.Dom valuation x ∧
          ElementaryTerm.eval valuation x ≠ 0 at defined
        have valuesAgree := ih.2 defined.1
        have targetNonzero : eval valuation (compileExpanded x) ≠ 0 := by
          simpa only [valuesAgree] using defined.2
        rw [compileExpanded, eval_Inv_opt _ _ targetNonzero,
          ElementaryTerm.eval, valuesAgree]
  | addition x y ihx ihy =>
      constructor
      · rw [compileExpanded, dom_A_iff, ElementaryTerm.Dom, ihx.1, ihy.1]
      · intro defined
        rw [compileExpanded, eval_A, ElementaryTerm.eval,
          ihx.2 defined.1, ihy.2 defined.2]
  | multiplication x y ihx ihy =>
      constructor
      · rw [compileExpanded, dom_M_opt_iff, ElementaryTerm.Dom, ihx.1, ihy.1]
      · intro defined
        rw [compileExpanded, eval_M_opt, ElementaryTerm.eval,
          ihx.2 defined.1, ihy.2 defined.2]
  | exponential x ih =>
      constructor
      · simpa [compileExpanded, ElementaryTerm.Dom, dom_X_iff] using ih.1
      · intro defined
        rw [compileExpanded, eval_X, ElementaryTerm.eval, ih.2 defined]
  | logarithm x ih =>
      constructor
      · rw [compileExpanded, dom_L_iff, ElementaryTerm.Dom]
        constructor
        · rintro ⟨targetDom, targetPositive⟩
          have sourceDom := ih.1.mp targetDom
          have valuesAgree := ih.2 sourceDom
          exact ⟨sourceDom, by rwa [valuesAgree] at targetPositive⟩
        · rintro ⟨sourceDom, sourcePositive⟩
          have valuesAgree := ih.2 sourceDom
          exact ⟨ih.1.mpr sourceDom, by rwa [valuesAgree]⟩
      · intro defined
        rw [compileExpanded, eval_L, ElementaryTerm.eval, ih.2 defined.1]

theorem compiler_domain_square {n : ℕ} (valuation : Fin n → ℝ)
    (term : ElementaryTerm n) :
    Dom valuation (compileExpanded term) ↔ ElementaryTerm.Dom valuation term :=
  (compiler_strong_square valuation term).1

theorem compiler_evaluator_square {n : ℕ} (valuation : Fin n → ℝ)
    (term : ElementaryTerm n) (defined : ElementaryTerm.Dom valuation term) :
    eval valuation (compileExpanded term) = ElementaryTerm.eval valuation term :=
  (compiler_strong_square valuation term).2 defined

/-! ## Literal rank and deliberately absent geometry -/

/-- This compiler changes operation representation; it is not a rewrite or
geometric dimension. -/
def compilerRank : LiteralRank where
  kind := .representation
  degree := 1

theorem compilerRank_is_representation : compilerRank.kind = .representation := rfl

theorem compilerRank_not_rewrite : compilerRank.kind ≠ .rewrite := by decide

theorem compilerRank_not_geometric : compilerRank.kind ≠ .geometric := by decide

/-- A direct compiler arrow is present, but no rank-skip repair cost has been
constructed. -/
def rankSkipCost : Option ℕ := none

/-- No phantom attachment has been constructed. -/
def phantomCount : Option ℕ := none

/-- No active-face realization has been constructed. -/
def activeFaceCount : Option ℕ := none

/-- No chain model or chain cost has been constructed. -/
def chainCost : Option ℕ := none

/-- No geometric realization or geometric cost has been constructed. -/
def geometricCost : Option ℕ := none

theorem rankSkipCost_is_absent : rankSkipCost = none := rfl
theorem phantomCount_is_absent : phantomCount = none := rfl
theorem activeFaceCount_is_absent : activeFaceCount = none := rfl
theorem chainCost_is_absent : chainCost = none := rfl
theorem geometricCost_is_absent : geometricCost = none := rfl

/-! ## Focused release-surface axiom audit -/

#print axioms dom_L_iff
#print axioms one_le_eval_G
#print axioms eval_M_opt
#print axioms reciprocal_chains_strongly_agree
#print axioms branch_guards_exhaust
#print axioms upstreamNeg_uses_undefined_L_zero
#print axioms upstreamNeg_totalized_wrong_at_two
#print axioms compileDirect_eq_compileExpanded
#print axioms compiler_domain_square
#print axioms compiler_evaluator_square
#print axioms compiler_strong_square
#print axioms compilerRank_is_representation
#print axioms compilerRank_not_geometric
#print axioms rankSkipCost_is_absent
#print axioms phantomCount_is_absent
#print axioms activeFaceCount_is_absent
#print axioms chainCost_is_absent
#print axioms geometricCost_is_absent

end

end EnvLean.DimensionalEquational.SafeEMLCompiler
