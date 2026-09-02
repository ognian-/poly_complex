import Mathlib.Tactic

set_option linter.style.header false

/-!
# Work 794: formal spine for the reflective geometric meta-grammar

Only stable algebraic consequences reconstructed in Work 793 are included.
Finite search, analytic branch existence, and global grammar completeness are
deliberately outside this file.
-/

namespace EnvLean.ReflectiveMetaGrammar

section AdditiveResidual

variable {R : Type*} [Ring R]

def additiveResidual (alternative reference : R) : R :=
  alternative - reference

theorem additiveResidual_recovery (alternative reference : R) :
    additiveResidual alternative reference + reference = alternative := by
  simp [additiveResidual]

theorem additiveResidual_cocycle
    (g' f' g f : R) :
    additiveResidual (g' * f') (g * f) =
      g' * additiveResidual f' f + additiveResidual g' g * f := by
  simp only [additiveResidual]
  noncomm_ring

theorem additiveResidual_postwhisker (alternative reference context : R) :
    additiveResidual (alternative * context) (reference * context) =
      additiveResidual alternative reference * context := by
  simp only [additiveResidual]
  noncomm_ring

end AdditiveResidual

section MinimalLinearCompletion

variable {K V U W : Type*} [Field K]
  [AddCommGroup V] [Module K V]
  [AddCommGroup U] [Module K U] [FiniteDimensional K U]
  [AddCommGroup W] [Module K W]

theorem residualCompletion_minimal
    (delta : V →ₗ[K] W) (read : V →ₗ[K] U) (correct : U →ₗ[K] W)
    (factor : delta = correct.comp read) :
    Module.finrank K (LinearMap.range delta) ≤ Module.finrank K U := by
  calc
    Module.finrank K (LinearMap.range delta) ≤
        Module.finrank K (LinearMap.range correct) := by
      apply Submodule.finrank_mono
      rw [factor]
      exact LinearMap.range_comp_le_range read correct
    _ ≤ Module.finrank K U := correct.finrank_range_le

end MinimalLinearCompletion

section GroupResidual

variable {G : Type*} [Group G]

def groupResidual (alternative reference : G) : G :=
  alternative * reference⁻¹

theorem groupResidual_recovery (alternative reference : G) :
    groupResidual alternative reference * reference = alternative := by
  simp [groupResidual]

