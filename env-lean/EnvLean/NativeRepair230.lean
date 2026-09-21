import EnvLean.Theory229Kernel
import Mathlib

set_option linter.style.header false

/-! # Reusable native-repair kernels for Theory230 -/

namespace EnvLean.NativeRepair230

/-- A defect written as a coboundary automatically satisfies the 2-cocycle law. -/
def coboundaryDefect {A B : Type*} [AddSemigroup A] [AddCommGroup B]
    (f : A → B) (a b : A) : B := f a + f b - f (a + b)

theorem coboundary_defect_cocycle {A B : Type*} [AddSemigroup A] [AddCommGroup B]
    (f : A → B) (a b c : A) :
    coboundaryDefect f a b + coboundaryDefect f (a + b) c =
      coboundaryDefect f b c + coboundaryDefect f a (b + c) := by
  simp only [coboundaryDefect, add_assoc]
  abel

/-- The square-zero Beta correction has the displayed inverse. -/
theorem square_zero_correction_inverse {R : Type*} [CommRing R] (x : R)
    (h : x * x = 0) : (1 - x) * (1 + x) = 1 := by
  calc
    (1 - x) * (1 + x) = 1 - x * x := by ring
    _ = 1 := by rw [h]; ring

/-- Useful correctly stated detector form, with a distinguished zero. -/
theorem detector_obstructs_boundary_zero {C D M : Type*} [Zero M]
    (boundary : D → C) (detector : C → M) (omega : C)
    (hzero : ∀ x, detector (boundary x) = 0)
    (homega : detector omega ≠ 0) :
    ¬ ∃ x, boundary x = omega := by
  rintro ⟨x, hx⟩
  apply homega
  rw [← hx]
  exact hzero x

theorem detector_obstructs_first_lift {C D M : Type*}
    [AddCommGroup C] [AddCommGroup D] [AddCommGroup M]
    (boundary : D →+ C) (detector : C →+ M) (omega : C)
    (hzero : ∀ x, detector (boundary x) = 0)
    (homega : detector omega ≠ 0) :
    ¬ ∃ x, boundary x = -omega := by
  rintro ⟨x, hx⟩
  have hz : detector (-omega) = 0 := by
    rw [← hx]
    exact hzero x
  apply homega
  have : -detector omega = 0 := by simpa using hz
  exact neg_eq_zero.mp this

variable {R V W : Type*} [Field R]
  [AddCommGroup V] [Module R V] [AddCommGroup W] [Module R W]

/-- Orthogonal projector determined by inclusion, observer, and inverse Gram data. -/
def kernelProjector (E : W →ₗ[R] V) (B : V →ₗ[R] W) (J : W →ₗ[R] W) : V →ₗ[R] V :=
  LinearMap.id - E.comp (J.comp B)

theorem kernel_projector_idempotent
    (E : W →ₗ[R] V) (B : V →ₗ[R] W) (J : W →ₗ[R] W)
    (h : ∀ w, B (E (J w)) = w) :
    (kernelProjector E B J).comp (kernelProjector E B J) = kernelProjector E B J := by
  ext x
  simp [kernelProjector, h]

theorem kernel_projector_right_orthogonal
    (E : W →ₗ[R] V) (B : V →ₗ[R] W) (J : W →ₗ[R] W)
    (h : ∀ w, B (E (J w)) = w) (x : V) :
    B (kernelProjector E B J x) = 0 := by
  simp [kernelProjector, h]

theorem kernel_projector_kills_exceptional
    (E : W →ₗ[R] V) (B : V →ₗ[R] W) (J : W →ₗ[R] W)
    (h : ∀ w, J (B (E w)) = w) (w : W) :
    kernelProjector E B J (E w) = 0 := by
  simp [kernelProjector, h]

/-- Any normalized retraction gives an idempotent projector. -/
def retractProjector (U : W →ₗ[R] V) (r : V →ₗ[R] W) : V →ₗ[R] V := U.comp r

theorem retract_projector_idempotent
    (U : W →ₗ[R] V) (r : V →ₗ[R] W) (h : ∀ w, r (U w) = w) :
    (retractProjector U r).comp (retractProjector U r) = retractProjector U r := by
  ext x
  simp [retractProjector, h]

theorem trace_multiplicities_from_involution
    (dimension smallTrace : ℤ)
    (h : dimension = 81) (hs : smallTrace = 9) :
    (dimension + smallTrace) / 2 = 45 ∧ (dimension - smallTrace) / 2 = 36 := by
  omega

theorem receiver_rank_full : 8 * 32 = 256 := by norm_num
theorem receiver_rank_H1_minimal : 8 * 16 = 128 := by norm_num
theorem receiver_rank_bare_D8 : 8 * 8 = 64 := by norm_num
theorem normalizer_trace_gap : (81 : ℤ) - 9 = 72 := by norm_num
theorem Tor_amplitude_increment : (1 : ℤ) - 0 = 1 := by norm_num

end EnvLean.NativeRepair230

#print axioms EnvLean.NativeRepair230.coboundary_defect_cocycle
#print axioms EnvLean.NativeRepair230.square_zero_correction_inverse
#print axioms EnvLean.NativeRepair230.detector_obstructs_boundary_zero
#print axioms EnvLean.NativeRepair230.detector_obstructs_first_lift
#print axioms EnvLean.NativeRepair230.kernel_projector_idempotent
#print axioms EnvLean.NativeRepair230.kernel_projector_right_orthogonal
#print axioms EnvLean.NativeRepair230.kernel_projector_kills_exceptional
#print axioms EnvLean.NativeRepair230.retract_projector_idempotent
#print axioms EnvLean.NativeRepair230.trace_multiplicities_from_involution
#print axioms EnvLean.NativeRepair230.receiver_rank_full
#print axioms EnvLean.NativeRepair230.receiver_rank_H1_minimal
#print axioms EnvLean.NativeRepair230.receiver_rank_bare_D8
#print axioms EnvLean.NativeRepair230.normalizer_trace_gap
#print axioms EnvLean.NativeRepair230.Tor_amplitude_increment
