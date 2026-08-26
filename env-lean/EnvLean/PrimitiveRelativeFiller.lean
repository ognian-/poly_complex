import EnvLean.BoundedGlobularThreeCell
import Mathlib.LinearAlgebra.Isomorphisms

set_option linter.style.header false
set_option linter.checkUnivs false

/-!
# Primitive relative fillers over the integers

This file isolates the integral chain-level statement behind the bounded
Work-123 three-cell.  A base two-skeleton has boundary `d₂`.  A completion
adds relative three- and four-chains with boundaries `d₃` and `d₄`.
Under the canonical cellular identifications

* `H₂(base) = ker d₂`, because the base has no three-cells; and
* `H₃(completion, base) = R₃ / range d₄`, because the relative
  degree-two group is zero,

the connecting homomorphism is induced by `d₃` and sends `[r]` to `d₃ r`.
If the two displayed chain positions are exact, this connecting map is an
integral linear equivalence.

The Work-123 specialization uses its exact `21 x 9` boundary matrix and its
one oriented primitive shell.  No global native coherence, semantic Cech
completion, or unrestricted cell-attachment theorem is asserted here.
-/

namespace EnvLean.PrimitiveRelativeFiller

universe u₁ u₂ u₃ u₄

/-! ## A two-skeleton and its relative completion -/

/--
The part of an integral cellular pair needed in degrees one through four.

`C₂ → C₁` is the base two-skeleton.  `R₄ → R₃` is the relative
part of the completion, and `d₃` records the attaching boundaries in the
base.  The two equations are the literal chain-complex conditions.
-/
structure TwoSkeletonCompletion
    (C₂ : Type u₂) (C₁ : Type u₁)
    (R₃ : Type u₃) (R₄ : Type u₄)
    [AddCommGroup C₂] [AddCommGroup C₁]
    [AddCommGroup R₃] [AddCommGroup R₄] where
  d₂ : C₂ →ₗ[ℤ] C₁
  d₃ : R₃ →ₗ[ℤ] C₂
  d₄ : R₄ →ₗ[ℤ] R₃
  d₂_d₃ : d₂.comp d₃ = 0
  d₃_d₄ : d₃.comp d₄ = 0

namespace TwoSkeletonCompletion

variable {C₂ : Type u₂} {C₁ : Type u₁}
  {R₃ : Type u₃} {R₄ : Type u₄}
  [AddCommGroup C₂] [AddCommGroup C₁]
  [AddCommGroup R₃] [AddCommGroup R₄]
  (completion : TwoSkeletonCompletion C₂ C₁ R₃ R₄)

/-- Degree-two homology of the base, canonically identified with its cycles. -/
abbrev BaseH2 := LinearMap.ker completion.d₂

/-- Degree-three relative homology of the completion over its two-skeleton. -/
abbrev RelativeH3 := R₃ ⧸ LinearMap.range completion.d₄

/-- The attaching boundary regarded as a map into base two-cycles. -/
def boundaryToCycles : R₃ →ₗ[ℤ] completion.BaseH2 :=
  completion.d₃.codRestrict (LinearMap.ker completion.d₂) fun chain => by
    have square := LinearMap.congr_fun completion.d₂_d₃ chain
    simpa using square

@[simp] theorem boundaryToCycles_apply_coe (chain : R₃) :
    ((completion.boundaryToCycles chain : completion.BaseH2) : C₂) =
      completion.d₃ chain :=
  rfl

/-- A relative four-boundary has zero attaching two-cycle. -/
theorem boundaryToCycles_d₄ (chain : R₄) :
    completion.boundaryToCycles (completion.d₄ chain) = 0 := by
  apply Subtype.ext
  have square := LinearMap.congr_fun completion.d₃_d₄ chain
  simpa using square

/-- The relative four-boundaries lie in the kernel of the attaching map. -/
theorem range_d₄_le_ker_boundaryToCycles :
    LinearMap.range completion.d₄ ≤
      LinearMap.ker completion.boundaryToCycles := by
  rintro _ ⟨chain, rfl⟩
  exact completion.boundaryToCycles_d₄ chain

