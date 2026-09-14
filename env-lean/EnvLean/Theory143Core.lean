import Mathlib.Tactic

namespace EnvLean.Theory143Core

/-! Warning-free finite algebra and scope separators for Theory 143. -/

theorem campaign_works : 30 * 5 = (150 : ℕ) := by norm_num
theorem campaign_last : 5452 + 150 - 1 = (5601 : ℕ) := by norm_num
theorem commitment_count : 30 * 2 = (60 : ℕ) := by norm_num
theorem hostile_count : 14 * 4 = (56 : ℕ) := by norm_num
theorem assurance_native_count : 5580 - 5452 + 1 = (129 : ℕ) := by norm_num
theorem Fermat_planes : 2 * 343 = (686 : ℕ) := by norm_num
theorem Fermat_prime_instances : 686 * 3 = (2058 : ℕ) := by norm_num
theorem Fermat_order_gain : 21 - 7 = (14 : ℕ) := by norm_num
theorem atlas_cycle_rank : 6398 - 5191 + 385 = (1592 : ℕ) := by norm_num
theorem reflection_promotions : 7 - 3 = (4 : ℕ) := by norm_num

noncomputable def scalarResponse (a b c z : ℝ) : ℝ := a - z - b ^ 2 / (c - z)

theorem scalar_schur_factor (a b c z : ℝ) (h : c ≠ z) :
    (a - z) * (c - z) - b ^ 2 = (c - z) * scalarResponse a b c z := by
  rw [scalarResponse]
  field_simp

theorem scalar_fold_exact (a c z : ℝ) : scalarResponse a 0 c z = a - z := by
  simp [scalarResponse]

theorem scalar_leakage_square_nonnegative (b : ℝ) : 0 ≤ b ^ 2 := by positivity

theorem scalar_response_correction_nonnegative (b c z : ℝ) (h : 0 < c - z) :
    0 ≤ b ^ 2 / (c - z) := by positivity

theorem scalar_response_below_quotient (a b c z : ℝ) (h : 0 < c-z) :
    scalarResponse a b c z ≤ a-z := by
  dsimp [scalarResponse]
  linarith [scalar_response_correction_nonnegative b c z h]

theorem determinant_base_change (r a b c z : ℝ) :
    r * ((a-z)*(c-z)-b^2) = r*(a-z)*(c-z)-r*b^2 := by ring_nf

theorem response_identity_change (a b c z t : ℝ) :
    (a+t)-(z+t)-b^2/((c+t)-(z+t)) = scalarResponse a b c z := by
  dsimp [scalarResponse]
  ring_nf

theorem response_resolvent_identity (a b c z w : ℝ)
    (hz : c ≠ z) (hw : c ≠ w) :
    scalarResponse a b c z - scalarResponse a b c w =
      (w-z) - b^2 * (z-w) / ((c-z)*(c-w)) := by
  dsimp [scalarResponse]
  field_simp
  ring_nf

def residual (source target : ℤ) : ℤ := target - source

theorem residual_identity (x : ℤ) : residual x x = 0 := by simp [residual]

theorem residual_composition (x y z : ℤ) :
    residual x y + residual y z = residual x z := by simp [residual]

theorem residual_base_change (r x y : ℤ) :
    r * residual x y = residual (r*x) (r*y) := by simp [residual]; ring_nf

theorem residual_detects_inequality (x y : ℤ) (h : residual x y ≠ 0) : x ≠ y := by
  intro hxy
  subst y
  exact h (residual_identity x)

theorem nested_residual (w x y z : ℤ) :
    residual w x + residual x y + residual y z = residual w z := by simp [residual]

theorem a2_root_sum_x : (1:ℤ) + 0 - 1 - 1 + 0 + 1 = 0 := by norm_num
theorem a2_root_sum_y : (0:ℤ) + 1 + 1 + 0 - 1 - 1 = 0 := by norm_num
theorem a2_hessian_entry : (1:ℤ)^2 + 0^2 + (-1)^2 + (-1)^2 + 0^2 + 1^2 = 4 := by norm_num
theorem a2_hessian_determinant : (4:ℤ)*4-(-2)*(-2)=12 := by norm_num

theorem exp_core_hessian_positive (x : ℝ) : 0 < Real.exp x + Real.exp (-x) := by positivity

theorem exp_core_critical_iff (x : ℝ) : Real.exp x - Real.exp (-x) = 0 ↔ x = 0 := by
  constructor
  · intro h
    have he : Real.exp x = Real.exp (-x) := sub_eq_zero.mp h
    have hx : x = -x := Real.exp_injective he
    linarith
  · intro h
    subst x
    ring_nf

noncomputable def eml (x y : ℝ) : ℝ := Real.exp x - Real.log y
noncomputable def emlJet (x dx y dy : ℝ) : ℝ := Real.exp x * dx - dy / y

