import Mathlib

/- Stable kernels only. This does not formalize Chow groups, the cubic Hodge
comparison, analytic log limits, or smooth metric/gluing premises. -/
namespace Theory328

theorem complete_comparison_sound {A B : Type*} (f : A → B)
    (hf : Function.Injective f) (x y : A) (h : f x = f y) : x = y := hf h

theorem complete_comparison_reconstruction {A B : Type*} (f : A → B)
    (hf : Function.Injective f) (g : B → A) (hg : ∀ b, f (g b) = b)
    (x : A) : g (f x) = x := hf (hg (f x))

theorem primitive_cubic_square (q p hp hh : ℚ)
    (hq : q = 9*p - 6*hp + hh) (hP : p = 3) (hHP : hp = 1)
    (hHH : hh = 3) : q = 24 := by
  rw [hP, hHP, hHH] at hq
  norm_num at hq
  exact hq

theorem plane_block_nonsingular : (3:ℚ)*3-1*1 = 8 := by norm_num

theorem quadric_coefficient_half (a b : ℚ) :
    ((a+b)/2)+((a-b)/2)=a ∧ ((a+b)/2)-((a-b)/2)=b := by
  constructor <;> ring

theorem central_end_chern (k : ℚ) :
    4*(2*k+1)-(k+2)^2 = k*(4-k) := by ring

theorem linear_avoided_crossing (gap t c rem slope : ℚ)
    (_ht : 0 ≤ t) (hr : rem ≤ t*(2*c-slope))
    (hg : 2*c*t-rem ≤ gap) : t*slope ≤ gap := by nlinarith

theorem full_panel_necessary {A B : Type*} (f : A → B)
    (x y : A) (hxy : x ≠ y) (h : f x = f y) : ¬Function.Injective f := by
  intro hf
  exact hxy (hf h)

end Theory328

#print axioms Theory328.complete_comparison_sound
#print axioms Theory328.complete_comparison_reconstruction
#print axioms Theory328.primitive_cubic_square
#print axioms Theory328.plane_block_nonsingular
#print axioms Theory328.quadric_coefficient_half
#print axioms Theory328.central_end_chern
#print axioms Theory328.linear_avoided_crossing
#print axioms Theory328.full_panel_necessary
