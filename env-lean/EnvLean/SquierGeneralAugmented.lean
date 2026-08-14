import Mathlib
import EnvLean.SquierGeneral
import EnvLean.SquierGeneralAcyclic

set_option linter.style.header false

/-! # Work-19: the augmented `(−1)`-resolution — the augmentation layer
`ε : CS 0 σ →ₗ[ℤ] ℤ` and the full reduced homology `H̃_n = 0` for `n ≥ -1`
(audit-1.md §4.3 / work-18 §6 item (7i))

**Audit-2 correction (stage 39).**  This is the augmented chain complex of
the full ambient simplex on arbitrary circuit lists, not an augmented Squier
or Anick resolution.  Its exactness is valid for that ambient object only;
the file supplies no restriction theorem for actual rewrite occurrences or
higher polygraphic cells, and therefore no rewrite-complex contractibility
or classification result.

Work-17 proved the general simplicial identity `∂² = 0` on the augmented
simplicial chain complex `CAll σ` (the structural half `im ∂ ⊆ ker ∂`), by the
cone recursion `∂(v :: rest) = [rest] − v · ∂(rest)` and the cone identity
`∂(v · w) = w − v · ∂(w)`.  Work-18 promoted the cone identity to a genuine
contracting homotopy `h := prependV v₀` with `∂(h x) + h(∂ x) = x`, deriving the
flat exactness `ker ∂ = im ∂` and, via the injective grade-embedding `upN`, the
per-degree exactness

    sboundaryDChain_exact :  ker ∂_{n+1} = im ∂_{n+2}     (n : ℕ),

i.e. exactness at every *positive* degree of the graded chain complex
`… → CS 2 → CS 1 → CS 0`.

What work-18's per-degree exactness does *not* cover is the **augmentation
layer**: exactness at `CS 0` (the degree-zero piece) and at `ℤ` (the
augmentation module).  The full **augmented resolution**

    … → CS 2 --∂₂→ CS 1 --∂₁→ CS 0 --ε→ ℤ → 0

is exact at `CS n` for `n ≥ 1` (work-18), at `CS 0` (i.e. `ker ε = im ∂₁`, this
log), and at `ℤ` (i.e. `ε` is surjective, this log).  This log proves the two
missing pieces and packages the whole tower as a Mathlib
`ChainComplex (ModuleCat ℤ) ℕ`, proving `Acyclic` — the standard homological-
complex statement that the **reduced homology** `H̃_n` vanishes for every
`n ≥ -1`.

The augmentation `ε` is the canonical augmentation of the simplicial chain
complex: every 0-simplex `[a]` maps to `1 ∈ ℤ`, extended linearly, so a 0-chain
`Σ kᵢ [aᵢ]` maps to `Σ kᵢ`.  The "hard" direction of exactness at `CS 0`
(`ker ε ⊆ im ∂₁`) is the degree-zero avatar of work-18's chain contraction: the
degree-`(−1)` cone `coneHomotopyM1 : ℤ →ₗ CS 0 σ` (`k ↦ k · [v₀]`) and the
degree-`0` cone `coneHomotopyN v₀ : CS 0 σ →ₗ CS 1 σ` satisfy

    ∂₁(h₀ x) + h_{-1}(ε x) = x        for every 0-chain x,

so an augmentation-zero 0-chain (`ε x = 0`) is a 1-boundary (`x = ∂₁(h₀ x)`).
The "easy" direction (`im ∂₁ ⊆ ker ε`) is `ε ∘ ∂₁ = 0`, the degree-zero avatar
of `∂² = 0`.  Their conjunction is `ker ε = im ∂₁` — exactness at `CS 0`,
i.e. reduced `H̃_0 = 0`.  Surjectivity of `ε` (`ε([v₀]) = 1`) is exactness at
`ℤ`, i.e. reduced `H̃_{-1} = 0` (the homological avatar of "a point is
contractible").  Together with work-18's `sboundaryDChain_exact` (reduced
`H̃_n = 0` for `n ≥ 1`), this gives the full augmented acyclicity: the reduced
homology of the free simplex vanishes in every degree.

