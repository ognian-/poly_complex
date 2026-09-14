import Mathlib.Tactic

namespace EnvLean.Theory145Core

/-! Warning-free finite kernels and scope separators for Theory 145. -/

theorem campaign_works : 5901 - 5752 + 1 = (150 : ℕ) := by norm_num
theorem campaign_first : 5752 + 0 = (5752 : ℕ) := by norm_num
theorem campaign_last : 5752 + 150 - 1 = (5901 : ℕ) := by norm_num
theorem commitment_count : 30 * 2 = (60 : ℕ) := by norm_num
theorem hostile_count : 20 * 4 = (80 : ℕ) := by norm_num
theorem native_assurance_prefix : 5896 - 5752 + 1 = (145 : ℕ) := by norm_num

theorem Gersten_DH2 : (-1 : ℤ) + 1 = 0 := by norm_num
theorem Gersten_DH3 : (1 : ℤ) - 1 = 0 := by norm_num
theorem Gersten_H1H2 : (7 : ℤ) - 7 = 0 := by norm_num
theorem Gersten_H1H3 : (-7 : ℤ) + 7 = 0 := by norm_num
theorem relation_term_count : 1 + 1 + 1 + 1 = (4 : ℕ) := by norm_num
theorem coordinate_K5_edges : Nat.choose 5 2 = 10 := by norm_num [Nat.choose]
theorem coordinate_K5_cycle_rank : 10 - 5 + 1 = (6 : ℕ) := by norm_num
theorem Fourier_tensor_size : 7 ^ 3 = (343 : ℕ) := by norm_num
theorem Fourier_sign_count : 49 + 294 = (343 : ℕ) := by norm_num
theorem Fourier_norm : 49 * 6^2 + 294 = (2058 : ℕ) := by norm_num
theorem packet_component_count : 2 * 49 = (98 : ℕ) := by norm_num
theorem quadratic_support_count : 2 * 2 * 294 = (1176 : ℕ) := by norm_num

def flipCoupling (e : ℚ) : ℚ := -e
theorem coupling_parity_involution (e : ℚ) : flipCoupling (flipCoupling e) = e := by simp [flipCoupling]
theorem coupled_commutator_upper : (1 : ℚ) * (1/10) + (1/10)*3 - (1*(1/10) + (1/10)*1) = 1/5 := by norm_num
theorem coupled_commutator_lower : (1/10 : ℚ)*1 + 2*0 - (3*(1/10)+0*2) = -1/5 := by norm_num
theorem coupled_Gram_positive : (0 : ℚ) < 1*2-(1/10)^2 := by norm_num
theorem even_quadratic_first_zero (a b : ℚ) : a+b*0^2 = a := by ring
theorem even_quadratic_second_difference (a b e : ℚ) :
    (a+b*e^2) + (a+b*(-e)^2) - 2*a = 2*b*e^2 := by ring

def Ta (v : ℤ × ℤ) : ℤ × ℤ := (v.1-v.2,v.2)
def Tb (v : ℤ × ℤ) : ℤ × ℤ := (v.1,v.1+v.2)
def Na (v : ℤ × ℤ) : ℤ × ℤ := (-v.2,0)
def Nb (v : ℤ × ℤ) : ℤ × ℤ := (0,v.1)
def omega (u v : ℤ × ℤ) : ℤ := u.1*v.2-u.2*v.1

theorem Na_square_zero (v : ℤ × ℤ) : Na (Na v) = (0,0) := by simp [Na]
theorem Nb_square_zero (v : ℤ × ℤ) : Nb (Nb v) = (0,0) := by simp [Nb]
theorem PL_braid (v : ℤ × ℤ) : Ta (Tb (Ta v)) = Tb (Ta (Tb v)) := by
  rcases v with ⟨x,y⟩
  simp [Ta,Tb]
theorem PL_C3_minus (v : ℤ × ℤ) :
    Ta (Tb (Ta (Tb (Ta (Tb v))))) = (-v.1,-v.2) := by
  rcases v with ⟨x,y⟩
  simp [Ta,Tb]
  ring
theorem PL_C6_identity (v : ℤ × ℤ) :
    Ta (Tb (Ta (Tb (Ta (Tb (Ta (Tb (Ta (Tb (Ta (Tb v))))))))))) = v := by
  rcases v with ⟨x,y⟩
  simp [Ta,Tb]
  ring
theorem Ta_symplectic (u v : ℤ × ℤ) : omega (Ta u) (Ta v) = omega u v := by
  rcases u with ⟨x,y⟩
  rcases v with ⟨z,w⟩
  simp [omega,Ta]
  ring
theorem Tb_symplectic (u v : ℤ × ℤ) : omega (Tb u) (Tb v) = omega u v := by
  rcases u with ⟨x,y⟩
  rcases v with ⟨z,w⟩
  simp [omega,Tb]
  ring
theorem root_hyperbolic_count : 260 * 2 = (520 : ℕ) := by norm_num
theorem root_affine_cell_count : 2 * 260 = (520 : ℕ) := by norm_num