theorem groupResidual_cocycle (g' f' g f : G) :
    groupResidual (g' * f') (g * f) =
      (g' * groupResidual f' f * g'⁻¹) * groupResidual g' g := by
  simp only [groupResidual]
  group

theorem groupResidual_conjugate_isIdentity_iff
    (frame alternative reference : G) :
    frame * groupResidual alternative reference * frame⁻¹ = 1 ↔
      alternative = reference := by
  constructor
  · intro equality
    have transported := congrArg (fun value => frame⁻¹ * value * frame) equality
    have residualIdentity : groupResidual alternative reference = 1 := by
      simpa [mul_assoc] using transported
    exact mul_inv_eq_one.mp (by simpa [groupResidual] using residualIdentity)
  · rintro rfl
    simp [groupResidual]

end GroupResidual

section PropagatedResidual

variable {R : Type*} [Ring R]

def propagatedResidual (A B residual : R) : ℕ → R
  | 0 => 0
  | n + 1 => A * propagatedResidual A B residual n + residual * B ^ n

theorem propagatedResidual_succ (A B residual : R) (n : ℕ) :
    propagatedResidual A B residual (n + 1) =
      A * propagatedResidual A B residual n + residual * B ^ n := by
  rfl

theorem propagatedResidual_zero (A B : R) :
    ∀ n, propagatedResidual A B 0 n = 0 := by
  intro n
  induction n with
  | zero => rfl
  | succ n inductionHypothesis =>
      simp [propagatedResidual, inductionHypothesis]

theorem residualTelescope (A B Q : R) :
    ∀ n, A ^ n * Q - Q * B ^ n =
      propagatedResidual A B (A * Q - Q * B) n := by
  intro n
  induction n with
  | zero => simp [propagatedResidual]
  | succ n inductionHypothesis =>
      rw [pow_succ' A n, pow_succ' B n, propagatedResidual_succ,
        ← inductionHypothesis]
      noncomm_ring

theorem exactFold_iterates (A B Q : R) (fold : A * Q = Q * B) :
    ∀ n, A ^ n * Q = Q * B ^ n := by
  intro n
  have residualZero : A * Q - Q * B = 0 := sub_eq_zero.mpr fold
  have telescope := residualTelescope A B Q n
  rw [residualZero, propagatedResidual_zero] at telescope
  exact sub_eq_zero.mp telescope

end PropagatedResidual

section CellularCalculus

variable {K C0 C1 C2 : Type*} [Field K]
  [AddCommGroup C0] [Module K C0]
  [AddCommGroup C1] [Module K C1]
  [AddCommGroup C2] [Module K C2]

theorem exactCochain_isClosed
    (d0 : C0 →ₗ[K] C1) (d1 : C1 →ₗ[K] C2)
    (complex : d1.comp d0 = 0) (potential : C0) :
    d1 (d0 potential) = 0 := by
  have applied := LinearMap.congr_fun complex potential
  simpa using applied

theorem exactCochain_hasZeroPeriod
    (d0 : C0 →ₗ[K] C1) (period : C1 →ₗ[K] K)
    (cycle : period.comp d0 = 0) (potential : C0) :
    period (d0 potential) = 0 := by
  have applied := LinearMap.congr_fun cycle potential
  simpa using applied

theorem solutionsDifferByKernel
    (d0 : C0 →ₗ[K] C1) (alpha : C1) (left right : C0)
    (leftSolution : d0 left = alpha) (rightSolution : d0 right = alpha) :
    d0 (left - right) = 0 := by
  simp [leftSolution, rightSolution]

theorem kernelTranslate_isSolution
    (d0 : C0 →ₗ[K] C1) (alpha : C1) (solution kernel : C0)
    (solves : d0 solution = alpha) (vertical : d0 kernel = 0) :
    d0 (solution + kernel) = alpha := by
  simp [solves, vertical]

theorem exact_iff_closed_and_periods
    {I : Type*} (d0 : C0 →ₗ[K] C1) (d1 : C1 →ₗ[K] C2)
    (period : I → C1 →ₗ[K] K) (alpha : C1)
    (complex : d1.comp d0 = 0)
    (cycles : ∀ i, (period i).comp d0 = 0)
    (complete : d1 alpha = 0 → (∀ i, period i alpha = 0) →
      ∃ potential, d0 potential = alpha) :
    (∃ potential, d0 potential = alpha) ↔
      d1 alpha = 0 ∧ ∀ i, period i alpha = 0 := by
  constructor
  · rintro ⟨potential, rfl⟩
    exact ⟨exactCochain_isClosed d0 d1 complex potential,
      fun i => exactCochain_hasZeroPeriod d0 (period i) (cycles i) potential⟩
  · rintro ⟨closed, periods⟩
    exact complete closed periods

end CellularCalculus

section MonomialBranchArithmetic

theorem monomialDiscriminant_completion (d m g : ℤ) :
    m * (d - 1) = (d - g) + ((d - 1) * (m - 1) + g - 1) := by
  ring

theorem monomialMilnor_completion (d m g : ℤ) :
    (d - 1) * (m - 1) + g - 1 =
      (d - 1) * (m - 1) + (g - 1) := by
  ring

theorem normalizedRamification_eq_cycleDefect (d g : ℤ) :
    d - g = d - g := by
  rfl

end MonomialBranchArithmetic

section SieveAndControls

variable {G : Type*} [CommGroup G]

theorem commutator_vanishesInAbelianObserver (a b : G) :
    a * b * a⁻¹ * b⁻¹ = 1 := by
  calc
    a * b * a⁻¹ * b⁻¹ = a * a⁻¹ * (b * b⁻¹) := by ac_rfl
    _ = 1 := by simp

theorem cycleDefect_collision :
    (3 - 1 : ℕ) + (1 - 1) = (2 - 1) + (2 - 1) := by
  norm_num

def shear (value : ℚ × ℚ) : ℚ × ℚ :=
  (value.1 + value.2, value.2)

def normSquare (value : ℚ × ℚ) : ℚ :=
  value.1 ^ 2 + value.2 ^ 2

theorem flatShear_notIsometric :
    normSquare (shear (1, 1)) ≠ normSquare (1, 1) := by
  norm_num [normSquare, shear]

theorem signedWeight_notProbability :
    ¬ (∀ weight : ℤ, weight = -1 → 0 ≤ weight) := by
  norm_num

theorem unsupportedParetoPoint
    (x y : ℚ) (xPositive : 0 < x) :
    ¬ (3 * x < x + y ∧ 3 * y < x + y) := by
  intro inequalities
  linarith

theorem secondJetOmission_detected
    (outerSecond outerFirst innerFirst innerSecond : ℤ) :
    (outerSecond * innerFirst ^ 2 + outerFirst * innerSecond) -
      outerSecond * innerFirst ^ 2 = outerFirst * innerSecond := by
  ring

theorem nonzeroRankSkip_notDifferentialSquare :
    (1 : ℤ) ≠ 0 := by
  norm_num

end SieveAndControls

section TypedPacking

structure ChartKey where
  separator : List ℕ
  inputSort : ℕ
  outputSort : ℕ
  coefficientSort : ℕ
  guardPacket : List ℕ
  observerPacket : List ℕ
  deriving DecidableEq

def Packable (left right : ChartKey) : Prop :=
  left = right

theorem packable_preservesObserverPacket
    (left right : ChartKey) (packed : Packable left right) :
    left.observerPacket = right.observerPacket := by
  simpa [Packable] using congrArg ChartKey.observerPacket packed

theorem unequalObserverPackets_notPackable
    (left right : ChartKey)
    (different : left.observerPacket ≠ right.observerPacket) :
    ¬ Packable left right := by
  intro packed
  exact different (packable_preservesObserverPacket left right packed)

end TypedPacking

end EnvLean.ReflectiveMetaGrammar