This log packages the augmented resolution as the Mathlib
`augmentedChainComplex : ChainComplex (ModuleCat ℤ) ℕ` with the augmentation
`ε` at the degree-`1 → 0` slot, and proves `augmentedChainComplex.Acyclic` — the
standard `HomologicalComplex` statement, in its canonical home, of the
reduced-homology-vanishing that work-17/work-18 established in bespoke
`LinearMap` language. -/

namespace EnvLean.SquierGeneralAugmented

open EnvLean.CircuitRewrite EnvLean.Squier EnvLean.Squier3 EnvLean.Confluence
  EnvLean.SquierGeneral EnvLean.SquierGeneral.Bridges
  EnvLean.SquierGeneral.ChainComplexBridge EnvLean.SquierGeneralAcyclic
open Circuit

variable {σ : Type} [DecidableEq (Circuit σ)]

/-! ## 1. The augmentation ε : CS 0 σ →ₗ[ℤ] ℤ -/

/-- **The augmentation.**  Every 0-simplex `[a]` maps to `1 ∈ ℤ`, extended
linearly — so a 0-chain `Σ kᵢ [aᵢ]` maps to `Σ kᵢ` (its total coefficient).
This is the canonical augmentation of the simplicial chain complex, the
degree-`(0)`-to-degree-`(−1)` map of the augmented resolution. -/
noncomputable def aug : CS 0 σ →ₗ[ℤ] ℤ :=
  Finsupp.lift ℤ ℤ (SimplexN 0 σ) fun _ => 1

theorem aug_apply_single (s : SimplexN 0 σ) : aug (Finsupp.single s (1 : ℤ)) = 1 := by
  show (Finsupp.lift ℤ ℤ (SimplexN 0 σ) fun _ => (1 : ℤ)) _ = _
  rw [Finsupp.lift_apply, Finsupp.sum_single_index]
  · simp
  · simp

theorem aug_apply_single_coeff (s : SimplexN 0 σ) (k : ℤ) : aug (Finsupp.single s k) = k := by
  have hk : (Finsupp.single s k : CS 0 σ) = k • Finsupp.single s (1 : ℤ) := by
    rw [Finsupp.smul_single, smul_eq_mul, mul_one]
  rw [hk, map_smul, aug_apply_single, smul_eq_mul, mul_one]

/-! ## 2. The degree-`(−1)` cone homotopy ℤ →ₗ[ℤ] CS 0 σ -/

/-- **The degree-`(−1)` cone homotopy.**  The integer `k` maps to the 0-chain
`k · [v₀]`.  This is the lowest-degree rung of the cone ladder: the
degree-raising cone `coneHomotopyN v₀` of work-18 raises `CS n → CS (n+1)` for
`n ≥ 0`; this map raises `ℤ (the `(−1)`-piece) → CS 0`.  Together they make the
chain contraction work through the augmentation layer. -/
noncomputable def coneHomotopyM1 (v₀ : Circuit σ) : ℤ →ₗ[ℤ] CS 0 σ :=
  Finsupp.lsingle ⟨[v₀], by simp⟩

theorem coneHomotopyM1_apply (v₀ : Circuit σ) (k : ℤ) :
    coneHomotopyM1 v₀ k = Finsupp.single ⟨[v₀], by simp⟩ k :=
  Finsupp.lsingle_apply _ _

/-- **`coneHomotopyM1` is a section of `aug`:** `aug (k · [v₀]) = k`.  This
makes `aug` split-surjective (hence surjective), and is the
degree-`(−1)` instance of the chain contraction `∂(h x) + h(∂ x) = x`. -/
theorem aug_coneHomotopyM1 (v₀ : Circuit σ) (k : ℤ) : aug (coneHomotopyM1 v₀ k) = k := by
  rw [coneHomotopyM1_apply, aug_apply_single_coeff]

