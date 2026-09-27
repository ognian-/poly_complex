import Mathlib

/-!
Stable algebraic kernels only.  The native fields, I-adic receiver,
admissible cubical cycles and geometric product maps are NOT constructed here.
The differential product hypotheses below explicitly retain the even/odd
Leibniz signs needed by the receiver-local written proof.
-/
namespace Theory294

theorem commutator_factorization {R : Type*} [Ring R]
    (X a b theta s : R) (hs : s = a + b * theta)
    (hXa : X * a = a * X) (hXb : X * b = b * X) :
    X * s - s * X = b * (X * theta - theta * X) := by
  rw [hs]
  calc
    X * (a + b * theta) - (a + b * theta) * X =
        (X * a - a * X) + ((X * b) * theta - b * (theta * X)) := by
      noncomm_ring
    _ = b * (X * theta - theta * X) := by
      rw [hXa, hXb]
      noncomm_ring

theorem commutator_compatibility {R : Type*} [Ring R]
    (X s theta : R) (hst : s * theta = theta * s) :
    (X * s - s * X) * theta - theta * (X * s - s * X) =
      (X * theta - theta * X) * s - s * (X * theta - theta * X) := by
  have hj :
      ((X * s - s * X) * theta - theta * (X * s - s * X)) -
        ((X * theta - theta * X) * s - s * (X * theta - theta * X)) =
      X * (s * theta - theta * s) - (s * theta - theta * s) * X := by
    noncomm_ring
  have hz : s * theta - theta * s = 0 := sub_eq_zero.mpr hst
  rw [hz, mul_zero, zero_mul, sub_self] at hj
  exact sub_eq_zero.mp hj

theorem extension_coefficient_separation {K : Type*} [Field K]
    (L : Subfield K) (b ell m : K) (hb : b ∉ L)
    (hell : ell ∈ L) (hm : m ∈ L) (h : ell * b + m = 0) :
    ell = 0 ∧ m = 0 := by
  have he : ell = 0 := by
    by_contra hne
    have hratio : b = -m / ell := by
      apply (eq_div_iff hne).2
      linear_combination h
    apply hb
    rw [hratio]
    exact L.div_mem (L.neg_mem hm) hell
  exact ⟨he, by simpa [he] using h⟩

theorem product_secondary_filler {R : Type*} [Ring R]
    (d : R →+ R) (F Z eta C : R)
    (hF : d F = Z + Z) (hZ : d Z = 0)
    (heta : d eta = 0) (hC : d C = -(eta + eta))
    (hFe : d (F * eta) = d F * eta + F * d eta)
    (hZC : d (Z * C) = d Z * C - Z * d C)
    (hFC : d (F * C) = d F * C + F * d C) :
    d (F * eta - Z * C) = 0 ∧
      d (-(F * C)) = (F * eta - Z * C) + (F * eta - Z * C) := by
  constructor
  · simp only [map_sub, hFe, hZC, hF, hZ, heta, hC]
    noncomm_ring
  · simp only [map_neg, hFC, hF, hC]
    noncomm_ring

#print axioms commutator_factorization
#print axioms commutator_compatibility
#print axioms extension_coefficient_separation
#print axioms product_secondary_filler

end Theory294