/--
The integral connecting homomorphism
`H₃(completion, base) → H₂(base)` in the canonical two-skeleton model.
-/
def connecting : completion.RelativeH3 →ₗ[ℤ] completion.BaseH2 :=
  (LinearMap.range completion.d₄).liftQ completion.boundaryToCycles
    completion.range_d₄_le_ker_boundaryToCycles

/-- The connecting homomorphism sends a relative representative to its
oriented attaching boundary. -/
@[simp] theorem connecting_mk (chain : R₃) :
    completion.connecting
        ((LinearMap.range completion.d₄).mkQ chain) =
      completion.boundaryToCycles chain :=
  rfl

/-- The subtype-valued attaching map has the same kernel as `d₃`. -/
theorem ker_boundaryToCycles :
    LinearMap.ker completion.boundaryToCycles =
      LinearMap.ker completion.d₃ := by
  ext chain
  constructor
  · intro boundaryZero
    have coerced := congrArg Subtype.val boundaryZero
    simpa using coerced
  · intro boundaryZero
    apply Subtype.ext
    simpa using boundaryZero

/-- Exactness at the new three-chains: every zero attaching combination is
the boundary of a relative four-chain. -/
def ExactAtThree : Prop :=
  LinearMap.ker completion.d₃ = LinearMap.range completion.d₄

/-- Every base two-cycle is an attaching boundary. -/
def FillsBaseH2 : Prop :=
  LinearMap.range completion.d₃ = LinearMap.ker completion.d₂

/-- Exactness `ker d₃ = range d₄` among the newly attached chains makes the
relative connecting homomorphism injective.  This is not the assertion that
the relative group `R₃ / range d₄` vanishes. -/
theorem connecting_injective_of_exactAtThree
    (exact : completion.ExactAtThree) :
    Function.Injective completion.connecting := by
  rw [← LinearMap.ker_eq_bot]
  unfold connecting
  apply Submodule.ker_liftQ_eq_bot
  rw [completion.ker_boundaryToCycles, exact]

/-- Filling every base two-cycle makes the connecting homomorphism surjective. -/
theorem boundaryToCycles_surjective_of_fillsBaseH2
    (fills : completion.FillsBaseH2) :
    Function.Surjective completion.boundaryToCycles := by
  intro cycle
  have cycleInRange : (cycle : C₂) ∈ LinearMap.range completion.d₃ := by
    rw [fills]
    exact cycle.property
  rcases cycleInRange with ⟨chain, equality⟩
  refine ⟨chain, ?_⟩
  apply Subtype.ext
  exact equality

/-- Filling every base two-cycle makes the relative connecting map surjective. -/
theorem connecting_surjective_of_fillsBaseH2
    (fills : completion.FillsBaseH2) :
    Function.Surjective completion.connecting := by
  intro cycle
  rcases completion.boundaryToCycles_surjective_of_fillsBaseH2 fills cycle with
    ⟨chain, rfl⟩
  exact ⟨(LinearMap.range completion.d₄).mkQ chain, rfl⟩

/-- The two exactness equations identify relative degree three with the
primitive absolute degree-two classes of the base. -/
noncomputable def connectingEquiv
    (exact : completion.ExactAtThree)
    (fills : completion.FillsBaseH2) :
    completion.RelativeH3 ≃ₗ[ℤ] completion.BaseH2 :=
  LinearEquiv.ofBijective completion.connecting
    ⟨completion.connecting_injective_of_exactAtThree exact,
      completion.connecting_surjective_of_fillsBaseH2 fills⟩

@[simp] theorem connectingEquiv_apply
    (exact : completion.ExactAtThree)
    (fills : completion.FillsBaseH2)
    (relativeClass : completion.RelativeH3) :
    completion.connectingEquiv exact fills relativeClass =
      completion.connecting relativeClass :=
  rfl

end TwoSkeletonCompletion

/-! ## The exact Work-123 rank-one specialization -/