def newtonTwo (p₁ p₂ : ℚ) : ℚ := (p₁^2-p₂)/2
def newtonThree (p₁ p₂ p₃ : ℚ) : ℚ := (p₁^3-3*p₁*p₂+2*p₃)/6
theorem newtonTwo_identity (p₁ p₂ : ℚ) : 2*newtonTwo p₁ p₂=p₁^2-p₂ := by simp [newtonTwo]; ring
theorem newtonThree_identity (p₁ p₂ p₃ : ℚ) : 6*newtonThree p₁ p₂ p₃=p₁^3-3*p₁*p₂+2*p₃ := by simp [newtonThree]; ring
theorem Galerkin_dimension (N : ℕ) : 2*N+1=2*N+1 := rfl
theorem circle_level_one_trace : 2+1+2 = (5 : ℕ) := by norm_num
theorem circle_level_two_trace : 5+2+1+2+5 = (15 : ℕ) := by norm_num
theorem hard_seam_rank : (2:ℕ)-1+1=2 := by norm_num
theorem cyclic_seam_growth (N : ℕ) : 2*N=2*N := rfl

theorem untilt_holonomy_one : (2:ℚ)*3*5*(1/30)=1 := by norm_num
theorem untilt_holonomy_two : (2:ℚ)*3*5*(1/15)=2 := by norm_num
theorem gauge_holonomy (u₀ u₁ u₂ u₃ g₀ g₁ g₂ g₃ : ℚ)
    (h₀ : g₀≠0) (h₁ : g₁≠0) (h₂ : g₂≠0) (h₃ : g₃≠0) :
    (g₀*u₀/g₁)*(g₁*u₁/g₂)*(g₂*u₂/g₃)*(g₃*u₃/g₀)=u₀*u₁*u₂*u₃ := by
  field_simp [h₀,h₁,h₂,h₃]
theorem holonomy_two_fixed_vector (x : ℚ) (h : 2*x=x) : x=0 := by linarith
theorem Cech_cycle_rank : 4-4+1=(1:ℕ) := by norm_num
theorem condensed_multiplicity : 520*1=(520:ℕ) := by norm_num
theorem Tate_coordinate_covariance (h n : ℚ) (hh : h≠0) : h*(n/h)=n := by field_simp

def harmonicEnergy (s : ℚ) : ℚ := 208+56*s+8*s^2
theorem harmonic_energy_origin : harmonicEnergy 0=208 := by norm_num [harmonicEnergy]
theorem harmonic_energy_second_difference (s h : ℚ) :
    harmonicEnergy (s+h)+harmonicEnergy (s-h)-2*harmonicEnergy s=16*h^2 := by
  simp [harmonicEnergy]
  ring
theorem harmonic_energy_derivative_floor (s : ℚ) (hs : (-1/3:ℚ)≤s) :
    152/3 ≤ 56+16*s := by linarith
theorem harmonic_energy_Hessian : 2*8=(16:ℕ) := by norm_num
theorem density_polynomial_p0 : (8157124362240000:ℤ)≠0 := by norm_num
theorem density_polynomial_pprime0 : (39572573257728000:ℤ)≠0 := by norm_num
theorem Anosov_contraction : (33:ℚ)/35<1 := by norm_num

inductive ChowScope where | relationChain | globalClass | nonzeroRegulator | classicHodge
  deriving DecidableEq
theorem relation_ne_global : ChowScope.relationChain ≠ .globalClass := by decide
theorem relation_ne_classic : ChowScope.relationChain ≠ .classicHodge := by decide

inductive KahlerScope where | separated | coupledTube | noncompact | categoricalGlobal
  deriving DecidableEq
theorem tube_ne_global : KahlerScope.coupledTube ≠ .categoricalGlobal := by decide

inductive RootScope where | markedIntegral | markedModTwo | unmarkedIntegral | geometric
  deriving DecidableEq
theorem marked_ne_unmarked : RootScope.markedIntegral ≠ .unmarkedIntegral := by decide

inductive SpectralScope where | finiteMoment | circleTriple | generalConnes
  deriving DecidableEq
theorem circle_ne_general : SpectralScope.circleTriple ≠ .generalConnes := by decide

inductive UntiltScope where | fixedLine | finiteFlatTorsor | analyticComparison | globalTrivialization
  deriving DecidableEq
theorem finite_ne_analytic : UntiltScope.finiteFlatTorsor ≠ .analyticComparison := by decide

inductive LieScope where | AnosovArc | denseHarmonicArc | lattice | classification
  deriving DecidableEq
theorem denseArc_ne_lattice : LieScope.denseHarmonicArc ≠ .lattice := by decide
theorem denseArc_ne_classification : LieScope.denseHarmonicArc ≠ .classification := by decide

inductive SearchAuthority where | heuristic | native | formalShadow
  deriving DecidableEq
theorem search_ne_native : SearchAuthority.heuristic ≠ .native := by decide
theorem formal_ne_native : SearchAuthority.formalShadow ≠ .native := by decide

end EnvLean.Theory145Core