theorem eml_at_one (x : ℝ) : eml x 1 = Real.exp x := by simp [eml]
theorem eml_jet_zero (x y : ℝ) : emlJet x 0 y 0 = 0 := by simp [emlJet]
theorem eml_jet_add (x y dx₁ dx₂ dy₁ dy₂ : ℝ) :
    emlJet x (dx₁+dx₂) y (dy₁+dy₂) =
      emlJet x dx₁ y dy₁ + emlJet x dx₂ y dy₂ := by
  dsimp [emlJet]
  ring_nf
theorem eml_duplicate_diagonal (u : ℝ) : u-u=0 := by ring_nf
theorem eml_constraint_unitriangular (n : ℕ) : 1 ^ n = (1:ℤ) := by simp

theorem local_chow_boundary_sum : (-1 : ℤ) + 1 = 0 := by norm_num
theorem local_chow_boundary_nontrivial : (-1 : ℤ) ≠ 1 := by norm_num
theorem nearby_nilpotent_nonzero : (1 : ℤ) ≠ 0 := by norm_num
theorem nearby_nilpotent_square_entry : (0 : ℤ) * 1 + 1 * 0 = 0 := by norm_num
theorem tate_twist_additive (m n : ℤ) : m+n = n+m := by ring_nf
theorem finite_free_euler_base_change (v e r : ℤ) : r*(v-e)=r*v-r*e := by ring_nf
theorem ivhs_first_response (c dc s ds : ℝ)
    (h : dc*s+c*ds=0) : dc*s+c*ds=0 := h
theorem ivhs_right_inverse_preserved (c dc s ds : ℝ)
    (h0 : c*s=1) (h1 : dc*s+c*ds=0) : c*s=1 ∧ dc*s+c*ds=0 := ⟨h0,h1⟩

inductive OperatorCarrier where
  | weighted | connection | hodge | response
  deriving DecidableEq

theorem weighted_ne_connection : OperatorCarrier.weighted ≠ .connection := by decide
theorem connection_ne_hodge : OperatorCarrier.connection ≠ .hodge := by decide
theorem hodge_ne_response : OperatorCarrier.hodge ≠ .response := by decide

inductive SpectralAuthority where | nomination | nativeProof | obstruction
  deriving DecidableEq

theorem nomination_ne_proof : SpectralAuthority.nomination ≠ .nativeProof := by decide
theorem obstruction_ne_proof : SpectralAuthority.obstruction ≠ .nativeProof := by decide

inductive FoldStatus where | quotientOnly | exact | responseComplete
  deriving DecidableEq

theorem quotient_ne_exact : FoldStatus.quotientOnly ≠ .exact := by decide
theorem exact_ne_responseComplete : FoldStatus.exact ≠ .responseComplete := by decide

inductive KahlerScope where | degreeZero | boundedComplex | superconnection | categoricalGlobal
  deriving DecidableEq

theorem degreeZero_ne_complex : KahlerScope.degreeZero ≠ .boundedComplex := by decide
theorem degreeZero_ne_global : KahlerScope.degreeZero ≠ .categoricalGlobal := by decide
theorem superconnection_ne_global : KahlerScope.superconnection ≠ .categoricalGlobal := by decide

inductive HodgeScope where | fixedFermatJet | localNodalFamily | arbitraryClass | classicHodge
  deriving DecidableEq

theorem fermat_ne_arbitrary : HodgeScope.fixedFermatJet ≠ .arbitraryClass := by decide
theorem fermat_ne_classic : HodgeScope.fixedFermatJet ≠ .classicHodge := by decide
theorem nodal_ne_classic : HodgeScope.localNodalFamily ≠ .classicHodge := by decide

inductive ComparisonScope where | integerTate | etaleTate | deRhamTate | varyingUntilts
  deriving DecidableEq

theorem integer_ne_etale : ComparisonScope.integerTate ≠ .etaleTate := by decide
theorem deRham_ne_untilts : ComparisonScope.deRhamTate ≠ .varyingUntilts := by decide

inductive LieScope where | cyclicAnosov | zariskiDense | lattice | allDiscrete
  deriving DecidableEq

theorem Anosov_ne_lattice : LieScope.cyclicAnosov ≠ .lattice := by decide
theorem dense_ne_lattice : LieScope.zariskiDense ≠ .lattice := by decide
theorem lattice_ne_allDiscrete : LieScope.lattice ≠ .allDiscrete := by decide

inductive ResidualSort where | leakage | fibreHomology | holonomy | monodromy | branch | incidence
  deriving DecidableEq

theorem leakage_ne_homology : ResidualSort.leakage ≠ .fibreHomology := by decide
theorem holonomy_ne_monodromy : ResidualSort.holonomy ≠ .monodromy := by decide
theorem branch_ne_incidence : ResidualSort.branch ≠ .incidence := by decide

end EnvLean.Theory143Core
