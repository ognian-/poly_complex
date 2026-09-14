import Mathlib.Tactic

namespace EnvLean.Theory147Core

/-! Warning-free finite and algebraic shadows for Theory 147. -/

theorem campaign_works : 6301 - 6102 + 1 = (200 : ℕ) := by norm_num
theorem campaign_first : 6102 + 0 = (6102 : ℕ) := by norm_num
theorem campaign_last : 6102 + 200 - 1 = (6301 : ℕ) := by norm_num
theorem commitment_count : 50 * 2 = (100 : ℕ) := by norm_num
theorem hostile_count : 28 * 4 = (112 : ℕ) := by norm_num
theorem independent_check_count : 62 = (62 : ℕ) := rfl

theorem Hodge_packet_size : 7 * 7 = (49 : ℕ) := by norm_num
theorem Hodge_two_packet_size : 2 * 49 = (98 : ℕ) := by norm_num
theorem Hodge_matched_observer : 49 * 3 = (147 : ℤ) := by norm_num
theorem Hodge_cycle_rank : 7 - 1 = (6 : ℕ) := by norm_num
theorem Hodge_cyclotomic_minimum_rank : Nat.totient 7 = 6 := by native_decide
theorem Hodge_three_symplectic_planes : 3 * 2 = (6 : ℕ) := by norm_num
theorem Hodge_Deligne_degree : 2 * 2 - 1 = (3 : ℕ) := by norm_num
theorem Hodge_cycle_degree : 2 * 2 = (4 : ℕ) := by norm_num
theorem Hodge_degrees_separate : (3 : ℕ) ≠ 4 := by norm_num
theorem Hodge_prefix_local (p r : ℚ) : (p+r)-p=r := by ring
theorem Hodge_prefix_terminal (r₀ r₁ r₂ r₃ r₄ r₅ r₆ : ℚ)
    (h : r₀+r₁+r₂+r₃+r₄+r₅+r₆=0) :
    0-(r₀+r₁+r₂+r₃+r₄+r₅)=r₆ := by linarith
theorem Hodge_reciprocity_corner (r : ℚ) : r + (-r) = 0 := by ring

theorem observer_curvature_decomposition {R : Type} [Ring R]
    (source right left : R) : source + right - left = source + (right-left) := by
  noncomm_ring
theorem observer_composition_cocycle {R : Type} [Ring R]
    (total intermediate observed : R) :
    total-observed = (total-intermediate)+(intermediate-observed) := by
  noncomm_ring
theorem observer_nested_coherence {R : Type} [AddSemigroup R]
    (a b c : R) : (a+b)+c=a+(b+c) := by simp [add_assoc]
theorem observer_cyclic_right : (1 : ℤ)^2 + 0^2 = 1 := by norm_num
theorem observer_cyclic_left : (0 : ℤ)^2 + 1^2 = 1 := by norm_num
theorem observer_trace_balance : (1 : ℤ) = 1 := rfl
theorem observer_signed_curvature : (1 : ℤ) - 0 = 1 ∧ 0 - 1 = -1 := by norm_num
theorem observer_balanced_nonzero : ((1 : ℤ),0) = (1,0) ∧ (1 : ℤ) ≠ 0 := by norm_num
theorem observer_nested_right : (1 : ℤ)+4+1=6 := by norm_num
theorem observer_nested_left : (4 : ℤ)+1+9=14 := by norm_num
theorem observer_Schur_effective : (2 : ℚ)-(1/3)=5/3 := by norm_num
theorem observer_inverse_compression_gap : (3/5 : ℚ)-(1/2)=1/10 := by norm_num

theorem polar_Sylvester_half : (1/2 : ℚ)+(1/2)=1 := by norm_num
theorem polar_phase_jet_upper : (1 : ℚ)-(1/2)=1/2 := by norm_num
theorem polar_phase_jet_lower : (0 : ℚ)-(1/2)=-1/2 := by norm_num
theorem polar_phase_Hessian : (1/4 : ℚ)>0 := by norm_num
theorem polar_coercive_constant : (1/20 : ℚ)/2=1/40 := by norm_num
theorem polar_mass_phase_product (x : ℚ) (hx : x ≠ 0) : x * (2/x)=2 := by field_simp

theorem spectral_joint_kernel_dimension : 4 - 3 = (1 : ℕ) := by norm_num
theorem spectral_frame_eigenvalues : (0+4+4+8 : ℕ)=16 := by norm_num
theorem spectral_orientation_x_cancel : ((-1 : ℤ)+1)=0 := by norm_num
theorem spectral_orientation_z_cancel : ((-1 : ℤ)+1)=0 := by norm_num
theorem spectral_index_multiplicity : 2*2=(4 : ℕ) := by norm_num
theorem spectral_index_not_primitive : (4 : ℤ) ≠ 1 := by norm_num
theorem spectral_dimension_endpoint : ¬ ((1 : ℕ) > 1) := by norm_num

theorem equipment_transverse_Tor : (0 : ℕ)=0 := rfl
theorem equipment_excess_Tor : (1 : ℕ)=1 := rfl
theorem equipment_Tor_separator : (0 : ℕ) ≠ 1 := by norm_num
theorem equipment_family_jump : (0 : ℕ) < 1 := by norm_num
theorem equipment_tensor_assoc {R : Type} [Semigroup R] (a b c : R) :
    (a*b)*c=a*(b*c) := by simp [mul_assoc]

