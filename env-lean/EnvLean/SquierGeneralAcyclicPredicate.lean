import Mathlib
import EnvLean.SquierGeneral
import EnvLean.SquierGeneralAcyclic
import EnvLean.SquierGeneralAugmented

set_option linter.style.header false

/-! # Work-20: the categorical `Acyclic` predicate — promoting the augmented
resolution's per-degree `LinearMap.ker = LinearMap.range` exactness to the
Mathlib `HomologicalComplex.Acyclic` (audit-1.md §4.3 / work-19 §6 item (7i′))

**Audit-2 correction (stage 39).**  The categorical `Acyclic` term packaged
here applies to the augmented **ambient free-simplex** complex of work-17–19.
It does not turn that object into the Squier rewrite subcomplex, show that the
cone homotopy preserves genuine rewrite cells, or prove a polygraphic/Anick
resolution.  The historical claim that this closes the Squier caveat is
retracted.

Work-17 proved the structural `∂² = 0`; work-18 promoted it to the per-degree
exactness `ker ∂_{n+1} = im ∂_{n+2}` (every positive-degree cycle is a boundary,
via the explicit contracting homotopy); work-19 completed the augmented
acyclicity — `range aug = ⊤` (surjectivity, reduced `H̃_{-1} = 0`) and
`ker aug = im ∂₁` (reduced `H̃_0 = 0`) — and packaged the augmented resolution

    … → CS 2 --∂₂→ CS 1 --∂₁→ CS 0 --ε→ ℤ → 0

as a Mathlib `augmentedChainComplex : ChainComplex (ModuleCat.{0} ℤ) ℕ` (with
the `∂² = 0` field `augmentedSq`).

Work-19's exactness was stated in the standard `LinearMap.ker = LinearMap.range`
form (`augmented_resolution_per_degree_exact`).  Work-19 §6 (item (7i′)) named
the natural capstone: promote that `LinearMap`-level exactness to the
categorical `HomologicalComplex.Acyclic` *predicate* on the packaged
`ChainComplex` — the standard homological-complex statement of "the reduced
homology vanishes in every degree".  The obstruction work-19 flagged is that
`(K.sc i).X₁` reduces through Mathlib's `shortComplexFunctor.obj`, whose
`prev`/`next` fields are built on `Classical.choose` and do not reduce
definitionally, so `K.sc i` does not unfold to the `ShortComplex.mk (K.d _ _)
(K.d _ _) _` one would naively expect.

This log clears that obstruction and proves the capstone.  The two ingredients
are:

  (1) `HomologicalComplex.exactAt_iff' : K.ExactAt j ↔ (K.sc' i j k).Exact`
      when `c.prev j = i` and `c.next j = k` — sidesteps the non-reducing
      `K.sc j` by going to `K.sc' i j k = ShortComplex.mk (K.d i j) (K.d j k)
      (K.d_comp_d i j k)`, whose carrier *does* reduce.

  (2) `ShortComplex.moduleCat_exact_iff_range_eq_ker : S.Exact ↔
      LinearMap.range S.f.hom = LinearMap.ker S.g.hom` — reduces the
      categorical `Exact` on a `ModuleCat` short complex to the
      `LinearMap`-level identity work-19 already proved.

The combination gives `K.ExactAt j` for every `j`, and hence `K.Acyclic`.  The
proof is uniform: at every degree the short complex's two maps reduce (via the
`ChainComplex.of_d` equation, with σ-bound helper lemmas for the variable
successor-degree differentials) to the `aug` / `sboundaryDChain` maps whose
`LinearMap.range = LinearMap.ker` identities work-18/work-19 established.  No
new enumeration, no new homology — purely the categorical packaging of the
already-proven per-degree exactness, in its standard home.

The headline:

