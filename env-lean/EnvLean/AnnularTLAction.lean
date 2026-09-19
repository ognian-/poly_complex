import EnvLean.PerfectMatching

set_option linter.style.header false

/-!
# Temperley--Lieb reconnection action on perfect matchings

The generator joins two distinct marked points.  A pre-existing joined pair
contributes the loop scalar `δ`; otherwise it contributes `1`.  The target
matching is the generic reconnection from `PerfectMatching`.
-/

namespace EnvLean.AnnularTLAction

open EnvLean.PerfectMatching

/-- A deterministic basis action with its scalar coefficient. -/
@[ext] structure ActionResult (R α : Type*) where
  coefficient : R
  matching : Matching α

namespace ActionResult

variable {R α : Type*} [Monoid R]

/-- Scalar multiplication of a basis-action result. -/
def scale (scalar : R) (result : ActionResult R α) : ActionResult R α :=
  { coefficient := scalar * result.coefficient
    matching := result.matching }

@[simp] theorem scale_coefficient (scalar : R) (result : ActionResult R α) :
    (result.scale scalar).coefficient = scalar * result.coefficient :=
  rfl

@[simp] theorem scale_matching (scalar : R) (result : ActionResult R α) :
    (result.scale scalar).matching = result.matching :=
  rfl

/-- Relabel only the matching carrier, retaining its scalar. -/
def relabel (result : ActionResult R α) (equiv : Equiv.Perm α) :
    ActionResult R α :=
  { coefficient := result.coefficient
    matching := result.matching.relabel equiv }

end ActionResult

section Generator

variable {R α : Type*} [CommSemiring R] [DecidableEq α]

/-- Scalar attached to a local reconnection. -/
def localCoefficient (delta : R) (left right : α)
    (matching : Matching α) : R :=
  if matching.partner left = right then delta else 1

/-- Temperley--Lieb basis generator joining `left` to `right`. -/
def generator (delta : R) (left right : α)
    (matching : Matching α) : ActionResult R α :=
  { coefficient := localCoefficient delta left right matching
    matching := matching.reconnect left right }

@[simp] theorem generator_matching (delta : R) (left right : α)
    (matching : Matching α) :
    (generator delta left right matching).matching =
      matching.reconnect left right :=
  rfl

@[simp] theorem generator_coefficient (delta : R) (left right : α)
    (matching : Matching α) :
    (generator delta left right matching).coefficient =
      localCoefficient delta left right matching :=
  rfl

/-- Apply a generator after a previous weighted basis action. -/
def step (delta : R) (left right : α)
    (input : ActionResult R α) : ActionResult R α :=
  let next := generator delta left right input.matching
  { coefficient := input.coefficient * next.coefficient
    matching := next.matching }

@[simp] theorem generator_target_paired (delta : R)
    (matching : Matching α) {left right : α} (distinct : left ≠ right) :
    (generator delta left right matching).matching.Paired left right :=
  matching.reconnect_paired distinct

/-- The matching part of a generator is idempotent. -/
theorem generator_matching_idempotent (delta : R)
    (matching : Matching α) {left right : α} (distinct : left ≠ right) :
    (generator delta left right
      (generator delta left right matching).matching).matching =
        (generator delta left right matching).matching := by
  exact matching.reconnect_idempotent distinct

/-- The general quadratic Temperley--Lieb relation on every perfect matching:
`e² = δe`. -/
theorem generator_quadratic (delta : R) (matching : Matching α)
    {left right : α} (distinct : left ≠ right) :
    step delta left right (generator delta left right matching) =
      (generator delta left right matching).scale delta := by
  have targetPaired :
      (matching.reconnect left right).partner left = right :=
    matching.reconnect_partner_left distinct
  apply ActionResult.ext
  · simp [step, generator, localCoefficient, targetPaired, mul_comm]
  · exact matching.reconnect_idempotent distinct

/-- Pairing is invariant under relabeling. -/
theorem localCoefficient_relabel (delta : R) (matching : Matching α)
    (equiv : Equiv.Perm α) (left right : α) :
    localCoefficient delta (equiv left) (equiv right)
        (matching.relabel equiv) =
      localCoefficient delta left right matching := by
  simp [localCoefficient]

/-- Generator action is equivariant under arbitrary relabeling. -/
theorem generator_relabel (delta : R) (matching : Matching α)
    (equiv : Equiv.Perm α) (left right : α) :
    generator delta (equiv left) (equiv right) (matching.relabel equiv) =
      (generator delta left right matching).relabel equiv := by
  apply ActionResult.ext
  · exact localCoefficient_relabel delta matching equiv left right
  · exact (matching.reconnect_relabel equiv left right).symm

end Generator

end EnvLean.AnnularTLAction

#print axioms EnvLean.AnnularTLAction.generator_quadratic
#print axioms EnvLean.AnnularTLAction.generator_relabel
