import Mathlib

namespace EnvLean.ValuedApartmentRelativeFibre

/-! Stable finite algebra from Works 2262--2292.  Global valuation-complex
topology, perfectoid realization, condensed hyperdescent, and analytic EML
claims remain outside this module. -/

def transition (i j : ℤ) : ℤ := j - i

theorem transition_identity (i : ℤ) : transition i i = 0 := by
  simp [transition]

theorem transition_inverse (i j : ℤ) : transition i j + transition j i = 0 := by
  simp [transition]

theorem transition_cocycle (i j k : ℤ) :
    transition i j + transition j k = transition i k := by
  simp [transition]

def add3 (a b : Fin 3) : Fin 3 := ⟨(a.val + b.val) % 3, Nat.mod_lt _ (by decide)⟩
def carry3 (a b : Fin 3) : ℕ := a.val + b.val - (a.val + b.val) % 3

theorem carry3_is_zero_or_three (a b : Fin 3) : carry3 a b = 0 ∨ carry3 a b = 3 := by
  fin_cases a <;> fin_cases b <;> decide

theorem carry3_normalized_left (a : Fin 3) : carry3 0 a = 0 := by
  fin_cases a <;> decide

theorem carry3_normalized_right (a : Fin 3) : carry3 a 0 = 0 := by
  fin_cases a <;> decide

theorem carry3_nontrivial : carry3 2 2 = 3 := by decide

theorem section_carry_reconstructs (a b : Fin 3) :
    (add3 a b).val + carry3 a b = a.val + b.val := by
  fin_cases a <;> fin_cases b <;> decide

theorem carry3_cocycle (a b c : Fin 3) :
    carry3 a b + carry3 (add3 a b) c =
      carry3 b c + carry3 a (add3 b c) := by
  fin_cases a <;> fin_cases b <;> fin_cases c <;> decide

def translate (shift point : ℤ) : ℤ := point + shift

theorem translate_identity (point : ℤ) : translate 0 point = point := by simp [translate]

theorem translate_compose (a b point : ℤ) :
    translate b (translate a point) = translate (a + b) point := by
  simp [translate]
  ring

theorem translate_inverse (a point : ℤ) :
    translate (-a) (translate a point) = point := by
  simp [translate]

theorem translate_distance (a x y : ℤ) :
    translate a x - translate a y = x - y := by
  simp [translate]

def clip (r : ℕ) : ℕ := min 1 r
def excess (r : ℕ) : ℕ := r - 1

theorem clip_excess_reconstructs (r : ℕ) : clip r + excess r = r := by
  simp [clip, excess]
  omega

theorem clip_excess_injective : Function.Injective (fun r => (clip r, excess r)) := by
  intro a b h
  have := congrArg (fun p : ℕ × ℕ => p.1 + p.2) h
  simpa [clip_excess_reconstructs] using this

theorem coefficient_address_reconstructs (r s c e : ℤ)
    (h : c + e = r + s) : r = c + e - s := by
  omega

theorem address_free_collision :
    (min 1 (0 + 2), (0 + 2) - 1) =
      (min 1 (1 + 1), (1 + 1) - 1) := by decide

theorem euclidean_cross_term (dc de : ℚ) :
    (dc + de)^2 = dc^2 + de^2 + 2*dc*de := by ring

theorem cross_term_witness :
    ((2 : ℚ)^2 = 1^2 + 1^2 + 2*1*1) := by norm_num

abbrev EdgeCurrent := ℤ × ℤ × ℤ × ℤ × ℤ
abbrev VertexCurrent := ℤ × ℤ × ℤ × ℤ

def boundary (j : EdgeCurrent) : VertexCurrent :=
  (-j.1-j.2.1,
   j.1-j.2.1-j.2.2.1,
   j.2.1+j.2.2.1-j.2.2.2.2,
   j.2.2.2.1+j.2.2.2.2)

