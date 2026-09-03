import Mathlib

set_option linter.style.header false
set_option linter.checkUnivs false

/-!
# Work 1001: reflective solid-harmonic formal spine

This file formalizes the algebraic spine independently checked in Work 1001:
nested nonlinear refinement, selector fixedness without averaging, the affine
integral lift obstruction, cofiber-valued integrability, cycle-flow
invariance, strongly connected support closure, signed comparison squares,
and transport of an already-given operator through an equivalence.

It does not formalize completed-solid hyperdescent, perfectoid geometry, or
the analytic coercivity argument in the source Kähler paper.
-/

namespace EnvLean.ReflectiveSolidHarmonic

section Refinement

variable {𝕜 : Type*} [Field 𝕜]

/-- Scale a nonlinear local cost so that `s` equal serial pieces recover the
coarse cost after internal minimization. -/
def refineRamp (f : 𝕜 → 𝕜) (s u : 𝕜) : 𝕜 :=
  f (s * u) / s

/-- Refinement is multiplicative in the subdivision parameter. -/
theorem refineRamp_nested (f : 𝕜 → 𝕜) (s t u : 𝕜) :
    refineRamp (refineRamp f s) t u = refineRamp f (s * t) u := by
  simp [refineRamp, div_div, mul_assoc]

/-- At the equal-increment point, the sum of `s` scaled costs is the original
coarse cost.  Positivity/convexity is what makes this point minimizing; the
identity itself is algebraic. -/
theorem equalIncrementEnergy (f : 𝕜 → 𝕜) (s u : 𝕜) (hs : s ≠ 0) :
    s * refineRamp f s (u / s) = f u := by
  have hArgument : s * (u / s) = u := by
    field_simp
  rw [refineRamp, hArgument]
  field_simp

/-- `s` serial conductances `s*q` have total resistance `1/q`. -/
theorem serialConductanceFold (s q : 𝕜) (hs : s ≠ 0) (hq : q ≠ 0) :
    s / (s * q) = 1 / q := by
  field_simp

end Refinement

section Selection

variable {X G : Type*}

def IsGlobalMin (F : X → ℝ) (point : X) : Prop :=
  ∀ other, F point ≤ F other

/-- A unique minimizer fixed as a class is fixed by every symmetry preserving
the functional.  No sum over the group and no inverse of its order appears. -/
theorem uniqueMinimizer_fixed
    (act : G → X → X) (F : X → ℝ) (point : X)
    (minimum : IsGlobalMin F point)
    (unique : ∀ other, IsGlobalMin F other → other = point)
    (invariant : ∀ g x, F (act g x) = F x) (g : G) :
    act g point = point := by
  apply unique
  intro other
  rw [invariant g point]
  exact minimum other

/-- The affine sign action `x ↦ 1-x` has no integral fixed lift. -/
theorem affineSign_noIntegralFixed (x : ℤ) : 1 - x ≠ x := by
  omega

/-- The same affine action acquires a fixed point after inverting two. -/
theorem affineSign_rationalFixed :
    (1 : ℚ) - (1 / 2 : ℚ) = (1 / 2 : ℚ) := by
  norm_num

/-- Equivalently, the elementary integral cofiber control has no solution. -/
theorem noIntegralHalf : ¬ ∃ x : ℤ, 2 * x = 1 := by
  rintro ⟨x, hx⟩
  omega

/-- Rationalization kills that particular integral obstruction. -/
theorem rationalHalfExists : ∃ x : ℚ, 2 * x = 1 := by
  exact ⟨1 / 2, by norm_num⟩

end Selection

section FlowAndRelativeCells

variable {E V : Type*} [AddCommGroup E] [AddCommGroup V]

/-- Adding a cycle (a kernel element of divergence) leaves local balance
unchanged. -/
theorem cycleShift_preservesDivergence
    (divergence : E →+ V) (flow cycle : E)
    (cycleClosed : divergence cycle = 0) :
    divergence (flow + cycle) = divergence flow := by
  simp [cycleClosed]

/-- In an acyclic sector, injectivity of divergence makes the balanced flow
unique. -/
theorem acyclicDivergence_unique
    (divergence : E →+ V) (acyclic : Function.Injective divergence)
    {left right : E} (sameBoundary : divergence left = divergence right) :
    left = right :=
  acyclic sameBoundary

end FlowAndRelativeCells

section IntegrabilityCofiber

