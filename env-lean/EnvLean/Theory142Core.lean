import Mathlib.Tactic

namespace EnvLean.Theory142Core

/-! Warning-free arithmetic, residual, and type-separation kernel for Theory 142. -/

theorem campaign_works : 30 * 5 = (150 : ℕ) := by norm_num
theorem campaign_last : 5302 + 150 - 1 = (5451 : ℕ) := by norm_num
theorem commitment_count : 30 * 2 = (60 : ℕ) := by norm_num
theorem hostile_count : 12 * 4 = (48 : ℕ) := by norm_num

theorem phase_pair_count : 5 * 5 * 5 = (125 : ℕ) := by norm_num
theorem chart_nodes : 33 + 9 = (42 : ℕ) := by norm_num
theorem chart_edges : 48 + 24 = (72 : ℕ) := by norm_num
theorem chart_cycle_rank : 72 - 42 + 1 = (31 : ℕ) := by norm_num
theorem chart_cell_rank : (26 : ℕ) ≤ 31 := by norm_num
theorem chart_unfilled : 31 - 26 = (5 : ℕ) := by norm_num
theorem old_chart_unfilled : 16 - 6 = (10 : ℕ) := by norm_num
theorem cycle_gap_decreased : (5 : ℕ) < 10 := by norm_num

theorem Fermat_planes : 2 * 343 = (686 : ℕ) := by norm_num
theorem Fermat_prime_instances : 686 * 3 = (2058 : ℕ) := by norm_num
theorem Fermat_presentation_split : 1860 + 1380 = (3240 : ℕ) := by norm_num
theorem Fermat_Galois_lines : 310 * 6 = (1860 : ℕ) := by norm_num
theorem packet_order : 7 ^ 3 = (343 : ℕ) := by norm_num
theorem Fourier_off_diagonal : 343 - 1 = (342 : ℕ) := by norm_num

theorem grammar_target : 4309 + 193 = (4502 : ℕ) := by norm_num
theorem atlas_nodes : 5013 + 178 = (5191 : ℕ) := by norm_num
theorem atlas_edges : 6190 + 208 = (6398 : ℕ) := by norm_num
theorem atlas_cells : 4210 + 58 = (4268 : ℕ) := by norm_num
theorem atlas_routes : 137425 + 297 = (137722 : ℕ) := by norm_num
theorem atlas_residuals : 1990 + 15 = (2005 : ℕ) := by norm_num

theorem cone_Euler_add (c d e : ℤ) : (d - c) + (e - d) = e - c := by ring

theorem contraction_Euler_split (m n a k : ℤ) :
    m - n + 1 = (a - k + 1) + ((m - a) - (n - k + 1) + 1) := by ring

theorem unfolding_rank {G O : ℕ} (h : G ≤ O) : G + (O - G) = O := by
  omega

theorem two_square_kernel {a b : ℝ} (h : a ^ 2 + b ^ 2 = 0) : a = 0 ∧ b = 0 := by
  constructor <;> nlinarith [sq_nonneg a, sq_nonneg b]

theorem dividedDifference_positive {u v : ℝ} (huv : u < v)
    (hcos : Real.cos v < Real.cos u) :
    0 < (Real.cos u - Real.cos v) / (v - u) := by
  exact div_pos (sub_pos.mpr hcos) (sub_pos.mpr huv)

inductive ResidualSort where
  | response | completion | holonomy | monodromy | branch | incidence
  deriving DecidableEq

theorem response_ne_completion : ResidualSort.response ≠ .completion := by decide
theorem holonomy_ne_monodromy : ResidualSort.holonomy ≠ .monodromy := by decide
theorem branch_ne_incidence : ResidualSort.branch ≠ .incidence := by decide
theorem response_ne_branch : ResidualSort.response ≠ .branch := by decide

inductive RelationAuthority where
  | native | guarded | open | separator | heuristic
  deriving DecidableEq

theorem heuristic_ne_native : RelationAuthority.heuristic ≠ .native := by decide
theorem open_ne_native : RelationAuthority.open ≠ .native := by decide
theorem separator_ne_native : RelationAuthority.separator ≠ .native := by decide
theorem guarded_ne_native : RelationAuthority.guarded ≠ .native := by decide

inductive FoldCarrier where
  | plainNorm | associatedBundle | branchCohomology | cyclicResidual
  deriving DecidableEq

theorem plain_ne_bundle : FoldCarrier.plainNorm ≠ .associatedBundle := by decide
theorem branch_ne_cycle : FoldCarrier.branchCohomology ≠ .cyclicResidual := by decide
theorem bundle_ne_branch : FoldCarrier.associatedBundle ≠ .branchCohomology := by decide

inductive HodgeScope where
  | fixedFermat | FermatFamily | arbitraryVariety | universal
  deriving DecidableEq

theorem fixed_ne_family : HodgeScope.fixedFermat ≠ .FermatFamily := by decide
theorem fixed_ne_arbitrary : HodgeScope.fixedFermat ≠ .arbitraryVariety := by decide
theorem fixed_ne_universal : HodgeScope.fixedFermat ≠ .universal := by decide

inductive MassScope where
  | degreeZeroQuiver | boundedComplex | superconnection | categoricalGlobal
  deriving DecidableEq

theorem quiver_ne_complex : MassScope.degreeZeroQuiver ≠ .boundedComplex := by decide
theorem quiver_ne_superconnection : MassScope.degreeZeroQuiver ≠ .superconnection := by decide
theorem quiver_ne_global : MassScope.degreeZeroQuiver ≠ .categoricalGlobal := by decide

inductive BranchCoefficient where
  | integerDeck | profiniteDeck | pAdicTate | complexPeriod
  deriving DecidableEq

theorem integer_ne_profinite : BranchCoefficient.integerDeck ≠ .profiniteDeck := by decide
theorem pAdic_ne_period : BranchCoefficient.pAdicTate ≠ .complexPeriod := by decide
theorem profinite_ne_period : BranchCoefficient.profiniteDeck ≠ .complexPeriod := by decide

inductive CoreStatus where | completedMinimum | diagonalAttainment | sourceCore
  deriving DecidableEq

theorem minimum_ne_attainment : CoreStatus.completedMinimum ≠ .diagonalAttainment := by decide
theorem minimum_ne_Core : CoreStatus.completedMinimum ≠ .sourceCore := by decide

end EnvLean.Theory142Core
