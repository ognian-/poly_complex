import Mathlib.Tactic

namespace EnvLean.Theory122Core

/-! A finite formal core for Theory 122.  It checks dimension, rank, residue,
first-jet, parity, and authority identities.  It does not formalize vanishing
cycles, V-filtrations, Gauss--Manin connections, Chow specialization, matrix
factorization categories, genuine spectra, edgewise subdivision, or any
version of the Hodge conjecture. -/

theorem collision_milnor_m1 : (7 - 1 : ℕ) ^ (2 * 1) = 36 := by
  norm_num

theorem collision_milnor_m2 : (7 - 1 : ℕ) ^ (2 * 2) = 1296 := by
  norm_num

theorem plane_vanishing_m1 : (7 - 1 : ℕ) = 6 := by
  norm_num

theorem plane_vanishing_m2_proper : (7 - 1 : ℕ) ^ 2 < 186 := by
  norm_num

theorem vanishing_degree_split : 20 + 146 + 20 = 186 := by
  norm_num

theorem mixed_monomial_rank : 4 * 4 * 3 = 48 := by
  norm_num

theorem alternating_cube_kernel : 456 - 108 = 348 := by
  norm_num

theorem gamma_residue_zero : (1 / 2 : ℚ) - 1 / 2 = 0 := by
  norm_num

def deltaPlus : ℤ × ℤ := (1, -1)
def deltaMinus : ℤ × ℤ := (-1, 1)

theorem factorization_jets_opposite :
    deltaMinus = (-deltaPlus.1, -deltaPlus.2) := by
  norm_num [deltaPlus, deltaMinus]

theorem derived_excess_euler : (1 : ℤ) - 1 = 0 := by
  norm_num

theorem ro_two_sigma_dimensions : 2 + 2 + 3 = 7 := by
  norm_num

def connesRank (n : ℕ) : ℕ := (n + 1) % 2

theorem connes_rank_panel :
    [connesRank 0, connesRank 1, connesRank 2,
     connesRank 3, connesRank 4, connesRank 5] = [1, 0, 1, 0, 1, 0] := by
  norm_num [connesRank]

inductive SearchAuthority where
  | heuristic
  | native
  | sourceBacked
  deriving DecidableEq

def bivariantSearchAuthority : SearchAuthority := .heuristic

theorem search_cannot_promote_itself :
    bivariantSearchAuthority ≠ .native ∧
    bivariantSearchAuthority ≠ .sourceBacked := by
  decide

end EnvLean.Theory122Core

