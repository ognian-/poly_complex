import Mathlib

/-! Algebraic kernels, not formalizations of the analytic/geometric arguments. -/
namespace Theory323
def leftA {R : Type*} [CommRing R] (t : R) (v : R × R × R) : R × R × R :=
  (0, v.1 + t*v.2.1, 0)
def leftB {R : Type*} [CommRing R] (t : R) (v : R × R × R) : R × R × R :=
  (0, 0, v.1 + 2*t*v.2.2)
theorem squareA {R : Type*} [CommRing R] (t : R) (v : R × R × R) :
    leftA t (leftA t v) = (0, t*(v.1+t*v.2.1),0) := by simp [leftA]
theorem squareB {R : Type*} [CommRing R] (t : R) (v : R × R × R) :
    leftB t (leftB t v) = (0,0,2*t*(v.1+2*t*v.2.2)) := by simp [leftB]
theorem mixedAB {R : Type*} [CommRing R] (t : R) (v : R × R × R) :
    leftA t (leftB t v) = (0,0,0) := by simp [leftA,leftB]
theorem mixedBA {R : Type*} [CommRing R] (t : R) (v : R × R × R) :
    leftB t (leftA t v) = (0,0,0) := by simp [leftA,leftB]
theorem baseChangeA {R S : Type*} [CommRing R] [CommRing S]
    (f : R →+* S) (t : R) (v : R × R × R) :
    (f (leftA t v).1, f (leftA t v).2.1, f (leftA t v).2.2) =
      leftA (f t) (f v.1,f v.2.1,f v.2.2) := by simp [leftA]
theorem cone_projection {R : Type*} [CommRing R] (a : R) : a-a=0 := sub_self a
theorem cone_retract {R : Type*} [CommRing R] (x y : R) :
    (y+(x-y),y+(0:R))=(x,y) := by ext <;> ring
theorem symmetric_primitive {R : Type*} [CommRing R] (a b : R) :
    (a-b)*(a-b)=a*a-2*a*b+b*b := by ring
theorem characteristic_discriminant {R : Type*} [CommRing R] (t : R) :
    (2+5*t^2)^2-4*t^2*(5+4*t^2)=4+9*t^4 := by ring
theorem trace_atom_mass {R : Type*} [CommRing R] (a : R) : a+a+a=2*a+a := by ring
#print axioms squareA
#print axioms squareB
#print axioms mixedAB
#print axioms mixedBA
#print axioms baseChangeA
#print axioms cone_projection
#print axioms cone_retract
#print axioms symmetric_primitive
#print axioms characteristic_discriminant
#print axioms trace_atom_mass
end Theory323
