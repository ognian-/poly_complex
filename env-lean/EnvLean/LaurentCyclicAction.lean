import EnvLean.CyclicCoverNaturality
import EnvLean.CyclicResultant

set_option linter.style.header false

/-!
# Genuine Laurent functional calculus for cyclic shifts

Matrices are noncommutative, so the commutative-target `LaurentPolynomial.eval₂`
is not applicable.  Instead we use the noncommutative monoid-algebra lift and
prove that scalar matrices commute with every integral power of the shift.
-/

namespace EnvLean.LaurentCyclicAction

open Polynomial LaurentPolynomial
open EnvLean.CyclicLaurentRepresentation
open EnvLean.CyclicCoverNaturality

variable (R : Type*) [CommRing R]
variable (N : ℕ) [NeZero N]

/-- Integral powers of the cyclic shift as a multiplicative monoid map. -/
def cyclicZPowUnit : Multiplicative ℤ →*
    (Matrix (ZMod N) (ZMod N) R)ˣ where
  toFun exponent := cyclicShiftUnit R N ^ exponent.toAdd
  map_one' := by simp
  map_mul' left right := by
    exact zpow_add _ _ _

def cyclicZPow : Multiplicative ℤ →*
    Matrix (ZMod N) (ZMod N) R :=
  (Units.coeHom _).comp (cyclicZPowUnit R N)

/-- Genuine two-sided evaluation at the cyclic shift unit. -/
noncomputable def cyclicLaurentRep : R[T;T⁻¹] →+* Matrix (ZMod N) (ZMod N) R :=
  AddMonoidAlgebra.liftNCRingHom (Matrix.scalar (ZMod N))
    (cyclicZPow R N) fun coefficient exponent =>
      Matrix.scalar_commute coefficient (fun _ => Commute.all _ _)
        (cyclicZPow R N exponent)

@[simp] theorem cyclicLaurentRep_C (a : R) :
    cyclicLaurentRep R N (LaurentPolynomial.C a) =
      Matrix.scalar (ZMod N) a := by
  change cyclicLaurentRep R N (AddMonoidAlgebra.single 0 a) = _
  rw [cyclicLaurentRep, AddMonoidAlgebra.liftNCRingHom_single]
  simp [cyclicZPow, cyclicZPowUnit]

@[simp] theorem cyclicLaurentRep_T (n : ℤ) :
    cyclicLaurentRep R N (LaurentPolynomial.T n) =
      ↑((cyclicShiftUnit R N) ^ n) := by
  change cyclicLaurentRep R N (AddMonoidAlgebra.single n 1) = _
  rw [cyclicLaurentRep, AddMonoidAlgebra.liftNCRingHom_single]
  simp [cyclicZPow, cyclicZPowUnit]

@[simp] theorem cyclicLaurentRep_T_one :
    cyclicLaurentRep R N (LaurentPolynomial.T 1) = cyclicShift R N := by
  simp [cyclicLaurentRep_T]

@[simp] theorem cyclicLaurentRep_T_neg_one :
    cyclicLaurentRep R N (LaurentPolynomial.T (-1)) =
      ↑(cyclicShiftUnit R N)⁻¹ := by
  simp [cyclicLaurentRep_T]

/-- The Laurent action extends, rather than merely resembles, the polynomial
cyclic representation. -/
theorem cyclicLaurentRep_toLaurent (p : R[X]) :
    cyclicLaurentRep R N p.toLaurent = cyclicPolynomialRep R N p := by
  induction p using Polynomial.induction_on' with
  | add p q hp hq => simp [hp, hq]
  | monomial degree coefficient =>
      simp [Polynomial.toLaurent_C_mul_T, cyclicPolynomialRep,
        Polynomial.eval₂_monomial]

/-- Translation by one has order dividing the sheet count. -/
theorem cyclicPerm_pow_card : cyclicPerm N ^ N = 1 := by
  ext i
  have iterate : ∀ k : ℕ, (cyclicPerm N ^ k) i = i + k := by
    intro k
    induction k with
    | zero => simp
    | succ k ih =>
        rw [pow_succ]
        simp [Equiv.Perm.mul_apply, cyclicPerm, add_comm]
        abel
  simpa using iterate N

/-- Unit-valued cyclic shift has order dividing the sheet count. -/
theorem cyclicShiftUnit_pow_card : (cyclicShiftUnit R N) ^ N = 1 := by
  rw [cyclicShiftUnit, ← map_pow, cyclicPerm_pow_card, map_one]

/-- Matrix form of the uniform order theorem. -/
theorem cyclicShift_pow_card : cyclicShift R N ^ N = 1 := by
  simpa only [coe_cyclicShiftUnit, Units.val_pow_eq_pow_val, Units.val_one]
    using congrArg Units.val (cyclicShiftUnit_pow_card R N)

/-- Laurent exponents are periodic modulo the cover order. -/
theorem cyclicLaurentRep_T_add_card (n : ℤ) :
    cyclicLaurentRep R N (LaurentPolynomial.T (n + N)) =
      cyclicLaurentRep R N (LaurentPolynomial.T n) := by
  simp only [cyclicLaurentRep_T]
  congr 1
  rw [zpow_add]
  simp [zpow_natCast, cyclicShiftUnit_pow_card]

/-- Pointwise action of the inverse deck transformation. -/
theorem cyclicShiftUnit_inv_mulVec (v : ZMod N → R) :
    Matrix.mulVec (↑(cyclicShiftUnit R N)⁻¹) v = fun i => v (i + 1) := by
  change Matrix.mulVec ((cyclicPerm N).permMatrix R) v = _
  rw [Matrix.permMatrix_mulVec]
  ext i
  simp [cyclicPerm]