def esub (a b : EdgeCurrent) : EdgeCurrent :=
  (a.1-b.1, a.2.1-b.2.1, a.2.2.1-b.2.2.1,
   a.2.2.2.1-b.2.2.2.1, a.2.2.2.2-b.2.2.2.2)

def vsub (a b : VertexCurrent) : VertexCurrent :=
  (a.1-b.1, a.2.1-b.2.1, a.2.2.1-b.2.2.1,
   a.2.2.2-b.2.2.2)

theorem boundary_sub (a b : EdgeCurrent) :
    boundary (esub a b) = vsub (boundary a) (boundary b) := by
  rcases a with ⟨a₀,a₁,a₂,a₃,a₄⟩
  rcases b with ⟨b₀,b₁,b₂,b₃,b₄⟩
  ext <;> simp [boundary, esub, vsub] <;> ring

theorem cech_triangle (a b c : ℤ) :
    (b-a) + (c-b) + (a-c) = 0 := by ring

theorem cech_edge_current (a b c : EdgeCurrent) :
    esub b a = esub c a → esub c b = (0,0,0,0,0) := by
  rcases a with ⟨a₀,a₁,a₂,a₃,a₄⟩
  rcases b with ⟨b₀,b₁,b₂,b₃,b₄⟩
  rcases c with ⟨c₀,c₁,c₂,c₃,c₄⟩
  simp [esub]
  omega

theorem incidence_cech_commute (a b : EdgeCurrent) :
    boundary (esub b a) = vsub (boundary b) (boundary a) := by
  exact boundary_sub b a

theorem rational_two_fills_one : (2 : ℚ) * (1/2) = 1 := by norm_num

theorem integral_two_does_not_fill_one : ¬ ∃ z : ℤ, 2*z = 1 := by
  intro h
  obtain ⟨z,hz⟩ := h
  omega

theorem integral_two_fills_two : ∃ z : ℤ, 2*z = 2 := by
  exact ⟨1, by norm_num⟩

theorem mod8_collision : (4 : ℕ) % 8 = 12 % 8 := by decide

theorem mod16_separation : (4 : ℕ) % 16 ≠ 12 % 16 := by decide

theorem residue_tower_compatibility (x : ℕ) :
    (x % 16) % 8 = x % 8 := by omega

theorem angular_restriction_compatibility (x : ℕ) :
    ((x % 32) % 16) % 8 = x % 8 := by omega

def dyadicEmbed (k : ℤ) : ℚ := k / 2

theorem dyadic_rank_skip (k : ℤ) : dyadicEmbed (2*k) = k := by
  simp [dyadicEmbed]

theorem coefficient_weight_covariance (vc vx m w : ℤ) :
    (vc + m*vx) + m*w = vc + m*(w+vx) := by ring

theorem total_defect_square_zero
    (dHorizontal dVertical : ℤ → ℤ)
    (hH : ∀ x, dHorizontal (dHorizontal x) = 0)
    (hV : ∀ x, dVertical (dVertical x) = 0)
    (hComm : ∀ x, dHorizontal (dVertical x) = dVertical (dHorizontal x))
    (hAddH : ∀ x y, dHorizontal (x+y) = dHorizontal x + dHorizontal y)
    (hAddV : ∀ x y, dVertical (x+y) = dVertical x + dVertical y)
    (x : ℤ) :
    dHorizontal (dHorizontal x + dVertical x) -
      dVertical (dHorizontal x + dVertical x) = 0 := by
  rw [hAddH, hAddV, hH, hV, hComm]
  simp

theorem proof_fibre_boundary_constant (boundary sphere base k : ℤ)
    (hs : sphere = 0) : boundary + base + k*sphere = boundary + base := by
  simp [hs]

theorem finite_groupoid_inverse_fills (g : ℤ) : g + (-g) = 0 := by ring

theorem finite_groupoid_associative (a b c : ℤ) : (a+b)+c = a+(b+c) := by ring

end EnvLean.ValuedApartmentRelativeFibre
