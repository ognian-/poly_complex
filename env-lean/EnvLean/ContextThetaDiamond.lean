import EnvLean.RelativeRankSix

set_option linter.style.header false

/-! # Contextual theta-diamond arithmetic -/

namespace EnvLean.ContextThetaDiamond

structure FacetProfile where
  thetaTransport : ℕ
  cubeSides : ℕ
  total : ℕ

def contextualDiamond : FacetProfile := ⟨4, 3, 7⟩

theorem contextualDiamond_split :
    contextualDiamond.total = contextualDiamond.thetaTransport + contextualDiamond.cubeSides := by
  decide

structure ResidualProfile where
  oldRank : ℕ
  constructorRank : ℕ
  newRank : ℕ

def tl7Residual : ResidualProfile := ⟨12, 5, 7⟩

theorem tl7_rank_reduction :
    tl7Residual.oldRank - tl7Residual.constructorRank = tl7Residual.newRank := by
  decide

structure H4Strata where
  native : ℕ
  globalCandidate : ℕ
  relativeOnly : ℕ

def tl7Strata : H4Strata := ⟨5, 4, 3⟩

theorem strata_partition :
    tl7Strata.native + tl7Strata.globalCandidate + tl7Strata.relativeOnly = 12 := by
  decide

def productFacetCount (base k : ℕ) : ℕ := base + 2 * k

theorem contextual_product_count (k : ℕ) :
    productFacetCount contextualDiamond.total k = 2 * k + 7 := by
  simp [productFacetCount, contextualDiamond, Nat.add_comm]

theorem theta_product_count (k : ℕ) :
    productFacetCount 3 k = 2 * k + 3 := by
  simp [productFacetCount, Nat.add_comm]

inductive FillerAuthority where
  | relativeCycle
  | globalShell
  | nativeConstructor
  deriving DecidableEq, Repr

theorem globalShell_ne_native :
    FillerAuthority.globalShell ≠ .nativeConstructor := by decide

end EnvLean.ContextThetaDiamond

#print axioms EnvLean.ContextThetaDiamond.contextualDiamond_split
#print axioms EnvLean.ContextThetaDiamond.tl7_rank_reduction
#print axioms EnvLean.ContextThetaDiamond.strata_partition
#print axioms EnvLean.ContextThetaDiamond.contextual_product_count
#print axioms EnvLean.ContextThetaDiamond.theta_product_count
#print axioms EnvLean.ContextThetaDiamond.globalShell_ne_native
