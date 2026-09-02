import Mathlib.Tactic

set_option linter.style.header false

/-!
# Work 774: formal spine for smooth weighted typed transport

This file formalizes only the algebraic laws that survived the Work 773
clean-room review.  Finite Catalan counts, diffeological realization, and
analytic branch existence remain in the executable evidence.
-/

namespace EnvLean.SmoothWeightedTransport

section FibreDescent

variable {X Y Z : Type*}

def FibreConstant (q : X → Y) (f : X → Z) : Prop :=
  ∀ ⦃x x' : X⦄, q x = q x' → f x = f x'

theorem factor_is_fibreConstant (q : X → Y) (f : X → Z) (g : Y → Z)
    (factor : f = g ∘ q) : FibreConstant q f := by
  intro x x' equality
  rw [factor]
  exact congrArg g equality

variable {R V W : Type*} [Semiring R]
  [AddCommMonoid V] [Module R V] [AddCommMonoid W] [Module R W]

theorem factoredDifferential_killsKernel
    (q : V →ₗ[R] W) (dg : W →ₗ[R] R) (v : V) (vertical : q v = 0) :
    (dg.comp q) v = 0 := by
  simp [vertical]

end FibreDescent

section SecondJets

variable {R : Type*} [CommRing R]

structure Jet2 where
  value : R
  first : R
  second : R

def Jet2.product (left right : Jet2 (R := R)) : Jet2 (R := R) where
  value := left.value * right.value
  first := left.first * right.value + left.value * right.first
  second := left.second * right.value + 2 * left.first * right.first
    + left.value * right.second

theorem product_second_component (left right : Jet2 (R := R)) :
    (left.product right).second =
      left.second * right.value + 2 * left.first * right.first
        + left.value * right.second := by
  rfl

theorem scalarSecondChain_residual
    (outerSecond outerFirst innerFirst innerSecond : R) :
    (outerSecond * innerFirst ^ 2 + outerFirst * innerSecond)
        - outerSecond * innerFirst ^ 2 = outerFirst * innerSecond := by
  ring

theorem criticalSecondChain_isTensorial
    (outerSecond innerFirst innerSecond : R) :
    outerSecond * innerFirst ^ 2 + 0 * innerSecond =
      outerSecond * innerFirst ^ 2 := by
  ring

theorem connectionCorrection_recoversTensor
    (raw tensor connection differential : R)
    (decomposition : raw = tensor + connection * differential) :
    raw - connection * differential = tensor := by
  rw [decomposition]
  ring

end SecondJets

section GradientTransport

variable {K : Type*} [Field K]

theorem projectedGradient_formula
    (q₀ q₁ a b c d derivative : K) :
    q₀ * (a * (derivative * q₀) + b * (derivative * q₁))
      + q₁ * (c * (derivative * q₀) + d * (derivative * q₁)) =
    derivative * (q₀ * (a * q₀ + b * q₁)
      + q₁ * (c * q₀ + d * q₁)) := by
  ring

theorem metricRightInverse_formula
    (q₀ q₁ a b c d : K)
    (nondegenerate : q₀ * (a * q₀ + b * q₁)
      + q₁ * (c * q₀ + d * q₁) ≠ 0) :
    q₀ * ((a * q₀ + b * q₁) /
      (q₀ * (a * q₀ + b * q₁) + q₁ * (c * q₀ + d * q₁)))
      + q₁ * ((c * q₀ + d * q₁) /
      (q₀ * (a * q₀ + b * q₁) + q₁ * (c * q₀ + d * q₁))) = 1 := by
  calc
    _ = (q₀ * (a * q₀ + b * q₁) + q₁ * (c * q₀ + d * q₁)) /
        (q₀ * (a * q₀ + b * q₁) + q₁ * (c * q₀ + d * q₁)) := by ring
    _ = 1 := div_self nondegenerate

end GradientTransport

section DeterminantLine

variable {R : Type*} [CommRing R]

structure Mat2 where
  a : R
  b : R
  c : R
  d : R

def Mat2.multiply (left right : Mat2 (R := R)) : Mat2 (R := R) where
  a := left.a * right.a + left.b * right.c
  b := left.a * right.b + left.b * right.d
  c := left.c * right.a + left.d * right.c
  d := left.c * right.b + left.d * right.d

def Mat2.determinant (matrix : Mat2 (R := R)) : R :=
  matrix.a * matrix.d - matrix.b * matrix.c

