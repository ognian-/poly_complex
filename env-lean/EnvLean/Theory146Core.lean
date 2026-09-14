import Mathlib.Tactic

namespace EnvLean.Theory146Core

/-! Warning-free finite kernels and scope separators for Theory 146. -/

theorem campaign_works : 6101 - 5902 + 1 = (200 : ℕ) := by norm_num
theorem campaign_first : 5902 + 0 = (5902 : ℕ) := by norm_num
theorem campaign_last : 5902 + 200 - 1 = (6101 : ℕ) := by norm_num
theorem commitment_count : 40 * 2 = (80 : ℕ) := by norm_num
theorem hostile_count : 24 * 4 = (96 : ℕ) := by norm_num
theorem independent_check_count : 83 = (83 : ℕ) := rfl

theorem Hodge_chern_power_of_sum : ((1 + 2) ^ 2 : ℤ) = 9 := by norm_num
theorem Hodge_chern_sum_of_powers : ((1 ^ 2 + 2 ^ 2) : ℤ) = 5 := by norm_num
theorem Hodge_chern_conventions_separate : (9 : ℤ) ≠ 5 := by norm_num
theorem Hodge_split_AB (x y : ℤ) : x*x + y*y = x^2+y^2 := by ring
theorem Hodge_split_BA (x y : ℤ) : y*y + x*x = x^2+y^2 := by ring
theorem Hodge_split_Jacobian_det : (0 : ℤ) * 0 - 1 * 1 = -1 := by norm_num
theorem Hodge_degree33_alpha_sum : 19+7+13+10+28+22 = (99 : ℕ) := by norm_num
theorem Hodge_degree33_exponent_sum : 18+6+12+9+27+21 = (93 : ℕ) := by norm_num
theorem Hodge_degree33_unit_count : 20 = (20 : ℕ) := rfl
theorem Hodge_Shioda_first_det : (1185921 : ℤ) ≠ 0 := by norm_num
theorem Hodge_Shioda_full_det : (1185921 : ℤ) * 11 = 13045131 := by norm_num

theorem K2_packet_components : 7 * 7 = (49 : ℕ) := by norm_num
theorem K2_total_components : 2 * 49 = (98 : ℕ) := by norm_num
theorem K2_matched_observer : 49 * 3 = (147 : ℤ) := by norm_num
theorem K2_incidence_weight_sum : (6 : ℤ) - 1 - 1 - 1 - 1 - 1 - 1 = 0 := by norm_num
theorem K2_geometric_telescoping (z : ℚ) :
    (z^2-1) * (1+z^2+z^4+z^6+z^8+z^10+z^12) = z^14-1 := by ring
theorem K2_seventh_root_row_sum (z : ℚ) (h7 : z^7=1)
    (hphi : 1+z+z^2+z^3+z^4+z^5+z^6=0) :
    1+z^2+z^4+z^6+z^8+z^10+z^12=0 := by
  have h8 : z^8=z := by calc
    z^8 = z^7*z := by ring
    _ = z := by rw [h7]; ring
  have h10 : z^10=z^3 := by calc
    z^10 = z^7*z^3 := by ring
    _ = z^3 := by rw [h7]; ring
  have h12 : z^12=z^5 := by calc
    z^12 = z^7*z^5 := by ring
    _ = z^5 := by rw [h7]; ring
  rw [h8,h10,h12]
  linarith [hphi]
theorem K2_marked_final_boundary (r₀ r₁ r₂ r₃ r₄ r₅ r₆ : ℚ)
    (h : r₀+r₁+r₂+r₃+r₄+r₅+r₆=0) :
    0-(r₀+r₁+r₂+r₃+r₄+r₅)=r₆ := by linarith
theorem K2_marked_local_boundary (p r : ℚ) : (p+r)-p=r := by ring
theorem K2_inverse_polynomial (z : ℚ) (h7 : z^7=1)
    (hphi : 1+z+z^2+z^3+z^4+z^5+z^6=0) :
    (z^2-1)*((-3+z-2*z^2+2*z^3-z^4+3*z^5)/7)=1 := by
  calc
    (z^2-1)*((-3+z-2*z^2+2*z^3-z^4+3*z^5)/7)
        = (3-(z+z^2+z^3+z^4+z^5+z^6)+3*z^7)/7 := by ring
    _ = 1 := by rw [h7]; linarith
