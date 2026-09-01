import Mathlib.Tactic

set_option linter.style.header false

/-!
# Work 720: formal wall-circuit and metric spine

This file formalizes the algebraic identities promoted by the independent
Work 719 checker.  Positivity chambers, canonical-form residue normalization,
and amplituhedron interpretation remain in the exact executable certificate.
-/

namespace EnvLean.AmplituhedronWallCircuit

variable {R : Type*} [CommRing R]

/-! ## Generic positively oriented quadrilateral normal form -/

/-- The four cofactor-weighted wall functions form a syzygy. -/
theorem quadrilateralWallSyzygy (u v x y : R) :
    u * (u + v - 1) * y
      + (-u) * (-v * x + u * y + v - y)
      + v * (v * x - u * y + u - x)
      + (-v * (u + v - 1)) * x = 0 := by
  ring

/-- The positive circuit half is the quadrilateral adjoint polynomial. -/
theorem quadrilateralPositiveAdjoint (u v x y : R) :
    u * (u + v - 1) * y
      + v * (v * x - u * y + u - x) =
    v ^ 2 * x + u ^ 2 * y + u * v - v * x - u * y := by
  ring

/-- The negative circuit half is the same adjoint polynomial. -/
theorem quadrilateralNegativeAdjoint (u v x y : R) :
    u * (-v * x + u * y + v - y)
      + v * (u + v - 1) * x =
    v ^ 2 * x + u ^ 2 * y + u * v - v * x - u * y := by
  ring

/-- Hence the two signed circuit decompositions balance. -/
theorem quadrilateralCircuitBalance (u v x y : R) :
    u * (u + v - 1) * y
      + v * (v * x - u * y + u - x) =
    u * (-v * x + u * y + v - y)
      + v * (u + v - 1) * x := by
  ring

/-! ## The exact A(5,2,2) specialization -/

theorem a522PositiveAdjoint (a b : R) :
    300 * (1 + a - 5 * b) + 150 * (1 - 14 * a + 10 * b) =
      450 * (1 - 4 * a) := by
  ring

theorem a522NegativeAdjoint (a b : R) :
    150 * (1 + 26 * a - 10 * b) + 300 * (1 - 19 * a + 5 * b) =
      450 * (1 - 4 * a) := by
  ring

/-- The primitive circuit retains the relation but not canonical scale. -/
theorem a522PrimitiveAdjoint (a b : R) :
    2 * (1 + a - 5 * b) + (1 - 14 * a + 10 * b) =
      3 * (1 - 4 * a) := by
  ring

/-- The raw cofactor magnitude is exactly the missing normalization. -/
theorem a522RawFromPrimitive (a b : R) :
    150 * (2 * (1 + a - 5 * b) + (1 - 14 * a + 10 * b)) =
      450 * (1 - 4 * a) := by
  ring

/-- Moving coefficient proofs along the circuit does not change their image.
This pointwise statement applies independently to every affine coefficient. -/
theorem coefficientFiberTransport
    (w0 w1 w2 w3 target l0 l1 l2 l3 t : R)
    (hCircuit : 2 * w0 + w1 - w2 - 2 * w3 = 0)
    (hTarget : l0 * w0 + l1 * w1 + l2 * w2 + l3 * w3 = target) :
    (l0 + 2 * t) * w0 + (l1 + t) * w1
      + (l2 - t) * w2 + (l3 - 2 * t) * w3 = target := by
  calc
    (l0 + 2 * t) * w0 + (l1 + t) * w1
        + (l2 - t) * w2 + (l3 - 2 * t) * w3 =
      (l0 * w0 + l1 * w1 + l2 * w2 + l3 * w3)
        + t * (2 * w0 + w1 - w2 - 2 * w3) := by ring
    _ = target := by rw [hCircuit, hTarget]; ring

/-! ## Canonical/metric determinant adapter in two dimensions -/

/-- Euclidean pullback metric volume is the square of the Jacobian. -/
theorem metricGramSquare2 (p q r s : R) :
    (p ^ 2 + r ^ 2) * (q ^ 2 + s ^ 2)
      - (p * q + r * s) ^ 2 = (p * s - q * r) ^ 2 := by
  ring

/-- The same identity with a generic symmetric coefficient metric. -/
theorem generalMetricGram2 (g00 g01 g11 p q r s : R) :
    (g00 * p ^ 2 + 2 * g01 * p * r + g11 * r ^ 2)
        * (g00 * q ^ 2 + 2 * g01 * q * s + g11 * s ^ 2)
      - (g00 * p * q + g01 * (p * s + q * r) + g11 * r * s) ^ 2 =
    (g00 * g11 - g01 ^ 2) * (p * s - q * r) ^ 2 := by
  ring

/-- Squared metric volume alone cannot recover orientation. -/
theorem orientationLossWitness :
    ((-1 : ℤ) ^ 2 = (1 : ℤ) ^ 2) ∧ (-1 : ℤ) ≠ 1 := by
  norm_num

end EnvLean.AmplituhedronWallCircuit
