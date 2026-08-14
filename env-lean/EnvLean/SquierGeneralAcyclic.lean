import Mathlib
import EnvLean.SquierGeneral

set_option linter.style.header false

/-! # Work-18: the augmented acyclicity — the explicit contracting homotopy
(audit-1.md §4.3 / work-17 §6 item (7h))

**Audit-2 correction (stage 39).**  The contraction proved here is for the
full ambient simplex on arbitrary circuit lists.  Prepending a base circuit
stays in that ambient simplex automatically, but no theorem says it preserves
a subcomplex of actual rewrite/polygraphic cells.  Hence the exactness below
does not prove that a Squier complex is acyclic or contractible.

Work-17 proved `∂² = 0` on the augmented simplicial chain complex `CAll σ`
(the "easy" half of a chain complex: `im ∂ ⊆ ker ∂`), by the cone recursion
`∂(v :: rest) = [rest] − v · ∂(rest)` and its **cone identity**
`∂(v · w) = w − v · ∂(w)` (`sboundaryAll_prependV`).

This log observes that the cone identity *is* the contracting homotopy in
algebraic form.  Fixing a base vertex `v₀` and setting `h := prependV v₀` (the
cone operator on `v₀`), the cone identity rearranges to the **chain
contraction**

    ∂(h x) + h(∂ x) = x        for every chain x,

i.e. `∂ ∘ h + h ∘ ∂ = id` as linear maps.  This is the algebraic avatar of
"the cone on `v₀` deformation-retracts the augmented complex onto a point":
the augmented simplicial chain complex of the free simplex is
**contractible**, hence **exact** (`ker ∂ = im ∂`, the "hard" half that
work-17 left open).

The exactness is the content of acyclicity: every cycle is a boundary (the
reverse inclusion `ker ∂ ⊆ im ∂`), with no enumeration, no critical pairs, no
termination argument — purely the cone identity, one line of algebra.  This is
the natural on-ramp to (7f): the *Squier* complex's exactness (`b_n = 0`) is
the same `ker ⊆ im` statement on a *subcomplex*; here we prove it on the
ambient free simplex, the contracting homotopy being the universal
(contractible) case.

The story is field-free (over `ℤ`), holds in every degree (flat on `CAll σ`
and, via the grade-embedding `upN` of work-17, per-degree on `CS n σ`), and
connects to Mathlib's `LinearMap.ker` / `LinearMap.range` exactness on the
dimension-indexed chain groups of work-17's `ChainComplexBridge`. -/

namespace EnvLean.SquierGeneralAcyclic

open EnvLean.CircuitRewrite EnvLean.Squier EnvLean.Squier3 EnvLean.Confluence
  EnvLean.SquierGeneral EnvLean.SquierGeneral.Bridges
  EnvLean.SquierGeneral.ChainComplexBridge
open Circuit

variable {σ : Type*} [DecidableEq (Circuit σ)]

/-! ## 1. The contracting homotopy and the chain contraction (flat) -/

/-- **The cone homotopy.**  Coning every simplex on a fixed base vertex `v₀`.
This is the algebraic avatar of the geometric cone construction — and (this
log) the contracting homotopy of the augmented chain complex. -/
noncomputable def coneHomotopy (v₀ : Circuit σ) : CAll σ →ₗ[ℤ] CAll σ :=
  prependV v₀

/-- **The chain-contraction identity (pointwise).**  For every chain `x`,
`(∂ ∘ h)(x) + (h ∘ ∂)(x) = x`, where `h = coneHomotopy v₀`.  This is the cone
identity `sboundaryAll_prependV` (`∂(v · w) = w − v · ∂w`) rearranged to
additive form: the augmented chain complex is contractible. -/
theorem chainContraction_apply (v₀ : Circuit σ) (x : CAll σ) :
    sboundaryAll (coneHomotopy v₀ x) + coneHomotopy v₀ (sboundaryAll x) = x := by
  show sboundaryAll (prependV v₀ x) + prependV v₀ (sboundaryAll x) = x
  rw [sboundaryAll_prependV]
  abel

/-- **The chain-contraction identity (linear-map form).**  As linear maps on the
augmented chain group, `sboundaryAll ∘ coneHomotopy v₀ + coneHomotopy v₀ ∘
sboundaryAll = LinearMap.id`. -/
theorem chainContraction (v₀ : Circuit σ) :
    sboundaryAll.comp (coneHomotopy v₀) + (coneHomotopy v₀).comp sboundaryAll =
      (LinearMap.id : CAll σ →ₗ[ℤ] CAll σ) := by
  apply LinearMap.ext
  intro x
  simp only [LinearMap.add_apply, LinearMap.comp_apply, LinearMap.id_coe,
    Function.comp_apply, id_eq]
  exact chainContraction_apply v₀ x