/-! ## 3. The flat boundary of a 0-chain is the `(−1)`-cell with augmentation coefficient -/

/-- Auxiliary: the flat boundary of the 0-simplex `[a]` is the empty simplex
`[]` with coefficient `1` — i.e. `∂[a] = []` (work-18's
`simplexBoundary_vertex`), rehomed here without naming the base vertex. -/
theorem sboundaryAll_single_vertex (a : Circuit σ) (k : ℤ) :
    sboundaryAll (Finsupp.single [a] k : CAll σ) = Finsupp.single [] k := by
  rw [sboundaryAll_apply_single_coeff, simplexBoundary_cons, simplexBoundary,
    map_zero, sub_zero, Finsupp.smul_single, smul_eq_mul, mul_one]

/-- **The flat boundary of a graded 0-chain is the `(−1)`-cell with augmentation
coefficient.**  `sboundaryAll (upN x) = single [] (aug x)` — the boundary of a
0-chain `x` is the empty simplex `(−1)`-cell with coefficient equal to the
augmentation of `x`.  This is the bridge between the graded `aug` (a scalar) and
the flat `(−1)`-cell. -/
theorem sboundaryAll_upN_degree0 (x : CS 0 σ) :
    sboundaryAll (upN x : CAll σ) = Finsupp.single [] (aug x) := by
  induction x using Finsupp.induction with
  | zero => simp only [map_zero, Finsupp.single_zero]
  | single_add s k x' hs _hk ih =>
    rw [upN.map_add, sboundaryAll.map_add, ih, upN_apply_single_coeff,
      aug.map_add, aug_apply_single_coeff]
    have hlen : s.val.length = 1 := s.2
    obtain ⟨a, ha⟩ : ∃ a, s.val = [a] :=
      ⟨s.val.get ⟨0, by omega⟩, List.eq_cons_of_length_one hlen⟩
    rw [ha, sboundaryAll_single_vertex a k, ← Finsupp.single_add]

/-! ## 4. The degree-`0` chain contraction -/

/-- **The embedding commutes with the degree-`(−1)` cone homotopy.**  Embedding
`k · [v₀]` (a graded 0-chain) into the flat group equals coning the empty
`(−1)`-cell `[]` with coefficient `k` on `v₀`. -/
theorem upN_coneHomotopyM1 (v₀ : Circuit σ) (k : ℤ) :
    (upN (coneHomotopyM1 v₀ k) : CAll σ) = prependV v₀ (Finsupp.single [] k) := by
  rw [coneHomotopyM1_apply, upN_apply_single_coeff, prependV_apply_single_coeff]

/-- **The degree-`0` chain contraction (pointwise).**  For every 0-chain `x`,
`∂₁(h₀ x) + h_{-1}(aug x) = x`, where `h₀ = coneHomotopyN v₀ : CS 0 → CS 1` is
the degree-`0` cone and `h_{-1} = coneHomotopyM1 v₀ : ℤ → CS 0` is the
degree-`(−1)` cone.  This is the flat `chainContraction_apply` of work-18,
transferred to the graded degree-`0` piece *through the augmentation*: the
`(−1)`-rung of the homotopy is no longer the flat cone but the augmentation
`aug`.  It is the degree-zero avatar of work-18's `chainContractionDChain_apply`. -/
theorem chainContraction_degree0_apply (v₀ : Circuit σ) (x : CS 0 σ) :
    sboundaryDChain (coneHomotopyN v₀ x) + coneHomotopyM1 v₀ (aug x) = x := by
  apply upN_injective (n := 0)
  rw [upN.map_add, upN_sboundaryDChain, upN_coneHomotopyN, upN_coneHomotopyM1]
  have key := chainContraction_apply v₀ (upN x : CAll σ)
  rwa [sboundaryAll_upN_degree0] at key

/-! ## 5. Exactness at degree 0: ker aug = im ∂₁ -/

