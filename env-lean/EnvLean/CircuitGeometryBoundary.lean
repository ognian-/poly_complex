import Mathlib
import EnvLean.CarrierSignature

set_option linter.style.header false

/-!
# Work 91: the flat circuit-to-geometry boundary

This file keeps three types apart: the displayed positive cube circuit, a
literal signed-monomial macroface signature, and a hypothetical encoder
between them.  The target size is the number of active semantic macrofaces;
the source size is the number of reachable node records.  The evaluator
square for the cube family forces every target to have at least `2^n` active
faces.  Since the supplied circuit has `3*n` reachable records (and `2*n-1`
operation nodes), no bound `C * inputSize^d` can hold for all `n`.

No move completeness, succinct geometric move, `UAPoly`, extension-complexity
lower bound, or PIT hardness theorem is asserted here.
-/

namespace EnvLean.CircuitGeometryBoundary

open Filter
open scoped Topology

abbrev FlatSignature := EnvLean.CarrierSignature.FlatLiteralSignature

/-- Reachable node records in the concrete Work-66 factored circuit.  The
zero-dimensional circuit is its single constant leaf. -/
def cubeCircuitNodes (n : ℕ) : ℕ := if n = 0 then 1 else 3 * n

/-- Operation nodes in the same supplied circuit; leaves are not operations. -/
def cubeCircuitOperations (n : ℕ) : ℕ :=
  EnvLean.CarrierSignature.sharedDAGSize n

theorem cubeCircuitNodes_eq {n : ℕ} (hn : 0 < n) :
    cubeCircuitNodes n = 3 * n := by
  simp [cubeCircuitNodes, Nat.ne_of_gt hn]

theorem cubeCircuitOperations_eq {n : ℕ} (hn : 0 < n) :
    cubeCircuitOperations n = 2 * n - 1 := by
  exact EnvLean.CarrierSignature.sharedDAGSize_exact hn

/-- A typed family-level encoder into the unchanged flat semantic-face
syntax.  `evaluator_commutes` is exactly the coefficient statement needed by
the Work-66 active-face theorem.  Construction time and move compatibility
are recorded as separate fields; neither is used to manufacture the size
contradiction. -/
structure FlatCubeEncoder where
  output : (n : ℕ) → FlatSignature n
  evaluator_commutes : ∀ n monomial, (output n).coeff monomial = 1
  polynomialConstructionTime : Prop
  moveCompatible : Prop

/-- The literal polynomial-output contract used in Work 91.  `C` and `d` are
fixed independently of the family parameter. -/
structure PolynomialOutputBound (encoder : FlatCubeEncoder) where
  C : ℕ
  d : ℕ
  output_le : ∀ n,
    (encoder.output n).activeFaces ≤ C * (cubeCircuitNodes n) ^ d

/-- Mathlib's exponential-dominates-polynomial theorem, specialized to the
exact `3*n` source-node map used above. -/
theorem exists_two_pow_gt_cubeNodePolynomial (C d : ℕ) :
    ∃ n, 0 < n ∧ C * (3 * n) ^ d < 2 ^ n := by
  have hsmall :
      (fun n : ℕ ↦ ((C * 3 ^ d : ℕ) : ℝ) * (n : ℝ) ^ d)
          =o[atTop] (fun n : ℕ ↦ (2 : ℝ) ^ n) := by
    simpa only [Nat.cast_mul, Nat.cast_pow] using
      (isLittleO_pow_const_const_pow_of_one_lt (R := ℝ) d
        (show (1 : ℝ) < 2 by norm_num)).const_mul_left
          (((C * 3 ^ d : ℕ) : ℝ))
  have hpositive : ∀ᶠ n : ℕ in atTop, 0 < ‖(2 : ℝ) ^ n‖ := by
    exact Filter.Eventually.of_forall fun n ↦ by
      simpa only [norm_pos_iff] using
        (pow_ne_zero n (by norm_num : (2 : ℝ) ≠ 0))
  have hlt := hsmall.eventuallyLT_norm_of_eventually_pos hpositive
  have hall : ∀ᶠ n : ℕ in atTop,
      1 ≤ n ∧
        ‖((C * 3 ^ d : ℕ) : ℝ) * (n : ℝ) ^ d‖ < ‖(2 : ℝ) ^ n‖ :=
    (eventually_ge_atTop 1).and hlt
  rw [eventually_atTop] at hall
  obtain ⟨N, hN⟩ := hall
  have hn := hN N le_rfl
  refine ⟨N, Nat.zero_lt_of_lt hn.1, ?_⟩
  have hreal :
      (((C * (3 * N) ^ d : ℕ) : ℝ)) < (((2 ^ N : ℕ) : ℝ)) := by
    simpa [Nat.cast_mul, Nat.cast_pow, mul_pow, mul_assoc,
      abs_of_nonneg] using hn.2
  exact_mod_cast hreal

/-- The unchanged literal semantic-face codomain admits no polynomial-output
encoder satisfying the evaluator square, even before construction-time and
move-compatibility obligations are considered. -/
theorem no_polynomial_output_encoder (encoder : FlatCubeEncoder) :
    ¬ Nonempty (PolynomialOutputBound encoder) := by
  rintro ⟨bound⟩
  obtain ⟨n, hnpos, hn⟩ :=
    exists_two_pow_gt_cubeNodePolynomial bound.C bound.d
  have hlower : 2 ^ n ≤ (encoder.output n).activeFaces :=
    EnvLean.CarrierSignature.cube_activeFaces_lower_bound
      (encoder.output n) (encoder.evaluator_commutes n)
  have hupper := bound.output_le n
  rw [cubeCircuitNodes_eq hnpos] at hupper
  omega

/-- Exact forgetful expansion contract for a separately typed shared semantic
DAG.  It does not postulate any moves on that DAG. -/
structure CircuitMacroballBoundary where
  circuitOperations : ℕ
  expandedActiveFaces : ℕ
  evaluatorCommutes : Prop
  expansionCharged : Prop

/-- A conditional PIT-to-connectivity implication may be used only when all
six premises are supplied. -/
structure PITConnectivityPremises where
  typedPolynomialEncoder : Prop
  evaluatorCommutation : Prop
  moveSoundness : Prop
  kernelCompleteness : Prop
  polynomialObjectBound : Prop
  polynomialCertificateBound : Prop

theorem pit_connectivity_only_under_all_premises
    (h : PITConnectivityPremises)
    (hencoder : h.typedPolynomialEncoder)
    (heval : h.evaluatorCommutation)
    (hsound : h.moveSoundness)
    (hcomplete : h.kernelCompleteness)
    (hobject : h.polynomialObjectBound)
    (hcertificate : h.polynomialCertificateBound) :
    h.typedPolynomialEncoder ∧ h.evaluatorCommutation ∧ h.moveSoundness ∧
      h.kernelCompleteness ∧ h.polynomialObjectBound ∧
      h.polynomialCertificateBound :=
  ⟨hencoder, heval, hsound, hcomplete, hobject, hcertificate⟩

end EnvLean.CircuitGeometryBoundary
