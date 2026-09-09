import Mathlib.Data.ZMod.Basic
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

namespace EnvLean.RelativeHandleGITStabilization

/-! A stable algebraic spine for Works 2399--2462.  The all-size
cone--cycle combinatorics, arbitrary-incidence topology, analytic branches,
general relative GIT, solid/perfectoid comparison, and statistical limit laws
remain outside this module. -/

def localBoundary (h : ℤ) : ℤ := h - 1

theorem trivial_boundary : localBoundary 1 = 0 := by
  norm_num [localBoundary]

theorem sign_boundary : localBoundary (-1) = -2 := by
  norm_num [localBoundary]

theorem sign_boundary_injective (x : ℤ)
    (h : localBoundary (-1) * x = 0) : x = 0 := by
  norm_num [localBoundary] at h
  exact h

theorem sign_boundary_vanishes_mod_two (x : ZMod 2) :
    (localBoundary (-1) : ZMod 2) * x = 0 := by
  rw [show (localBoundary (-1) : ZMod 2) = 0 by decide]
  simp

def sl2HandleDet (trace : ℤ) : ℤ := 2 - trace

theorem det_sub_identity_2x2 (a b c d : ℤ) :
    (a - 1) * (d - 1) - b * c = 1 - (a + d) + (a * d - b * c) := by
  ring

theorem sl2_handle_formula (a b c d : ℤ) (hdet : a * d - b * c = 1) :
    (a - 1) * (d - 1) - b * c = sl2HandleDet (a + d) := by
  rw [det_sub_identity_2x2, hdet]
  simp [sl2HandleDet]
  ring

theorem trace_two_is_degenerate : sl2HandleDet 2 = 0 := by
  norm_num [sl2HandleDet]

def occurrenceFold (x y : ℤ) : ℤ := x + y

theorem occurrence_difference_is_kernel (x : ℤ) :
    occurrenceFold x (-x) = 0 := by
  simp [occurrenceFold]

theorem occurrence_fold_surjective (z : ℤ) :
    ∃ x y, occurrenceFold x y = z := by
  exact ⟨z, 0, by simp [occurrenceFold]⟩

theorem occurrence_fold_respects_sum (a b c d : ℤ) :
    occurrenceFold (a + c) (b + d) =
      occurrenceFold a b + occurrenceFold c d := by
  simp [occurrenceFold]
  ring

def scalarSlice {K : Type} [Field K] (g x : K) : K := x / g

theorem scalar_slice_identity {K : Type} [Field K] (g x : K) (hg : g ≠ 0) :
    g * scalarSlice g x = x := by
  rw [scalarSlice, div_eq_mul_inv]
  calc
    g * (x * g⁻¹) = x * (g * g⁻¹) := by ring
    _ = x := by simp [hg]

def gaDisplacement {K : Type} [Field K] (s g : K) : K := s * g

theorem ga_free_off_divisor {K : Type} [Field K] (s g : K)
    (hg : g ≠ 0) (hfix : gaDisplacement s g = 0) : s = 0 := by
  exact (mul_eq_zero.mp hfix).resolve_right hg

theorem ga_full_stabilizer_on_divisor {K : Type} [Field K] (s : K) :
    gaDisplacement s 0 = 0 := by
  simp [gaDisplacement]

def firstFittingGood {K : Type} [Field K] (g : K) : Prop := g ≠ 0

theorem fitting_good_gives_slice {K : Type} [Field K] (g : K)
    (hg : firstFittingGood g) : ∀ x, g * scalarSlice g x = x := by
  intro x
  exact scalar_slice_identity g x hg

def addOneEulerResponse (kerRank cokerRank : ℤ) : ℤ := cokerRank - kerRank

theorem add_one_response_zero : addOneEulerResponse 0 0 = 0 := by
  norm_num [addOneEulerResponse]

theorem add_one_response_creation : addOneEulerResponse 0 1 = 1 := by
  norm_num [addOneEulerResponse]

theorem add_one_response_merger : addOneEulerResponse 1 0 = -1 := by
  norm_num [addOneEulerResponse]

theorem response_additive (k₁ c₁ k₂ c₂ : ℤ) :
    addOneEulerResponse (k₁ + k₂) (c₁ + c₂) =
      addOneEulerResponse k₁ c₁ + addOneEulerResponse k₂ c₂ := by
  simp [addOneEulerResponse]
  ring

def degreeAttachment (d x : ℤ) : ℤ := d * x
def degreeAttachmentModTwo (d x : ZMod 2) : ZMod 2 := d * x

theorem degree_two_has_no_integral_kernel (x : ℤ)
    (h : degreeAttachment 2 x = 0) : x = 0 := by
  norm_num [degreeAttachment] at h
  exact h

theorem degree_two_dies_mod_two (x : ZMod 2) :
    degreeAttachmentModTwo 2 x = 0 := by
  rw [show (2 : ZMod 2) = 0 by decide]
  simp [degreeAttachmentModTwo]

def emlFirstJetAtBase (dx dy : ℤ) : ℤ := dx - dy

theorem eml_base_jet_surjective (z : ℤ) :
    ∃ dx dy, emlFirstJetAtBase dx dy = z := by
  exact ⟨z, 0, by simp [emlFirstJetAtBase]⟩

theorem eml_diagonal_jet_kernel (x : ℤ) :
    emlFirstJetAtBase x x = 0 := by
  simp [emlFirstJetAtBase]

def searchVisibility : Bool := true
def proofAuthority : Bool := false

theorem visibility_is_not_authority :
    searchVisibility = true ∧ proofAuthority = false := by
  decide

end EnvLean.RelativeHandleGITStabilization
