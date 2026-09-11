import Mathlib.Tactic

namespace EnvLean.Theory121Core

/-! A deliberately finite formal core for Theory 121.  It proves the rank,
filtration, Hamming, characteristic-two, and authority identities used by the
native arguments.  It does not formalize wonderful compactifications,
variations of Hodge structure, Chow groups, spectra, the source split-family
Hodge theorem, or any unrestricted Hodge conjecture. -/

abbrev F₂ := ZMod 2

theorem weighted_boundary_dimensions (d k : ℕ)
    (hk : 2 ≤ k) (hkd : k ≤ d) :
    (d - k) + 1 + (k - 2) = d - 1 := by
  omega

theorem nested_kernel_dimensions (d k l : ℕ)
    (hlk : l ≤ k) (hkd : k ≤ d) :
    (d - k) + (k - l) = d - l := by
  omega

theorem tangent_residual_dimension (d : ℕ) (hd : 2 ≤ d) :
    1 + (d - 2) = d - 1 := by
  omega

theorem collision_plane_kernel (d k : ℤ) (m : ℕ) :
    (d - 1) ^ (m + 1) - (k - 1) * (d - 1) ^ m =
      (d - k) * (d - 1) ^ m := by
  rw [pow_succ]
  ring

theorem hamming_distance_zero_relation :
    (31 : ℤ) + 6 * (-5) = 1 := by
  norm_num

theorem hamming_distance_one_relation :
    (-5 : ℤ) + 6 * 1 = 1 := by
  norm_num

theorem hamming_distance_two_relation :
    (1 : ℤ) + 6 * 0 = 1 := by
  norm_num

theorem plane_packet_rank_m2d7 :
    1 + 6 ^ 3 = 217 := by
  norm_num

theorem plane_packet_rank_m3d7 :
    1 + 6 ^ 4 = 1297 := by
  norm_num

theorem alternating_cube_square_m2d7 :
    2 ^ 3 * 7 ^ 2 = 392 := by
  norm_num

def exchange (a : F₂ × F₂) : F₂ × F₂ := (a.2, a.1)

def exchangeNorm (a : F₂ × F₂) : F₂ × F₂ := a + exchange a

theorem exchange_involutive (a : F₂ × F₂) :
    exchange (exchange a) = a := by
  rfl

theorem exchange_norm_fixed (a : F₂ × F₂) :
    exchange (exchangeNorm a) = exchangeNorm a := by
  ext <;> simp [exchangeNorm, exchange, add_comm]

theorem exchange_norm_square_zero (a : F₂ × F₂) :
    exchangeNorm (exchangeNorm a) = 0 := by
  apply Prod.ext
  · change (a.1 + a.2) + (a.2 + a.1) = 0
    ring_nf
    simp only [CharTwo.two_eq_zero, mul_zero, add_zero]
  · change (a.2 + a.1) + (a.1 + a.2) = 0
    ring_nf
    simp only [CharTwo.two_eq_zero, mul_zero, add_zero]

def twistedShadowTateBridge (a : F₂ × F₂) : F₂ × F₂ := a

theorem twisted_shadow_bridge_bijective :
    Function.Bijective twistedShadowTateBridge := by
  exact Function.bijective_id

theorem nilpotent_corner_survives :
    twistedShadowTateBridge (0, 1) ≠ (0, 0) := by
  intro h
  have hsnd := congrArg Prod.snd h
  norm_num [twistedShadowTateBridge] at hsnd

theorem coefficiented_incidence_d7 :
    2 * (7 - 2) = 10 := by
  norm_num

theorem coefficiented_incidence_simple_collision :
    2 * (6 - 2) = 8 := by
  norm_num

theorem split_ivhs_degree_separator (d : ℕ) (hd : 2 ≤ d) :
    2 * d - 4 < 2 * d - 2 := by
  omega

inductive SearchAuthority where
  | heuristic
  | native
  | sourceBacked
  deriving DecidableEq

def reflectionAuthority : SearchAuthority := .heuristic

theorem reflection_never_proves_itself :
    reflectionAuthority ≠ .native ∧
    reflectionAuthority ≠ .sourceBacked := by
  decide

end EnvLean.Theory121Core
