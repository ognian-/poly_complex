import Mathlib

/-! Reusable algebraic kernels for the nonunital relative right cone.
These do not formalize the geometric comparison or analytic source inputs. -/
namespace Theory325
variable {R : Type*} [CommRing R]
structure Cone (R : Type*) where
  e : R
  c0 : R
  ci : R
  v : R
@[ext] theorem Cone.ext' (a b : Cone R) (he : a.e=b.e)
    (h0 : a.c0=b.c0) (hi : a.ci=b.ci) (hv : a.v=b.v) : a=b := by
  cases a; cases b; simp_all
def mul (a b : Cone R) : Cone R :=
  ⟨a.e*b.e, a.c0*b.e, a.ci*b.e, a.e*b.v+a.v*b.e⟩
def add (a b : Cone R) : Cone R :=
  ⟨a.e+b.e,a.c0+b.c0,a.ci+b.ci,a.v+b.v⟩
def differential (a : Cone R) : Cone R := ⟨0,a.e,a.e,0⟩
def parity (a : Cone R) : Cone R := ⟨a.e,-a.c0,-a.ci,a.v⟩
def zero : Cone R := ⟨0,0,0,0⟩
def rightUnit : Cone R := ⟨1,0,0,0⟩
def logAction (a : Cone R) : Cone R := ⟨0,0,0,a.c0-a.ci⟩

theorem mul_assoc (a b c : Cone R) : mul (mul a b) c = mul a (mul b c) := by
  ext <;> simp only [mul] <;> ring
theorem right_unit (a : Cone R) : mul a rightUnit = a := by
  ext <;> simp [mul,rightUnit]
theorem differential_square (a : Cone R) : differential (differential a)=zero := by
  rfl
theorem graded_leibniz (a b : Cone R) :
    differential (mul a b) = add (mul (differential a) b) (mul (parity a) (differential b)) := by
  ext <;> simp [differential,mul,add,parity]
theorem parity_product (a b : Cone R) : parity (mul a b)=mul (parity a) (parity b) := by
  ext <;> simp [parity,mul]
theorem log_square (a : Cone R) : logAction (logAction a)=zero := by
  ext <;> simp [logAction,zero]
theorem log_kills_boundary (a : Cone R) : logAction (differential a)=zero := by
  ext <;> simp [logAction,differential,zero]
theorem log_is_closed (a : Cone R) : differential (logAction a)=zero := by
  rfl
theorem idempotent_gauge_guard (q : R) (h : q*q=q) : q*(q-1)=0 := by
  linear_combination h

#print axioms mul_assoc
#print axioms right_unit
#print axioms differential_square
#print axioms graded_leibniz
#print axioms parity_product
#print axioms log_square
#print axioms log_kills_boundary
#print axioms log_is_closed
#print axioms idempotent_gauge_guard
end Theory325
