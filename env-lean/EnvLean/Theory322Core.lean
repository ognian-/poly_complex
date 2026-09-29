import Mathlib

/-! Reusable algebraic kernels only. No analytic spectral theorem, geometric
cycle theorem or filtered comparison is claimed kernel-verified here. -/
namespace Theory322

def companion {R : Type*} [CommRing R] (t : R) (v : R × R) : R × R :=
  (t * v.2, v.1)

theorem companion_square {R : Type*} [CommRing R] (t : R) (v : R × R) :
    companion t (companion t v) = (t*v.1, t*v.2) := by rfl

theorem companion_specializes {R S : Type*} [CommRing R] [CommRing S]
    (f : R →+* S) (t : R) (v : R × R) :
    (f (companion t v).1, f (companion t v).2) =
      companion (f t) (f v.1, f v.2) := by simp [companion]

def primitive (v : ℚ × ℚ) : ℚ × ℚ := ((v.1-v.2)/2, (v.2-v.1)/2)

theorem primitive_idempotent (v : ℚ × ℚ) :
    primitive (primitive v) = primitive v := by
  ext <;> simp only [primitive] <;> ring

theorem primitive_kernel (v : ℚ × ℚ) : primitive v = (0,0) ↔ v.1=v.2 := by
  constructor
  · intro h
    have h1 := congrArg Prod.fst h
    simp only [primitive] at h1
    linarith
  · intro h
    ext <;> simp [primitive, h]

theorem primitive_norm (a b : ℚ) :
    ((a-b)/2)^2 + ((b-a)/2)^2 = (a-b)^2/2 := by ring

theorem cone_square_second {A B : Type*} [AddCommGroup A] [AddCommGroup B]
    (da : A →+ A) (db : B →+ B) (r : A →+ B)
    (commute : ∀ x, r (da x)=db (r x)) (square : ∀ x, db (db x)=0)
    (a : A) (b : B) : r (da a)-db (r a-db b)=0 := by
  rw [map_sub, commute, square]
  simp

theorem cone_gauge_boundary {A B : Type*} [AddCommGroup A] [AddCommGroup B]
    (da : A →+ A) (db : B →+ B) (r : A →+ B)
    (commute : ∀ x, r (da x)=db (r x)) (eta phi : A) :
    r (eta-da phi)-db (-r phi)=r eta := by
  rw [map_sub, map_neg, commute]
  abel

theorem spectral_mass (alpha : ℚ) (r k : ℕ) (hk : k ≤ r) :
    alpha*(k:ℚ)+alpha*((r-k:ℕ):ℚ)=alpha*(r:ℚ) := by
  rw [Nat.cast_sub hk]; ring

#print axioms companion_square
#print axioms companion_specializes
#print axioms primitive_idempotent
#print axioms primitive_kernel
#print axioms primitive_norm
#print axioms cone_square_second
#print axioms cone_gauge_boundary
#print axioms spectral_mass
end Theory322
