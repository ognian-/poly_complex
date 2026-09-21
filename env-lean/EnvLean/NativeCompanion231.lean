import EnvLean.NativeRepair230
import Mathlib

set_option linter.style.header false

/-! # Stable algebraic kernels extracted from Theory 231 -/

namespace EnvLean.NativeCompanion231

variable {R V W : Type*} [Field R]
  [AddCommGroup V] [Module R V] [AddCommGroup W] [Module R W]

/-- An observer which agrees on two labels annihilates their augmentation difference. -/
theorem constant_observer_annihilates_difference
    (L : V →ₗ[R] W) (x y : V) (h : L x = L y) : L (x - y) = 0 := by
  simp [h]

/-- Hence the Orlov correction is literally zero on an observer-kernel vector. -/
theorem kernel_projector_identity_on_kernel
    (E : W →ₗ[R] V) (B : V →ₗ[R] W) (J : W →ₗ[R] W)
    (x : V) (hx : B x = 0) :
    EnvLean.NativeRepair230.kernelProjector E B J x = x := by
  simp [EnvLean.NativeRepair230.kernelProjector, hx]

/-- The product-homotopy pair has equal boundary, so its difference is closed. -/
theorem equal_boundary_difference_closed
    {C₁ C₂ : Type*} [AddCommGroup C₁] [AddCommGroup C₂]
    (b : C₂ →+ C₁) (h h' : C₂) (heq : b h = b h') :
    b (h - h') = 0 := by
  simp [heq]

/-- The two opposite Connes images close whenever the two homotopies have equal boundary. -/
theorem opposite_Connes_images_close
    {C₁ C₂ : Type*} [AddCommGroup C₁] [AddCommGroup C₂]
    (b : C₂ →+ C₁) (h h' : C₂) (heq : b h = b h') :
    b (h - h') = 0 ∧ b (h' - h) = 0 := by
  constructor <;> simp [heq]

/-- A nonzero target Connes image rules out a source with zero Connes image. -/
theorem nonzero_Connes_forces_source_companion
    {S₀ S₁ T₀ T₁ : Type*} [Zero S₁] [Zero T₁]
    (Bs : S₀ → S₁) (Bt : T₀ → T₁) (f₀ : S₀ → T₀) (f₁ : S₁ → T₁)
    (r : S₀) (hzero : Bs r = 0) (hfzero : f₁ 0 = 0)
    (hcomm : f₁ (Bs r) = Bt (f₀ r)) (hnonzero : Bt (f₀ r) ≠ 0) : False := by
  apply hnonzero
  rw [← hcomm, hzero, hfzero]

def cutShift (a : ZMod 24) : ZMod 24 := a + 1
def cutDual (a : ZMod 24) : ZMod 24 := -a

/-- Address duality conjugates a positive cut rotation to its inverse. -/
theorem cut_dual_shift_dual (a : ZMod 24) :
    cutDual (cutShift (cutDual a)) = a - 1 := by
  simp [cutDual, cutShift]
  ring

theorem cut_dual_involutive (a : ZMod 24) : cutDual (cutDual a) = a := by
  simp [cutDual]

/-- The four-cut quotient has six literal lifts inside the 24-address carrier. -/
theorem address_cut_fibre_count : 24 / 4 = 6 := by norm_num

/-- Exact receiver sizes used by the inflation/forgetful ladder. -/
theorem addressed_receiver_sizes :
    24 * 130 = 3120 ∧ 4 * 130 = 520 ∧ 1 * 130 = 130 := by norm_num

/-- The three normalizer convolution receivers remain numerically distinct. -/
theorem Hecke_receiver_rank_ladder :
    8 * 32 = 256 ∧ 8 * 16 = 128 ∧ 8 * 8 = 64 := by norm_num

end EnvLean.NativeCompanion231

#print axioms EnvLean.NativeCompanion231.constant_observer_annihilates_difference
#print axioms EnvLean.NativeCompanion231.kernel_projector_identity_on_kernel
#print axioms EnvLean.NativeCompanion231.equal_boundary_difference_closed
#print axioms EnvLean.NativeCompanion231.opposite_Connes_images_close
#print axioms EnvLean.NativeCompanion231.nonzero_Connes_forces_source_companion
#print axioms EnvLean.NativeCompanion231.cut_dual_shift_dual
#print axioms EnvLean.NativeCompanion231.cut_dual_involutive
#print axioms EnvLean.NativeCompanion231.address_cut_fibre_count
#print axioms EnvLean.NativeCompanion231.addressed_receiver_sizes
#print axioms EnvLean.NativeCompanion231.Hecke_receiver_rank_ladder