theorem interaction_cube_terms : 2^8=(256 : ℕ) := by norm_num
theorem interaction_cube_paths : Nat.factorial 8=(40320 : ℕ) := by norm_num
theorem interaction_cube_squares : Nat.choose 8 2 * 2^6=(1792 : ℕ) := by native_decide
theorem interaction_matched_outcomes : 6+2=(8 : ℕ) := by norm_num

def S1 (a d e h : ℚ) : ℚ := (a+d)*(e+h)
def S2 (c d e : ℚ) : ℚ := (c+d)*e
def S3 (a f h : ℚ) : ℚ := a*(f-h)
def S4 (d g e : ℚ) : ℚ := d*(g-e)
def S5 (a b h : ℚ) : ℚ := (a+b)*h
def S6 (c a e f : ℚ) : ℚ := (c-a)*(e+f)
def S7 (b d g h : ℚ) : ℚ := (b-d)*(g+h)

theorem Strassen_c11 (a b _c d e _f g h : ℚ) :
    S1 a d e h + S4 d g e - S5 a b h + S7 b d g h = a*e+b*g := by
  simp [S1,S4,S5,S7]
  ring
theorem Strassen_c12 (a b _c _d _e f _g h : ℚ) :
    S3 a f h + S5 a b h = a*f+b*h := by
  simp [S3,S5]
  ring
theorem Strassen_c21 (_a _b c d e _f g _h : ℚ) :
    S2 c d e + S4 d g e = c*e+d*g := by
  simp [S2,S4]
  ring
theorem Strassen_c22 (a _b c d e f _g h : ℚ) :
    S1 a d e h - S2 c d e + S3 a f h + S6 c a e f = c*f+d*h := by
  simp [S1,S2,S3,S6]
  ring
theorem Strassen_rank_separator : (7 : ℕ) ≠ 8 := by norm_num
theorem Strassen_add_recurrence : 7*18+18*4=(198 : ℕ) := by norm_num
theorem Strassen_cost_difference (M A : ℤ) :
    (8*M+4*A)-(7*M+18*A)=M-14*A := by ring

theorem pressure_centered_eigen_plus :
    (1/3 : ℚ)*(1/2)+(2/3)*(-1/2)=-1/6 := by norm_num
theorem pressure_centered_eigen_minus :
    (2/3 : ℚ)*(1/2)+(1/3)*(-1/2)=1/6 := by norm_num
theorem pressure_variance : (1/4 : ℚ)>0 := by norm_num
theorem pressure_covariance_sum : (1/4 : ℚ)*(1+2*(-1/4))=1/8 := by norm_num
theorem pressure_Poisson_factor : (1-( -1/3 : ℚ))⁻¹=3/4 := by norm_num
theorem surface_complex_dimensions : 8-32+8=(-16 : ℤ) := by norm_num
theorem surface_H1_dimension : 32-8-8=(16 : ℕ) := by norm_num
theorem surface_tangent_energy : (1 : ℚ)+1=2 := by norm_num
theorem surface_rose_energy_loss : (2 : ℚ)-1=1 := by norm_num

inductive Theory147Scope where
  | relativeK2 | absoluteChow | selectedFermat | classicHodge
  | polarRepair | sourceKahler | numericHessian | certifiedHessian
  | rationalOrientation | integralPD | finiteTriple | generalConnes
  | conormalProarrow | untiltEffectivity | matchedBenchmark | interactionUniversal
  | exactTensor | IEEEAlgorithm | discreteFox | continuousCorlette
  | pressureArc | LieClassification | heuristicSearch | nativeProof
  deriving DecidableEq

theorem K2_absolute_scope_stop : Theory147Scope.relativeK2 ≠ .absoluteChow := by decide
theorem Hodge_classic_scope_stop : Theory147Scope.selectedFermat ≠ .classicHodge := by decide
theorem Kahler_source_scope_stop : Theory147Scope.polarRepair ≠ .sourceKahler := by decide
theorem Hessian_certificate_scope_stop : Theory147Scope.numericHessian ≠ .certifiedHessian := by decide
theorem spectral_integral_scope_stop : Theory147Scope.rationalOrientation ≠ .integralPD := by decide
theorem Connes_general_scope_stop : Theory147Scope.finiteTriple ≠ .generalConnes := by decide
theorem untilt_effectivity_scope_stop : Theory147Scope.conormalProarrow ≠ .untiltEffectivity := by decide
theorem interaction_universality_scope_stop : Theory147Scope.matchedBenchmark ≠ .interactionUniversal := by decide
theorem Strassen_IEEE_scope_stop : Theory147Scope.exactTensor ≠ .IEEEAlgorithm := by decide
theorem Corlette_continuous_scope_stop : Theory147Scope.discreteFox ≠ .continuousCorlette := by decide
theorem Lie_classification_scope_stop : Theory147Scope.pressureArc ≠ .LieClassification := by decide
theorem search_authority_scope_stop : Theory147Scope.heuristicSearch ≠ .nativeProof := by decide

end EnvLean.Theory147Core
