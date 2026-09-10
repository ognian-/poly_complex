import Mathlib.Data.ZMod.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

namespace EnvLean.ResidualReliftSecondJet

/-! Warning-free algebraic spine for Works 2535--2593. Absolute matching
homotopy, source-native Work2 provenance, solid/perfectoid descent, analytic
domains, universal C-star completion, and real-atlas probability models remain
outside this module and retain their native certificates. -/

def gradedLoss (n b r : ℤ) : ℤ := (n - b) * r

theorem graded_loss_nested (n b c r : ℤ) :
    gradedLoss n c r = gradedLoss n b r + gradedLoss b c r := by
  simp [gradedLoss]
  ring

theorem graded_loss_zero (n b : ℤ) : gradedLoss n b 0 = 0 := by
  simp [gradedLoss]

theorem graded_loss_thickness_one (n b : ℤ) :
    gradedLoss n b 1 = n - b := by
  simp [gradedLoss]

def fold2 (x : ℚ × ℚ) : ℚ := x.1 + x.2

def relift2 (z : ℚ) : ℚ × ℚ := (z / 2, z / 2)

theorem fold_relift2 (z : ℚ) : fold2 (relift2 z) = z := by
  simp [fold2, relift2]

theorem relift2_symmetric_unique (s : ℚ × ℚ) (z : ℚ)
    (hs : s.1 = s.2) (hq : fold2 s = z) : s = relift2 z := by
  have h1 : s.1 = z / 2 := by
    simp [fold2] at hq
    linarith
  have h2 : s.2 = z / 2 := by
    linarith
  ext <;> simp [relift2, h1, h2]

def meanProjector2 (x : ℚ × ℚ) : ℚ × ℚ :=
  ((x.1 + x.2) / 2, (x.1 + x.2) / 2)

def kernelProjector2 (x : ℚ × ℚ) : ℚ × ℚ :=
  ((x.1 - x.2) / 2, (x.2 - x.1) / 2)

theorem mean_projector_idempotent (x : ℚ × ℚ) :
    meanProjector2 (meanProjector2 x) = meanProjector2 x := by
  ext <;> simp [meanProjector2]

theorem kernel_projector_idempotent (x : ℚ × ℚ) :
    kernelProjector2 (kernelProjector2 x) = kernelProjector2 x := by
  ext <;> simp [kernelProjector2] <;> ring

theorem fold_kernel_projector_zero (x : ℚ × ℚ) :
    fold2 (kernelProjector2 x) = 0 := by
  simp [fold2, kernelProjector2]
  ring

theorem projector_kernel_decomposition (x : ℚ × ℚ) :
    (meanProjector2 x).1 + (kernelProjector2 x).1 = x.1 ∧
    (meanProjector2 x).2 + (kernelProjector2 x).2 = x.2 := by
  simp [meanProjector2, kernelProjector2]
  constructor <;> ring

theorem occurrence_metric_diagonal (a : ℚ) :
    2 * (a / 2) ^ 2 - 1 =
      (a ^ 2 / 2 - 1 / 2) - 1 / 2 := by
  ring

theorem occurrence_metric_off_diagonal (a : ℚ) :
    2 * (a / 2) ^ 2 =
      (a ^ 2 / 2 - 1 / 2) + 1 / 2 := by
  ring

theorem occurrence_second_response (a f : ℚ) :
    2 * (f / 2) * (a / 2) + 2 * (a / 2) * (f / 2) = a * f := by
  ring

@[ext] structure Jet2 where
  d : ℚ
  h : ℚ

def composeJet2 (outer inner : Jet2) : Jet2 :=
  ⟨outer.d * inner.d,
   outer.h * inner.d ^ 2 + outer.d * inner.h⟩

theorem compose_jet2_associative (a b c : Jet2) :
    composeJet2 (composeJet2 a b) c =
      composeJet2 a (composeJet2 b c) := by
  ext <;> simp [composeJet2] <;> ring

def emlStationaryJet : Jet2 := ⟨0, 1⟩

theorem eml_stationary_second_visible :
    emlStationaryJet.d = 0 ∧ emlStationaryJet.h = 1 := by
  decide

def scalarMetricResidual (a g h : ℚ) : ℚ := a ^ 2 * h - g

theorem scalar_metric_residual_cocycle (a b g h k : ℚ) :
    scalarMetricResidual (b * a) g k =
      scalarMetricResidual a g h + a ^ 2 * scalarMetricResidual b h k := by
  simp [scalarMetricResidual]
  ring

def commutator {R : Type} [Ring R] (x y : R) : R := x * y - y * x

def redundantMoment {R : Type} [Ring R] (old p pstar : R) : R :=
  old + commutator p pstar

theorem redundant_moment_residual {R : Type} [Ring R] (old p pstar : R) :
    redundantMoment old p pstar - old = commutator p pstar := by
  simp [redundantMoment]

theorem opposite_commutators_cancel {R : Type} [Ring R] (x y : R) :
    commutator x y + commutator y x = 0 := by
  simp [commutator]

theorem scaled_moment_zero_iff (c μ : ℚ) (hc : c ≠ 0) :
    c * μ = 0 ↔ μ = 0 := by
  constructor
  · intro h
    exact (mul_eq_zero.mp h).resolve_left hc
  · intro h
    simp [h]

def privateChordObserver (i j : Fin 14) : ℤ := if i = j then 1 else 0

theorem private_chord_self (i : Fin 14) :
    privateChordObserver i i = 1 := by
  simp [privateChordObserver]

theorem private_chord_other (i j : Fin 14) (h : i ≠ j) :
    privateChordObserver i j = 0 := by
  simp [privateChordObserver, h]

theorem mod_two_cone_residual (x : ZMod 2) : (2 : ZMod 2) * x = 0 := by
  rw [show (2 : ZMod 2) = 0 by decide]
  simp

def searchVisibility : Bool := true
def proofAuthority : Bool := false

theorem visibility_never_supplies_authority :
    searchVisibility = true ∧ proofAuthority = false := by
  decide

end EnvLean.ResidualReliftSecondJet
