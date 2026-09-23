import EnvLean.Theory243Core

set_option linter.style.header false

/-!
# Theory 244: the integral split-pair identity

This is the reusable additive kernel behind the native Chow identity
`Dᵢ - Dⱼ = 2 (Q₊,ᵢ - Q₊,ⱼ)` when every pair of components has the
same integral total class.  The geometric fact that the two components
really sum to the pullback plane class is not proved here.
-/

namespace EnvLean.Theory244Core

theorem split_pair_difference {A : Type*} [AddCommGroup A]
    (p q r s h : A) (hp : p + q = h) (hr : r + s = h) :
    (p - q) - (r - s) = (p - r) + (p - r) := by
  have hq : q = h - p := by
    calc
      q = (p + q) - p := by abel
      _ = h - p := by rw [hp]
  have hs : s = h - r := by
    calc
      s = (r + s) - r := by abel
      _ = h - r := by rw [hr]
  rw [hq, hs]
  abel

theorem mixed_corner_expansion {A : Type*} [AddCommGroup A]
    (d00 d10 d01 d11 : A) :
    (d00 - d10) - (d01 - d11) = d00 - d10 - d01 + d11 := by
  abel

end EnvLean.Theory244Core

#print axioms EnvLean.Theory244Core.split_pair_difference
#print axioms EnvLean.Theory244Core.mixed_corner_expansion
