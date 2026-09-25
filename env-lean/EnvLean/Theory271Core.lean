import Mathlib.Algebra.Module.LinearMap.Basic

/-!
Exact-support transport under two different actions. These are general
additive kernels only: no Chow group, weighted model, or analytic residue
is constructed or assumed formalized here.
-/
namespace Theory271
variable {A B C : Type*} [AddCommGroup A] [AddCommGroup B] [AddCommGroup C]

theorem two_action_image_fixed
    (f : A →+ B) (tau delta : A → A) (x : A)
    (hsame : f (tau x) = f (delta x)) (hfix : f (delta x) = f x) :
    f (x - tau x) = 0 := by
  rw [map_sub, hsame, hfix, sub_self]

theorem exact_support_lift
    (f : A →+ B) (g : C →+ A)
    (hexact : ∀ a, f a = 0 ↔ ∃ c, g c = a)
    (a : A) (hzero : f a = 0) : ∃ c, g c = a :=
  (hexact a).mp hzero

theorem nonzero_exact_support_lift
    (f : A →+ B) (g : C →+ A)
    (hexact : ∀ a, f a = 0 ↔ ∃ c, g c = a)
    (a : A) (hzero : f a = 0) (hne : a ≠ 0) :
    ∃ c, g c = a ∧ c ≠ 0 := by
  obtain ⟨c, hc⟩ := exact_support_lift f g hexact a hzero
  refine ⟨c, hc, ?_⟩
  intro hz
  apply hne
  rw [← hc, hz, map_zero]

theorem two_action_nonzero_support
    (f : A →+ B) (g : C →+ A)
    (hexact : ∀ a, f a = 0 ↔ ∃ c, g c = a)
    (tau delta : A → A) (x : A)
    (hsame : f (tau x) = f (delta x)) (hfix : f (delta x) = f x)
    (hne : x - tau x ≠ 0) : ∃ c, g c = x - tau x ∧ c ≠ 0 :=
  nonzero_exact_support_lift f g hexact _ (two_action_image_fixed f tau delta x hsame hfix) hne

theorem detector_on_image_obstructs_zero
    {D : Type*} [AddCommGroup D] (g : C →+ A) (d : A →+ D) (c : C)
    (hne : d (g c) ≠ 0) : g c ≠ 0 := by
  intro hz
  apply hne
  rw [hz, map_zero]

theorem detector_factoring_through_loss_is_zero
    {D : Type*} [AddCommGroup D] (f : A →+ B) (d : B →+ D)
    (a : A) (hz : f a = 0) : d (f a) = 0 := by
  rw [hz, map_zero]

#print axioms two_action_image_fixed
#print axioms exact_support_lift
#print axioms nonzero_exact_support_lift
#print axioms two_action_nonzero_support
#print axioms detector_on_image_obstructs_zero
#print axioms detector_factoring_through_loss_is_zero
end Theory271
