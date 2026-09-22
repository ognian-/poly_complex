import EnvLean.Theory241Core

set_option linter.style.header false

/-!
# Theory 242 finite projector kernels

Only abstract ring identities are formalized. The existence of relative Chow
correspondences, smooth families, periods, and the Hodge response is proved or
scoped separately; none is encoded as a `Prop := True` formal shadow here.
-/

namespace EnvLean.Theory242Core

theorem nested_projector_difference
    {R : Type*} [Ring R] (e p : R)
    (he : e * e = e) (hp : p * p = p)
    (hep : e * p = p) (hpe : p * e = p) :
    (e - p) * (e - p) = e - p := by
  calc
    (e - p) * (e - p) = e * e - e * p - p * e + p * p := by
      simp only [mul_sub, sub_mul]
      abel
    _ = e - p := by
      rw [he, hp, hep, hpe]
      abel

theorem normalized_rank_one_kernel (x : ℚ) (hx : x * x = 98 * x) :
    (x / 98) * (x / 98) = x / 98 := by
  calc
    (x / 98) * (x / 98) = (x * x) / (98 * 98) := by ring
    _ = (98 * x) / (98 * 98) := by rw [hx]
    _ = x / 98 := by ring

theorem selected_rank_complements :
    301 - 49 = 252 ∧ 231 - 49 = 182 ∧ 2 * 43 - 2 * (-6 : ℤ) = 98 := by
  norm_num

theorem zero_trace_after_sign (x : ℤ) : 4 * x + -(4 * x) = 0 := by
  omega

end EnvLean.Theory242Core

#print axioms EnvLean.Theory242Core.nested_projector_difference
#print axioms EnvLean.Theory242Core.normalized_rank_one_kernel
#print axioms EnvLean.Theory242Core.selected_rank_complements
#print axioms EnvLean.Theory242Core.zero_trace_after_sign
