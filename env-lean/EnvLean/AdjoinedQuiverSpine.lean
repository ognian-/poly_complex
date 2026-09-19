import EnvLean.RootedPathCertificate
import EnvLean.CommonSpineComparison

set_option linter.style.header false

/-!
# Adjoining addressed graph relations along a certified common spine

Two relation systems often share an addressed common graph but have different
extra edges.  Their edge occurrence types are represented by sums, so the
common sector is retained literally.  Every extra edge is sent to the chosen
rooted common path between its endpoints.  This supplies the retraction and
chain-map data required by `CommonSpineComparison` without identifying either
full relation system with the common graph.
-/

namespace EnvLean.AdjoinedQuiverSpine

open EnvLean.FiniteGraphChain
open EnvLean.RootedPathCertificate
open EnvLean.CommonSpineComparison

universe uK uV uC uE uF

variable {K : Type uK} [Field K]
variable {Vertex : Type uV} {CommonEdge : Type uC}
variable {ExtraEdge : Type uE} {OtherExtraEdge : Type uF}

/-- Adjoin an addressed family of extra edges to a common quiver. -/
def adjoin (common : FiniteQuiver Vertex CommonEdge)
    (extra : FiniteQuiver Vertex ExtraEdge) :
    FiniteQuiver Vertex (CommonEdge ⊕ ExtraEdge) where
  src
    | .inl edge => common.src edge
    | .inr edge => extra.src edge
  tgt
    | .inl edge => common.tgt edge
    | .inr edge => extra.tgt edge

/-- Literal inclusion of common edge occurrences. -/
noncomputable def includeCommon :
    Chains (K := K) CommonEdge →ₗ[K]
      Chains (K := K) (CommonEdge ⊕ ExtraEdge) :=
  Finsupp.lift (Chains (K := K) (CommonEdge ⊕ ExtraEdge)) K CommonEdge
    fun edge => Finsupp.single (.inl edge) 1

@[simp] theorem includeCommon_single (edge : CommonEdge) (coefficient : K) :
    includeCommon (K := K) (ExtraEdge := ExtraEdge)
        (Finsupp.single edge coefficient) =
      Finsupp.single (.inl edge) coefficient := by
  simp [includeCommon]

/-- Replace every extra edge by the difference of its two rooted common
paths; retain every common edge occurrence literally. -/
noncomputable def replaceExtra
    {common : FiniteQuiver Vertex CommonEdge}
    (paths : RootedPathData (K := K) common)
    (extra : FiniteQuiver Vertex ExtraEdge) :
    Chains (K := K) (CommonEdge ⊕ ExtraEdge) →ₗ[K]
      Chains (K := K) CommonEdge :=
  Finsupp.lift (Chains (K := K) CommonEdge) K (CommonEdge ⊕ ExtraEdge)
    fun edge => match edge with
      | .inl commonEdge => Finsupp.single commonEdge 1
      | .inr extraEdge =>
          paths.path (extra.tgt extraEdge) - paths.path (extra.src extraEdge)

@[simp] theorem replaceExtra_single_common
    {common : FiniteQuiver Vertex CommonEdge}
    (paths : RootedPathData (K := K) common)
    (extra : FiniteQuiver Vertex ExtraEdge)
    (edge : CommonEdge) (coefficient : K) :
    replaceExtra paths extra (Finsupp.single (.inl edge) coefficient) =
      Finsupp.single edge coefficient := by
  simp [replaceExtra]

@[simp] theorem replaceExtra_single_extra
    {common : FiniteQuiver Vertex CommonEdge}
    (paths : RootedPathData (K := K) common)
    (extra : FiniteQuiver Vertex ExtraEdge)
    (edge : ExtraEdge) (coefficient : K) :
    replaceExtra paths extra (Finsupp.single (.inr edge) coefficient) =
      coefficient •
        (paths.path (extra.tgt edge) - paths.path (extra.src edge)) := by
  simp [replaceExtra]

/-- Common-edge inclusion commutes with incidence boundaries. -/
theorem boundary_includeCommon
    (common : FiniteQuiver Vertex CommonEdge)
    (extra : FiniteQuiver Vertex ExtraEdge)
    (chain : Chains (K := K) CommonEdge) :
    boundary (K := K) (adjoin common extra)
        (includeCommon (K := K) (ExtraEdge := ExtraEdge) chain) =
      boundary (K := K) common chain := by
  induction chain using Finsupp.induction with
  | zero => simp
  | single_add edge coefficient rest edge_not_mem coefficient_ne_zero inductionHypothesis =>
      rw [map_add, map_add, map_add, inductionHypothesis]
      simp [adjoin, boundary_single]

