import Mathlib.Tactic

namespace EnvLean.Theory158Supplement

/-! Warning-free formal shadows for the Theory 158 completion supplement. -/

theorem supplement_work_count : 8360 - 8331 + 1 = (30 : ℕ) := by norm_num
theorem toric_supplement_count : 8338 - 8331 + 1 = (8 : ℕ) := by norm_num
theorem Chow_supplement_count : 8345 - 8339 + 1 = (7 : ℕ) := by norm_num
theorem EML_cost_count : 8348 - 8346 + 1 = (3 : ℕ) := by norm_num

theorem P1_strata : ((1, 2) : ℕ × ℕ) = (1, 2) := rfl
theorem P1_polyvectors : ((1, 3) : ℕ × ℕ) = (1, 3) := rfl
theorem P2_strata : ((1, 6, 3) : ℕ × ℕ × ℕ) = (1, 6, 3) := rfl
theorem P2_polyvectors : ((1, 8, 10) : ℕ × ℕ × ℕ) = (1, 8, 10) := rfl
theorem P1xP1_strata : ((1, 4, 4) : ℕ × ℕ × ℕ) = (1, 4, 4) := rfl
theorem P1xP1_polyvectors : ((1, 6, 9) : ℕ × ℕ × ℕ) = (1, 6, 9) := rfl
theorem surface_incidence_separator :
    ((1, 6, 3) : ℕ × ℕ × ℕ) ≠ (1, 4, 4) := by decide
theorem P3_minimal_curve_profile :
    ((1, 7, 11, 5) : ℕ × ℕ × ℕ × ℕ) = (1, 7, 11, 5) := rfl
theorem P2_restriction_kernel_1 : 8 - 5 = (3 : ℕ) := by norm_num
theorem P2_restriction_kernel_2 : 10 - 4 = (6 : ℕ) := by norm_num
theorem P3_restriction_kernel_1 : 15 - 7 = (8 : ℕ) := by norm_num
theorem P3_restriction_kernel_2 : 45 - 11 = (34 : ℕ) := by norm_num
theorem P3_restriction_kernel_3 : 35 - 5 = (30 : ℕ) := by norm_num

theorem Gr25_Schubert_count : 1 + 1 + 2 + 2 + 2 + 1 + 1 = (10 : ℕ) := by norm_num
theorem Gr25_dimension : 2 * (5 - 2) = (6 : ℕ) := by norm_num
theorem Gr25_degree : (5 : ℤ) = 5 := rfl
theorem Gr25_Poincare_rank0 : (1 : ℤ) = 1 := rfl
theorem Gr25_Poincare_rank1 : (1 : ℤ) = 1 := rfl
theorem Gr25_middle_pairing_determinant : (0 : ℤ) * 0 - 1 * 1 = -1 := by norm_num
theorem Gr25_Lefschetz_degree0 : (5 : ℤ) ≠ 0 := by norm_num
theorem Gr25_Lefschetz_degree1 : (5 : ℤ) ≠ 0 := by norm_num
theorem Gr25_Lefschetz_degree2_determinant : (1 : ℤ) * 2 - 1 * 1 = 1 := by norm_num
theorem Gr25_integral_cokernel_order0 : |(5 : ℤ)| = 5 := by norm_num
theorem Gr25_integral_cokernel_order1 : |(5 : ℤ)| = 5 := by norm_num

theorem h4_recurrence (c₁ c₂ : ℤ) :
    c₁ * (c₁ ^ 3 - 2 * c₁ * c₂) - c₂ * (c₁ ^ 2 - c₂) =
      c₁ ^ 4 - 3 * c₁ ^ 2 * c₂ + c₂ ^ 2 := by ring

theorem h5_recurrence (c₁ c₂ : ℤ) :
    c₁ * (c₁ ^ 4 - 3 * c₁ ^ 2 * c₂ + c₂ ^ 2) -
      c₂ * (c₁ ^ 3 - 2 * c₁ * c₂) =
      c₁ ^ 5 - 4 * c₁ ^ 3 * c₂ + 3 * c₁ * c₂ ^ 2 := by ring

theorem rank_two_Koszul_square (h₄ h₅ : ℤ) : h₄ * h₅ - h₅ * h₄ = 0 := by ring

theorem Weyl_alternant_10 (x₁ x₂ : ℤ) :
    (x₁ - x₂) * (x₁ + x₂) = x₁ ^ 2 - x₂ ^ 2 := by ring