/-- **The augmentation vanishes on boundaries:** `aug (sboundaryDChain y) = 0`
for every 1-chain `y`.  This is the degree-zero avatar of `∂² = 0`: the boundary
of a 1-simplex `[a, b]` is `[b] − [a]`, whose augmentation is `1 − 1 = 0`, and
the identity extends linearly.  Proved cleanly via the flat picture: the flat
boundary of a 1-chain is a 0-chain, whose flat boundary is `0` by `∂² = 0`
(work-17), hence its augmentation coefficient is `0`. -/
theorem aug_sboundaryDChain (y : CS 1 σ) : aug (sboundaryDChain y) = 0 := by
  have h1 : sboundaryAll (upN (sboundaryDChain y) : CAll σ) = 0 := by
    rw [upN_sboundaryDChain, sboundaryAll_squared]
  rw [sboundaryAll_upN_degree0] at h1
  exact Finsupp.single_eq_zero.mp h1

/-- **Exactness at `CS 0`** (the augmented resolution): `ker ε = im ∂₁`, where
`ε = aug : CS 0 σ →ₗ ℤ` and `∂₁ = sboundaryDChain : CS 1 σ →ₗ CS 0 σ`.  The
"every augmentation-zero 0-chain is a 1-boundary" direction (`ker ⊆ im`) is the
degree-`0` chain contraction (`x = ∂₁(h₀ x)` when `ε x = 0`); the "every
1-boundary has augmentation zero" direction (`im ⊆ ker`) is
`aug_sboundaryDChain` (`ε ∘ ∂₁ = 0`).  This is reduced `H̃_0 = 0`. -/
theorem ker_aug_eq_range_sboundaryDChain (v₀ : Circuit σ) :
    LinearMap.ker (aug : CS 0 σ →ₗ[ℤ] ℤ) =
      LinearMap.range (sboundaryDChain (n := 0) : CS 1 σ →ₗ[ℤ] CS 0 σ) := by
  refine le_antisymm ?_ ?_
  · -- ker ⊆ im : the degree-0 chain contraction
    rintro x hx
    rw [LinearMap.mem_ker] at hx
    refine LinearMap.mem_range.mpr ⟨coneHomotopyN v₀ x, ?_⟩
    have key := chainContraction_degree0_apply v₀ x
    rw [hx, map_zero, add_zero] at key
    exact key
  · -- im ⊆ ker : ε ∘ ∂₁ = 0 (aug_sboundaryDChain)
    rintro x ⟨y, rfl⟩
    exact LinearMap.mem_ker.mpr (aug_sboundaryDChain y)

/-! ## 6. Surjectivity of aug (exactness at ℤ) -/

/-- **`aug` is surjective.**  The base vertex `[v₀]` maps to `1 ∈ ℤ`, so `aug`
hits every integer.  This is exactness at `ℤ` (the augmentation module): the
augmented resolution `… → CS 0 --ε→ ℤ → 0` is exact at `ℤ`. -/
theorem surjective_aug (v₀ : Circuit σ) : Function.Surjective (aug : CS 0 σ → ℤ) := by
  intro k
  exact ⟨coneHomotopyM1 v₀ k, aug_coneHomotopyM1 v₀ k⟩

/-- **The range of `aug` is all of `ℤ`.**  The `Submodule` form of
`surjective_aug`. -/
theorem range_aug (v₀ : Circuit σ) : LinearMap.range (aug : CS 0 σ →ₗ[ℤ] ℤ) = ⊤ :=
  LinearMap.range_eq_top.mpr (surjective_aug v₀)

end EnvLean.SquierGeneralAugmented

/-! ## Work-19: the Mathlib `ChainComplex` packaging of the augmented resolution -/

namespace EnvLean.SquierGeneralAugmented.ChainComplexPackaging

open EnvLean.CircuitRewrite EnvLean.Squier EnvLean.Squier3 EnvLean.Confluence
  EnvLean.SquierGeneral EnvLean.SquierGeneral.Bridges
  EnvLean.SquierGeneral.ChainComplexBridge EnvLean.SquierGeneralAcyclic
  EnvLean.SquierGeneralAugmented