> **Theorem (machine-checked): `augmentedChainComplex.Acyclic`.**  The augmented
> resolution `augmentedChainComplex σ : ChainComplex (ModuleCat.{0} ℤ) ℕ` is
> `Acyclic` — i.e. `ExactAt i` for every `i : ℕ`.  This is the standard
> `HomologicalComplex` form of the reduced-homology-vanishing
> `H̃_n(CAll σ) = 0` (every `n ≥ -1`) that work-17/work-18/work-19 established,
> now stated as a single categorical predicate on the packaged `ChainComplex`.

Precisely, this closes the categorical-packaging task for the ambient
free-simplex complex: its acyclicity is a single `Acyclic` term rather than a
`LinearMap.ker = LinearMap.range` conjunction restated by hand.  It does not
close the Squier rewrite-subcomplex caveat; occurrence-level cells,
restriction of the contraction, and generation/coherence theorems remain
unformalised. -/

namespace EnvLean.SquierGeneralAcyclicPredicate

open EnvLean.CircuitRewrite EnvLean.Squier EnvLean.Squier3 EnvLean.Confluence
  EnvLean.SquierGeneral EnvLean.SquierGeneral.Bridges
  EnvLean.SquierGeneral.ChainComplexBridge EnvLean.SquierGeneralAcyclic
  EnvLean.SquierGeneralAugmented EnvLean.SquierGeneralAugmented.ChainComplexPackaging
open CategoryTheory CategoryTheory.Limits
open Circuit

variable {σ : Type} [DecidableEq (Circuit σ)]

/-! ## 0. The `ComplexShape.down ℕ` index lemmas

The augmented resolution is a `ChainComplex (ModuleCat ℤ) ℕ`, i.e. a
homological complex for `ComplexShape.down ℕ` (`Rel i j ↔ j + 1 = i`): the
differential is `d : X (n+1) ⟶ X n`, `prev j = j + 1`, `next j = j - 1` (and
`next 0 = 0`).  These three lemmas pin the `(prev j, j, next j)` triples at
every degree, supplying the hypotheses of `exactAt_iff'`. -/

/-- **The predecessor in the down-ℕ shape is the successor.**  `prev j = j + 1`
— so the differential *into* degree `j` is `d (j + 1) j`. -/
theorem down_prev (j : ℕ) : (ComplexShape.down ℕ).prev j = j + 1 :=
  ComplexShape.prev_eq' (ComplexShape.down ℕ) (ComplexShape.down_mk (j + 1) j rfl)

/-- **The successor in the down-ℕ shape lowers the degree.**  `next (j + 1) = j`
— so the differential *out of* degree `j + 1` is `d (j + 1) j`. -/
theorem down_next_succ (j : ℕ) : (ComplexShape.down ℕ).next (j + 1) = j :=
  ComplexShape.next_eq' (ComplexShape.down ℕ) (ComplexShape.down_mk (j + 1) j rfl)

/-- **The successor is fixed at the left boundary.**  `next 0 = 0`: there is no
differential out of degree `0` (the augmentation module `ℤ`), so the short
complex at degree `0` is `X 1 --d 1 0--> X 0 --0--> X 0` and exactness there is
the surjectivity of `aug`. -/
theorem down_next_zero : (ComplexShape.down ℕ).next 0 = 0 :=
  ComplexShape.next_eq_self' (ComplexShape.down ℕ) 0
    (fun k hk => by simp [ComplexShape.down_Rel] at hk)

/-! ## 1. The differential equations (the bridge from `of.d` to `aug`/`∂`)

The augmented complex is built by `ChainComplex.of`, whose differential is
`of.d X d i j = if i = j + 1 then eqToHom _ ≫ d j else 0`.  The equation
`ChainComplex.of_d j : of.d X d (j + 1) j = d j` rewrites the concrete
differential `(augmentedChainComplex σ).d (j + 1) j` to `augmentedD σ j`, which
(in turn) reduces to `aug` (at `j = 0`) or `sboundaryDChain` (at `j ≥ 1`).
For the variable successor-degree differentials (`d (n + 3) (n + 2)`,
`d (n + 2) (n + 1)`) we record the equations as σ-bound lemmas — this avoids
both the `eqToHom` non-reduction at variable `Nat` indices and the
`show`/`change` metavar-hazard of referencing `aug`/`sboundaryDChain` inline. -/

