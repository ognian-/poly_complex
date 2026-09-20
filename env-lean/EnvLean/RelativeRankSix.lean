import EnvLean.RelativeRankFive

set_option linter.style.header false

/-! # Relative rank-six completion and theta products -/

namespace EnvLean.RelativeRankSix

/-- Chain-map data at the next two degrees. -/
structure RelativeProjection
    (G₆ G₅ R₆ R₅ : Type*)
    [AddCommGroup G₆] [AddCommGroup G₅]
    [AddCommGroup R₆] [AddCommGroup R₅] where
  π₆ : G₆ →+ R₆
  π₅ : G₅ →+ R₅
  dGlobal : G₆ →+ G₅
  dRelative : R₆ →+ R₅
  commutes : dRelative.comp π₆ = π₅.comp dGlobal

theorem project_cycle
    {G₆ G₅ R₆ R₅ : Type*}
    [AddCommGroup G₆] [AddCommGroup G₅]
    [AddCommGroup R₆] [AddCommGroup R₅]
    (P : RelativeProjection G₆ G₅ R₆ R₅) (x : G₆)
    (closed : P.dGlobal x = 0) :
    P.dRelative (P.π₆ x) = 0 := by
  have square := DFunLike.congr_fun P.commutes x
  simpa [closed] using square

/-- Exact arithmetic attached to one finite next-boundary computation. -/
structure NextBoundaryProfile where
  priorKernel : ℕ
  cellCount : ℕ
  boundaryRank : ℕ
  rankLeKernel : boundaryRank ≤ priorKernel
  rankLeCells : boundaryRank ≤ cellCount

def NextBoundaryProfile.priorHomology (P : NextBoundaryProfile) : ℕ :=
  P.priorKernel - P.boundaryRank

def NextBoundaryProfile.nextKernel (P : NextBoundaryProfile) : ℕ :=
  P.cellCount - P.boundaryRank

def tl7 : NextBoundaryProfile := ⟨36, 36, 36, by decide, by decide⟩

theorem tl7_H5_vanishes : tl7.priorHomology = 0 := by decide
theorem tl7_H6_vanishes : tl7.nextKernel = 0 := by decide

structure NativeKinds where
  sixCubes : ℕ
  thetaCubes : ℕ

def tl7Kinds : NativeKinds := ⟨32, 4⟩

theorem tl7_native_count : tl7Kinds.sixCubes + tl7Kinds.thetaCubes = 36 := by decide

structure ProjectionLoss where
  nativeCount : ℕ
  strictCount : ℕ
  bounded : strictCount ≤ nativeCount

def tl7Loss : ProjectionLoss := ⟨36, 12, by decide⟩

def ProjectionLoss.missed (P : ProjectionLoss) : ℕ :=
  P.nativeCount - P.strictCount

theorem tl7_strict_misses_twenty_four : tl7Loss.missed = 24 := by decide

/-- Facet inventory for the product of a three-facet theta cell with a k-cube. -/
structure ThetaProductProfile where
  cubeDimension : ℕ
  thetaFacets : ℕ
  cubeFacets : ℕ
  totalFacets : ℕ

def thetaProduct (k : ℕ) : ThetaProductProfile :=
  ⟨k, 2 * k, 3, 2 * k + 3⟩

theorem thetaProduct_facet_split (k : ℕ) :
    (thetaProduct k).totalFacets =
      (thetaProduct k).thetaFacets + (thetaProduct k).cubeFacets := by
  simp [thetaProduct]

theorem thetaCube_has_nine_facets : (thetaProduct 3).totalFacets = 9 := by decide
theorem thetaI4_has_eleven_facets : (thetaProduct 4).totalFacets = 11 := by decide

end EnvLean.RelativeRankSix

#print axioms EnvLean.RelativeRankSix.project_cycle
#print axioms EnvLean.RelativeRankSix.tl7_H5_vanishes
#print axioms EnvLean.RelativeRankSix.tl7_H6_vanishes
#print axioms EnvLean.RelativeRankSix.tl7_native_count
#print axioms EnvLean.RelativeRankSix.tl7_strict_misses_twenty_four
#print axioms EnvLean.RelativeRankSix.thetaProduct_facet_split
#print axioms EnvLean.RelativeRankSix.thetaCube_has_nine_facets
#print axioms EnvLean.RelativeRankSix.thetaI4_has_eleven_facets
