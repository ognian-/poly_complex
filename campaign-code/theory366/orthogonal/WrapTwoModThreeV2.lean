import Mathlib

namespace Theory366V2
open Matrix
abbrev K := ZMod 3
def A : Matrix (Fin 3) (Fin 3) K := !![-1,1,0; 0,-1,1; 2,0,-1]
def H : Matrix (Fin 3) (Fin 3) K := !![1,1,1; 2,1,1; 2,2,1]

-- These are finite coefficient equalities, not a formal proof of native
-- tensor cohomology, flat transport over Z, a building map or Floer geometry.
theorem inverse_left : H * A = 1 := by decide
theorem inverse_right : A * H = 1 := by decide
theorem sign_transport_is_unit : (2 : K) * 2 = 1 := by decide
theorem sign_projector_denominator : (2 : K)⁻¹ = 2 := by
  apply inv_eq_of_mul_eq_one_left
  decide
#print axioms inverse_left
#print axioms inverse_right
#print axioms sign_transport_is_unit
#print axioms sign_projector_denominator
end Theory366V2