/-- **The `d 1 0` differential is the augmentation.**
`(augmentedChainComplex σ).d 1 0 = ModuleCat.ofHom aug`. -/
theorem d10_eq_aug : (augmentedChainComplex σ).d 1 0 =
    ModuleCat.ofHom (aug : CS 0 σ →ₗ[ℤ] ℤ) :=
  ChainComplex.of_d (augmentedX σ) (augmentedD σ) 0

/-- **The `d (n + 3) (n + 2)` differential is `∂_{n+2}`.**
`(augmentedChainComplex σ).d (n + 3) (n + 2) = ModuleCat.ofHom (sboundaryDChain
(n := n + 1))`. -/
theorem d_succ_succ (n : ℕ) : (augmentedChainComplex σ).d (n + 3) (n + 2) =
    ModuleCat.ofHom (sboundaryDChain (n := n + 1)) :=
  ChainComplex.of_d (augmentedX σ) (augmentedD σ) (n + 2)

/-- **The `d (n + 2) (n + 1)` differential is `∂_{n+1}`.**
`(augmentedChainComplex σ).d (n + 2) (n + 1) = ModuleCat.ofHom (sboundaryDChain
(n := n))`. -/
theorem d_succ (n : ℕ) : (augmentedChainComplex σ).d (n + 2) (n + 1) =
    ModuleCat.ofHom (sboundaryDChain (n := n)) :=
  ChainComplex.of_d (augmentedX σ) (augmentedD σ) (n + 1)

/-! ## 2. Exactness at each degree

At every degree `j`, the short complex `X (prev j) --d (prev j) j--> X j
--d j (next j)--> X (next j)` is exact: `ker (d j (next j)) = range (d (prev j)
j)`.  The three cases — degree `0` (surjectivity of `aug`, reduced `H̃_{-1} =
0`), degree `1` (`ker aug = im ∂₁`, reduced `H̃_0 = 0`), and degree `n + 2` for
`n ≥ 0` (`ker ∂_{n+1} = im ∂_{n+2}`, reduced `H̃_n = 0`) — are exactly the
three pieces of work-19's `augmented_resolution_per_degree_exact`, now stated
in the categorical `ExactAt` form. -/

/-- **Exactness at degree `0`** (the augmentation module `ℤ`): the short
complex `CS 0 σ --aug--> ℤ --0--> ℤ` is exact, i.e. `aug` is surjective
(reduced `H̃_{-1} = 0`).  This is `range aug = ⊤` (`range_aug`, work-19)
combined with `ker 0 = ⊤`. -/
theorem augmentedChainComplex_ExactAt_zero (v₀ : Circuit σ) :
    (augmentedChainComplex σ).ExactAt 0 := by
  rw [HomologicalComplex.exactAt_iff' (augmentedChainComplex σ) 1 0 0
      (down_prev 0) down_next_zero]
  rw [ShortComplex.moduleCat_exact_iff_range_eq_ker]
  exact (range_aug v₀).trans LinearMap.ker_zero.symm

/-- **Exactness at degree `1`** (`CS 0 σ`): the short complex
`CS 1 σ --∂₁--> CS 0 σ --aug--> ℤ` is exact, i.e. `ker aug = im ∂₁` (reduced
`H̃_0 = 0`).  This is work-19's `ker_aug_eq_range_sboundaryDChain`, in the
categorical `ExactAt` form. -/
theorem augmentedChainComplex_ExactAt_one (v₀ : Circuit σ) :
    (augmentedChainComplex σ).ExactAt 1 := by
  rw [HomologicalComplex.exactAt_iff' (augmentedChainComplex σ) 2 1 0
      (down_prev 1) (down_next_succ 0)]
  rw [ShortComplex.moduleCat_exact_iff_range_eq_ker]
  exact (ker_aug_eq_range_sboundaryDChain v₀).symm