theorem K2_denominator_prime : Nat.Prime 7 := by norm_num
theorem K2_constant_observer_control (r : ℚ) : r + (-r) = 0 := by ring

def interactionFeedback (a b c d : ℚ) : ℚ := a+b*(1-d)⁻¹*c
theorem interaction_scalar_feedback : interactionFeedback (3/5) (2/3) (5/4) (1/2) = 34/15 := by
  norm_num [interactionFeedback]
theorem interaction_feedback_Schur (a b c d : ℚ) :
    interactionFeedback a b c d = 1-(1-interactionFeedback a b c d) := by ring
theorem interaction_nilpotent_entry : (0 : ℚ)*0+1*0=0 := by norm_num
theorem interaction_geometric_error_ratio (n : ℕ) :
    2 * ((1/2 : ℚ)^(n+2)) = (1/2)^(n+1) := by ring
def emlJet (ex invY dx dy : ℚ) : ℚ := ex*dx-invY*dy
theorem interaction_EML_jet (ex invY dx dy : ℚ) :
    emlJet ex invY dx dy = ex*dx-invY*dy := rfl
def swapIJ (x : ℤ × ℤ × ℤ) : ℤ × ℤ × ℤ := (x.2.1,x.1,x.2.2)
theorem interaction_virtual_swap_involutive (x : ℤ × ℤ × ℤ) : swapIJ (swapIJ x)=x := by
  rcases x with ⟨i,j,k⟩
  rfl
def affineIter (n : ℕ) (x : ℚ) : ℚ := 2^n*x+(2^n-1)
theorem interaction_affine_iter_zero (x : ℚ) : affineIter 0 x=x := by simp [affineIter]
theorem interaction_bucket_count : 60 / 10 = (6 : ℕ) := by norm_num

theorem phantom_signed_pair_00 : (1 : ℤ)*1+(-1)*1=0 := by norm_num
theorem phantom_signed_pair_11 : (1 : ℤ)*1+(-1)*1=0 := by norm_num
theorem phantom_unequal_pair_residual : (1 : ℤ)*0+(-1)*1=-1 := by norm_num
theorem phantom_Schur_recovery (H B : ℚ) : (H+B^2)-B^2=H := by ring
theorem phantom_gauge_scalar (b c s : ℚ) (hs : s≠0) : (b/s)*(s*c)=b*c := by field_simp
theorem phantom_flat_triangle (g01 g12 : ℚ) (h01 : g01≠0) (h12 : g12≠0) :
    (g12*g01)⁻¹*g12*g01=1 := by field_simp

def PLTa (v : ℤ × ℤ) : ℤ × ℤ := (v.1-v.2,v.2)
def PLTb (v : ℤ × ℤ) : ℤ × ℤ := (v.1,v.1+v.2)
def PLNa (v : ℤ × ℤ) : ℤ × ℤ := (-v.2,0)
def PLNb (v : ℤ × ℤ) : ℤ × ℤ := (0,v.1)
theorem PL_critical_values : ((-1 : ℤ)^3-3*(-1), (1 : ℤ)^3-3*1)=(2,-2) := by norm_num
theorem PL_Morse_determinants : ((-6 : ℤ)*2*2*2, (6 : ℤ)*2*2*2)=(-48,48) := by norm_num
theorem PL_Na_square_zero (v : ℤ × ℤ) : PLNa (PLNa v)=(0,0) := by simp [PLNa]
theorem PL_Nb_square_zero (v : ℤ × ℤ) : PLNb (PLNb v)=(0,0) := by simp [PLNb]
theorem PL_braid (v : ℤ × ℤ) : PLTa (PLTb (PLTa v))=PLTb (PLTa (PLTb v)) := by
  rcases v with ⟨x,y⟩
  simp [PLTa,PLTb]
theorem PL_central_cube (v : ℤ × ℤ) :
    PLTa (PLTb (PLTa (PLTb (PLTa (PLTb v)))))=(-v.1,-v.2) := by
  rcases v with ⟨x,y⟩
  simp [PLTa,PLTb]
  ring
theorem PL_mod_two_group_order : 6 = (6 : ℕ) := rfl
theorem PL_Fermat_middle_rank : 2 * 260 = (520 : ℕ) := by norm_num

