import EnvLean.AlternativeBinaryBases

set_option linter.style.header false
set_option linter.checkUnivs false

/-!
# Work 132: scalar constraints and directional first jets

The source, EML, and direct-five languages already have exact safe-real value
and domain squares in Works 127--128.  This module adds the directional
first-jet evaluator and proves the named TV1 pilot.  It also certifies the
dual-number face-word calculation and the distinction between nonzero and
unit over a non-field.  Nothing here constructs a carrier cell or a global
complex logarithm.
-/

namespace EnvLean.DimensionalEquational.ScalarJetKernel

open SafeEMLCompiler AlternativeBinaryBases

noncomputable section

@[ext]
structure FirstJet where
  value : ℝ
  tangent : ℝ

def jetZero : FirstJet := ⟨0, 0⟩
def jetOne : FirstJet := ⟨1, 0⟩
def jetNeg (x : FirstJet) : FirstJet := ⟨-x.value, -x.tangent⟩
def jetAdd (x y : FirstJet) : FirstJet :=
  ⟨x.value + y.value, x.tangent + y.tangent⟩
def jetSub (x y : FirstJet) : FirstJet :=
  ⟨x.value - y.value, x.tangent - y.tangent⟩
def jetMul (x y : FirstJet) : FirstJet :=
  ⟨x.value * y.value, x.tangent * y.value + x.value * y.tangent⟩
def jetInv (x : FirstJet) : FirstJet :=
  ⟨1 / x.value, -x.tangent / x.value ^ 2⟩
def jetDiv (x y : FirstJet) : FirstJet :=
  ⟨x.value / y.value,
    (x.tangent * y.value - x.value * y.tangent) / y.value ^ 2⟩
def jetExp (x : FirstJet) : FirstJet :=
  ⟨Real.exp x.value, Real.exp x.value * x.tangent⟩
def jetLog (x : FirstJet) : FirstJet :=
  ⟨Real.log x.value, x.tangent / x.value⟩

/-- Uniform first-jet lift of `E(a,b)=exp(a)-log(b)`. -/
def jetEML (x y : FirstJet) : FirstJet :=
  ⟨Real.exp x.value - Real.log y.value,
    Real.exp x.value * x.tangent - y.tangent / y.value⟩

theorem jetEML_local_rule (x y : FirstJet) :
    jetEML x y =
      ⟨Real.exp x.value - Real.log y.value,
        Real.exp x.value * x.tangent - y.tangent / y.value⟩ := rfl

def sourceJetEval {n : ℕ} (valuation : Fin n → FirstJet) : ElementaryTerm n → FirstJet
  | .var index => valuation index
  | .identity x => sourceJetEval valuation x
  | .negation x => jetNeg (sourceJetEval valuation x)
  | .reciprocal x => jetInv (sourceJetEval valuation x)
  | .addition x y => jetAdd (sourceJetEval valuation x) (sourceJetEval valuation y)
  | .multiplication x y => jetMul (sourceJetEval valuation x) (sourceJetEval valuation y)
  | .exponential x => jetExp (sourceJetEval valuation x)
  | .logarithm x => jetLog (sourceJetEval valuation x)

def emlJetEval {n : ℕ} (valuation : Fin n → FirstJet) : EMLTerm n → FirstJet
  | .var index => valuation index
  | .one => jetOne
  | .eml left right => jetEML (emlJetEval valuation left) (emlJetEval valuation right)

def direct5JetEval {n : ℕ} (valuation : Fin n → FirstJet) : Direct5Term n → FirstJet
  | .var index => valuation index
  | .one => jetOne
  | .apply .difference left right =>
      jetSub (direct5JetEval valuation left) (direct5JetEval valuation right)
  | .apply .multiplication left right =>
      jetMul (direct5JetEval valuation left) (direct5JetEval valuation right)
  | .apply .division left right =>
      jetDiv (direct5JetEval valuation left) (direct5JetEval valuation right)
  | .apply .expShift left right =>
      jetAdd (direct5JetEval valuation left) (jetExp (direct5JetEval valuation right))
  | .apply .logShift left right =>
      jetAdd (direct5JetEval valuation left) (jetLog (direct5JetEval valuation right))