/-- **Exactness at degree `n + 2`** (`CS (n + 1) σ`, `n ≥ 0`): the short complex
`CS (n + 2) σ --∂_{n+2}--> CS (n + 1) σ --∂_{n+1}--> CS n σ` is exact, i.e.
`ker ∂_{n+1} = im ∂_{n+2}` (reduced `H̃_n = 0` for `n ≥ 0`).  This is work-18's
`sboundaryDChain_exact`, in the categorical `ExactAt` form. -/
theorem augmentedChainComplex_ExactAt_succ_succ (v₀ : Circuit σ) (n : ℕ) :
    (augmentedChainComplex σ).ExactAt (n + 2) := by
  rw [HomologicalComplex.exactAt_iff' (augmentedChainComplex σ) (n + 3) (n + 2) (n + 1)
      (down_prev (n + 2)) (down_next_succ (n + 1))]
  change (ShortComplex.mk ((augmentedChainComplex σ).d (n + 3) (n + 2))
    ((augmentedChainComplex σ).d (n + 2) (n + 1))
    ((augmentedChainComplex σ).d_comp_d (n + 3) (n + 2) (n + 1))).Exact
  rw [ShortComplex.moduleCat_exact_iff_range_eq_ker]
  -- the two `d`-equations, applied via `simp` (which handles the dependent
  -- `zero`-field of the `ShortComplex.mk` that `rw` cannot rewrite through)
  simp only [d_succ_succ, d_succ]
  exact (sboundaryDChain_exact v₀).symm

/-! ## 3. The categorical `Acyclic` predicate (the capstone) -/

/-- **THE AUGMENTED RESOLUTION IS ACYCLIC.**  Combining the three per-degree
exactness lemmas (`augmentedChainComplex_ExactAt_zero`,
`augmentedChainComplex_ExactAt_one`,
`augmentedChainComplex_ExactAt_succ_succ`), the augmented resolution

    … → CS 2 --∂₂→ CS 1 --∂₁→ CS 0 --ε→ ℤ → 0

packaged as `augmentedChainComplex σ : ChainComplex (ModuleCat.{0} ℤ) ℕ` is
`Acyclic` — exact at every degree.  This is the standard `HomologicalComplex`
form of the reduced-homology-vanishing `H̃_n(CAll σ) = 0` (every `n ≥ -1`) that
work-17/work-18/work-19 established in `LinearMap` language, now stated as a
single categorical predicate on the packaged `ChainComplex`. -/
theorem augmentedChainComplex_acyclic (v₀ : Circuit σ) :
    (augmentedChainComplex σ).Acyclic := by
  intro i
  match i with
  | 0 => exact augmentedChainComplex_ExactAt_zero v₀
  | 1 => exact augmentedChainComplex_ExactAt_one v₀
  | n + 2 => exact augmentedChainComplex_ExactAt_succ_succ v₀ n

/-- **The reduced-homology reformulation.**  `Acyclic` is, by definition,
`ExactAt i` for every `i`; and `ExactAt i ↔ IsZero (homology i)` (when the
short complex has homology).  Restated: the homology of
`augmentedChainComplex σ` vanishes in every degree — the categorical shadow of
"the free simplex on all circuits is contractible". -/
theorem augmentedChainComplex_homology_isZero (v₀ : Circuit σ) (i : ℕ) :
    IsZero ((augmentedChainComplex σ).homology i) := by
  have h := augmentedChainComplex_acyclic v₀ i
  rwa [HomologicalComplex.exactAt_iff_isZero_homology] at h

end EnvLean.SquierGeneralAcyclicPredicate
