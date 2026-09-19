import EnvLean.AnnularTLRotation
import EnvLean.AnnularTLNoncrossing
import Mathlib.Tactic

set_option linter.style.header false

/-!
# Native finite Temperley--Lieb clients

The Catalan bases are actual perfect matchings.  The finite action tables are
linked back to generic reconnection pointwise, and all affine quadratic,
neighbor, distant, and rotation laws below are kernel-decided finite theorems.
-/

namespace EnvLean.FiniteTLClients

open EnvLean.PerfectMatching
open EnvLean.AnnularTLAction

inductive TL4Basis where
  | b0
  | b1
  deriving DecidableEq, Repr
instance : Fintype TL4Basis where
  elems := {TL4Basis.b0, TL4Basis.b1}
  complete := by intro basis; cases basis <;> simp
def partner4 : TL4Basis → Fin 4 → Fin 4
  | .b0 => ![1, 0, 3, 2]
  | .b1 => ![3, 2, 1, 0]

noncomputable def matching4 (basis : TL4Basis) : Matching (Fin 4) where
  partner := Equiv.ofBijective (partner4 basis) (by cases basis <;> decide)
  noFixed := by intro point; cases basis <;> fin_cases point <;> decide
  involutive := by intro point; cases basis <;> fin_cases point <;> decide

def next4 : Fin 4 → Fin 4 := ![1, 2, 3, 0]

def step4 (generator : Fin 4) : TL4Basis → Bool × TL4Basis
  | .b0 => ![(true, TL4Basis.b0), (false, TL4Basis.b1), (true, TL4Basis.b0), (false, TL4Basis.b1)] generator
  | .b1 => ![(false, TL4Basis.b0), (true, TL4Basis.b1), (false, TL4Basis.b0), (true, TL4Basis.b1)] generator


inductive TL6Basis where
  | b0
  | b1
  | b2
  | b3
  | b4
  deriving DecidableEq, Repr
instance : Fintype TL6Basis where
  elems := {TL6Basis.b0, TL6Basis.b1, TL6Basis.b2, TL6Basis.b3, TL6Basis.b4}
  complete := by intro basis; cases basis <;> simp
def partner6 : TL6Basis → Fin 6 → Fin 6
  | .b0 => ![1, 0, 3, 2, 5, 4]
  | .b1 => ![1, 0, 5, 4, 3, 2]
  | .b2 => ![3, 2, 1, 0, 5, 4]
  | .b3 => ![5, 2, 1, 4, 3, 0]
  | .b4 => ![5, 4, 3, 2, 1, 0]

noncomputable def matching6 (basis : TL6Basis) : Matching (Fin 6) where
  partner := Equiv.ofBijective (partner6 basis) (by cases basis <;> decide)
  noFixed := by intro point; cases basis <;> fin_cases point <;> decide
  involutive := by intro point; cases basis <;> fin_cases point <;> decide

def next6 : Fin 6 → Fin 6 := ![1, 2, 3, 4, 5, 0]

def step6 (generator : Fin 6) : TL6Basis → Bool × TL6Basis
  | .b0 => ![(true, TL6Basis.b0), (false, TL6Basis.b2), (true, TL6Basis.b0), (false, TL6Basis.b1), (true, TL6Basis.b0), (false, TL6Basis.b4)] generator
  | .b1 => ![(true, TL6Basis.b1), (false, TL6Basis.b3), (false, TL6Basis.b0), (true, TL6Basis.b1), (false, TL6Basis.b0), (false, TL6Basis.b3)] generator
  | .b2 => ![(false, TL6Basis.b0), (true, TL6Basis.b2), (false, TL6Basis.b0), (false, TL6Basis.b3), (true, TL6Basis.b2), (false, TL6Basis.b3)] generator
  | .b3 => ![(false, TL6Basis.b1), (true, TL6Basis.b3), (false, TL6Basis.b4), (true, TL6Basis.b3), (false, TL6Basis.b2), (true, TL6Basis.b3)] generator
  | .b4 => ![(false, TL6Basis.b0), (false, TL6Basis.b3), (true, TL6Basis.b4), (false, TL6Basis.b3), (false, TL6Basis.b0), (true, TL6Basis.b4)] generator


theorem tl4_card : Fintype.card TL4Basis = 2 := by decide
theorem tl6_card : Fintype.card TL6Basis = 5 := by decide

theorem matching4_noncrossing (basis : TL4Basis) :
    EnvLean.AnnularTLNoncrossing.Noncrossing (matching4 basis) := by
  intro first second
  cases basis <;> fin_cases first <;> fin_cases second <;>
    simp [EnvLean.AnnularTLNoncrossing.ChordsCross, matching4, partner4]

