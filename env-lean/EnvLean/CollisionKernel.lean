import Mathlib

set_option linter.style.header false

/-! # Signed fold kernels and contraction obligations -/

namespace EnvLean.CollisionKernel

universe u v w x

variable {Fine : Type u} {Coarse : Type v}
  [AddCommGroup Fine] [AddCommGroup Coarse]

/-- Parallel occurrences with the same signed fold value give a kernel element. -/
theorem fibreDifference_mem_ker (fold : Fine →+ Coarse) {first second : Fine}
    (sameImage : fold first = fold second) : first - second ∈ AddMonoidHom.ker fold := by
  simp only [AddMonoidHom.mem_ker, map_sub]
  exact sub_eq_zero.mpr sameImage

/-- A square of differentials and fold maps. -/
structure DifferentialFold (FineNow : Type u) (FinePrevious : Type v)
    (CoarseNow : Type w) (CoarsePrevious : Type x)
    [AddCommGroup FineNow] [AddCommGroup FinePrevious]
    [AddCommGroup CoarseNow] [AddCommGroup CoarsePrevious] where
  fineBoundary : FineNow →+ FinePrevious
  coarseBoundary : CoarseNow →+ CoarsePrevious
  foldNow : FineNow →+ CoarseNow
  foldPrevious : FinePrevious →+ CoarsePrevious
  commutes : foldPrevious.comp fineBoundary = coarseBoundary.comp foldNow

/-- Boundaries restrict to the signed fold kernel. -/
theorem boundary_mem_kernel
    {FineNow : Type u} {FinePrevious : Type v}
    {CoarseNow : Type w} {CoarsePrevious : Type x}
    [AddCommGroup FineNow] [AddCommGroup FinePrevious]
    [AddCommGroup CoarseNow] [AddCommGroup CoarsePrevious]
    (square : DifferentialFold FineNow FinePrevious CoarseNow CoarsePrevious)
    {value : FineNow} (membership : value ∈ AddMonoidHom.ker square.foldNow) :
    square.fineBoundary value ∈ AddMonoidHom.ker square.foldPrevious := by
  simp only [AddMonoidHom.mem_ker] at membership ⊢
  have pointwise := DFunLike.congr_fun square.commutes value
  simpa [membership] using pointwise

/-- Explicit low-degree contracting data.  Its fields, rather than a rank
calculation, are the authority needed to claim kernel acyclicity. -/
structure LowContraction (K₁ : Type u) (K₂ : Type v) (K₃ : Type w)
    [AddCommGroup K₁] [AddCommGroup K₂] [AddCommGroup K₃] where
  d₂ : K₂ →+ K₁
  d₃ : K₃ →+ K₂
  h₁ : K₁ →+ K₂
  h₂ : K₂ →+ K₃
  contractOne : ∀ value, d₂ (h₁ value) = value
  contractTwo : ∀ value, d₃ (h₂ value) + h₁ (d₂ value) = value

theorem degreeOne_is_boundary
    {K₁ : Type u} {K₂ : Type v} {K₃ : Type w}
    [AddCommGroup K₁] [AddCommGroup K₂] [AddCommGroup K₃]
    (contraction : LowContraction K₁ K₂ K₃) (value : K₁) :
    ∃ preimage, contraction.d₂ preimage = value := by
  exact ⟨contraction.h₁ value, contraction.contractOne value⟩

theorem degreeTwo_cycle_is_boundary
    {K₁ : Type u} {K₂ : Type v} {K₃ : Type w}
    [AddCommGroup K₁] [AddCommGroup K₂] [AddCommGroup K₃]
    (contraction : LowContraction K₁ K₂ K₃) {value : K₂}
    (cycle : contraction.d₂ value = 0) :
    ∃ preimage, contraction.d₃ preimage = value := by
  refine ⟨contraction.h₂ value, ?_⟩
  have identity := contraction.contractTwo value
  simpa [cycle] using identity

end EnvLean.CollisionKernel

#print axioms EnvLean.CollisionKernel.fibreDifference_mem_ker
#print axioms EnvLean.CollisionKernel.boundary_mem_kernel
#print axioms EnvLean.CollisionKernel.degreeTwo_cycle_is_boundary
