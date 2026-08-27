import EnvLean.TypedDefectLadder
import Mathlib.Tactic

set_option linter.style.header false
set_option linter.checkUnivs false

/-!
# Composable colored defect ladders

This file formalizes only the representative-level statements earned by the
Work-149 finite tower.  A morphism between two ladders sharing the same
neutral target induces maps between their literal kernels.  Chain-map
composition and connecting-defect naturality then follow from the supplied
commuting equations.  No homology long exact sequence, global adapter
category, or comparison 2-cell is constructed here.
-/

namespace EnvLean.ColoredP4Tower

open EnvLean.TypedDefectLadder

universe uF2 uF1 uF0 uC2 uC1 uC0 uN2 uN1 uN0

/-! ## Composition of supplied chain squares -/

/-- Two supplied one-degree chain squares compose.  This is equation
evidence; the theorem does not manufacture a square cell. -/
theorem composite_chain_square
    {F1 : Type uF1} {F0 : Type uF0}
    {C1 : Type uC1} {C0 : Type uC0}
    {N1 : Type uN1} {N0 : Type uN0}
    [AddCommGroup F1] [AddCommGroup F0]
    [AddCommGroup C1] [AddCommGroup C0]
    [AddCommGroup N1] [AddCommGroup N0]
    (fineD : F1 →+ F0) (coarseD : C1 →+ C0) (neutralD : N1 →+ N0)
    (fineToCoarse1 : F1 →+ C1) (fineToCoarse0 : F0 →+ C0)
    (coarseToNeutral1 : C1 →+ N1) (coarseToNeutral0 : C0 →+ N0)
    (fineSquare : ∀ value,
      fineToCoarse0 (fineD value) = coarseD (fineToCoarse1 value))
    (coarseSquare : ∀ value,
      coarseToNeutral0 (coarseD value) =
        neutralD (coarseToNeutral1 value))
    (value : F1) :
    (coarseToNeutral0.comp fineToCoarse0) (fineD value) =
      neutralD ((coarseToNeutral1.comp fineToCoarse1) value) := by
  simp only [AddMonoidHom.comp_apply]
  rw [fineSquare, coarseSquare]

/-! ## A map of ladders over one fixed neutral target -/

/-- A literal map from a fine source ladder to a coarse source ladder over
the identity map of the shared neutral target.  Every commuting equation is
supplied as data. -/
structure LadderMorphism
    {F2 : Type uF2} {F1 : Type uF1} {F0 : Type uF0}
    {C2 : Type uC2} {C1 : Type uC1} {C0 : Type uC0}
    {N2 : Type uN2} {N1 : Type uN1} {N0 : Type uN0}
    [AddCommGroup F2] [AddCommGroup F1] [AddCommGroup F0]
    [AddCommGroup C2] [AddCommGroup C1] [AddCommGroup C0]
    [AddCommGroup N2] [AddCommGroup N1] [AddCommGroup N0]
    (fine : Ladder F2 F1 F0 N2 N1 N0)
    (coarse : Ladder C2 C1 C0 N2 N1 N0) where
  map2 : F2 →+ C2
  map1 : F1 →+ C1
  map0 : F0 →+ C0
  commutesD2 : ∀ value,
    map1 (fine.sourceD2 value) = coarse.sourceD2 (map2 value)
  commutesD1 : ∀ value,
    map0 (fine.sourceD1 value) = coarse.sourceD1 (map1 value)
  commutesForget2 : ∀ value,
    coarse.forget2 (map2 value) = fine.forget2 value
  commutesForget1 : ∀ value,
    coarse.forget1 (map1 value) = fine.forget1 value
  commutesForget0 : ∀ value,
    coarse.forget0 (map0 value) = fine.forget0 value
  sameTargetD2 : ∀ value, coarse.targetD2 value = fine.targetD2 value
  sameTargetD1 : ∀ value, coarse.targetD1 value = fine.targetD1 value

namespace LadderMorphism

variable
    {F2 : Type uF2} {F1 : Type uF1} {F0 : Type uF0}
    {C2 : Type uC2} {C1 : Type uC1} {C0 : Type uC0}
    {N2 : Type uN2} {N1 : Type uN1} {N0 : Type uN0}
    [AddCommGroup F2] [AddCommGroup F1] [AddCommGroup F0]
    [AddCommGroup C2] [AddCommGroup C1] [AddCommGroup C0]
    [AddCommGroup N2] [AddCommGroup N1] [AddCommGroup N0]
    {fine : Ladder F2 F1 F0 N2 N1 N0}
    {coarse : Ladder C2 C1 C0 N2 N1 N0}
    (morphism : LadderMorphism fine coarse)