theorem matching6_noncrossing (basis : TL6Basis) :
    EnvLean.AnnularTLNoncrossing.Noncrossing (matching6 basis) := by
  intro first second
  cases basis <;> fin_cases first <;> fin_cases second <;>
    simp [EnvLean.AnnularTLNoncrossing.ChordsCross, matching6, partner6]

noncomputable def crossing4 : Matching (Fin 4) where
  partner := Equiv.ofBijective ![2, 3, 0, 1] (by decide)
  noFixed := by intro point; fin_cases point <;> decide
  involutive := by intro point; fin_cases point <;> decide

theorem crossing4_not_noncrossing :
    ¬ EnvLean.AnnularTLNoncrossing.Noncrossing crossing4 := by
  intro noncrossing
  exact noncrossing 0 1 (by
    simp [EnvLean.AnnularTLNoncrossing.ChordsCross, crossing4])

theorem step4_loop_correct (generator : Fin 4) (basis : TL4Basis) :
    (step4 generator basis).1 = decide (partner4 basis generator = next4 generator) := by
  fin_cases generator <;> cases basis <;> decide

theorem step6_loop_correct (generator : Fin 6) (basis : TL6Basis) :
    (step6 generator basis).1 = decide (partner6 basis generator = next6 generator) := by
  fin_cases generator <;> cases basis <;> decide

theorem step4_reconnect_correct (generator : Fin 4) (basis : TL4Basis) (point : Fin 4) :
    partner4 (step4 generator basis).2 point =
      ((matching4 basis).reconnect generator (next4 generator)).partner point := by
  fin_cases generator <;> cases basis <;> fin_cases point <;> decide

theorem step6_reconnect_correct (generator : Fin 6) (basis : TL6Basis) (point : Fin 6) :
    partner6 (step6 generator basis).2 point =
      ((matching6 basis).reconnect generator (next6 generator)).partner point := by
  fin_cases generator <;> cases basis <;> fin_cases point <;> decide

def run6 : List (Fin 6) → Nat × TL6Basis → Nat × TL6Basis
  | [], state => state
  | generator :: rest, (loops, basis) =>
      let result := step6 generator basis
      run6 rest (loops + if result.1 then 1 else 0, result.2)

theorem affine_quadratic (generator : Fin 6) (basis : TL6Basis) :
    let first := step6 generator basis
    let second := step6 generator first.2
    second.2 = first.2 ∧ second.1 = true := by
  fin_cases generator <;> cases basis <;> decide

theorem affine_neighbor (generator : Fin 6) (basis : TL6Basis) :
    run6 [generator, next6 generator, generator] (0, basis) =
      run6 [generator] (0, basis) := by
  fin_cases generator <;> cases basis <;> decide

def cyclicAdjacent6 (left right : Fin 6) : Bool :=
  right = next6 left || left = next6 right

theorem affine_distant (left right : Fin 6) (basis : TL6Basis)
    (distant : left ≠ right ∧ cyclicAdjacent6 left right = false) :
    run6 [left, right] (0, basis) = run6 [right, left] (0, basis) := by
  fin_cases left <;> fin_cases right <;> cases basis <;> simp_all [cyclicAdjacent6, next6, run6, step6]

def rotate6 : TL6Basis → TL6Basis
  | .b0 => .b3
  | .b1 => .b2
  | .b2 => .b4
  | .b3 => .b0
  | .b4 => .b1


def iterateRotate6 : Nat → TL6Basis → TL6Basis
  | 0 => id
  | steps + 1 => fun basis => rotate6 (iterateRotate6 steps basis)

theorem rotate6_period (basis : TL6Basis) : iterateRotate6 6 basis = basis := by
  cases basis <;> decide

theorem rotate6_generator_covariance (generator : Fin 6) (basis : TL6Basis) :
    (step6 generator basis).1 = (step6 (next6 generator) (rotate6 basis)).1 ∧
      rotate6 (step6 generator basis).2 =
        (step6 (next6 generator) (rotate6 basis)).2 := by
  fin_cases generator <;> cases basis <;> decide

/-- Scalar closure forgets the Catalan state; its noninjectivity is the exact
trace/cotrace information loss used as a fold guard. -/
def closureLoops6 (_basis : TL6Basis) : Nat := 3

theorem closureLoops6_not_injective : ¬ Function.Injective closureLoops6 := by
  intro injective
  have equality : TL6Basis.b0 = TL6Basis.b1 := injective rfl
  cases equality

end EnvLean.FiniteTLClients
