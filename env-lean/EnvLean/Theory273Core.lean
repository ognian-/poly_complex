import Mathlib.LinearAlgebra.Quotient.Basic
import Mathlib.Tactic

/-! Algebraic descent of a split detector through a relation quotient.
No Chow groups, overlap geometry, or analytical category is formalized. -/
namespace Theory273

variable {K V W : Type*} [Ring K]
  [AddCommGroup V] [Module K V] [AddCommGroup W] [Module K W]

theorem detector_descends (S : Submodule K V) (p : V →ₗ[K] W)
    (h : S ≤ LinearMap.ker p) :
    (S.liftQ p h).comp S.mkQ = p := S.liftQ_mkQ p h

theorem descended_detector_retracts (S : Submodule K V)
    (p : V →ₗ[K] W) (i : W →ₗ[K] V)
    (h : S ≤ LinearMap.ker p) (hi : p.comp i = LinearMap.id) (w : W) :
    S.liftQ p h (S.mkQ (i w)) = w := by
  change p (i w) = w
  exact LinearMap.congr_fun hi w

theorem included_summand_injective (S : Submodule K V)
    (p : V →ₗ[K] W) (i : W →ₗ[K] V)
    (h : S ≤ LinearMap.ker p) (hi : p.comp i = LinearMap.id) :
    Function.Injective (S.mkQ.comp i) := by
  intro x y heq
  have hp := congrArg (S.liftQ p h) heq
  simpa only [LinearMap.comp_apply, descended_detector_retracts S p i h hi] using hp

theorem detector_zero_on_relation (S : Submodule K V)
    (p : V →ₗ[K] W) (h : S ≤ LinearMap.ker p)
    (v : V) (hv : v ∈ S) : p v = 0 := h hv

section RationalCharacter
variable {A : Type*} [AddCommGroup A] [Module ℚ A]

theorem invariant_detector_misses_minus (d : A →ₗ[ℚ] A)
    (p : A →ₗ[ℚ] ℚ) (x : A) (hx : d x = -x)
    (hp : p.comp d = p) : p x = 0 := by
  have heq := LinearMap.congr_fun hp x
  simp only [LinearMap.comp_apply, hx, map_neg] at heq
  linarith

end RationalCharacter

#print axioms detector_descends
#print axioms descended_detector_retracts
#print axioms included_summand_injective
#print axioms detector_zero_on_relation
#print axioms invariant_detector_misses_minus

end Theory273
