import Mathlib

set_option linter.style.header false
set_option linter.checkUnivs false

/-!
# Chain splits and connecting obstructions

An additive right inverse gives an explicit base-plus-kernel coordinate.  A
degreewise right inverse of a chain map is stronger only when its components
also commute with the differentials.  A cycle with no closed lift therefore
rules out every chain section, not merely one chosen basis section.
-/

namespace EnvLean.ChainSplitObstructions

open Function

variable {A S : Type*} [AddCommGroup A] [AddCommGroup S]

def splitDefect (q : A →+ S) (σ : S →+ A) (a : A) : A :=
  a - σ (q a)

theorem splitDefect_mem_ker (q : A →+ S) (σ : S →+ A)
    (right : RightInverse σ q) (a : A) : splitDefect q σ a ∈ q.ker := by
  change q (splitDefect q σ a) = 0
  rw [splitDefect, map_sub]
  rw [right (q a)]
  exact sub_self (q a)

theorem split_reconstruct (q : A →+ S) (σ : S →+ A) (a : A) :
    σ (q a) + splitDefect q σ a = a := by
  simp [splitDefect]

/-- A supplied additive section gives a literal base-times-kernel coordinate.
It does not assert that such a section is canonical. -/
def splitAddEquiv (q : A →+ S) (σ : S →+ A) (right : RightInverse σ q) :
    A ≃+ S × q.ker where
  toFun a := (q a, ⟨splitDefect q σ a, splitDefect_mem_ker q σ right a⟩)
  invFun p := σ p.1 + p.2.1
  left_inv a := by
    exact split_reconstruct q σ a
  right_inv p := by
    rcases p with ⟨s, k⟩
    apply Prod.ext
    · change q (σ s + k.1) = s
      rw [map_add, right s, k.property, add_zero]
    · apply Subtype.ext
      change σ s + k.1 - σ (q (σ s + k.1)) = k.1
      rw [map_add, right s, k.property, add_zero]
      simp
  map_add' a b := by
    apply Prod.ext
    · simp
    · apply Subtype.ext
      simp [splitDefect, map_add]
      abel

variable {C₂ C₁ D₂ D₁ : Type*}
variable [AddCommGroup C₂] [AddCommGroup C₁]
variable [AddCommGroup D₂] [AddCommGroup D₁]

structure ChainSection
    (dC : C₂ →+ C₁) (dD : D₂ →+ D₁)
    (q₂ : C₂ →+ D₂) (q₁ : C₁ →+ D₁) where
  s₂ : D₂ →+ C₂
  s₁ : D₁ →+ C₁
  right₂ : RightInverse s₂ q₂
  right₁ : RightInverse s₁ q₁
  square : dC.comp s₂ = s₁.comp dD

/-- A chain section sends every target cycle to a closed source lift. -/
theorem chainSection_closedLift
    {dC : C₂ →+ C₁} {dD : D₂ →+ D₁}
    {q₂ : C₂ →+ D₂} {q₁ : C₁ →+ D₁}
    (sec : ChainSection dC dD q₂ q₁) (z : D₂) (closed : dD z = 0) :
    q₂ (sec.s₂ z) = z ∧ dC (sec.s₂ z) = 0 := by
  refine ⟨sec.right₂ z, ?_⟩
  have squareAt := DFunLike.congr_fun sec.square z
  simpa [closed] using squareAt

/-- If one target cycle has no closed lift, no choice of degreewise sections
can satisfy the chain square. -/
theorem noChainSection_of_noClosedLift
    {dC : C₂ →+ C₁} {dD : D₂ →+ D₁}
    {q₂ : C₂ →+ D₂} {q₁ : C₁ →+ D₁}
    (z : D₂) (closed : dD z = 0)
    (noClosedLift : ∀ x : C₂, q₂ x = z → dC x ≠ 0) :
    ¬ Nonempty (ChainSection dC dD q₂ q₁) := by
  rintro ⟨sec⟩
  have lifted := chainSection_closedLift sec z closed
  exact noClosedLift (sec.s₂ z) lifted.1 lifted.2

/-- A release-preserving symmetry that exchanges two distinct sections makes
the first section non-invariant. -/
theorem movedSection_notInvariant
    (q : A →+ S) (σ τ : S →+ A) (e : A ≃+ A)
    (_preserves : q.comp e.toAddMonoidHom = q)
    (moved : e.toAddMonoidHom.comp σ = τ) (distinct : σ ≠ τ) :
    e.toAddMonoidHom.comp σ ≠ σ := by
  intro invariant
  apply distinct
  calc
    σ = e.toAddMonoidHom.comp σ := invariant.symm
    _ = τ := moved

end EnvLean.ChainSplitObstructions
