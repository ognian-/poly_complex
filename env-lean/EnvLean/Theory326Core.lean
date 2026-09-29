import Mathlib

/-! Reusable finite kernels only. No formal claim about the global tropical
filling, normal functions, infinite-dimensional PDE or algebraic lifting. -/
namespace Theory326
variable {R : Type*} [CommRing R]

theorem scaled_nilpotent_inverse (x : R) (h : x^3=0) :
    (12+6*x+2*x^2)*(12-6*x+x^2)=144 := by
  linear_combination (2*x-6)*h

theorem scaled_exponential_factor (x : R) (h : x^3=0) :
    x*(6+3*x+x^2)=6*x+3*x^2 := by
  linear_combination h

theorem koszul_deletion_factor (d f g : R) : d*(f*g)=g*(d*f) := by ring

theorem theta_flux_11 (t : R) : t+(2-t)=2 := by ring
theorem theta_flux_12 (t : R) : t*(-1)*(-1)=t := by ring
theorem theta_period_determinant (t : R) (h : t^2=2) : 2*2-t*t=2 := by
  linear_combination -h

structure B (R : Type*) where
  e : R
  c0 : R
  ci : R
  v : R
@[ext] theorem B.ext' (a b : B R) (he:a.e=b.e) (h0:a.c0=b.c0)
    (hi:a.ci=b.ci) (hv:a.v=b.v) : a=b := by cases a;cases b;simp_all
def mul (a b : B R) : B R := ⟨a.e*b.e,a.c0*b.e,a.ci*b.e,a.e*b.v+a.v*b.e⟩
def d (a : B R) : B R := ⟨0,a.e,a.e,0⟩
def parity (a : B R) : B R := ⟨a.e,-a.c0,-a.ci,a.v⟩
def act (a : B R) : B R := ⟨0,0,0,a.c0-a.ci⟩
def hom (a b : B R) : B R := ⟨0,0,0,-a.c0*b.c0+a.ci*b.ci⟩
def add (a b : B R) : B R := ⟨a.e+b.e,a.c0+b.c0,a.ci+b.ci,a.v+b.v⟩
def sub (a b : B R) : B R := ⟨a.e-b.e,a.c0-b.c0,a.ci-b.ci,a.v-b.v⟩

theorem log_action_homotopy (a b : B R) :
    sub (act (mul a b)) (mul a (act b)) =
      add (d (hom a b)) (add (hom (d a) b) (hom (parity a) (d b))) := by
  ext <;> simp [sub,act,mul,add,d,hom,parity] <;> ring

#print axioms scaled_nilpotent_inverse
#print axioms scaled_exponential_factor
#print axioms koszul_deletion_factor
#print axioms theta_flux_11
#print axioms theta_flux_12
#print axioms theta_period_determinant
#print axioms log_action_homotopy
end Theory326