/-- Edge replacement has exactly the same vertex boundary as the adjoined
edge chain. -/
theorem boundary_replaceExtra
    (common : FiniteQuiver Vertex CommonEdge)
    (paths : RootedPathData (K := K) common)
    (extra : FiniteQuiver Vertex ExtraEdge)
    (chain : Chains (K := K) (CommonEdge ⊕ ExtraEdge)) :
    boundary (K := K) common (replaceExtra paths extra chain) =
      boundary (K := K) (adjoin common extra) chain := by
  induction chain using Finsupp.induction with
  | zero => simp
  | single_add edge coefficient rest edge_not_mem coefficient_ne_zero inductionHypothesis =>
      rw [map_add, map_add, map_add, inductionHypothesis]
      cases edge with
      | inl commonEdge =>
          simp [adjoin, boundary_single]
      | inr extraEdge =>
          rw [replaceExtra_single_extra, map_smul, map_sub,
            paths.boundary_path, paths.boundary_path]
          simp only [smul_sub, Finsupp.smul_single, smul_eq_mul, mul_one,
            adjoin, boundary_single]
          module

/-- Replacing after literal inclusion is the identity. -/
theorem replaceExtra_includeCommon
    {common : FiniteQuiver Vertex CommonEdge}
    (paths : RootedPathData (K := K) common)
    (extra : FiniteQuiver Vertex ExtraEdge) :
    (replaceExtra paths extra).comp
        (includeCommon (K := K) (ExtraEdge := ExtraEdge)) = LinearMap.id := by
  apply Finsupp.lhom_ext
  intro edge coefficient
  simp [LinearMap.comp_apply]

/-- Literal common-edge inclusion is injective; the replacement map is an
explicit left inverse. -/
theorem includeCommon_injective
    {common : FiniteQuiver Vertex CommonEdge}
    (paths : RootedPathData (K := K) common)
    (extra : FiniteQuiver Vertex ExtraEdge) :
    Function.Injective
      (includeCommon (K := K) (CommonEdge := CommonEdge)
        (ExtraEdge := ExtraEdge)) := by
  intro left right equality
  have congruence := congrArg (replaceExtra paths extra) equality
  have leftInverse := LinearMap.congr_fun
    (replaceExtra_includeCommon paths extra) left
  have rightInverse := LinearMap.congr_fun
    (replaceExtra_includeCommon paths extra) right
  simp only [LinearMap.comp_apply, LinearMap.id_apply] at leftInverse rightInverse
  exact leftInverse.symm.trans (congruence.trans rightInverse)

/-- Rooted paths in the common graph remain rooted paths in every adjoined
graph. -/
noncomputable def adjoinedRootedPaths
    {common : FiniteQuiver Vertex CommonEdge}
    (paths : RootedPathData (K := K) common)
    (extra : FiniteQuiver Vertex ExtraEdge) :
    RootedPathData (K := K) (adjoin common extra) where
  root := paths.root
  path vertex := includeCommon (K := K) (ExtraEdge := ExtraEdge)
    (paths.path vertex)
  boundary_path vertex := by
    rw [boundary_includeCommon, paths.boundary_path]

/-- Two graph extensions of one rooted common graph form a certified common
spine. -/
noncomputable def spine
    {common : FiniteQuiver Vertex CommonEdge}
    (paths : RootedPathData (K := K) common)
    (extra : FiniteQuiver Vertex ExtraEdge)
    (otherExtra : FiniteQuiver Vertex OtherExtraEdge) :
    SpineComparison
      (boundary (K := K) common)
      (boundary (K := K) (adjoin common extra))
      (boundary (K := K) (adjoin common otherExtra)) where
  commonToSource := includeCommon
  commonToTarget := includeCommon
  sourceToCommon := replaceExtra paths extra
  commonToSource_chain := by
    apply LinearMap.ext
    intro chain
    exact boundary_includeCommon common extra chain
  commonToTarget_chain := by
    apply LinearMap.ext
    intro chain
    exact boundary_includeCommon common otherExtra chain
  sourceToCommon_chain := by
    apply LinearMap.ext
    intro chain
    exact boundary_replaceExtra common paths extra chain
  retractsCommon := replaceExtra_includeCommon paths extra
  commonToTarget_injective := includeCommon_injective paths otherExtra

end EnvLean.AdjoinedQuiverSpine