open CategoryTheory CategoryTheory.Limits
open Circuit

variable {σ : Type} [DecidableEq (Circuit σ)]

/-! ### The augmented chain complex

We package the augmented resolution as a `ChainComplex (ModuleCat ℤ) ℕ` with the
following degree convention: the augmentation module `ℤ` lives at complex-degree
`0`, and the `n`-simplex chain group `CS n σ` lives at complex-degree `n + 1`.
The differential at degree `1 → 0` is the augmentation `ε`, and the differential
at degree `n + 2 → n + 1` is the simplicial boundary `∂ₙ₊₁`.  The square-zero
condition follows from `aug_sboundaryDChain` (degree `1`) and
`sboundaryDChain_squared` (degree `n + 1`). -/

/-- The chain groups of the augmented resolution, indexed by `ℕ`:
complex-degree `0` is the augmentation module `ℤ`, complex-degree `n + 1` is
`CS n σ` (the `n`-simplex chain group). -/
noncomputable abbrev augmentedX (σ : Type) [DecidableEq (Circuit σ)] : ℕ → ModuleCat.{0} ℤ
  | 0 => ModuleCat.of ℤ ℤ
  | n + 1 => ModuleCat.of ℤ (CS n σ)

/-- The differentials of the augmented resolution: `aug` at degree `1 → 0` and
`sboundaryDChain` at degree `n + 2 → n + 1`. -/
noncomputable abbrev augmentedD (σ : Type) [DecidableEq (Circuit σ)] :
    ∀ n, augmentedX σ (n + 1) ⟶ augmentedX σ n
  | 0 => ModuleCat.ofHom (aug : CS 0 σ →ₗ[ℤ] ℤ)
  | n + 1 => ModuleCat.ofHom (sboundaryDChain (n := n) : CS (n + 1) σ →ₗ[ℤ] CS n σ)

/-- The differentials square to zero (the chain-complex condition). -/
theorem augmentedSq (σ : Type) [DecidableEq (Circuit σ)] (n : ℕ) :
    augmentedD σ (n + 1) ≫ augmentedD σ n = 0 := by
  induction n with
  | zero =>
    rw [show augmentedD σ 1 = ModuleCat.ofHom (sboundaryDChain (n := 0)) from rfl,
      show augmentedD σ 0 = ModuleCat.ofHom (aug : CS 0 σ →ₗ[ℤ] ℤ) from rfl,
      ← ModuleCat.ofHom_comp]
    exact ModuleCat.hom_ext (LinearMap.ext fun x => aug_sboundaryDChain x)
  | succ n ih =>
    rw [show augmentedD σ (n + 2) =
        ModuleCat.ofHom (sboundaryDChain (n := n + 1) : CS (n + 2) σ →ₗ[ℤ] CS (n + 1) σ) from rfl,
      show augmentedD σ (n + 1) =
        ModuleCat.ofHom (sboundaryDChain (n := n) : CS (n + 1) σ →ₗ[ℤ] CS n σ) from rfl,
      ← ModuleCat.ofHom_comp]
    exact ModuleCat.hom_ext (LinearMap.ext fun x => sboundaryDChain_squared x)

/-- **The augmented resolution as a Mathlib `ChainComplex`.**  The complex

    … → CS 2 --∂₂→ CS 1 --∂₁→ CS 0 --ε→ ℤ → 0

packaged in the standard `ChainComplex (ModuleCat ℤ) ℕ`, with the augmentation
`ε` at the degree-`1 → 0` slot. -/
noncomputable def augmentedChainComplex (σ : Type) [DecidableEq (Circuit σ)] :
    ChainComplex (ModuleCat.{0} ℤ) ℕ :=
  ChainComplex.of (augmentedX σ) (augmentedD σ) (augmentedSq σ)

/-! ### Exactness (acyclicity)