open EnvLean.BoundedGlobularThreeCell

/-- The Work-123 degree-two boundary, bundled additively. -/
def work123D2AddHom : Work123TwoChains →+ Work123OneChains where
  toFun := work123D2
  map_zero' := by
    funext edge
    simp [work123D2]
  map_add' left right := by
    funext edge
    simp [work123D2, mul_add, Finset.sum_add_distrib]

/-- The Work-123 degree-two boundary as an integral linear map. -/
def work123D2Linear : Work123TwoChains →ₗ[ℤ] Work123OneChains :=
  work123D2AddHom.toIntLinearMap

@[simp] theorem work123D2Linear_apply (chain : Work123TwoChains) :
    work123D2Linear chain = work123D2 chain :=
  rfl

/-- The one Work-123 three-cell boundary, bundled additively. -/
def work123D3AddHom : ℤ →+ Work123TwoChains where
  toFun := work123D3
  map_zero' := work123_d3_zero
  map_add' := work123_d3_add

/-- The one Work-123 three-cell boundary as an integral linear map. -/
def work123D3Linear : ℤ →ₗ[ℤ] Work123TwoChains :=
  work123D3AddHom.toIntLinearMap

@[simp] theorem work123D3Linear_apply (coefficient : ℤ) :
    work123D3Linear coefficient = work123D3 coefficient :=
  rfl

/-- There are no relative four-cells in the bounded Work-123 attachment. -/
abbrev Work123FourChains := Fin 0 → ℤ

def work123D4Linear : Work123FourChains →ₗ[ℤ] ℤ := 0

/-- Work 123 as a literal one-three-cell completion of its fixed two-skeleton. -/
def work123Completion : TwoSkeletonCompletion
    Work123TwoChains Work123OneChains ℤ Work123FourChains where
  d₂ := work123D2Linear
  d₃ := work123D3Linear
  d₄ := work123D4Linear
  d₂_d₃ := by
    apply LinearMap.ext
    intro coefficient
    change work123D2 (work123D3 coefficient) = 0
    exact work123_d2_d3_zero coefficient
  d₃_d₄ := by
    apply LinearMap.ext
    intro chain
    simp [work123D4Linear]

abbrev Work123BaseH2 := work123Completion.BaseH2

abbrev Work123RelativeH3 := work123Completion.RelativeH3

/-- Work 123 is exact at its newly added three-chain group. -/
theorem work123_exactAtThree : work123Completion.ExactAtThree := by
  unfold TwoSkeletonCompletion.ExactAtThree
  rw [LinearMap.ker_eq_bot.mpr work123_d3_split_injective]
  simp [work123Completion, work123D4Linear]

/-- The single Work-123 attaching boundary spans every integral two-cycle. -/
theorem work123_fillsBaseH2 : work123Completion.FillsBaseH2 := by
  unfold TwoSkeletonCompletion.FillsBaseH2
  ext chain
  constructor
  · rintro ⟨coefficient, equality⟩
    rw [LinearMap.mem_ker]
    rw [← equality]
    exact work123_d2_d3_zero coefficient
  · intro boundaryZero
    rw [LinearMap.mem_ker] at boundaryZero
    rcases (work123_d2_eq_zero_iff_d3_multiple chain).mp boundaryZero with
      ⟨coefficient, equality⟩
    exact ⟨coefficient, equality.symm⟩

/-- The relative class of the positively oriented Work-123 three-cell. -/
def work123RelativeGenerator : Work123RelativeH3 :=
  (LinearMap.range work123Completion.d₄).mkQ 1

/-- The primitive signed Work-123 shell, regarded as a base homology class. -/
def work123PrimitiveCycle : Work123BaseH2 :=
  ⟨work123D3Generator, by
    change work123D2 work123D3Generator = 0
    have boundaryZero := work123_d2_d3_zero 1
    have oneBoundary : work123D3 1 = work123D3Generator := by
      funext face
      simp [work123D3]
    rw [oneBoundary] at boundaryZero
    exact boundaryZero⟩

