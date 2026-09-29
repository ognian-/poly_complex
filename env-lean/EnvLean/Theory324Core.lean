import Mathlib

/-! All-rank finite-flat star multiplication kernels. No analytic claims. -/
namespace Theory324
variable {R S : Type*} [CommRing R] [CommRing S] {n : Nat}
abbrev Star (R : Type*) (n : Nat) := R × (Fin n → R)
def mul (t : R) (c : Fin n → R) (u v : Star R n) : Star R n :=
  (u.1*v.1, fun i => u.1*v.2 i + v.1*u.2 i + t*c i*u.2 i*v.2 i)
def one : Star R n := (1,fun _ => 0)
def ev (t : R) (c : Fin n → R) (i : Fin n) (u : Star R n) : R :=
  u.1+t*c i*u.2 i
theorem star_assoc (t : R) (c : Fin n → R) (u v w : Star R n) :
    mul t c (mul t c u v) w = mul t c u (mul t c v w) := by
  apply Prod.ext
  · simp only [mul]; ring
  · funext i; simp only [mul]; ring
theorem star_comm (t : R) (c : Fin n → R) (u v : Star R n) :
    mul t c u v = mul t c v u := by
  apply Prod.ext
  · simp only [mul]; ring
  · funext i; simp only [mul]; ring
theorem star_unit (t : R) (c : Fin n → R) (u : Star R n) :
    mul t c one u = u := by
  apply Prod.ext
  · simp [mul,one]
  · funext i; simp [mul,one]
theorem evaluation_mul (t : R) (c : Fin n → R) (i : Fin n) (u v : Star R n) :
    ev t c i (mul t c u v) = ev t c i u * ev t c i v := by
  simp only [ev,mul]; ring
theorem central_square_zero (c : Fin n → R) (u v : Fin n → R) :
    mul 0 c (0,u) (0,v) = (0,fun _ => 0) := by
  apply Prod.ext
  · simp [mul]
  · funext i; simp [mul]
def change (f : R →+* S) (u : Star R n) : Star S n :=
  (f u.1,fun i => f (u.2 i))
theorem base_change_mul (f : R →+* S) (t : R) (c : Fin n → R) (u v : Star R n) :
    change f (mul t c u v) = mul (f t) (fun i => f (c i)) (change f u) (change f v) := by
  apply Prod.ext
  · simp [change,mul]
  · funext i; simp [change,mul]
theorem rank_one_correction (t c x : R) : (t*c)^2*x^2+x^2=(1+(t*c)^2)*x^2 := by ring
theorem kernel_mass (a : R) (d : Nat) : a*(d+1)-a=a*d := by ring
#print axioms star_assoc
#print axioms star_comm
#print axioms star_unit
#print axioms evaluation_mul
#print axioms central_square_zero
#print axioms base_change_mul
#print axioms rank_one_correction
#print axioms kernel_mass
end Theory324