/-- The fine-to-coarse map restricts to the literal degree-two kernels. -/
def kernelTwoMap : fine.KernelTwo →+ coarse.KernelTwo where
  toFun value := ⟨morphism.map2 value.1, by
    change coarse.forget2 (morphism.map2 value.1) = 0
    rw [morphism.commutesForget2, value.property]⟩
  map_zero' := by
    apply Subtype.ext
    exact map_zero morphism.map2
  map_add' left right := by
    apply Subtype.ext
    exact map_add morphism.map2 left.1 right.1

/-- The fine-to-coarse map restricts to the literal degree-one kernels. -/
def kernelOneMap : fine.KernelOne →+ coarse.KernelOne where
  toFun value := ⟨morphism.map1 value.1, by
    change coarse.forget1 (morphism.map1 value.1) = 0
    rw [morphism.commutesForget1, value.property]⟩
  map_zero' := by
    apply Subtype.ext
    exact map_zero morphism.map1
  map_add' left right := by
    apply Subtype.ext
    exact map_add morphism.map1 left.1 right.1

/-- Kernel restriction still commutes with the induced kernel boundary. -/
theorem kernelBoundary_natural (value : fine.KernelTwo) :
    morphism.kernelOneMap (fine.kernelBoundary value) =
      coarse.kernelBoundary (morphism.kernelTwoMap value) := by
  apply Subtype.ext
  exact morphism.commutesD2 value.1

/-- A surjective degree-two source map induces a surjection between the
literal kernels because both ladders have the same neutral target. -/
theorem kernelTwoMap_surjective
    (mapSurjective : Function.Surjective morphism.map2) :
    Function.Surjective morphism.kernelTwoMap := by
  intro value
  obtain ⟨preimage, mapsToValue⟩ := mapSurjective value.1
  have preimageKernel : fine.forget2 preimage = 0 := by
    rw [← morphism.commutesForget2, mapsToValue, value.property]
  refine ⟨⟨preimage, preimageKernel⟩, ?_⟩
  apply Subtype.ext
  exact mapsToValue

/-- A surjective degree-one source map likewise induces a surjection between
the literal degree-one kernels. -/
theorem kernelOneMap_surjective
    (mapSurjective : Function.Surjective morphism.map1) :
    Function.Surjective morphism.kernelOneMap := by
  intro value
  obtain ⟨preimage, mapsToValue⟩ := mapSurjective value.1
  have preimageKernel : fine.forget1 preimage = 0 := by
    rw [← morphism.commutesForget1, mapsToValue, value.property]
  refine ⟨⟨preimage, preimageKernel⟩, ?_⟩
  apply Subtype.ext
  exact mapsToValue

/-- The kernel of the restricted map is exactly tested by the underlying
fine-to-coarse map; no extra condition is introduced by the subtype. -/
theorem kernelOneMap_eq_zero_iff (value : fine.KernelOne) :
    morphism.kernelOneMap value = 0 ↔ morphism.map1 value.1 = 0 := by
  constructor
  · intro equality
    exact congrArg Subtype.val equality
  · intro equality
    apply Subtype.ext
    exact equality

/-- The connecting representative is natural under a supplied ladder
morphism.  The equality follows from the source boundary square and the
declared compatibility of both forgetting maps. -/
theorem boundaryDefect_natural
    (target : N2) (fineLift : F2)
    (fineIsLift : fine.forget2 fineLift = target)
    (targetClosed : fine.targetD2 target = 0) :
    morphism.kernelOneMap
        (fine.boundaryDefect target fineLift fineIsLift targetClosed) =
      coarse.boundaryDefect target (morphism.map2 fineLift)
        (by rw [morphism.commutesForget2, fineIsLift])
        (by rw [morphism.sameTargetD2, targetClosed]) := by
  apply Subtype.ext
  exact morphism.commutesD2 fineLift

/-- Finite order of a representative can be transported along the induced
kernel map.  Nontriviality remains a separate hypothesis, as in Work 149's
executable Smith calculation. -/
theorem kernelOneMap_nsmul_zero
    (value : fine.KernelOne) (order : ℕ)
    (killed : order • value = 0) :
    order • morphism.kernelOneMap value = 0 := by
  rw [← map_nsmul, killed, map_zero]

end LadderMorphism

end EnvLean.ColoredP4Tower