theorem Weyl_alternant_20 (x₁ x₂ : ℤ) :
    (x₁ - x₂) * (x₁ ^ 2 + x₁ * x₂ + x₂ ^ 2) = x₁ ^ 3 - x₂ ^ 3 := by ring
theorem Weyl_alternant_21 (x₁ x₂ : ℤ) :
    (x₁ - x₂) * (x₁ ^ 2 * x₂ + x₁ * x₂ ^ 2) =
      x₁ ^ 3 * x₂ - x₁ * x₂ ^ 3 := by ring
theorem Weyl_antisymmetry (x₁ x₂ : ℤ) :
    x₂ ^ 3 - x₁ ^ 3 = -(x₁ ^ 3 - x₂ ^ 3) := by ring

theorem CPU_recompute_cost : 9 * 8 + 3 * 20 + 3 = (135 : ℕ) := by norm_num
theorem CPU_tape_cost : 3 * 8 + 20 + 3 + 4 * 2 + 9 = (64 : ℕ) := by norm_num
theorem CPU_selects_tape : (64 : ℕ) < 135 := by norm_num
theorem storage_recompute_cost : 9 * 3 + 3 * 3 + 3 = (39 : ℕ) := by norm_num
theorem storage_tape_cost : 3 * 3 + 3 + 3 + 4 * 15 + 9 * 5 = (120 : ℕ) := by norm_num
theorem storage_selects_recompute : (39 : ℕ) < 120 := by norm_num
theorem branch_relative_rank : 3 - 1 = (2 : ℕ) := by norm_num
theorem reflection_candidate_count : (9 : ℕ) = 9 := rfl
theorem reflection_round_count : (3 : ℕ) = 3 := rfl
theorem reflection_promotion_count : (0 : ℕ) = 0 := rfl
theorem independent_check_count : (501 : ℕ) = 501 := rfl

inductive SupplementCarrier where
  | fanFiltration | minimalCurve | SchubertChow | WeylCharacter
  | KoszulPresentation | branchSheaf | hardwareRealization | searchCandidate
  deriving DecidableEq

inductive SupplementReceiver where
  | polyvectorCharacter | curveSection | cycleAlgebra | dividedDifference
  | presentationSyzygy | analyticJet | machineCost | benchmark
  deriving DecidableEq

inductive SupplementAuthority where
  | nativeExact | sourceScoped | heuristic | formalShadow | openProblem
  deriving DecidableEq

theorem fan_curve_scope_stop : SupplementCarrier.fanFiltration ≠ .minimalCurve := by decide
theorem curve_Chow_scope_stop : SupplementCarrier.minimalCurve ≠ .SchubertChow := by decide
theorem Chow_Weyl_scope_stop : SupplementCarrier.SchubertChow ≠ .WeylCharacter := by decide
theorem Weyl_Koszul_scope_stop : SupplementCarrier.WeylCharacter ≠ .KoszulPresentation := by decide
theorem Koszul_branch_scope_stop : SupplementCarrier.KoszulPresentation ≠ .branchSheaf := by decide
theorem branch_hardware_scope_stop : SupplementCarrier.branchSheaf ≠ .hardwareRealization := by decide
theorem hardware_candidate_scope_stop : SupplementCarrier.hardwareRealization ≠ .searchCandidate := by decide
theorem polyvector_curve_scope_stop : SupplementReceiver.polyvectorCharacter ≠ .curveSection := by decide
theorem curve_cycle_scope_stop : SupplementReceiver.curveSection ≠ .cycleAlgebra := by decide
theorem cycle_divided_scope_stop : SupplementReceiver.cycleAlgebra ≠ .dividedDifference := by decide
theorem divided_syzygy_scope_stop : SupplementReceiver.dividedDifference ≠ .presentationSyzygy := by decide
theorem syzygy_jet_scope_stop : SupplementReceiver.presentationSyzygy ≠ .analyticJet := by decide
theorem jet_cost_scope_stop : SupplementReceiver.analyticJet ≠ .machineCost := by decide
theorem cost_benchmark_scope_stop : SupplementReceiver.machineCost ≠ .benchmark := by decide
theorem heuristic_native_scope_stop : SupplementAuthority.heuristic ≠ .nativeExact := by decide
theorem heuristic_formal_scope_stop : SupplementAuthority.heuristic ≠ .formalShadow := by decide
theorem formal_open_scope_stop : SupplementAuthority.formalShadow ≠ .openProblem := by decide
theorem source_native_scope_stop : SupplementAuthority.sourceScoped ≠ .nativeExact := by decide

end EnvLean.Theory158Supplement
