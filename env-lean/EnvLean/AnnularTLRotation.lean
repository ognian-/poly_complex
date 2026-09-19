import EnvLean.AnnularTLAction

set_option linter.style.header false

/-!
# Abstract cyclic symmetry of Temperley--Lieb matching actions

The annular rotation arguments need only a permutation of the marked points
with a certified period.  Keeping the carrier abstract makes the results
usable for finite link patterns, periodic covers, and coloured variants.
-/

namespace EnvLean.AnnularTLRotation

open EnvLean.PerfectMatching
open EnvLean.AnnularTLAction

/-- The `steps`-fold composite of a permutation, using `Equiv.trans` in the
same order as repeated matching relabeling. -/
def iterateEquiv {α : Type*} (rotation : Equiv.Perm α) : Nat → Equiv.Perm α
  | 0 => Equiv.refl α
  | steps + 1 => (iterateEquiv rotation steps).trans rotation

@[simp] theorem iterateEquiv_zero {α : Type*} (rotation : Equiv.Perm α) :
    iterateEquiv rotation 0 = Equiv.refl α :=
  rfl

@[simp] theorem iterateEquiv_succ {α : Type*} (rotation : Equiv.Perm α)
    (steps : Nat) :
    iterateEquiv rotation (steps + 1) =
      (iterateEquiv rotation steps).trans rotation :=
  rfl

/-- Iteration composes additively. -/
theorem iterateEquiv_add {α : Type*} (rotation : Equiv.Perm α)
    (first second : Nat) :
    iterateEquiv rotation (first + second) =
      (iterateEquiv rotation first).trans (iterateEquiv rotation second) := by
  induction second with
  | zero => simp
  | succ second inductionHypothesis =>
      rw [Nat.add_succ, iterateEquiv_succ, iterateEquiv_succ,
        inductionHypothesis]
      rfl

/-- A marked-point rotation with an explicitly certified (not necessarily
minimal) positive period. -/
structure RotationSystem (α : Type*) where
  rotation : Equiv.Perm α
  period : Nat
  period_pos : 0 < period
  closes : iterateEquiv rotation period = Equiv.refl α

namespace RotationSystem

variable {α R : Type*}

/-- Rotate a matching without materializing an annular diagram. -/
def rotateMatching (system : RotationSystem α) (steps : Nat)
    (matching : Matching α) : Matching α :=
  matching.relabel (iterateEquiv system.rotation steps)

@[simp] theorem rotateMatching_zero (system : RotationSystem α)
    (matching : Matching α) :
    system.rotateMatching 0 matching = matching := by
  simp [rotateMatching]

/-- Successive rotations add their step counts. -/
theorem rotateMatching_add (system : RotationSystem α) (first second : Nat)
    (matching : Matching α) :
    system.rotateMatching second (system.rotateMatching first matching) =
      system.rotateMatching (first + second) matching := by
  rw [rotateMatching, rotateMatching, rotateMatching,
    Matching.relabel_trans, iterateEquiv_add]

/-- The certified period acts trivially on every perfect matching. -/
theorem rotateMatching_period (system : RotationSystem α)
    (matching : Matching α) :
    system.rotateMatching system.period matching = matching := by
  rw [rotateMatching, system.closes]
  exact matching.relabel_refl

/-- Rotation transports pairing incidence exactly. -/
theorem paired_rotate_iff (system : RotationSystem α) (steps : Nat)
    (matching : Matching α) (left right : α) :
    (system.rotateMatching steps matching).Paired
        (iterateEquiv system.rotation steps left)
        (iterateEquiv system.rotation steps right) ↔
      matching.Paired left right := by
  exact Matching.paired_relabel_iff matching
    (iterateEquiv system.rotation steps) left right

/-- Rotate the matching component of a weighted basis action. -/
def rotateResult [Monoid R] (system : RotationSystem α) (steps : Nat)
    (result : ActionResult R α) : ActionResult R α :=
  result.relabel (iterateEquiv system.rotation steps)

@[simp] theorem rotateResult_coefficient [Monoid R]
    (system : RotationSystem α) (steps : Nat) (result : ActionResult R α) :
    (system.rotateResult steps result).coefficient = result.coefficient :=
  rfl

theorem rotateResult_period [Monoid R] (system : RotationSystem α)
    (result : ActionResult R α) :
    system.rotateResult system.period result = result := by
  apply ActionResult.ext
  · rfl
  · exact system.rotateMatching_period result.matching

/-- Annular covariance: rotating the input, the two ports, and the output is
the same as applying the unrotated generator and then rotating. -/
theorem generator_rotate [CommSemiring R] [DecidableEq α]
    (system : RotationSystem α) (steps : Nat) (delta : R)
    (matching : Matching α) (left right : α) :
    generator delta
        (iterateEquiv system.rotation steps left)
        (iterateEquiv system.rotation steps right)
        (system.rotateMatching steps matching) =
      system.rotateResult steps (generator delta left right matching) := by
  exact generator_relabel delta matching
    (iterateEquiv system.rotation steps) left right

end RotationSystem

end EnvLean.AnnularTLRotation

#print axioms EnvLean.AnnularTLRotation.iterateEquiv_add
#print axioms EnvLean.AnnularTLRotation.RotationSystem.rotateMatching_period
#print axioms EnvLean.AnnularTLRotation.RotationSystem.generator_rotate