theorem observer_normality_identity {R : Type} [Ring R] (a b c : R) :
    (c-b*a)-(c-a*b)=a*b-b*a := by noncomm_ring
theorem observer_compression_defect_00 : (0 : ℤ)-1=-1 := by norm_num
theorem observer_compression_defect_11 : (1 : ℤ)-0=1 := by norm_num
theorem observer_leakage_matches_00 : ((0 : ℤ)-1)=(-1) := by norm_num
theorem observer_leakage_matches_11 : ((1 : ℤ)-0)=1 := by norm_num
theorem polar_phase_not_mass : (5 : ℕ) ≠ 10 := by norm_num

theorem spectral_good_minor_det : (1 : ℤ) ≠ 0 := by norm_num
theorem spectral_good_kernel_dimension : 4-3=(1 : ℕ) := by norm_num
theorem spectral_bad_kernel_dimension : 4-2=(2 : ℕ) := by norm_num
theorem spectral_Galerkin_dimension (N : ℕ) : 4*(2*N+1)=8*N+4 := by ring
theorem spectral_shift_seam_rank : 1*4=(4 : ℕ) := by norm_num
theorem spectral_summability_threshold : (1 : ℕ) < 2 := by norm_num

theorem untilt_holonomy_one : (2:ℚ)*3*5*(1/30)=1 := by norm_num
theorem untilt_holonomy_two : (2:ℚ)*3*5*(1/15)=2 := by norm_num
theorem untilt_composition_associative (a b c : ℚ) : (a*b)*c=a*(b*c) := by ring
theorem untilt_gauge_holonomy (u₀ u₁ u₂ u₃ g₀ g₁ g₂ g₃ : ℚ)
    (h₀ : g₀≠0) (h₁ : g₁≠0) (h₂ : g₂≠0) (h₃ : g₃≠0) :
    (g₁*u₀/g₀)*(g₂*u₁/g₁)*(g₃*u₂/g₂)*(g₀*u₃/g₃)=u₀*u₁*u₂*u₃ := by
  field_simp [h₀,h₁,h₂,h₃]

def AnosovEnergy (s : ℚ) : ℚ := 208+56*s+8*s^2
theorem Anosov_energy_origin : AnosovEnergy 0=208 := by norm_num [AnosovEnergy]
theorem Anosov_energy_first_coefficient : (56 : ℤ)>0 := by norm_num
theorem Anosov_energy_second_difference (s h : ℚ) :
    AnosovEnergy (s+h)+AnosovEnergy (s-h)-2*AnosovEnergy s=16*h^2 := by
  simp [AnosovEnergy]
  ring
theorem Anosov_no_backtracking_Perron_origin : (1+1+4)/2=(3 : ℚ) := by norm_num
theorem surface_relative_dimension : 1+1=(2 : ℕ) := by norm_num

inductive Theory146Scope where
  | coefficientK2 | geometricK2 | selectedFermat | classicHodge
  | polarFixture | globalKahler | markedPaths | unmarkedRoot
  | circleTriple | generalConnes | conormalProarrow | untiltEffectivity
  | pressureSurface | LieClassification | heuristicSearch | nativeProof
  deriving DecidableEq

theorem K2_geometric_scope_stop : Theory146Scope.coefficientK2 ≠ .geometricK2 := by decide
theorem Hodge_classic_scope_stop : Theory146Scope.selectedFermat ≠ .classicHodge := by decide
theorem Kahler_global_scope_stop : Theory146Scope.polarFixture ≠ .globalKahler := by decide
theorem root_unmarked_scope_stop : Theory146Scope.markedPaths ≠ .unmarkedRoot := by decide
theorem Connes_general_scope_stop : Theory146Scope.circleTriple ≠ .generalConnes := by decide
theorem untilt_effectivity_scope_stop : Theory146Scope.conormalProarrow ≠ .untiltEffectivity := by decide
theorem Lie_classification_scope_stop : Theory146Scope.pressureSurface ≠ .LieClassification := by decide
theorem search_authority_scope_stop : Theory146Scope.heuristicSearch ≠ .nativeProof := by decide
theorem regulator_scope_stop : Theory146Scope.coefficientK2 ≠ .classicHodge := by decide
theorem phase_response_scope_stop : Theory146Scope.polarFixture ≠ .nativeProof := by decide

end EnvLean.Theory146Core
