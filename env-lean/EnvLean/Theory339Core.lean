import Mathlib

/- Stable additive extension kernels. No formal proof of Baer/Zorn,
   infinite section nonvanishing, carrier homotopies or Mellin analysis. -/
namespace Theory339

theorem square_zero_shear_inverse {E : Type*} [AddCommGroup E]
    (n : E →+ E) (hn : ∀ v, n (n v) = 0) (v : E) :
    v + n v - n (v + n v) = v := by
  simp [map_add, hn]

theorem section_difference_in_kernel {E B : Type*}
    [AddCommGroup E] [AddCommGroup B]
    (f : E →+ B) (s t : B →+ E)
    (hs : ∀ b, f (s b) = b) (ht : ∀ b, f (t b) = b) (b : B) :
    f (t b - s b) = 0 := by
  simp [map_sub, hs, ht]

theorem shear_preserves_quotient {E B : Type*}
    [AddCommGroup E] [AddCommGroup B]
    (f : E →+ B) (n : E →+ E) (hn : ∀ v, f (n v) = 0) (v : E) :
    f (v + n v) = f v := by
  simp [map_add, hn]

#print axioms square_zero_shear_inverse
#print axioms section_difference_in_kernel
#print axioms shear_preserves_quotient
end Theory339