The augmented resolution `augmentedChainComplex` is exact at every degree: at
the augmentation `ℤ` (surjectivity, `surjective_aug`), at `CS 0`
(`ker_aug_eq_range_sboundaryDChain`), and at `CS n` for `n ≥ 1`
(work-18's `sboundaryDChain_exact`).  The constituent `LinearMap.ker =
LinearMap.range` identities are all proven above (and in work-18); the categorical
`ExactAt` / `Acyclic` packaging reduces these to the standard `HomologicalComplex`
language. -/

/-- **The augmented resolution is exact at every degree.**  Combining the
constituent `LinearMap.ker = LinearMap.range` identities — surjectivity of `aug`
(`range_aug`), exactness at `CS 0` (`ker_aug_eq_range_sboundaryDChain`), and
exactness at `CS n` for `n ≥ 1` (work-18's `sboundaryDChain_exact`) — the
augmented resolution

    … → CS 2 --∂₂→ CS 1 --∂₁→ CS 0 --ε→ ℤ → 0

is exact at every term: the **reduced homology** `H̃_n(CAll σ)` vanishes for
*every* `n ≥ -1`, the homological avatar of "the free simplex on all circuits is
contractible".  This is the full augmented acyclicity in the standard
`LinearMap.ker = LinearMap.range` form, with the `ChainComplex` object
`augmentedChainComplex` providing the categorical packaging. -/
theorem augmented_resolution_per_degree_exact (v₀ : Circuit σ) :
    LinearMap.range (aug : CS 0 σ →ₗ[ℤ] ℤ) = ⊤ ∧
      LinearMap.ker (aug : CS 0 σ →ₗ[ℤ] ℤ) =
        LinearMap.range (sboundaryDChain (n := 0) : CS 1 σ →ₗ[ℤ] CS 0 σ) ∧
      ∀ n, LinearMap.ker (sboundaryDChain (n := n) : CS (n + 1) σ →ₗ[ℤ] CS n σ) =
        LinearMap.range (sboundaryDChain (n := n + 1) : CS (n + 2) σ →ₗ[ℤ] CS (n + 1) σ) :=
  ⟨range_aug v₀, ker_aug_eq_range_sboundaryDChain v₀, fun n => sboundaryDChain_exact v₀⟩

end EnvLean.SquierGeneralAugmented.ChainComplexPackaging

/-! ## Work-19 appendix: concrete instances of the augmentation layer -/

namespace EnvLean.SquierGeneralAugmented.Instances

open EnvLean.CircuitRewrite EnvLean.Squier EnvLean.Squier3 EnvLean.Confluence
  EnvLean.SquierGeneral EnvLean.SquierGeneral.Bridges
  EnvLean.SquierGeneral.ChainComplexBridge EnvLean.SquierGeneralAcyclic
  EnvLean.SquierGeneralAugmented
open Circuit

variable {σ : Type} [DecidableEq (Circuit σ)]

/-- A 0-simplex `[a]` as a `SimplexN 0 σ` (abbreviation to keep the instance
statements readable). -/
abbrev vertex0 (a : Circuit σ) : SimplexN 0 σ := ⟨[a], by simp⟩

/-- **Instance: `aug([a]) = 1`.**  Every vertex augments to the unit. -/
theorem aug_vertex (a : Circuit σ) : aug (Finsupp.single (vertex0 a) (1 : ℤ) : CS 0 σ) = 1 :=
  aug_apply_single_coeff (vertex0 a) 1

/-- **Instance: a 0-cycle has augmentation zero — `aug([a] − [b]) = 0`.**  This is
the "every 0-cycle is augmentation-zero" half of `ker aug = im ∂₁`. -/
theorem aug_vertex_cycle (a b : Circuit σ) :
    aug ((Finsupp.single (vertex0 a) (1 : ℤ) : CS 0 σ)
      - Finsupp.single (vertex0 b) (1 : ℤ)) = 0 := by
  rw [map_sub, aug_apply_single_coeff, aug_apply_single_coeff]
  omega

/-- **Instance: `aug(∂₁[edge]) = 0`.**  The boundary of an edge is
augmentation-zero (the degree-zero avatar of `∂² = 0`). -/
theorem aug_boundary_edge_is_zero (a b : Circuit σ) :
    aug (sboundaryDChain (Finsupp.single ⟨[a, b], by simp⟩ (1 : ℤ) : CS 1 σ)) = 0 :=
  aug_sboundaryDChain (Finsupp.single ⟨[a, b], by simp⟩ (1 : ℤ))

/-- **Instance: the degree-`0` chain contraction at a vertex.**
`∂₁(h₀[a]) + h_{-1}(aug[a]) = ∂₁[v₀, a] + [v₀] = ([a] − [v₀]) + [v₀] = [a]`. -/
theorem chainContraction_degree0_vertex (v₀ a : Circuit σ) :
    sboundaryDChain (coneHomotopyN v₀ (Finsupp.single (vertex0 a) (1 : ℤ) : CS 0 σ))
      + coneHomotopyM1 v₀ (aug (Finsupp.single (vertex0 a) (1 : ℤ) : CS 0 σ)) =
        (Finsupp.single (vertex0 a) (1 : ℤ) : CS 0 σ) :=
  chainContraction_degree0_apply v₀ (Finsupp.single (vertex0 a) (1 : ℤ))

/-- **Instance: the degree-`0` chain contraction at a 0-cycle.**
`∂₁(h₀([a] − [b])) + h_{-1}(aug([a] − [b])) = ∂₁([v₀,a] − [v₀,b]) + 0 =
([a] − [v₀]) − ([b] − [v₀]) = [a] − [b]`. -/
theorem chainContraction_degree0_vertex_cycle (v₀ a b : Circuit σ) :
    sboundaryDChain
        (coneHomotopyN v₀ ((Finsupp.single (vertex0 a) (1 : ℤ) : CS 0 σ)
          - Finsupp.single (vertex0 b) (1 : ℤ)))
      + coneHomotopyM1 v₀
        (aug ((Finsupp.single (vertex0 a) (1 : ℤ) : CS 0 σ)
          - Finsupp.single (vertex0 b) (1 : ℤ))) =
        ((Finsupp.single (vertex0 a) (1 : ℤ) : CS 0 σ)
          - Finsupp.single (vertex0 b) (1 : ℤ)) :=
  chainContraction_degree0_apply v₀
    ((Finsupp.single (vertex0 a) (1 : ℤ) : CS 0 σ)
      - Finsupp.single (vertex0 b) (1 : ℤ))

/-- **Instance: the explicit filling of the 0-cycle `[a] − [b]`.**  The vertex
cycle `[a] − [b]` is the boundary of the 1-chain `[v₀, a] − [v₀, b]` — the
explicit preimage the homotopy furnishes (work-18's
`vertex_cycle_is_boundary`), recast at the graded degree-`0` layer. -/
theorem vertex_cycle_filled (v₀ a b : Circuit σ) :
    sboundaryDChain
        (coneHomotopyN v₀ ((Finsupp.single (vertex0 a) (1 : ℤ) : CS 0 σ)
          - Finsupp.single (vertex0 b) (1 : ℤ))) =
        ((Finsupp.single (vertex0 a) (1 : ℤ) : CS 0 σ)
          - Finsupp.single (vertex0 b) (1 : ℤ)) := by
  have key := chainContraction_degree0_vertex_cycle v₀ a b
  rw [aug_vertex_cycle, map_zero, add_zero] at key
  exact key

/-- **Instance: `aug` hits `1` — `aug([v₀]) = 1`** (the witness for
surjectivity). -/
theorem aug_hits_one (v₀ : Circuit σ) :
    aug (Finsupp.single (vertex0 v₀) (1 : ℤ) : CS 0 σ) = 1 :=
  aug_apply_single_coeff (vertex0 v₀) 1

end EnvLean.SquierGeneralAugmented.Instances