variable {R X E : Type*} [Field R]
variable [AddCommGroup X] [Module R X]
variable [AddCommGroup E] [Module R E]

/-- The intrinsic integrability residual is the class modulo realizable edge
differences. -/
def integrabilityResidual (boundary : X →ₗ[R] E) (edgeDatum : E) :
    E ⧸ LinearMap.range boundary :=
  (LinearMap.range boundary).mkQ edgeDatum

/-- The relative residual vanishes exactly when the edge datum has a vertex
potential. -/
theorem integrabilityResidual_eq_zero_iff
    (boundary : X →ₗ[R] E) (edgeDatum : E) :
    integrabilityResidual boundary edgeDatum = 0 ↔
      ∃ vertexDatum, boundary vertexDatum = edgeDatum := by
  rw [integrabilityResidual, Submodule.mkQ_apply,
    Submodule.Quotient.mk_eq_zero]
  rfl

end IntegrabilityCofiber

section StrongConnectivity

variable {Vertex : Type*}

/-- A support closed under arrows stays closed along an arbitrary directed
path. -/
theorem support_closed_along_path
    (arrow : Vertex → Vertex → Prop) (support : Set Vertex)
    (closed : ∀ {i j}, arrow i j → i ∈ support → j ∈ support)
    {source target : Vertex}
    (path : Relation.ReflTransGen arrow source target)
    (sourceIn : source ∈ support) : target ∈ support := by
  induction path with
  | refl => exact sourceIn
  | tail path step inductionHypothesis =>
      exact closed step inductionHypothesis

/-- A nonempty arrow-closed support in a strongly connected directed graph is
the whole vertex set.  This is the combinatorial core of simplicity for the
thin nonzero-arrow sector. -/
theorem stronglyConnected_closedSupport_eq_univ
    (arrow : Vertex → Vertex → Prop)
    (stronglyConnected : ∀ i j, Relation.ReflTransGen arrow i j)
    (support : Set Vertex)
    (closed : ∀ {i j}, arrow i j → i ∈ support → j ∈ support)
    (nonempty : support.Nonempty) : support = Set.univ := by
  ext target
  constructor
  · intro _
    trivial
  · intro _
    rcases nonempty with ⟨source, sourceIn⟩
    exact support_closed_along_path arrow support closed
      (stronglyConnected source target) sourceIn

end StrongConnectivity

section SignedTotalization

variable {R : Type*} [CommRing R]

/-- One oriented comparison square contributes opposite cross terms. -/
theorem comparisonSquare_crossCancellation (forward backward : R)
    (commutes : forward = backward) : forward - backward = 0 := by
  rw [commutes]
  exact sub_self backward

/-- The three pairwise comparison squares cancel independently in a signed
three-axis totalization. -/
theorem threeAxis_crossCancellation
    (cw wc cr rc wr rw : R)
    (hCW : cw = wc) (hCR : cr = rc) (hWR : wr = rw) :
    (cw - wc) + (cr - rc) + (wr - rw) = 0 := by
  rw [hCW, hCR, hWR]
  simp

/-- The unsigned version already fails over the integers on the unit cube. -/
theorem unsignedUnitCube_fails :
    (1 + 1 + 1 + 1 + 1 + 1 : ℤ) ≠ 0 := by
  norm_num

end SignedTotalization

section Transport

variable {X Y : Type*}

/-- An equivalence transports an operator that has already been supplied. -/
def transportOperator (equivalence : X ≃ Y) (operator : X → X) : Y → Y :=
  equivalence ∘ operator ∘ equivalence.symm

/-- Transport commutes with the comparison equivalence. -/
theorem transportOperator_square
    (equivalence : X ≃ Y) (operator : X → X) (point : X) :
    transportOperator equivalence operator (equivalence point) =
      equivalence (operator point) := by
  simp [transportOperator]

end Transport

end EnvLean.ReflectiveSolidHarmonic

#print axioms EnvLean.ReflectiveSolidHarmonic.refineRamp_nested
#print axioms EnvLean.ReflectiveSolidHarmonic.uniqueMinimizer_fixed
#print axioms EnvLean.ReflectiveSolidHarmonic.integrabilityResidual_eq_zero_iff
#print axioms EnvLean.ReflectiveSolidHarmonic.stronglyConnected_closedSupport_eq_univ
#print axioms EnvLean.ReflectiveSolidHarmonic.threeAxis_crossCancellation