/-- The connecting homomorphism sends the relative cell generator to the
named primitive absolute two-class, with the frozen Work-123 orientation. -/
@[simp] theorem work123_connecting_generator :
    work123Completion.connecting work123RelativeGenerator =
      work123PrimitiveCycle := by
  change work123Completion.connecting
      ((LinearMap.range work123Completion.d₄).mkQ 1) =
    work123PrimitiveCycle
  rw [TwoSkeletonCompletion.connecting_mk]
  apply Subtype.ext
  change work123D3 1 = work123D3Generator
  funext face
  simp [work123D3]

/-- The Work-123 connecting map is an integral linear equivalence. -/
noncomputable def work123ConnectingEquiv :
    Work123RelativeH3 ≃ₗ[ℤ] Work123BaseH2 :=
  work123Completion.connectingEquiv
    work123_exactAtThree work123_fillsBaseH2

@[simp] theorem work123ConnectingEquiv_generator :
    work123ConnectingEquiv work123RelativeGenerator =
      work123PrimitiveCycle := by
  exact work123_connecting_generator

/-! ## The degree-three mapping-cone sign -/

/--
The degree-three differential formula in the ordinary homological mapping
cone convention.  This is only the displayed degree, not a claim that the
given maps have already been packaged as a complete chain map.
-/
def mappingConeBoundaryAtThree
    {C₂ : Type u₂} {C₁ : Type u₁}
    {D₃ : Type u₃} {D₂ : Type u₄}
    [AddCommGroup C₂] [AddCommGroup C₁]
    [AddCommGroup D₃] [AddCommGroup D₂]
    (sourceBoundary : C₂ →ₗ[ℤ] C₁)
    (targetBoundary : D₃ →ₗ[ℤ] D₂)
    (comparison : C₂ →ₗ[ℤ] D₂)
    (chain : D₃ × C₂) : D₂ × C₁ :=
  (targetBoundary chain.1 + comparison chain.2,
    -sourceBoundary chain.2)

/-- A target filler of a compared source cycle gives the closed cone
representative `(filler, -cycle)`. -/
theorem mappingCone_filler_cycle
    {C₂ : Type u₂} {C₁ : Type u₁}
    {D₃ : Type u₃} {D₂ : Type u₄}
    [AddCommGroup C₂] [AddCommGroup C₁]
    [AddCommGroup D₃] [AddCommGroup D₂]
    (sourceBoundary : C₂ →ₗ[ℤ] C₁)
    (targetBoundary : D₃ →ₗ[ℤ] D₂)
    (comparison : C₂ →ₗ[ℤ] D₂)
    (cycle : C₂) (filler : D₃)
    (sourceClosed : sourceBoundary cycle = 0)
    (fills : targetBoundary filler = comparison cycle) :
    mappingConeBoundaryAtThree sourceBoundary targetBoundary comparison
        (filler, -cycle) = 0 := by
  apply Prod.ext
  · simp [mappingConeBoundaryAtThree, fills]
  · simp [mappingConeBoundaryAtThree, sourceClosed]

/-- With the connecting convention `-π₂`, the cone representative
`(filler,-cycle)` returns the positively oriented source cycle. -/
@[simp] theorem mappingCone_connecting_sign
    {C₂ : Type u₂} {D₃ : Type u₃}
    [AddCommGroup C₂] (filler : D₃) (cycle : C₂) :
    -((filler, -cycle) : D₃ × C₂).2 = cycle := by
  simp

end EnvLean.PrimitiveRelativeFiller

#print axioms EnvLean.PrimitiveRelativeFiller.TwoSkeletonCompletion.connecting_mk
#print axioms
  EnvLean.PrimitiveRelativeFiller.TwoSkeletonCompletion.connectingEquiv
#print axioms EnvLean.PrimitiveRelativeFiller.work123_connecting_generator
#print axioms EnvLean.PrimitiveRelativeFiller.work123ConnectingEquiv
#print axioms EnvLean.PrimitiveRelativeFiller.mappingCone_filler_cycle
