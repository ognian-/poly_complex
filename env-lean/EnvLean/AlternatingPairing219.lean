import Mathlib

set_option linter.style.header false

/-! # Stable arithmetic kernels of the alternating-pairing client -/

namespace EnvLean.AlternatingPairing219

def catalanPrefix : List ℕ := [1, 1, 2, 5, 14, 42]
def ternaryFussPrefix : List ℕ := [1, 1, 3, 12, 55, 273]

theorem Catalan_prefix_length : catalanPrefix.length = 6 := rfl
theorem Catalan_n5 : catalanPrefix[5]? = some 42 := rfl
theorem carrier_count_separator : catalanPrefix[2]? ≠ ternaryFussPrefix[2]? := by decide

theorem normalized_loop_cup_stable (loops n : ℤ) :
    (loops + 1) - (n + 1) = loops - n := by ring

theorem rotation_addition_associative (size a b c : ℕ) :
    ((a + b) % size + c) % size = (a + (b + c)) % size := by
  rw [Nat.mod_add_mod]
  rw [Nat.add_assoc]

structure AnnularProfile where
  n : ℕ
  objects : ℕ
  arrows : ℕ

def n5Profile : AnnularProfile := ⟨5, 42, 420⟩

theorem n5_arrow_count : n5Profile.arrows = 2 * n5Profile.n * n5Profile.objects := by
  decide

end EnvLean.AlternatingPairing219

#print axioms EnvLean.AlternatingPairing219.carrier_count_separator
#print axioms EnvLean.AlternatingPairing219.normalized_loop_cup_stable
#print axioms EnvLean.AlternatingPairing219.rotation_addition_associative
#print axioms EnvLean.AlternatingPairing219.n5_arrow_count
