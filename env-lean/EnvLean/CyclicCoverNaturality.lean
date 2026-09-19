import EnvLean.CyclicLaurentRepresentation

set_option linter.style.header false

/-!
# Naturality along finite cyclic covers

If `M ∣ N`, precomposition with the quotient `ZMod N → ZMod M` inflates
functions on the smaller cyclic quotient to functions on the larger one.  The
map below is a genuine intertwiner for the cyclic shifts.
-/

namespace EnvLean.CyclicCoverNaturality

open EnvLean.CyclicLaurentRepresentation
open Polynomial

variable (R : Type*) [CommRing R]

/-- The quotient of cyclic deck groups associated to a divisibility proof. -/
def cyclicQuotient {M N : ℕ} (h : M ∣ N) : ZMod N →+* ZMod M :=
  ZMod.castHom h (ZMod M)

/-- Pullback of functions along a finite cyclic quotient. -/
def cyclicInflate {M N : ℕ} [NeZero M] [NeZero N] (h : M ∣ N) :
    (ZMod M → R) →ₗ[R] (ZMod N → R) where
  toFun v := v ∘ cyclicQuotient h
  map_add' _ _ := rfl
  map_smul' _ _ := rfl

@[simp]
theorem cyclicInflate_apply {M N : ℕ} [NeZero M] [NeZero N]
    (h : M ∣ N) (v : ZMod M → R) (i : ZMod N) :
    cyclicInflate R h v i = v (cyclicQuotient h i) :=
  rfl

/-- Inflation intertwines the two deck transformations. -/
theorem cyclicInflate_shift_intertwines {M N : ℕ} [NeZero M] [NeZero N]
    (h : M ∣ N) (v : ZMod M → R) :
    Matrix.mulVec (cyclicShift R N) (cyclicInflate R h v) =
      cyclicInflate R h (Matrix.mulVec (cyclicShift R M) v) := by
  rw [cyclicShift_mulVec, cyclicShift_mulVec]
  ext i
  simp [cyclicInflate, cyclicQuotient, Function.comp_def, ZMod.cast_sub h,
    ZMod.cast_one h]

/-- Every power of the deck transformation is natural under inflation. -/
theorem cyclicInflate_shift_pow_intertwines {M N : ℕ} [NeZero M] [NeZero N]
    (h : M ∣ N) (k : ℕ) (v : ZMod M → R) :
    Matrix.mulVec (cyclicShift R N ^ k) (cyclicInflate R h v) =
      cyclicInflate R h (Matrix.mulVec (cyclicShift R M ^ k) v) := by
  induction k with
  | zero => simp
  | succ k ih =>
      rw [pow_succ', pow_succ']
      rw [← Matrix.mulVec_mulVec, ← Matrix.mulVec_mulVec]
      rw [ih, cyclicInflate_shift_intertwines]

/-- Scalar matrices are natural under every pullback of functions. -/
theorem cyclicInflate_scalar_intertwines {M N : ℕ} [NeZero M] [NeZero N]
    (h : M ∣ N) (a : R) (v : ZMod M → R) :
    Matrix.mulVec (Matrix.scalar (ZMod N) a) (cyclicInflate R h v) =
      cyclicInflate R h (Matrix.mulVec (Matrix.scalar (ZMod M) a) v) := by
  rw [Matrix.scalar_apply, Matrix.diagonal_const_mulVec,
    Matrix.scalar_apply, Matrix.diagonal_const_mulVec]
  exact ((cyclicInflate R h).map_smul a v).symm

/-- Polynomial functional calculus is natural along every finite cyclic
cover. -/
theorem cyclicInflate_polynomial_intertwines {M N : ℕ} [NeZero M] [NeZero N]
    (h : M ∣ N) (p : R[X]) (v : ZMod M → R) :
    Matrix.mulVec (cyclicPolynomialRep R N p) (cyclicInflate R h v) =
      cyclicInflate R h (Matrix.mulVec (cyclicPolynomialRep R M p) v) := by
  induction p using Polynomial.induction_on' with
  | add p q hp hq =>
      simp only [map_add, Matrix.add_mulVec]
      rw [hp, hq]
  | monomial k a =>
      simp only [cyclicPolynomialRep, Polynomial.eval₂RingHom'_apply,
        Polynomial.eval₂_monomial]
      rw [← Matrix.mulVec_mulVec, ← Matrix.mulVec_mulVec]
      rw [cyclicInflate_shift_pow_intertwines]
      rw [cyclicInflate_scalar_intertwines]

/-- Iterated inflation agrees with inflation along the composite quotient. -/
theorem cyclicInflate_trans {L M N : ℕ} [NeZero L] [NeZero M] [NeZero N]
    (hLM : L ∣ M) (hMN : M ∣ N) :
    cyclicInflate R (dvd_trans hLM hMN) =
      (cyclicInflate R hMN).comp (cyclicInflate R hLM) := by
  apply LinearMap.ext
  intro v
  funext i
  change v ((ZMod.castHom (dvd_trans hLM hMN) (ZMod L)) i) =
    v ((ZMod.castHom hLM (ZMod L)) ((ZMod.castHom hMN (ZMod M)) i))
  have hc := congrArg
    (fun f : ZMod N →+* ZMod L => f i)
    (ZMod.castHom_comp hLM hMN)
  exact congrArg v hc.symm

/-- Concrete nontrivial tower used as a regression control. -/
theorem cyclicInflate_tower_two_six_twelve :
    cyclicInflate R (show 2 ∣ 12 by norm_num) =
      (cyclicInflate R (show 6 ∣ 12 by norm_num)).comp
        (cyclicInflate R (show 2 ∣ 6 by norm_num)) := by
  exact cyclicInflate_trans R (show 2 ∣ 6 by norm_num) (show 6 ∣ 12 by norm_num)

end EnvLean.CyclicCoverNaturality
