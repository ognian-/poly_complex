import Mathlib.Algebra.Module.LinearMap.Basic

/-!
The reusable equivariant-image annihilation kernel.

An additive map sends `x - τ x` to zero when its equivariant target action
fixes `f x`.  The converse and two obstruction orientations are proved with
general variables. The source and target actions need not themselves be
additive, invertible, involutive, or globally trivial. No Chow group,
correspondence, realization functor, geometric cycle, or nonzero input is
constructed by this file.
-/

namespace Theory270

section Additive

variable {A B : Type*} [AddCommGroup A] [AddCommGroup B]

/-- Equivariance at one supplied point identifies its difference image. -/
theorem equivariant_difference_image
    (f : A →+ B) (τ : A → A) (h : B → B) (x : A)
    (hequiv : f (τ x) = h (f x)) :
    f (x - τ x) = f x - h (f x) := by
  rw [map_sub, hequiv]

/-- Under pointwise equivariance, annihilation is exactly image fixedness. -/
theorem difference_annihilated_iff_image_fixed
    (f : A →+ B) (τ : A → A) (h : B → B) (x : A)
    (hequiv : f (τ x) = h (f x)) :
    f (x - τ x) = 0 ↔ h (f x) = f x := by
  rw [equivariant_difference_image f τ h x hequiv, sub_eq_zero]
  exact eq_comm

/-- A target action need only fix the supplied image, not every target point. -/
theorem equivariant_image_fixed_annihilates_difference
    (f : A →+ B) (τ : A → A) (h : B → B) (x : A)
    (hequiv : f (τ x) = h (f x)) (hfixed : h (f x) = f x) :
    f (x - τ x) = 0 :=
  (difference_annihilated_iff_image_fixed f τ h x hequiv).2 hfixed

/-- A nonzero difference image obstructs target fixedness under equivariance. -/
theorem nonzero_difference_obstructs_image_fixedness
    (f : A →+ B) (τ : A → A) (h : B → B) (x : A)
    (hequiv : f (τ x) = h (f x)) (hnonzero : f (x - τ x) ≠ 0) :
    h (f x) ≠ f x := by
  intro hfixed
  exact hnonzero (equivariant_image_fixed_annihilates_difference f τ h x hequiv hfixed)

/-- If image fixedness is already required by a candidate receiver, a
nonzero difference image rejects its equivariance claim at that point. -/
theorem nonzero_difference_obstructs_equivariance
    (f : A →+ B) (τ : A → A) (h : B → B) (x : A)
    (hfixed : h (f x) = f x) (hnonzero : f (x - τ x) ≠ 0) :
    f (τ x) ≠ h (f x) := by
  intro hequiv
  exact hnonzero (equivariant_image_fixed_annihilates_difference f τ h x hequiv hfixed)

/-- Uniform equivariance and fixedness on the image suffice.  Global
triviality of `h` and an involution identity for `τ` are not hypotheses. -/
theorem image_fixed_equivariance_annihilates_all_differences
    (f : A →+ B) (τ : A → A) (h : B → B)
    (hequiv : ∀ x, f (τ x) = h (f x))
    (hfixed : ∀ x, h (f x) = f x) :
    ∀ x, f (x - τ x) = 0 := by
  intro x
  exact equivariant_image_fixed_annihilates_difference f τ h x (hequiv x) (hfixed x)

end Additive

section Linear

variable {R M N : Type*} [Semiring R]
variable [AddCommGroup M] [AddCommGroup N] [Module R M] [Module R N]

/-- Linear specialization; no field or scalar-commutativity assumption. -/
theorem linear_equivariant_image_fixed_annihilates_difference
    (f : M →ₗ[R] N) (τ : M → M) (h : N → N) (x : M)
    (hequiv : f (τ x) = h (f x)) (hfixed : h (f x) = f x) :
    f (x - τ x) = 0 :=
  equivariant_image_fixed_annihilates_difference f.toAddMonoidHom τ h x hequiv hfixed

/-- A linear receiver obeys the same exact necessary-and-sufficient guard. -/
theorem linear_difference_annihilated_iff_image_fixed
    (f : M →ₗ[R] N) (τ : M → M) (h : N → N) (x : M)
    (hequiv : f (τ x) = h (f x)) :
    f (x - τ x) = 0 ↔ h (f x) = f x :=
  difference_annihilated_iff_image_fixed f.toAddMonoidHom τ h x hequiv

end Linear

#print axioms equivariant_difference_image
#print axioms difference_annihilated_iff_image_fixed
#print axioms equivariant_image_fixed_annihilates_difference
#print axioms nonzero_difference_obstructs_image_fixedness
#print axioms nonzero_difference_obstructs_equivariance
#print axioms image_fixed_equivariance_annihilates_all_differences
#print axioms linear_equivariant_image_fixed_annihilates_difference
#print axioms linear_difference_annihilated_iff_image_fixed

end Theory270
