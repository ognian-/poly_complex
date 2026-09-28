import Mathlib

namespace Theory308

variable {V W : Type*} [AddCommGroup V] [AddCommGroup W]

/-- A bilinear carry, not a forgotten tail, determines addition. -/
def carryAdd (B : V →+ V →+ W) (x y : V × W) : V × W :=
  (x.1 + y.1, x.2 + y.2 + B x.1 y.1)

theorem carry_associative (B : V →+ V →+ W) (x y z : V × W) :
    carryAdd B (carryAdd B x y) z = carryAdd B x (carryAdd B y z) := by
  ext <;> simp [carryAdd, map_add, AddMonoidHom.add_apply] <;> abel

theorem carry_commutative (B : V →+ V →+ W)
    (symm : ∀ x y, B x y = B y x) (x y : V × W) :
    carryAdd B x y = carryAdd B y x := by
  ext <;> simp [carryAdd, symm x.1 y.1] <;> abel

theorem carry_zero (B : V →+ V →+ W) (x : V × W) :
    carryAdd B x (0,0) = x ∧ carryAdd B (0,0) x = x := by
  simp [carryAdd]

theorem carry_self (B : V →+ V →+ W)
    (vTwo : ∀ v : V, v + v = 0) (wTwo : ∀ w : W, w + w = 0)
    (alt : ∀ v, B v v = 0) (x : V × W) :
    carryAdd B x x = (0,0) := by
  simp [carryAdd, vTwo, wTwo, alt]

/-- A new boundary observer that does not vanish forbids every purported
upper filler having that boundary; no norm or spectral test replaces this. -/
theorem boundary_obstructs_upper {U : Type*} [AddCommGroup U]
    (d : V →+ W) (b : U →+ V) (chain : ∀ u, d (b u) = 0)
    (v : V) (nonzero : d v ≠ 0) : ¬ ∃ u, b u = v := by
  rintro ⟨u, hu⟩
  have h := chain u
  rw [hu] at h
  exact nonzero h

#print axioms carry_associative
#print axioms carry_commutative
#print axioms carry_zero
#print axioms carry_self
#print axioms boundary_obstructs_upper
end Theory308