/-! ## 2. Exactness of the augmented complex: ker ∂ = im ∂ -/

/-- **The augmented chain complex is exact (flat).**  `ker ∂ = im ∂` — every
cycle is a boundary, every boundary is a cycle.  The "every cycle is a
boundary" direction (`ker ⊆ im`) is the contracting homotopy: if `∂x = 0`
then `x = ∂(h x)`.  The "every boundary is a cycle" direction (`im ⊆ ker`) is
`∂² = 0` (work-17's `sboundaryAll_squared`).  This is the augmented
acyclicity: the reduced homology of the free simplex vanishes in every degree. -/
theorem ker_eq_range_sboundaryAll (v₀ : Circuit σ) :
    LinearMap.ker (sboundaryAll : CAll σ →ₗ[ℤ] CAll σ) =
      LinearMap.range sboundaryAll := by
  refine le_antisymm ?_ ?_
  · -- ker ⊆ im : the contracting homotopy
    rintro x hx
    rw [LinearMap.mem_ker] at hx
    refine LinearMap.mem_range.mpr ⟨coneHomotopy v₀ x, ?_⟩
    have key := chainContraction_apply v₀ x
    rw [hx, map_zero, add_zero] at key
    exact key
  · -- im ⊆ ker : ∂² = 0 (work-17)
    rintro x ⟨y, rfl⟩
    exact LinearMap.mem_ker.mpr (sboundaryAll_squared y)

/-! ## 3. The graded cone homotopy and per-degree exactness -/

/-- **The graded cone homotopy.**  Coning an `n`-simplex on the base vertex
`v₀` produces an `(n+1)`-simplex (the length goes from `n + 1` to `n + 2`),
i.e. this raises degree by 1 — the degree-respecting avatar of `coneHomotopy`. -/
noncomputable def coneHomotopyN (v₀ : Circuit σ) {n : ℕ} :
    CS n σ →ₗ[ℤ] CS (n + 1) σ :=
  Finsupp.lift (CS (n + 1) σ) ℤ (SimplexN n σ) fun s =>
    Finsupp.single ⟨v₀ :: s.val, by rw [List.length_cons, s.2]⟩ 1

theorem coneHomotopyN_apply_single (v₀ : Circuit σ) {n : ℕ} (s : SimplexN n σ) :
    coneHomotopyN v₀ (Finsupp.single s (1 : ℤ) : CS n σ) =
      (Finsupp.single ⟨v₀ :: s.val, by rw [List.length_cons, s.2]⟩ 1
        : CS (n + 1) σ) := by
  show (Finsupp.lift _ _ _ _) _ = _
  rw [Finsupp.lift_apply, Finsupp.sum_single_index]
  · simp only [one_smul]
  · simp [zero_smul]

theorem coneHomotopyN_apply_single_coeff (v₀ : Circuit σ) {n : ℕ}
    (s : SimplexN n σ) (k : ℤ) :
    coneHomotopyN v₀ (Finsupp.single s k : CS n σ) =
      (Finsupp.single ⟨v₀ :: s.val, by rw [List.length_cons, s.2]⟩ k
        : CS (n + 1) σ) := by
  have hk : (Finsupp.single s k : CS n σ) = k • Finsupp.single s (1 : ℤ) := by
    rw [Finsupp.smul_single, smul_eq_mul, mul_one]
  rw [hk, map_smul, coneHomotopyN_apply_single, Finsupp.smul_single, smul_eq_mul,
    mul_one]

/-- **The embedding commutes with the cone homotopy.**  Coning a graded chain
on `v₀` then embedding equals embedding then coning on `v₀` (the flat
`coneHomotopy`). -/
theorem upN_coneHomotopyN (v₀ : Circuit σ) {n : ℕ} (x : CS n σ) :
    (upN (coneHomotopyN v₀ x) : CAll σ) = coneHomotopy v₀ (upN x) := by
  show (upN (coneHomotopyN v₀ x) : CAll σ) = prependV v₀ (upN x)
  induction x using Finsupp.induction with
  | zero => simp only [map_zero]
  | single_add s k x' hs _hk ih =>
    rw [(coneHomotopyN v₀).map_add, upN.map_add, upN.map_add, (prependV v₀).map_add,
      coneHomotopyN_apply_single_coeff, upN_apply_single_coeff, upN_apply_single_coeff,
      prependV_apply_single_coeff, ih]

/-- **The graded chain-contraction identity (pointwise).**  For every
`(n+1)`-chain `x`, `∂(h x) + h(∂ x) = x`, where `h = coneHomotopyN` is the
degree-raising cone on `v₀`.  This is the flat `chainContraction_apply`
transferred through the injective grade-embedding `upN`. -/
theorem chainContractionDChain_apply (v₀ : Circuit σ) {n : ℕ} (x : CS (n + 1) σ) :
    sboundaryDChain (coneHomotopyN v₀ x) + coneHomotopyN v₀ (sboundaryDChain x) = x := by
  apply upN_injective (n := n + 1)
  simp only [upN.map_add, upN_sboundaryDChain, upN_coneHomotopyN, chainContraction_apply]

/-- **The augmented chain complex is exact per degree.**  At degree `n + 1`,
`ker ∂_{n+1} = im ∂_{n+2}`: every `(n+1)`-cycle is an `(n+2)`-boundary and
vice versa.  This is the flat exactness `ker_eq_range_sboundaryAll`,
transferred to the graded `ChainComplex` of work-17, at every degree. -/
theorem sboundaryDChain_exact (v₀ : Circuit σ) {n : ℕ} :
    LinearMap.ker (sboundaryDChain (n := n) : CS (n + 1) σ →ₗ[ℤ] CS n σ) =
      LinearMap.range (sboundaryDChain (n := n + 1)) := by
  refine le_antisymm ?_ ?_
  · -- ker ⊆ im : the graded chain contraction
    rintro x hx
    rw [LinearMap.mem_ker] at hx
    refine LinearMap.mem_range.mpr ⟨coneHomotopyN v₀ x, ?_⟩
    have key := chainContractionDChain_apply v₀ x
    rw [hx, map_zero, add_zero] at key
    exact key
  · -- im ⊆ ker : ∂² = 0 (work-17's sboundaryDChain_squared)
    rintro x ⟨y, rfl⟩
    exact LinearMap.mem_ker.mpr (sboundaryDChain_squared y)

end EnvLean.SquierGeneralAcyclic

/-! ## Work-18 appendix: concrete instances of the chain contraction

The chain-contraction identity `∂(h x) + h(∂ x) = x` and the exactness
`ker ∂ = im ∂` are verified at the level of named generators, to make the
abstract theorems tangible (mirroring work-17's
`simplexBoundary_edge / _triangle / _tetra`).  Each holds for the base vertex
`v₀`. -/

namespace EnvLean.SquierGeneralAcyclic.Instances

open EnvLean.CircuitRewrite EnvLean.Squier EnvLean.Squier3 EnvLean.Confluence
  EnvLean.SquierGeneral EnvLean.SquierGeneral.Bridges
  EnvLean.SquierGeneral.ChainComplexBridge EnvLean.SquierGeneralAcyclic
open Circuit

variable {σ : Type*} [DecidableEq (Circuit σ)]

/-- **The augmented base case: `∂[v₀] = []`.**  The boundary of the 0-simplex
`[v₀]` is the empty `(−1)`-simplex — the augmented identity that makes the cone
recursion uniform (work-17). -/
theorem simplexBoundary_vertex (v₀ : Circuit σ) :
    simplexBoundary [v₀] = Finsupp.single [] (1 : ℤ) := by
  rw [simplexBoundary_cons, simplexBoundary, map_zero, sub_zero]

/-- **Instance: the empty-simplex layer.**  The chain contraction at the
`(−1)`-cell: `∂(h []) + h(∂ []) = ∂([v₀]) + h(0) = []`, i.e. the augmented
`(−1)`-cell is itself a boundary (`[] = ∂[v₀]`).  This is the augmented
acyclicity at the base of the tower — the homological shadow of "a point is
contractible". -/
theorem chainContraction_empty (v₀ : Circuit σ) :
    sboundaryAll (coneHomotopy v₀ (Finsupp.single [] (1 : ℤ) : CAll σ))
      + coneHomotopy v₀ (sboundaryAll (Finsupp.single [] (1 : ℤ))) =
        (Finsupp.single [] (1 : ℤ) : CAll σ) :=
  chainContraction_apply v₀ (Finsupp.single [] (1 : ℤ))

/-- **Instance: the vertex layer.**  The chain contraction at a vertex:
`∂(h [a]) + h(∂[a]) = ∂([v₀, a]) + h([]) = ([a] − [v₀]) + [v₀] = [a]`. -/
theorem chainContraction_vertex (v₀ a : Circuit σ) :
    sboundaryAll (coneHomotopy v₀ (Finsupp.single [a] (1 : ℤ) : CAll σ))
      + coneHomotopy v₀ (sboundaryAll (Finsupp.single [a] (1 : ℤ))) =
        (Finsupp.single [a] (1 : ℤ) : CAll σ) :=
  chainContraction_apply v₀ (Finsupp.single [a] (1 : ℤ))

/-- **Instance: the edge layer.**  The chain contraction at an edge:
`∂(h [a, b]) + h(∂[a, b]) = ∂([v₀, a, b]) + h([b] − [a])` recovers `[a, b]`,
witnessing that the edge is a boundary of the cone triangle. -/
theorem chainContraction_edge (v₀ a b : Circuit σ) :
    sboundaryAll (coneHomotopy v₀ (Finsupp.single [a, b] (1 : ℤ) : CAll σ))
      + coneHomotopy v₀ (sboundaryAll (Finsupp.single [a, b] (1 : ℤ))) =
        (Finsupp.single [a, b] (1 : ℤ) : CAll σ) :=
  chainContraction_apply v₀ (Finsupp.single [a, b] (1 : ℤ))

/-- **Instance: every 0-cycle is a 1-boundary — the vertex cycle `[a] − [b]` is
`∂([v₀, a] − [v₀, b])`.**  Concretely, `∂(v₀ · ([a] − [b])) = [a] − [b]`, since
`∂[v₀, a] = [a] − [v₀]` and `∂[v₀, b] = [b] − [v₀]` (work-17's
`simplexBoundary_edge`).  This is the per-degree exactness `ker ∂₁ = im ∂₂` in
disguise: the 0-cycle `[a] − [b]` (augmentation-zero) is the boundary of the
1-chain `[v₀, a] − [v₀, b]`. -/
theorem vertex_cycle_is_boundary (v₀ a b : Circuit σ) :
    sboundaryAll (coneHomotopy v₀
      ((Finsupp.single [a] (1 : ℤ) : CAll σ)
        - Finsupp.single [b] (1 : ℤ))) =
        (Finsupp.single [a] (1 : ℤ) : CAll σ) - Finsupp.single [b] (1 : ℤ) := by
  -- ∂(v₀·([a] − [b])) = ∂([v₀,a] − [v₀,b]) = ∂[v₀,a] − ∂[v₀,b]
  --   = ([a] − [v₀]) − ([b] − [v₀]) = [a] − [b]
  show sboundaryAll (prependV v₀
      ((Finsupp.single [a] (1 : ℤ) : CAll σ)
        - Finsupp.single [b] (1 : ℤ))) =
        (Finsupp.single [a] (1 : ℤ) : CAll σ) - Finsupp.single [b] (1 : ℤ)
  rw [(prependV v₀).map_sub, prependV_apply_single_coeff,
    prependV_apply_single_coeff, sboundaryAll.map_sub,
    sboundaryAll_apply_single_coeff, sboundaryAll_apply_single_coeff,
    simplexBoundary_edge, simplexBoundary_edge]
  abel

/-- **Instance: a 1-cycle is a 2-boundary — the triangle boundary
`[b, c] − [a, c] + [a, b]` is `∂` of the cone tetrahedron.**  Concretely,
`∂(v₀ · (∂[a, b, c])) = ∂[a, b, c]` (the boundary of the cone on the boundary
is the boundary).  This is the per-degree exactness `ker ∂₂ = im ∂₃` in
disguise: a triangle's boundary (a 1-cycle) is the boundary of the cone
tetrahedron on `v₀`. -/
theorem triangle_cycle_is_boundary (v₀ a b c : Circuit σ) :
    sboundaryAll (coneHomotopy v₀ (simplexBoundary [a, b, c])) =
      simplexBoundary [a, b, c] := by
  -- ∂(v₀ · ∂[a,b,c]) = ∂[a,b,c] − v₀·∂(∂[a,b,c]) = ∂[a,b,c] − 0 = ∂[a,b,c]
  show sboundaryAll (prependV v₀ (simplexBoundary [a, b, c])) =
    simplexBoundary [a, b, c]
  rw [sboundaryAll_prependV, simplexBoundary_squared, map_zero, sub_zero]

end EnvLean.SquierGeneralAcyclic.Instances
