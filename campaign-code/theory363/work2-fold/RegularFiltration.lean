import Mathlib

/- Reusable algebra kernel only. No Heisenberg PBW, native chain, or radius claim. -/
namespace Theory363
variable {R : Type*} [Monoid R]

theorem regular_raises_iff
    (F : ℕ → Set R)
    (unit_zero : (1 : R) ∈ F 0)
    (multiplicative : ∀ {i j : ℕ} {x y : R},
      x ∈ F i → y ∈ F j → x * y ∈ F (i + j))
    (x : R) (a : ℕ) :
    (∀ (q : ℕ) (m : R), m ∈ F q → x * m ∈ F (q + a)) ↔ x ∈ F a := by
  constructor
  · intro raises
    simpa using raises 0 1 unit_zero
  · intro member q m m_member
    simpa [Nat.add_comm] using multiplicative member m_member
end Theory363
#print axioms Theory363.regular_raises_iff
