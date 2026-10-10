import Mathlib

namespace Theory368

/-- General positive-modulus carry. Only natural-number arithmetic is asserted;
the geometric and character-indexed chain maps are separate written work. -/
theorem positive_modulus_power_carry (b m w j : Nat) (hb : 0 < b) :
    m * (w / b) + (m * (w % b) + j) / b = (m * w + j) / b := by
  have expand : b * (m * (w / b)) + (m * (w % b) + j) = m * w + j := by
    calc
      b * (m * (w / b)) + (m * (w % b) + j) =
          m * (w % b + b * (w / b)) + j := by ring
      _ = m * w + j := by rw [Nat.mod_add_div]
  calc
    m * (w / b) + (m * (w % b) + j) / b =
        (b * (m * (w / b)) + (m * (w % b) + j)) / b := by
      exact (Nat.mul_add_div hb (m * (w / b)) (m * (w % b) + j)).symm
    _ = (m * w + j) / b := by rw [expand]

/-- The original grid-three arithmetic specialization. -/
theorem grid_three_power_carry (m w j : Nat) :
    m * (w / 3) + (m * (w % 3) + j) / 3 = (m * w + j) / 3 := by
  exact positive_modulus_power_carry 3 m w j (by omega)

/-- The quotient recovers the outer index in a mixed subdivision. -/
theorem mixed_subdivision_quotient (m i j : Nat) (hm : 0 < m) (hj : j < m) :
    (m * i + j) / m = i := by
  rw [Nat.mul_add_div hm, Nat.div_eq_of_lt hj, Nat.add_zero]

/-- The remainder recovers the inner index; it does not change orientation. -/
theorem mixed_subdivision_remainder (m i j : Nat) (hj : j < m) :
    (m * i + j) % m = j := by
  rw [Nat.mul_add_mod_self_left, Nat.mod_eq_of_lt hj]

/-- The bounded index bijection, with empty factors handled by `Fin` itself.
This supplies indexing only, not a geometric subdivision or chain-map proof. -/
def mixedSubdivisionEquiv (n m : Nat) : Fin n × Fin m ≃ Fin (n * m) :=
  finProdFinEquiv

theorem mixed_subdivision_index_value (n m : Nat) (i : Fin n) (j : Fin m) :
    (mixedSubdivisionEquiv n m (i, j)).val = m * i.val + j.val := by
  simp [mixedSubdivisionEquiv, finProdFinEquiv, Nat.add_comm]

theorem mixed_subdivision_inverse_value (n m : Nat) (k : Fin (n * m)) :
    ((mixedSubdivisionEquiv n m).symm k).1.val = k.val / m ∧
    ((mixedSubdivisionEquiv n m).symm k).2.val = k.val % m := by
  constructor <;> rfl

#print axioms positive_modulus_power_carry
#print axioms grid_three_power_carry
#print axioms mixed_subdivision_quotient
#print axioms mixed_subdivision_remainder
#print axioms mixedSubdivisionEquiv
#print axioms mixed_subdivision_index_value
#print axioms mixed_subdivision_inverse_value

end Theory368
