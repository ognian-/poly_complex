import Mathlib

set_option linter.style.header false

/-! # Observer-relative quotients for Theory228

The kernel separates a quotient from the observer family for which it is a
sufficient statistic.  This is the reusable algebraic core behind the finite
pilots and the source-scoped matroid application.
-/

namespace EnvLean.ObserverRelative228

variable {α β γ : Type*}

/-- An observer factors through a quotient when it is obtained by observing
the quotient. -/
def FactorsThrough (q : α → β) (o : α → γ) : Prop :=
  ∃ obar : β → γ, o = obar ∘ q

/-- Any factorizing observer is constant on every quotient fibre. -/
theorem factorsThrough_fibre_constant {q : α → β} {o : α → γ}
    (h : FactorsThrough q o) :
    ∀ x y, q x = q y → o x = o y := by
  rcases h with ⟨obar, rfl⟩
  intro x y hxy
  simp [Function.comp_apply, hxy]

/-- For a surjective quotient, fibre constancy is also sufficient. -/
theorem factorsThrough_of_surjective {q : α → β} {o : α → γ}
    (hq : Function.Surjective q)
    (hfibre : ∀ x y, q x = q y → o x = o y) :
    FactorsThrough q o := by
  classical
  let s : β → α := fun b => Classical.choose (hq b)
  have hs : ∀ b, q (s b) = b := fun b => Classical.choose_spec (hq b)
  refine ⟨fun b => o (s b), ?_⟩
  funext x
  exact hfibre x (s (q x)) (hs (q x)).symm

/-- A counterobserver differing on one kernel-pair cannot factor through the
same quotient. -/
theorem escape_counterobserver {q : α → β} {o : α → γ}
    {x y : α} (hqxy : q x = q y) (hoxy : o x ≠ o y) :
    ¬ FactorsThrough q o := by
  intro h
  exact hoxy (factorsThrough_fibre_constant h x y hqxy)

/-- The descended observer is unique when the quotient is surjective. -/
theorem descended_observer_unique {q : α → β} (hq : Function.Surjective q)
    {obar₁ obar₂ : β → γ} {o : α → γ}
    (h₁ : o = obar₁ ∘ q) (h₂ : o = obar₂ ∘ q) :
    obar₁ = obar₂ := by
  funext b
  obtain ⟨a, rfl⟩ := hq b
  exact congrFun (h₁.symm.trans h₂) a

/-- A family certificate is deliberately indexed by its observer family. -/
structure ObserverFamilyCertificate (q : α → β) (ι : Type*)
    (observer : ι → α → γ) : Prop where
  factors : ∀ i, FactorsThrough q (observer i)

theorem family_certificate_fibre_constant {q : α → β} {ι : Type*}
    {observer : ι → α → γ} (h : ObserverFamilyCertificate q ι observer) :
    ∀ i x y, q x = q y → observer i x = observer i y := by
  intro i
  exact factorsThrough_fibre_constant (h.factors i)

end EnvLean.ObserverRelative228

#print axioms EnvLean.ObserverRelative228.factorsThrough_fibre_constant
#print axioms EnvLean.ObserverRelative228.factorsThrough_of_surjective
#print axioms EnvLean.ObserverRelative228.escape_counterobserver
#print axioms EnvLean.ObserverRelative228.descended_observer_unique
#print axioms EnvLean.ObserverRelative228.family_certificate_fibre_constant
