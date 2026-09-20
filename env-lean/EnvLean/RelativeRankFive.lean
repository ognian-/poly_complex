import Mathlib

set_option linter.style.header false

/-! # Relative rank-five incidence -/

namespace EnvLean.RelativeRankFive

/-- A chain-map square from a global incidence carrier to a relative one. -/
structure RelativeProjection
    (G₄ G₃ R₄ R₃ : Type*)
    [AddCommGroup G₄] [AddCommGroup G₃]
    [AddCommGroup R₄] [AddCommGroup R₃] where
  π₄ : G₄ →+ R₄
  π₃ : G₃ →+ R₃
  dGlobal : G₄ →+ G₃
  dRelative : R₄ →+ R₃
  commutes : dRelative.comp π₄ = π₃.comp dGlobal

/-- A globally certified cycle remains closed after relative projection. -/
theorem project_cycle
    {G₄ G₃ R₄ R₃ : Type*}
    [AddCommGroup G₄] [AddCommGroup G₃]
    [AddCommGroup R₄] [AddCommGroup R₃]
    (P : RelativeProjection G₄ G₃ R₄ R₃) (x : G₄)
    (closed : P.dGlobal x = 0) :
    P.dRelative (P.π₄ x) = 0 := by
  have square := DFunLike.congr_fun P.commutes x
  simpa [closed] using square

/-- Deep means zero only after the global facet has been retained and projected. -/
def IsDeep
    {G₄ G₃ R₄ R₃ : Type*}
    [AddCommGroup G₄] [AddCommGroup G₃]
    [AddCommGroup R₄] [AddCommGroup R₃]
    (P : RelativeProjection G₄ G₃ R₄ R₃) (x : G₄) : Prop :=
  P.π₄ x = 0

theorem deep_projects_zero
    {G₄ G₃ R₄ R₃ : Type*}
    [AddCommGroup G₄] [AddCommGroup G₃]
    [AddCommGroup R₄] [AddCommGroup R₃]
    (P : RelativeProjection G₄ G₃ R₄ R₃) (x : G₄)
    (deep : IsDeep P x) : P.π₄ x = 0 :=
  deep

/-- Rank bookkeeping after adjoining an addressed higher boundary family. -/
structure HigherRankProfile where
  hBefore : ℕ
  cellCount : ℕ
  boundaryRank : ℕ
  imageBound : boundaryRank ≤ hBefore
  relationBound : boundaryRank ≤ cellCount

def HigherRankProfile.hAfter (P : HigherRankProfile) : ℕ :=
  P.hBefore - P.boundaryRank

def HigherRankProfile.hNext (P : HigherRankProfile) : ℕ :=
  P.cellCount - P.boundaryRank

def tl6 : HigherRankProfile := ⟨22, 14, 14, by decide, by decide⟩
def tl7 : HigherRankProfile := ⟨352, 376, 340, by decide, by decide⟩

theorem tl6_hAfter : tl6.hAfter = 8 := by decide
theorem tl6_hNext : tl6.hNext = 0 := by decide
theorem tl7_hAfter : tl7.hAfter = 12 := by decide
theorem tl7_hNext : tl7.hNext = 36 := by decide

/-- Strict survival before incidence is observably weaker than relative attachment. -/
structure ProjectionLoss where
  nativeCount : ℕ
  strictCount : ℕ
  bounded : strictCount ≤ nativeCount

def tl6Loss : ProjectionLoss := ⟨14, 0, by decide⟩
def tl7Loss : ProjectionLoss := ⟨376, 152, by decide⟩

def ProjectionLoss.missed (P : ProjectionLoss) : ℕ :=
  P.nativeCount - P.strictCount

theorem tl6_all_missed_by_strict : tl6Loss.missed = 14 := by decide
theorem tl7_strict_misses_224 : tl7Loss.missed = 224 := by decide

/-- The split facet-incidence counts of the theta--tetrahedron. -/
structure SplitShell where
  cubes : ℕ
  thetas : ℕ
  cubeEdges : ℕ
  thetaEdges : ℕ
  mixedEdges : ℕ

def thetaTetrahedron : SplitShell := ⟨4, 4, 6, 0, 12⟩

theorem thetaTetrahedron_facets :
    thetaTetrahedron.cubes + thetaTetrahedron.thetas = 8 := by decide

theorem thetaTetrahedron_split_edges :
    thetaTetrahedron.cubeEdges + thetaTetrahedron.thetaEdges +
      thetaTetrahedron.mixedEdges = 18 := by decide

end EnvLean.RelativeRankFive

#print axioms EnvLean.RelativeRankFive.project_cycle
#print axioms EnvLean.RelativeRankFive.deep_projects_zero
#print axioms EnvLean.RelativeRankFive.tl6_hAfter
#print axioms EnvLean.RelativeRankFive.tl6_hNext
#print axioms EnvLean.RelativeRankFive.tl7_hAfter
#print axioms EnvLean.RelativeRankFive.tl7_hNext
#print axioms EnvLean.RelativeRankFive.tl6_all_missed_by_strict
#print axioms EnvLean.RelativeRankFive.tl7_strict_misses_224
#print axioms EnvLean.RelativeRankFive.thetaTetrahedron_facets
#print axioms EnvLean.RelativeRankFive.thetaTetrahedron_split_edges
