import Mathlib

/-! Noncommutative kernels used in Theory263. These statements do not
formalize completeness, HPL, Chow groups or any analytic comparison. -/
namespace Theory263
variable {R : Type*} [Ring R]

theorem resolvent_left (k x y u : R) (hu : (1 + k * x) * u = 1) :
    (1 + k * x) * (1 + (u * k) * y) = 1 + k * (x + y) := by
  calc
    _ = (1 + k * x) + ((1 + k * x) * u) * k * y := by noncomm_ring
    _ = 1 + k * (x + y) := by rw [hu]; noncomm_ring

theorem resolvent_right (k x y v : R) (hv : v * (1 + x * k) = 1) :
    (1 + y * (k * v)) * (1 + x * k) = 1 + (x + y) * k := by
  calc
    _ = (1 + x * k) + y * k * (v * (1 + x * k)) := by noncomm_ring
    _ = 1 + (x + y) * k := by rw [hv]; noncomm_ring

theorem inverse_product_left (a b u v : R) (ha : u * a = 1) (hb : v * b = 1) :
    (v * u) * (a * b) = 1 := by
  calc
    _ = v * (u * a) * b := by noncomm_ring
    _ = 1 := by rw [ha]; simpa using hb

theorem inverse_product_right (a b u v : R) (ha : a * u = 1) (hb : b * v = 1) :
    (a * b) * (v * u) = 1 := by
  calc
    _ = a * (b * v) * u := by noncomm_ring
    _ = 1 := by rw [hb]; simpa using ha

theorem square_zero_inverse_left (x : R) (hx : x * x = 0) :
    (1 + x) * (1 - x) = 1 := by
  calc
    _ = 1 - x * x := by noncomm_ring
    _ = 1 := by rw [hx, sub_zero]

theorem square_zero_inverse_right (x : R) (hx : x * x = 0) :
    (1 - x) * (1 + x) = 1 := by
  calc
    _ = 1 - x * x := by noncomm_ring
    _ = 1 := by rw [hx, sub_zero]

end Theory263