theorem jetEval_X {n : ℕ} (valuation : Fin n → FirstJet) (x : EMLTerm n) :
    emlJetEval valuation (X x) = jetExp (emlJetEval valuation x) := by
  ext <;> simp [emlJetEval, X, jetEML, jetOne, jetExp]

theorem jetEval_L {n : ℕ} (valuation : Fin n → FirstJet) (x : EMLTerm n)
    (positive : 0 < (emlJetEval valuation x).value) :
    emlJetEval valuation (L x) = jetLog (emlJetEval valuation x) := by
  ext
  · simp [emlJetEval, L, X, jetEML, jetOne, jetLog, Real.log_exp]
  · simp [emlJetEval, L, X, jetEML, jetOne, jetLog, Real.log_exp]
    field_simp [ne_of_gt positive]

theorem jetEval_S {n : ℕ} (valuation : Fin n → FirstJet) (a b : EMLTerm n)
    (positive : 0 < (emlJetEval valuation a).value) :
    emlJetEval valuation (S a b) =
      jetSub (emlJetEval valuation a) (emlJetEval valuation b) := by
  rw [show S a b = E (L a) (X b) by rfl]
  simp only [emlJetEval, jetEML, jetEval_L valuation a positive,
    jetEval_X]
  ext
  · simp [jetLog, jetExp, jetSub, Real.exp_log positive, Real.log_exp]
  · simp [jetLog, jetExp, jetSub, Real.exp_log positive]
    field_simp [ne_of_gt positive]

theorem jetEval_G {n : ℕ} (valuation : Fin n → FirstJet) (x : EMLTerm n) :
    emlJetEval valuation (G x) =
      jetSub (jetExp (emlJetEval valuation x))
        (emlJetEval valuation x) := by
  rw [show G x = S (X x) x by rfl,
    jetEval_S valuation (X x) x]
  · rw [jetEval_X]
  · rw [jetEval_X]
    exact Real.exp_pos _

theorem jetEval_G_positive {n : ℕ} (valuation : Fin n → FirstJet)
    (x : EMLTerm n) : 0 < (emlJetEval valuation (G x)).value := by
  rw [jetEval_G]
  simp only [jetSub, jetExp]
  have bound := Real.add_one_le_exp (emlJetEval valuation x).value
  linarith

theorem jetEval_A {n : ℕ} (valuation : Fin n → FirstJet) (x y : EMLTerm n) :
    emlJetEval valuation (A x y) =
      jetAdd (emlJetEval valuation x) (emlJetEval valuation y) := by
  rw [show A x y = S (X x) (S (G x) y) by rfl,
    jetEval_S valuation (X x) (S (G x) y)]
  · rw [jetEval_X, jetEval_S valuation (G x) y (jetEval_G_positive valuation x),
      jetEval_G]
    ext <;> simp [jetSub, jetAdd, jetExp] <;> ring
  · rw [jetEval_X]
    exact Real.exp_pos _

/-- The nontrivial named source `exp(log x + y)`. -/
def pilotSource : ElementaryTerm 2 :=
  .exponential (.addition (.logarithm (.var 0)) (.var 1))

def pilotJetValuation (x y : FirstJet) : Fin 2 → FirstJet := ![x, y]
def pilotValueValuation (x y : ℝ) : Fin 2 → ℝ := ![x, y]

theorem pilot_source_jet (x y : FirstJet) :
    sourceJetEval (pilotJetValuation x y) pilotSource =
      jetExp (jetAdd (jetLog x) y) := rfl

theorem pilot_eml_jet_square (x y : FirstJet) (positive : 0 < x.value) :
    emlJetEval (pilotJetValuation x y) (compileExpanded pilotSource) =
      sourceJetEval (pilotJetValuation x y) pilotSource := by
  rw [pilot_source_jet]
  change emlJetEval (pilotJetValuation x y)
      (X (A (L (.var 0)) (.var 1))) = _
  rw [jetEval_X, jetEval_A,
    jetEval_L (pilotJetValuation x y) (.var 0) positive]
  rfl