/-- Inflation also intertwines the inverse deck transformation. -/
theorem cyclicInflate_shift_inv_intertwines {M N : ℕ} [NeZero M] [NeZero N]
    (h : M ∣ N) (v : ZMod M → R) :
    Matrix.mulVec (↑(cyclicShiftUnit R N)⁻¹) (cyclicInflate R h v) =
      cyclicInflate R h (Matrix.mulVec (↑(cyclicShiftUnit R M)⁻¹) v) := by
  rw [cyclicShiftUnit_inv_mulVec, cyclicShiftUnit_inv_mulVec]
  ext i
  simp [cyclicInflate, cyclicQuotient, Function.comp_def, ZMod.cast_add h,
    ZMod.cast_one h]

-- Integer induction elaborates the negative-power matrix coercions deeply.
set_option maxHeartbeats 2000000 in
/-- Every integral shift power, hence every Laurent monomial, is natural
along a finite cyclic quotient. -/
theorem cyclicInflate_shift_zpow_intertwines {M N : ℕ} [NeZero M] [NeZero N]
    (h : M ∣ N) (exponent : ℤ) (v : ZMod M → R) :
    Matrix.mulVec (↑((cyclicShiftUnit R N) ^ exponent)) (cyclicInflate R h v) =
      cyclicInflate R h
        (Matrix.mulVec (↑((cyclicShiftUnit R M) ^ exponent)) v) := by
  induction exponent using Int.induction_on generalizing v with
  | zero => simp
  | succ exponent ih =>
      rw [zpow_add_one, zpow_add_one, Units.val_mul, Units.val_mul,
        ← Matrix.mulVec_mulVec, ← Matrix.mulVec_mulVec]
      have shiftStep := cyclicInflate_shift_intertwines R h v
      change Matrix.mulVec (↑(cyclicShiftUnit R N)) (cyclicInflate R h v) =
        cyclicInflate R h (Matrix.mulVec (↑(cyclicShiftUnit R M)) v) at shiftStep
      rw [shiftStep]
      exact ih (Matrix.mulVec (↑(cyclicShiftUnit R M)) v)
  | pred exponent ih =>
      rw [zpow_sub_one, zpow_sub_one, Units.val_mul, Units.val_mul,
        ← Matrix.mulVec_mulVec, ← Matrix.mulVec_mulVec]
      rw [cyclicInflate_shift_inv_intertwines]
      exact ih (Matrix.mulVec (↑(cyclicShiftUnit R M)⁻¹) v)

/-- Full Laurent functional calculus is natural under cyclic cover
inflation. -/
theorem cyclicInflate_laurent_intertwines {M N : ℕ} [NeZero M] [NeZero N]
    (h : M ∣ N) (p : R[T;T⁻¹]) (v : ZMod M → R) :
    Matrix.mulVec (cyclicLaurentRep R N p) (cyclicInflate R h v) =
      cyclicInflate R h (Matrix.mulVec (cyclicLaurentRep R M p) v) := by
  induction p using LaurentPolynomial.induction_on' with
  | add p q hp hq =>
      simp only [map_add, Matrix.add_mulVec]
      rw [hp, hq]
  | C_mul_T exponent coefficient =>
      simp only [map_mul, cyclicLaurentRep_C, cyclicLaurentRep_T]
      rw [← Matrix.mulVec_mulVec, ← Matrix.mulVec_mulVec]
      rw [cyclicInflate_shift_zpow_intertwines]
      rw [cyclicInflate_scalar_intertwines]

/-! Exact characteristic-polynomial regression clients.  Together with the
uniform order theorem, these support guarded resultant consumers without
pretending that finitely many computations prove the uniform pattern. -/

theorem cyclicShift_charpoly_one :
    (cyclicShift ℤ 1).charpoly = X - 1 := by
  let e : ZMod 1 ≃ Fin 1 := Equiv.refl (Fin 1)
  let P : Matrix (Fin 1) (Fin 1) ℤ := !![1]
  have hmatrix : Matrix.reindex e e (cyclicShift ℤ 1) = P := by decide
  rw [← Matrix.charpoly_reindex e, hmatrix, Matrix.charpoly, Matrix.det_fin_one]
  simp [Matrix.charmatrix, P]

theorem cyclicShift_charpoly_two :
    (cyclicShift ℤ 2).charpoly = X ^ 2 - 1 := by
  let e : ZMod 2 ≃ Fin 2 := Equiv.refl (Fin 2)
  let P : Matrix (Fin 2) (Fin 2) ℤ := !![0, 1; 1, 0]
  have hmatrix : Matrix.reindex e e (cyclicShift ℤ 2) = P := by decide
  rw [← Matrix.charpoly_reindex e, hmatrix, Matrix.charpoly, Matrix.det_fin_two]
  simp [Matrix.charmatrix, P]
  ring

theorem cyclic_two_X_sub_three_det :
    Matrix.det (cyclicPolynomialRep ℤ 2 (X - Polynomial.C 3)) = 8 := by
  rw [EnvLean.CyclicResultant.cyclic_linear_det_eq_resultant ℤ 2
    cyclicShift_charpoly_two]
  rw [Polynomial.resultant_X_sub_C_right (X ^ 2 - 1 : ℤ[X]) 2 3
    (by compute_degree)]
  norm_num

end EnvLean.LaurentCyclicAction
