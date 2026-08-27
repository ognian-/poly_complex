import Mathlib

set_option linter.style.header false
set_option linter.checkUnivs false

/-!
# Two-chart root transition descent

For two connected charts meeting in two components, chartwise labels glue
exactly when the two transition labels agree.  The root transition word
`(0,1)` over `ZMod 2` therefore has no compatible chartwise section.
-/

namespace EnvLean.RootTransitionDescent

variable {G : Type*} [AddGroup G]

def Compatible (upper lower minus plus : G) : Prop :=
  minus = plus + upper ∧ minus = plus + lower

theorem exists_compatible_iff (upper lower : G) :
    (∃ minus plus, Compatible upper lower minus plus) ↔ upper = lower := by
  constructor
  · rintro ⟨minus, plus, upperEq, lowerEq⟩
    have equality : plus + upper = plus + lower := upperEq.symm.trans lowerEq
    exact add_left_cancel equality
  · intro equality
    refine ⟨upper, 0, ?_⟩
    simp [Compatible, equality]

def IsCoboundary (upper lower : G) : Prop :=
  ∃ difference, upper = difference ∧ lower = difference

omit [AddGroup G] in
theorem isCoboundary_iff (upper lower : G) :
    IsCoboundary upper lower ↔ upper = lower := by
  constructor
  · rintro ⟨difference, rfl, rfl⟩
    rfl
  · intro equality
    exact ⟨upper, rfl, equality.symm⟩

def holonomy (upper lower : G) : G :=
  upper - lower

theorem holonomy_zero_iff (upper lower : G) :
    holonomy upper lower = 0 ↔ upper = lower := by
  exact sub_eq_zero

/-- The upper identity transition and lower deck transition cannot be
simultaneously satisfied by labels constant on both connected charts. -/
theorem rootTransition_noSection :
    ¬ ∃ minus plus : ZMod 2, Compatible 0 1 minus plus := by
  intro compatible
  have impossible : (0 : ZMod 2) = 1 :=
    (exists_compatible_iff (0 : ZMod 2) 1).mp compatible
  norm_num at impossible

/-- Equal transition labels admit the two deck-related chart choices in the
two-sheet coefficient group. -/
theorem equalTransition_twoSections (transition : ZMod 2) :
    Compatible transition transition transition 0 ∧
    Compatible transition transition (1 + transition) 1 ∧
    (transition, (0 : ZMod 2)) ≠ (1 + transition, (1 : ZMod 2)) := by
  constructor
  · simp [Compatible]
  constructor
  · simp [Compatible, add_comm]
  · intro equality
    have := congrArg Prod.snd equality
    norm_num at this

end EnvLean.RootTransitionDescent