theorem pilot_direct5_jet_square (x y : FirstJet) :
    direct5JetEval (pilotJetValuation x y) (compileDirect5 pilotSource) =
      sourceJetEval (pilotJetValuation x y) pilotSource := by
  ext <;> simp [pilotSource, pilotJetValuation,
    sourceJetEval, direct5JetEval, compileDirect5, direct5Apply, direct5Zero,
    jetOne, jetSub, jetAdd, jetExp, jetLog]

theorem pilot_domain_cospan (x y : ℝ) :
    (EMLTerm.Dom (pilotValueValuation x y) (compileExpanded pilotSource) ↔
      ElementaryTerm.Dom (pilotValueValuation x y) pilotSource) ∧
    (Direct5Term.Dom (pilotValueValuation x y) (compileDirect5 pilotSource) ↔
      ElementaryTerm.Dom (pilotValueValuation x y) pilotSource) :=
  ⟨compiler_domain_square _ _, direct5_compiler_domain_square _ _⟩

theorem pilot_source_domain_iff (x y : ℝ) :
    ElementaryTerm.Dom (pilotValueValuation x y) pilotSource ↔ 0 < x := by
  simp [pilotSource, pilotValueValuation, ElementaryTerm.Dom,
    ElementaryTerm.eval]

/-! ## Exact negative controls -/

theorem two_nonzero_mod_six : (2 : ZMod 6) ≠ 0 := by decide

theorem two_has_no_inverse_mod_six :
    ¬ ∃ y : ZMod 6, (2 : ZMod 6) * y = 1 := by decide

theorem same_value_different_tangent :
    (FirstJet.mk 0 1).value = (FirstJet.mk 0 0).value ∧
      (FirstJet.mk 0 1).tangent ≠ (FirstJet.mk 0 0).tangent := by
  norm_num

/-- Integral dual numbers with `epsilon^2=0`. -/
@[ext]
structure DualInt where
  constant : ℤ
  epsilon : ℤ
deriving DecidableEq, Repr

def dualAdd (x y : DualInt) : DualInt :=
  ⟨x.constant + y.constant, x.epsilon + y.epsilon⟩
def dualNeg (x : DualInt) : DualInt := ⟨-x.constant, -x.epsilon⟩
def dualSub (x y : DualInt) : DualInt := dualAdd x (dualNeg y)
def dualMul (x y : DualInt) : DualInt :=
  ⟨x.constant * y.constant,
    x.constant * y.epsilon + x.epsilon * y.constant⟩
def dualScale (coefficient : ℤ) (x : DualInt) : DualInt :=
  ⟨coefficient * x.constant, coefficient * x.epsilon⟩

def dualZ : DualInt := ⟨0, 1⟩
def dualO : DualInt := ⟨1, 0⟩
def faceWordDeltaDual : DualInt :=
  dualSub
    (dualSub (dualScale 4 (dualMul (dualMul dualZ dualZ) dualZ))
      (dualScale 2 (dualMul (dualMul dualZ dualO) dualO)))
    (dualScale 2 (dualMul (dualMul dualZ dualZ) dualO))

theorem face_word_delta_dual_exact : faceWordDeltaDual = ⟨0, -2⟩ := by
  decide

theorem face_word_delta_first_order_nonzero :
    faceWordDeltaDual.epsilon ≠ 0 := by
  norm_num [faceWordDeltaDual, dualSub, dualAdd, dualNeg, dualScale, dualMul,
    dualZ, dualO]

/-- Branch and carrier evidence are deliberately absent at this stage. -/
def globalComplexLogEvidence : Option Unit := none
def geometricCarrierEvidence : Option Unit := none

theorem globalComplexLogEvidence_is_absent : globalComplexLogEvidence = none := rfl
theorem geometricCarrierEvidence_is_absent : geometricCarrierEvidence = none := rfl

end

end EnvLean.DimensionalEquational.ScalarJetKernel
