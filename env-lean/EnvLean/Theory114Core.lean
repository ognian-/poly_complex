import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.FieldSimp

namespace EnvLean.Theory114Core

/-! Finite algebraic spine only.  Hilbert--Burch, derived and singularity
categories, localizing invariants, and source theorems remain external. -/

theorem syzygy_one (t x y : ℚ) :
    y ^ 2 * (x * y - t * y ^ 2) + (t * y - x) * y ^ 3 = 0 := by
  ring

theorem syzygy_two (t x y : ℚ) :
    (-y) * x ^ 2 + (x + t * y) * (x * y - t * y ^ 2) +
      t ^ 2 * y ^ 3 = 0 := by
  ring

theorem fitting_minor_one (t x y : ℚ) :
    t ^ 2 * y ^ 2 - (-(x + t * y)) * (x - t * y) = x ^ 2 := by
  ring

theorem fitting_minor_two (t x y : ℚ) :
    t ^ 2 * 0 - (-y) * (x - t * y) = x * y - t * y ^ 2 := by
  ring

theorem fitting_minor_three (t x y : ℚ) :
    (-(x + t * y)) * 0 - (-y) * y ^ 2 = y ^ 3 := by
  ring

theorem generic_t_squared_elimination (t x y : ℚ) :
    t ^ 2 * y ^ 3 = y * x ^ 2 - (x + t * y) * (x * y - t * y ^ 2) := by
  ring

theorem normalized_generic_homotopy (t x y : ℚ) (ht : t ≠ 0) :
    (y / t ^ 2) * x ^ 2 - ((x + t * y) / t ^ 2) *
      (x * y - t * y ^ 2) = y ^ 3 := by
  field_simp [ht]
  ring

structure Z3 where
  a : ℤ
  b : ℤ
  c : ℤ
  deriving DecidableEq

structure Z4 where
  a : ℤ
  b : ℤ
  c : ℤ
  d : ℤ
  deriving DecidableEq

def excisionD (v : Z3) : Z4 := ⟨v.a, v.b, v.a + v.b, v.c⟩
def excisionM (v : Z4) : ℤ := -v.a - v.b + v.c

theorem excision_composite_zero (v : Z3) :
    excisionM (excisionD v) = 0 := by
  simp [excisionM, excisionD]

theorem excision_kernel_is_image (v : Z4) (h : excisionM v = 0) :
    ∃ u : Z3, excisionD u = v := by
  rcases v with ⟨a, b, c, d⟩
  refine ⟨⟨a, b, d⟩, ?_⟩
  simp [excisionM] at h
  simp [excisionD]
  linarith

def hostileD (a b : ℤ) : Z4 := ⟨a, b, a + b, 0⟩

theorem hostile_missing_coordinate :
    ¬ ∃ a b : ℤ, hostileD a b = (⟨0, 0, 0, 1⟩ : Z4) := by
  intro h
  rcases h with ⟨a, b, h⟩
  have hd := congrArg Z4.d h
  norm_num [hostileD] at hd

def hodgeTwo (t : ℚ) : ℚ := 40 + 32 * t ^ 2
def hodgeFour (t : ℚ) : ℚ := 80 + 160 * t ^ 2 + 88 * t ^ 4

theorem hodge_two_order_factor (t : ℚ) :
    hodgeTwo t - hodgeTwo 0 = t ^ 2 * 32 := by
  unfold hodgeTwo
  ring

theorem hodge_four_order_factor (t : ℚ) :
    hodgeFour t - hodgeFour 0 = t ^ 2 * (160 + 88 * t ^ 2) := by
  unfold hodgeFour
  ring

def nodalTorDim (n : ℕ) : ℕ := if n % 2 = 0 then 1 else 0

theorem nodal_tor_one_zero : nodalTorDim 1 = 0 := by
  norm_num [nodalTorDim]

theorem nodal_tor_two_one : nodalTorDim 2 = 1 := by
  norm_num [nodalTorDim]

theorem zero_cannot_receive_generic_inverse (u : ℚ) :
    (0 : ℚ) * u ≠ 1 := by
  norm_num

inductive Authority where
  | heuristic
  | native
  deriving DecidableEq

def searchAuthority : Authority := .heuristic

theorem search_never_promotes_itself : searchAuthority ≠ .native := by
  decide

end EnvLean.Theory114Core
