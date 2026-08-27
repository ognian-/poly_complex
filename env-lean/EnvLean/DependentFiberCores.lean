import Mathlib

set_option linter.style.header false
set_option linter.checkUnivs false

/-!
# Dependent fibers and faithful cores

Every map is canonically equivalent to the dependent sum of its fibers.  For
a surjection, sections are exactly choices of one point in every fiber, and
their ranges are faithful cores.  Relations descend precisely when they are
constant on pairs of fibers.  No theorem here chooses a section.
-/

namespace EnvLean.DependentFiberCores

open Function

variable {A S : Type*}

def Fiber (q : A → S) (s : S) := {a : A // q a = s}

/-- The dependent-fiber presentation is canonical for every total map. -/
def dependentFiberEquiv (q : A → S) : A ≃ Σ s, Fiber q s where
  toFun a := ⟨q a, ⟨a, rfl⟩⟩
  invFun p := p.2.1
  left_inv _ := rfl
  right_inv p := by
    rcases p with ⟨s, a, h⟩
    cases h
    rfl

structure Section (q : A → S) where
  toFun : S → A
  right_inv : ∀ s, q (toFun s) = s

instance (q : A → S) : CoeFun (Section q) (fun _ => S → A) :=
  ⟨Section.toFun⟩

@[ext]
theorem Section.ext {q : A → S} {left right : Section q}
    (h : left.toFun = right.toFun) : left = right := by
  cases left
  cases right
  cases h
  rfl

/-- Every section is injective. -/
theorem section_injective (q : A → S) (σ : Section q) : Injective σ := by
  intro left right equality
  have := congrArg q equality
  simpa [σ.right_inv] using this

def FaithfulCore (q : A → S) (core : Set A) : Prop :=
  ∀ s, ∃! a, a ∈ core ∧ q a = s

/-- The range of a section meets every fiber exactly once. -/
theorem section_range_faithful (q : A → S) (σ : Section q) :
    FaithfulCore q (Set.range σ) := by
  intro s
  refine ⟨σ s, ⟨⟨s, rfl⟩, σ.right_inv s⟩, ?_⟩
  intro a ha
  rcases ha.1 with ⟨t, rfl⟩
  have equality : t = s := by
    rw [← σ.right_inv t, ha.2]
  subst t
  rfl

/-- A faithful core supplies a section by taking its unique point in each
fiber.  This is noncomputable because the core is given propositionally. -/
noncomputable def faithfulCore_section
    (q : A → S) (core : Set A) (hcore : FaithfulCore q core) : Section q where
  toFun s := Classical.choose (hcore s)
  right_inv s := (Classical.choose_spec (hcore s)).1.2

theorem faithfulCore_section_mem
    (q : A → S) (core : Set A) (hcore : FaithfulCore q core) (s : S) :
    faithfulCore_section q core hcore s ∈ core :=
  (Classical.choose_spec (hcore s)).1.1

/-- Reconstructing a section from the range of a section returns the same
pointwise choice. -/
theorem faithfulCore_section_range
    (q : A → S) (σ : Section q) :
    faithfulCore_section q (Set.range σ) (section_range_faithful q σ) = σ := by
  apply Section.ext
  funext s
  exact ((Classical.choose_spec (section_range_faithful q σ s)).2
    (σ s) ⟨⟨s, rfl⟩, σ.right_inv s⟩).symm

/-- A fiber-preserving symmetry that moves the chosen point rules out
invariance of that section under all fiber symmetries. -/
theorem nontrivialFiber_noInvariantSection
    (q : A → S) (σ : Section q) (e : Equiv.Perm A)
    (preserves : ∀ a, q (e a) = q a) {s : S}
    (moves : e (σ s) ≠ σ s) :
    (∀ a, q (e a) = q a) ∧ ¬ ∀ t, e (σ t) = σ t := by
  refine ⟨preserves, ?_⟩
  intro invariant
  exact moves (invariant s)

def FiberConstant (q : A → S) (relation : A → A → Prop) : Prop :=
  ∀ a a' b b', q a = q a' → q b = q b' →
    (relation a b ↔ relation a' b')

/-- For a surjection, a source relation descends to the interface exactly
when it is constant on every ordered pair of fibers. -/
theorem relationFactors_iff
    (q : A → S) (surjective : Surjective q) (relation : A → A → Prop) :
    (∃ interfaceRelation : S → S → Prop,
      ∀ a b, relation a b ↔ interfaceRelation (q a) (q b)) ↔
      FiberConstant q relation := by
  constructor
  · rintro ⟨interfaceRelation, factors⟩ a a' b b' ha hb
    rw [factors a b, factors a' b', ha, hb]
  · intro constant
    choose representative hrepresentative using surjective
    let interfaceRelation : S → S → Prop := fun s t =>
      relation (representative s) (representative t)
    refine ⟨interfaceRelation, ?_⟩
    intro a b
    exact constant a (representative (q a)) b (representative (q b))
      (hrepresentative (q a)).symm (hrepresentative (q b)).symm

end EnvLean.DependentFiberCores