theorem determinant_multiply (left right : Mat2 (R := R)) :
    (left.multiply right).determinant = left.determinant * right.determinant := by
  cases left
  cases right
  simp [Mat2.multiply, Mat2.determinant]
  ring

theorem determinantLine_frameCovariance
    (target jacobian source : Mat2 (R := R)) :
    ((target.multiply jacobian).multiply source).determinant =
      target.determinant * jacobian.determinant * source.determinant := by
  rw [determinant_multiply, determinant_multiply]

end DeterminantLine

section TransportAndHolonomy

variable {G : Type*} [Group G]

theorem potentialSquare_holonomy
    (p₀ p₁ p₂ p₃ : G) :
    (p₀ * p₃⁻¹) * (p₃ * p₂⁻¹) * (p₂ * p₁⁻¹) * (p₁ * p₀⁻¹) = 1 := by
  group

theorem holonomyConjugate_isIdentity_iff (frame holonomy : G) :
    frame * holonomy * frame⁻¹ = 1 ↔ holonomy = 1 := by
  constructor
  · intro equality
    have transported := congrArg (fun value => frame⁻¹ * value * frame) equality
    simpa [mul_assoc] using transported
  · rintro rfl
    simp

theorem transport_nat_add (transport : G) (left right : ℕ) :
    transport ^ (left + right) = transport ^ left * transport ^ right := by
  exact pow_add transport left right

theorem inverseTransport_cancels (transport : G) :
    transport⁻¹ * transport = 1 := by
  simp

end TransportAndHolonomy

section RelativeFilling

variable {G H : Type*} [Group G] [Group H]

def FillingCompatible (representation : G →* H) (boundary : G) : Prop :=
  representation boundary = 1

theorem fillingCompatible_of_relator
    (representation : G →* H) (boundary : G) (relation : boundary = 1) :
    FillingCompatible representation boundary := by
  simp [FillingCompatible, relation]

theorem noFlatFilling_of_nontrivialImage
    (representation : G →* H) (boundary : G)
    (nontrivial : representation boundary ≠ 1) :
    ¬ FillingCompatible representation boundary := by
  exact nontrivial

theorem fillingCompatible_power
    (representation : G →* H) (boundary : G) (degree : ℕ)
    (killed : representation boundary ^ degree = 1) :
    FillingCompatible representation (boundary ^ degree) := by
  simpa [FillingCompatible] using killed

end RelativeFilling

section JetNaturality

variable {V : Type*}

def iterateOperator (operator : V → V) : ℕ → V → V
  | 0 => id
  | n + 1 => fun value => operator (iterateOperator operator n value)

theorem commutingOperator_commutesWithEveryJet
    (derivative transport : V → V)
    (commutes : ∀ value, derivative (transport value) =
      transport (derivative value)) :
    ∀ order value,
      iterateOperator derivative order (transport value) =
        transport (iterateOperator derivative order value) := by
  intro order
  induction order with
  | zero =>
      intro value
      rfl
  | succ order inductionHypothesis =>
      intro value
      simp only [iterateOperator]
      rw [inductionHypothesis, commutes]

end JetNaturality

section OutsideDual

def triangularTransport (value : ℚ × ℚ) : ℚ × ℚ :=
  (value.1, value.1 + value.2)

def triangularDual (value : ℚ × ℚ) : ℚ × ℚ :=
  (value.1 + value.2, value.2)

def triangularInverse (value : ℚ × ℚ) : ℚ × ℚ :=
  (value.1, value.2 - value.1)

def dot2 (left right : ℚ × ℚ) : ℚ :=
  left.1 * right.1 + left.2 * right.2

theorem triangularDual_isAdjoint (covector value : ℚ × ℚ) :
    dot2 covector (triangularTransport value) =
      dot2 (triangularDual covector) value := by
  simp [dot2, triangularTransport, triangularDual]
  ring

theorem outsideDual_isNotInverse :
    triangularDual (0, 1) ≠ triangularInverse (0, 1) := by
  norm_num [triangularDual, triangularInverse]

theorem flatTransport_isNotAutomaticallyIsometric :
    dot2 (triangularTransport (1, 1)) (triangularTransport (1, 1)) ≠
      dot2 (1, 1) (1, 1) := by
  norm_num [dot2, triangularTransport]

end OutsideDual

section AdditiveResidue

theorem additiveResidue_compose (residue left right : ℤ) :
    (left + right) * residue = left * residue + right * residue := by
  ring

theorem integralResidue_vanishesModOne (residue : ℤ) :
    residue % 1 = 0 := by
  omega

end AdditiveResidue

end EnvLean.SmoothWeightedTransport
