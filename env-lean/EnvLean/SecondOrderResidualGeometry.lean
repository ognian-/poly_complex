import Mathlib.Tactic

set_option linter.style.header false

/-!
# Work 855: formal spine for second-order residual geometry

Only stable algebraic consequences are formalized here. Crossed-module
realization, free-group Fox calculus, analytic continuation, Fitting support
in general schemes, Squier FDT, and reflective completeness remain outside
the claims of this file.
-/

namespace EnvLean.SecondOrderResidualGeometry

section CurvedTower

variable {R : Type*} [Ring R]

def curvature (dPrev d : R) : R := dPrev * d

theorem gradedBianchi (d₀ d₁ d₂ : R) :
    d₀ * curvature d₁ d₂ = curvature d₀ d₁ * d₂ := by
  simp [curvature, mul_assoc]

theorem foldCurvature
    (d₁ d₂ d₁' d₂' q₀ q₁ q₂ : R)
    (h₁ : q₀ * d₁ = d₁' * q₁)
    (h₂ : q₁ * d₂ = d₂' * q₂) :
    q₀ * curvature d₁ d₂ = curvature d₁' d₂' * q₂ := by
  calc
    q₀ * curvature d₁ d₂ = (q₀ * d₁) * d₂ := by
      simp [curvature, mul_assoc]
    _ = (d₁' * q₁) * d₂ := by rw [h₁]
    _ = d₁' * (q₁ * d₂) := by simp [mul_assoc]
    _ = d₁' * (d₂' * q₂) := by rw [h₂]
    _ = curvature d₁' d₂' * q₂ := by simp [curvature, mul_assoc]

theorem curvedHomotopy (d d' h : R) :
    d' * (d' * h + h * d) - (d' * h + h * d) * d =
      (d' * d') * h - h * (d * d) := by
  noncomm_ring

theorem flatHomotopy_isChainMap (d d' h : R)
    (flat : d * d = 0) (flat' : d' * d' = 0) :
    d' * (d' * h + h * d) = (d' * h + h * d) * d := by
  apply sub_eq_zero.mp
  simpa [flat, flat'] using curvedHomotopy d d' h

theorem lowerFlat_doesNotForceHigher :
    curvature (0 : ℤ) 1 = 0 ∧ curvature (1 : ℤ) 1 ≠ 0 := by
  norm_num [curvature]

theorem higherFlat_doesNotForceLower :
    curvature (1 : ℤ) 1 ≠ 0 ∧ curvature (1 : ℤ) 0 = 0 := by
  norm_num [curvature]

theorem Bianchi_doesNotForceVanishing :
    (1 : ℤ) * curvature 1 1 = curvature 1 1 * 1 ∧
      curvature (1 : ℤ) 1 ≠ 0 := by
  norm_num [curvature]

end CurvedTower

section HigherBoundary

variable {R : Type*} [Ring R]

theorem quotientResidualFactorization
    (u v vInv : R) (rightInverse : v * vInv = 1) :
    u * vInv - 1 = (u - v) * vInv := by
  calc
    u * vInv - 1 = u * vInv - v * vInv := by rw [rightInverse]
    _ = (u - v) * vInv := by noncomm_ring

theorem transportedDifference_recoversNaiveOnShell
    (du dv q : R) (onShell : q = 1) :
    du - q * dv = du - dv := by
  simp [onShell]

theorem transportedDifference_needsCoefficientControl :
    (3 : ℤ) - 2 * 5 ≠ 3 - 5 := by
  norm_num

end HigherBoundary

section ProofCurvature

variable {G : Type*} [Group G]

def proofCurvature (a b : G) : G := a * b * (b * a)⁻¹

theorem proofCurvature_eq_one_iff (a b : G) :
    proofCurvature a b = 1 ↔ a * b = b * a := by
  constructor
  · intro flat
    have transported := congrArg (fun value : G => value * (b * a)) flat
    simpa [proofCurvature, mul_assoc] using transported
  · intro commute
    simp only [proofCurvature]
    rw [commute]
    simp

theorem proofCurvature_contextCovariant (g a b : G) :
    proofCurvature (g * a * g⁻¹) (g * b * g⁻¹) =
      g * proofCurvature a b * g⁻¹ := by
  simp only [proofCurvature]
  group

end ProofCurvature

section CommutativeProofCurvature

variable {G : Type*} [CommGroup G]

theorem commutativeProofCurvature (a b : G) :
    proofCurvature a b = 1 := by
  exact (proofCurvature_eq_one_iff a b).2 (mul_comm a b)

end CommutativeProofCurvature

section SyzygyDeletion

variable {R : Type*} [Ring R]

theorem unitPivotDeletion (r₁ r₂ r₃ : R)
    (relation : r₁ + r₂ - r₃ = 0)
    (h₁ : r₁ = 0) (h₂ : r₂ = 0) : r₃ = 0 := by
  rw [h₁, h₂] at relation
  simpa using relation

theorem cancellablePivotDeletion (a r₁ r₂ r₃ : R)
    (relation : r₁ + r₂ - a * r₃ = 0)
    (h₁ : r₁ = 0) (h₂ : r₂ = 0)
    (cancel : Function.Injective (fun value : R => a * value)) : r₃ = 0 := by
  have productZero : a * r₃ = 0 := by
    rw [h₁, h₂] at relation
    simpa using relation
  apply cancel
  simpa using productZero

theorem noncancellablePivot_control :
    let r₁ : ZMod 2 := 0
    let r₂ : ZMod 2 := 0
    let r₃ : ZMod 2 := 1
    r₁ + r₂ - 2 * r₃ = 0 ∧ r₁ = 0 ∧ r₂ = 0 ∧ r₃ ≠ 0 := by
  decide

end SyzygyDeletion

section FactorSupport

variable {R : Type*} [CommRing R] [NoZeroDivisors R]

theorem higherFactorSupport (t x y : R) :
    t * x = 0 ∧ t * y = 0 ↔ t = 0 ∨ (x = 0 ∧ y = 0) := by
  constructor
  · rintro ⟨hx, hy⟩
    rcases mul_eq_zero.mp hx with ht | hx
    · exact Or.inl ht
    rcases mul_eq_zero.mp hy with ht | hy
    · exact Or.inl ht
    · exact Or.inr ⟨hx, hy⟩
  · rintro (rfl | ⟨rfl, rfl⟩) <;> simp

theorem zeroDivisorSupport_control :
    let t : ZMod 4 := 2
    let x : ZMod 4 := 2
    t * x = 0 ∧ t ≠ 0 ∧ x ≠ 0 := by
  decide

end FactorSupport

section DeckIncidenceMetric

variable {R : Type*} [CommRing R]

def triangleEnergy (a b c : R) : R :=
  (a - b)^2 + (b - c)^2 + (c - a)^2

theorem deckCycleSyzygy (a b c : R) :
    (a - b) + (b - c) + (c - a) = 0 := by
  ring

theorem deckEdgesFlat_iff (a b c : R) :
    a - b = 0 ∧ b - c = 0 ∧ c - a = 0 ↔ a = b ∧ b = c := by
  constructor
  · rintro ⟨hab, hbc, _⟩
    exact ⟨sub_eq_zero.mp hab, sub_eq_zero.mp hbc⟩
  · rintro ⟨rfl, rfl⟩
    simp

theorem triangleEnergy_isLaplacian (a b c : R) :
    triangleEnergy a b c =
      2 * (a^2 + b^2 + c^2 - a*b - b*c - c*a) := by
  simp [triangleEnergy]
  ring

theorem triangleEnergy_diagonalHessian (a b c : R) :
    triangleEnergy (a + 1) b c - 2 * triangleEnergy a b c +
      triangleEnergy (a - 1) b c = 4 := by
  simp [triangleEnergy]
  ring

theorem triangleEnergy_mixedHessian (a b c : R) :
    triangleEnergy (a + 1) (b + 1) c - triangleEnergy (a + 1) b c -
      triangleEnergy a (b + 1) c + triangleEnergy a b c = -2 := by
  simp [triangleEnergy]
  ring

theorem realTriangleEnergy_zero_iff (a b c : ℝ) :
    triangleEnergy a b c = 0 ↔ a = b ∧ b = c := by
  constructor
  · intro energyZero
    have hab : (a - b)^2 = 0 := by
      dsimp [triangleEnergy] at energyZero
      nlinarith [sq_nonneg (a - b), sq_nonneg (b - c), sq_nonneg (c - a)]
    have hbc : (b - c)^2 = 0 := by
      dsimp [triangleEnergy] at energyZero
      nlinarith [sq_nonneg (a - b), sq_nonneg (b - c), sq_nonneg (c - a)]
    exact ⟨sub_eq_zero.mp (sq_eq_zero_iff.mp hab),
      sub_eq_zero.mp (sq_eq_zero_iff.mp hbc)⟩
  · rintro ⟨rfl, rfl⟩
    simp [triangleEnergy]

theorem indefiniteEnergy_control :
    (1 : ℤ)^2 - (1 : ℤ)^2 = 0 ∧ (1 : ℤ) ≠ 0 := by
  norm_num

end DeckIncidenceMetric

section RelativeObjects

inductive CellState where
  | absent
  | attachedNull
  | attachedNonnull
  | structural
  deriving DecidableEq

inductive IdentitySpecies where
  | peiffer
  | surviving
  | proofComparison
  | deckCycle
  deriving DecidableEq

structure HigherCell where
  relativeRank : ℕ
  residual : ℤ
  state : CellState
  species : IdentitySpecies
  deriving DecidableEq

theorem absent_notAttachedNull : CellState.absent ≠ CellState.attachedNull := by
  decide

theorem Peiffer_notSurviving : IdentitySpecies.peiffer ≠ IdentitySpecies.surviving := by
  decide

theorem zeroResidual_doesNotFixState :
    let left : HigherCell := ⟨3, 0, .attachedNull, .surviving⟩
    let right : HigherCell := ⟨3, 0, .structural, .peiffer⟩
    left.residual = right.residual ∧ left ≠ right := by
  decide

def ambientDimension (shift relativeRank : ℕ) : ℕ := shift + relativeRank

theorem relativeAttachment_shiftInvariant (shift rank : ℕ) :
    ambientDimension shift (rank + 1) = ambientDimension shift rank + 1 := by
  simp [ambientDimension, Nat.add_assoc]

end RelativeObjects

section ReflectivePacking

structure SecondOrderLens where
  higherMap : Option ℕ
  higherResidual : Option ℕ
  identitySpecies : Option ℕ
  realization : Option ℕ
  deriving DecidableEq

structure ReflectiveKey where
  inherited : ℕ
  secondOrder : SecondOrderLens
  deriving DecidableEq

def forgetSecondOrder (key : ReflectiveKey) : ℕ := key.inherited

theorem forgetSecondOrder_preservesBase (key : ReflectiveKey) :
    forgetSecondOrder key = key.inherited := by
  rfl

theorem unequalSecondOrderWitness_notPackable
    (left right : ReflectiveKey)
    (different : left.secondOrder ≠ right.secondOrder) : left ≠ right := by
  intro equality
  exact different (congrArg ReflectiveKey.secondOrder equality)

structure ProofCell where
  source : ℕ
  target : ℕ
  verified : Bool

def ProofCell.Admissible (cell : ProofCell) : Prop := cell.verified = true

theorem verifiedProofCell_admissible (source target : ℕ) :
    ProofCell.Admissible ⟨source, target, true⟩ := by
  simp [ProofCell.Admissible]

theorem unverifiedProofCell_notAdmissible (source target : ℕ) :
    ¬ ProofCell.Admissible ⟨source, target, false⟩ := by
  simp [ProofCell.Admissible]

end ReflectivePacking

end EnvLean.SecondOrderResidualGeometry
