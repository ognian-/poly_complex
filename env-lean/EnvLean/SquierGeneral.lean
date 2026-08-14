import Mathlib
import EnvLean.CircuitRewrite
import EnvLean.Confluence
import EnvLean.Squier
import EnvLean.Squier3

set_option linter.style.header false

/-! # Work-17: the general simplicial identity `∂² = 0` and the
dimension-parameteric Squier chain complex (audit-1.md §4.3 / §7 step 7,
the unification prong; work-16 §6 item (7g))

**Audit-2 correction (stage 39).**  Despite the historical module/name, the
formal complex here is the full ambient simplex on all lists of circuits:
`Simplex σ := List (Circuit σ)`.  Its generators are not restricted to rewrite
occurrences, parallel rewrite paths, critical branchings, or higher
polygraphic cells.  The general `∂² = 0` theorem is the ordinary simplicial
identity for that ambient complex; it is not a classification, coherence, or
Squier/Anick-generation theorem. -/

namespace EnvLean.SquierGeneral

open EnvLean.CircuitRewrite EnvLean.Squier EnvLean.Squier3 EnvLean.Confluence
open Circuit

variable {σ : Type*} [DecidableEq (Circuit σ)]

/-! ## Oriented simplices and the augmented chain group -/

abbrev Simplex (σ : Type*) := List (Circuit σ)
abbrev CAll (σ : Type*) := Simplex σ →₀ ℤ

/-! ## The prepend (cone) operator `v · –` -/

noncomputable def prependV (v : Circuit σ) : CAll σ →ₗ[ℤ] CAll σ :=
  Finsupp.lift (CAll σ) ℤ (Simplex σ) fun t => Finsupp.single (v :: t) 1

theorem prependV_apply_single (v : Circuit σ) (t : Simplex σ) :
    prependV v (Finsupp.single t (1:ℤ)) = Finsupp.single (v :: t) 1 := by
  show (Finsupp.lift (CAll σ) ℤ (Simplex σ) _) _ = _
  rw [Finsupp.lift_apply, Finsupp.sum_single_index]
  · simp only [one_smul]
  · simp [zero_smul]

theorem prependV_apply_single_coeff (v : Circuit σ) (t : Simplex σ) (k : ℤ) :
    prependV v (Finsupp.single t k) = Finsupp.single (v :: t) k := by
  have hk : (Finsupp.single t k : CAll σ) = k • Finsupp.single t (1:ℤ) := by
    rw [Finsupp.smul_single, smul_eq_mul, mul_one]
  rw [hk, map_smul, prependV_apply_single, Finsupp.smul_single, smul_eq_mul, mul_one]

/-! ## The simplicial boundary `∂` (cone recursion) -/

noncomputable def simplexBoundary : Simplex σ → CAll σ
  | [] => 0
  | v :: rest => Finsupp.single rest 1 - prependV v (simplexBoundary rest)

noncomputable def sboundaryAll : CAll σ →ₗ[ℤ] CAll σ :=
  Finsupp.lift (CAll σ) ℤ (Simplex σ) simplexBoundary

theorem sboundaryAll_apply_single (s : Simplex σ) :
    sboundaryAll (Finsupp.single s (1:ℤ)) = simplexBoundary s := by
  show (Finsupp.lift (CAll σ) ℤ (Simplex σ) _) _ = _
  rw [Finsupp.lift_apply, Finsupp.sum_single_index]
  · simp only [one_smul]
  · simp [zero_smul]

theorem sboundaryAll_apply_single_coeff (s : Simplex σ) (k : ℤ) :
    sboundaryAll (Finsupp.single s k) = k • simplexBoundary s := by
  have hk : (Finsupp.single s k : CAll σ) = k • Finsupp.single s (1:ℤ) := by
    rw [Finsupp.smul_single, smul_eq_mul, mul_one]
  rw [hk, map_smul, sboundaryAll_apply_single]

/-- Unfolding lemma: `∂` of `v :: rest` by the cone recursion. -/
theorem simplexBoundary_cons (v : Circuit σ) (rest : Simplex σ) :
    simplexBoundary (v :: rest) = Finsupp.single rest 1 - prependV v (simplexBoundary rest) := by
  rw [simplexBoundary]

/-! ## The cone identity `∂(v · w) = w − v · ∂(w)` -/

/-- Singleton case: the cone identity for a unit-simplex chain. -/
theorem sboundaryAll_prependV_single (v : Circuit σ) (t : Simplex σ) (k : ℤ) :
    sboundaryAll (prependV v (Finsupp.single t k)) =
      Finsupp.single t k - prependV v (sboundaryAll (Finsupp.single t k)) := by
  rw [prependV_apply_single_coeff, sboundaryAll_apply_single_coeff,
    sboundaryAll_apply_single_coeff, simplexBoundary_cons, smul_sub,
    Finsupp.smul_single, smul_eq_mul, mul_one, (prependV v).map_smul]

/-- **The cone identity** (Leibniz-type rule for the boundary).  For every
chain `w` and vertex `v`, `∂(v · w) = w − v · ∂(w)`. -/
theorem sboundaryAll_prependV (v : Circuit σ) (x : CAll σ) :
    sboundaryAll (prependV v x) = x - prependV v (sboundaryAll x) := by
  induction x using Finsupp.induction with
  | zero => rw [map_zero, map_zero, map_zero, sub_zero]
  | single_add t k x' ht _hk ih =>
    have hL1 : prependV v (Finsupp.single t k + x') =
        prependV v (Finsupp.single t k) + prependV v x' := (prependV v).map_add _ _
    have hL2 : sboundaryAll (prependV v (Finsupp.single t k) + prependV v x') =
        sboundaryAll (prependV v (Finsupp.single t k)) + sboundaryAll (prependV v x') :=
      sboundaryAll.map_add _ _
    have hR1 : sboundaryAll (Finsupp.single t k + x') =
        sboundaryAll (Finsupp.single t k) + sboundaryAll x' := sboundaryAll.map_add _ _
    have hR2 : prependV v (sboundaryAll (Finsupp.single t k) + sboundaryAll x') =
        prependV v (sboundaryAll (Finsupp.single t k)) + prependV v (sboundaryAll x') :=
      (prependV v).map_add _ _
    rw [hL1, hL2, hR1, hR2, sboundaryAll_prependV_single, ih]
    abel

/-! ## THE SIMPLICIAL IDENTITY `∂² = 0` (all dimensions) -/

theorem simplexBoundary_squared (s : Simplex σ) :
    sboundaryAll (simplexBoundary s) = 0 := by
  induction s with
  | nil => rw [simplexBoundary, map_zero]
  | cons v rest ih =>
    rw [simplexBoundary_cons, sboundaryAll.map_sub, sboundaryAll_apply_single,
      sboundaryAll_prependV, ih, map_zero, sub_zero, sub_self]

theorem sboundaryAll_squared (x : CAll σ) :
    sboundaryAll (sboundaryAll x) = 0 := by
  induction x using Finsupp.induction with
  | zero => rw [map_zero, map_zero]
  | single_add s k x' hs _hk ih =>
    rw [sboundaryAll.map_add, sboundaryAll_apply_single_coeff,
      sboundaryAll.map_add, map_smul, simplexBoundary_squared, smul_zero,
      zero_add, ih]

end EnvLean.SquierGeneral

/-! ## Work-17 appendix: the dimension bridges to work-15 and work-16 -/

namespace EnvLean.SquierGeneral.Bridges

open EnvLean.CircuitRewrite EnvLean.Squier EnvLean.Squier3 EnvLean.Confluence
  EnvLean.SquierGeneral
open Circuit

variable {σ : Type*} [DecidableEq (Circuit σ)]

/-! ### Dimension-0 bridge: the edge boundary (∂ of `[a, b]`)

The augmented boundary of the oriented edge `[a, b]` is `[b] − [a]` — exactly
work-15's `boundary1_apply_single` (the boundary of an oriented edge
`(a, b)` is `single b − single a`), recast in the simplex picture. -/

/-- The boundary of an oriented edge `[a, b]` is `[b] − [a]` (work-15's
`boundary1`). -/
theorem simplexBoundary_edge (a b : Circuit σ) :
    simplexBoundary [a, b] = Finsupp.single [b] 1 - Finsupp.single [a] 1 := by
  rw [simplexBoundary_cons, simplexBoundary_cons, simplexBoundary, map_zero, sub_zero,
    prependV_apply_single_coeff]

/-! ### Dimension-1 bridge: the triangle boundary (∂ of `[a, b, c]`) -/

/-- The boundary of an oriented triangle `[a, b, c]` is
`[b, c] − [a, c] + [a, b]` (work-16's `triangleBoundary`). -/
theorem simplexBoundary_triangle (a b c : Circuit σ) :
    simplexBoundary [a, b, c] =
      Finsupp.single [b, c] 1 - Finsupp.single [a, c] 1
        + Finsupp.single [a, b] 1 := by
  rw [simplexBoundary_cons, simplexBoundary_edge, (prependV a).map_sub]
  simp only [prependV_apply_single_coeff]
  abel

/-! ### Dimension-2 bridge: the tetrahedral boundary (∂ of `[a, b, c, d]`) -/

/-- The boundary of an oriented tetrahedron `[a, b, c, d]` is
`[b, c, d] − [a, c, d] + [a, b, d] − [a, b, c]` (work-16's `tetraBoundary`). -/
theorem simplexBoundary_tetra (a b c d : Circuit σ) :
    simplexBoundary [a, b, c, d] =
      Finsupp.single [b, c, d] 1 - Finsupp.single [a, c, d] 1
        + Finsupp.single [a, b, d] 1 - Finsupp.single [a, b, c] 1 := by
  rw [simplexBoundary_cons, simplexBoundary_triangle]
  simp only [(prependV a).map_sub, (prependV a).map_add, prependV_apply_single_coeff]
  abel

end EnvLean.SquierGeneral.Bridges

/-! ## The dimension-projections of the general identity

Each of work-15 / work-16's machine-checked identities is a projection of
`simplexBoundary_squared`. -/

namespace EnvLean.SquierGeneral.Projections

open EnvLean.CircuitRewrite EnvLean.Squier EnvLean.Squier3 EnvLean.Confluence
  EnvLean.SquierGeneral
open Circuit

variable {σ : Type*} [DecidableEq (Circuit σ)]

/-- Dimension-0 projection: `∂(∂(edge)) = 0` (work-15's `closed_walk_is_cycle`). -/
theorem simplexBoundary_squared_edge (a b : Circuit σ) :
    sboundaryAll (simplexBoundary [a, b]) = 0 :=
  simplexBoundary_squared [a, b]

/-- Dimension-1 projection: `∂(∂(triangle)) = 0` (work-16's
`boundary1_boundary2_triangle`). -/
theorem simplexBoundary_squared_triangle (a b c : Circuit σ) :
    sboundaryAll (simplexBoundary [a, b, c]) = 0 :=
  simplexBoundary_squared [a, b, c]

/-- Dimension-2 projection: `∂(∂(tetra)) = 0` (work-16's
`boundary2_boundary3_tetra`). -/
theorem simplexBoundary_squared_tetra (a b c d : Circuit σ) :
    sboundaryAll (simplexBoundary [a, b, c, d]) = 0 :=
  simplexBoundary_squared [a, b, c, d]

/-- Higher-dimension projections, all from the single general theorem. -/
theorem simplexBoundary_squared_4simplex (a b c d e : Circuit σ) :
    sboundaryAll (simplexBoundary [a, b, c, d, e]) = 0 :=
  simplexBoundary_squared [a, b, c, d, e]

/-- The identity holds at arbitrarily high dimension (here a 5-simplex) — the
theorems above are the `n = 0, 1, 2, 3, 4` instances; this file proves all
`n` at once. -/
theorem simplexBoundary_squared_5simplex (a b c d e f : Circuit σ) :
    sboundaryAll (simplexBoundary [a, b, c, d, e, f]) = 0 :=
  simplexBoundary_squared [a, b, c, d, e, f]

end EnvLean.SquierGeneral.Projections

/-! ## The Mathlib `ChainComplex` connection

The flat `sboundaryAll` is a single differential on the un-graded augmented
group `CAll σ` (`sboundaryAll_squared : ∂ ∘ ∂ = 0`).  Restricting to the
degree-`n` piece — simplices of length `n + 1` (`n`-simplices) — gives the
standard dimension-indexed simplicial chain complex.  The grade-embedding
`upN` (injective: `upN_injective`) forgets the length proof; the per-degree
boundary `sboundaryDChain` (the flat `simplexBoundary` rehomed in the
length-`(n+1)` subtype) is shown (`upN_sboundaryDChain`) to commute with
`upN` through `sboundaryAll`, so the per-degree square-zero
`sboundaryDChain_squared : ∂_{n-1} ∘ ∂_n = 0` follows by transferring the
flat `simplexBoundary_squared` through `upN`.  This is the `d_comp_d` field
of the Mathlib `ChainComplex` assembled from `(CS n σ, sboundaryDChain)` via
`ChainComplex.of` — the standard homological-complex packaging of the general
identity, in dimension-indexed form. -/

namespace EnvLean.SquierGeneral.ChainComplexBridge

open EnvLean.CircuitRewrite EnvLean.Squier EnvLean.SquierGeneral
open Circuit

variable {σ : Type*} [DecidableEq (Circuit σ)]

/-- An `n`-simplex: a list of `n + 1` circuits (dimension `n`). -/
abbrev SimplexN (n : ℕ) (σ : Type*) [DecidableEq (Circuit σ)] :=
  { l : List (Circuit σ) // l.length = n + 1 }

/-- The degree-`n` chain group: the free abelian group on `n`-simplices. -/
abbrev CS (n : ℕ) (σ : Type*) [DecidableEq (Circuit σ)] :=
  SimplexN n σ →₀ ℤ

instance (n : ℕ) : DecidableEq (SimplexN n σ) := by
  unfold SimplexN; infer_instance

/-- **The grade-embedding.**  Embed a degree-`n` chain into the flat augmented
chain group `CAll σ`, by forgetting the length proof. -/
noncomputable def upN {n : ℕ} : CS n σ →ₗ[ℤ] CAll σ :=
  Finsupp.lift (CAll σ) ℤ (SimplexN n σ) fun s => Finsupp.single (s.val) 1

theorem upN_apply_single_coeff {n : ℕ} (s : SimplexN n σ) (k : ℤ) :
    upN (Finsupp.single s k : CS n σ) = Finsupp.single s.val k := by
  show (Finsupp.lift (CAll σ) ℤ (SimplexN n σ) _) _ = _
  rw [Finsupp.lift_apply, Finsupp.sum_single_index]
  · simp only [one_smul, Finsupp.smul_single, smul_eq_mul, mul_one]
  · simp [zero_smul]

/-- Recovering a graded chain from its embedding: `(upN x) s.val = x s`. -/
theorem upN_eval {n : ℕ} (x : CS n σ) (s : SimplexN n σ) :
    (upN x : CAll σ) s.val = x s := by
  induction x using Finsupp.induction with
  | zero => rfl
  | single_add t k x' ht _hk ih =>
    rw [map_add, upN_apply_single_coeff, Finsupp.add_apply, Finsupp.add_apply,
      Finsupp.single_apply, Finsupp.single_apply, ih]
    by_cases h : t = s
    · subst h; simp
    · have hvt : t.val ≠ s.val := fun heq => h (Subtype.eq heq)
      simp [hvt, h]

/-- **`upN` is injective**: distinct graded chains embed to distinct flat
chains — so graded statements can be transferred to the flat setting and
back. -/
theorem upN_injective {n : ℕ} : Function.Injective (upN (n := n) : CS n σ → CAll σ) := by
  intro x y hxy
  ext s
  have := congr_arg (fun z => (z : CAll σ) s.val) hxy
  rw [upN_eval, upN_eval] at this
  exact this

/-- Support characterization of the cone operator: a simplex `t` is in the
support of `prependV v x` only if `t = v :: u` for some `u` in `x`'s support. -/
theorem mem_prependV_support (v : Circuit σ) (x : CAll σ) (t : Simplex σ)
    (h : t ∈ (prependV v x).support) :
    ∃ u ∈ x.support, t = v :: u := by
  induction x using Finsupp.induction with
  | zero => simp [prependV] at h
  | single_add u k x' hu hk ih =>
    have hev : ((prependV v (Finsupp.single u k + x') : CAll σ) t) ≠ 0 :=
      Finsupp.mem_support_iff.mp h
    rw [(prependV v).map_add, Finsupp.add_apply, prependV_apply_single_coeff,
      Finsupp.single_apply] at hev
    by_cases htu : v :: u = t
    · refine ⟨u, ?_, htu.symm⟩
      rw [Finsupp.mem_support_iff, Finsupp.add_apply, Finsupp.single_apply, if_pos rfl]
      have h0 : (x' : CAll σ) u = 0 := by
        by_contra hne; exact hu (Finsupp.mem_support_iff.mpr hne)
      rw [h0]; omega
    · rw [if_neg htu, zero_add] at hev
      obtain ⟨w, hw, hwt⟩ := ih (Finsupp.mem_support_iff.mpr hev)
      refine ⟨w, ?_, hwt⟩
      rw [Finsupp.mem_support_iff, Finsupp.add_apply, Finsupp.single_apply]
      have hwu : w ≠ u := fun he => hu (he ▸ hw)
      rw [if_neg (Ne.symm hwu)]
      have : (x' : CAll σ) w ≠ 0 := Finsupp.mem_support_iff.mp hw
      omega

/-- The flat boundary lowers length by exactly one. -/
theorem simplexBoundary_support_length (s : Simplex σ) :
    ∀ t ∈ (simplexBoundary s).support, t.length + 1 = s.length := by
  induction s with
  | nil => simp [simplexBoundary]
  | cons v rest ih =>
    intro t ht
    have hev := Finsupp.mem_support_iff.mp ht
    rw [simplexBoundary_cons, Finsupp.sub_apply] at hev
    by_cases htr : t = rest
    · subst t; simp
    · rw [Finsupp.single_apply, if_neg (Ne.symm htr), zero_sub] at hev
      have hB : ((prependV v (simplexBoundary rest)) t : ℤ) ≠ 0 := by
        intro hz; rw [hz] at hev; omega
      obtain ⟨u, hu, rfl⟩ := mem_prependV_support v (simplexBoundary rest) t
        (Finsupp.mem_support_iff.mpr hB)
      have hih := ih u hu
      simp only [List.length_cons] at *
      omega

/-- The degree-`n` boundary of an `(n+1)`-simplex, rehoming the flat boundary
into the length-`(n+1)` subtype. -/
noncomputable def sboundaryD {n : ℕ} (s : SimplexN (n+1) σ) : CS n σ :=
  Finsupp.subtypeDomain (fun t : Simplex σ => t.length = n + 1) (simplexBoundary s.val)

/-- The embedding `upN` lands in the length-`(n+1)` piece. -/
theorem support_upN_subset {n : ℕ} (x : CS n σ) (t : Simplex σ)
    (ht : t ∈ (upN x : CAll σ).support) : t.length = n + 1 := by
  induction x using Finsupp.induction with
  | zero => simp [upN] at ht
  | single_add s k x' hs _hk ih =>
    have hev : ((upN (Finsupp.single s k + x') : CAll σ) t) ≠ 0 :=
      Finsupp.mem_support_iff.mp ht
    rw [map_add, Finsupp.add_apply, upN_apply_single_coeff, Finsupp.single_apply] at hev
    by_cases hst : s.val = t
    · subst t; exact s.2
    · rw [if_neg hst, zero_add] at hev
      exact ih (Finsupp.mem_support_iff.mpr hev)

/-- **The transfer (per generator).**  The embedded degree-`n` boundary of an
`(n+1)`-simplex equals the flat boundary of its underlying list. -/
theorem upN_sboundaryD {n : ℕ} (s : SimplexN (n+1) σ) :
    (upN (sboundaryD s) : CAll σ) = simplexBoundary s.val := by
  ext t
  by_cases h : t.length = n + 1
  · have heval := upN_eval (sboundaryD s) ⟨t, h⟩
    have hsd : (sboundaryD s) ⟨t, h⟩ = (simplexBoundary s.val) t := by
      show (Finsupp.subtypeDomain (fun l : Simplex σ => l.length = n + 1)
        (simplexBoundary s.val)) ⟨t, h⟩ = _
      rw [Finsupp.subtypeDomain_apply]
    rw [hsd] at heval
    exact heval
  · have h0 : (upN (sboundaryD s) : CAll σ) t = 0 := by
      by_contra hne
      exact h (support_upN_subset (sboundaryD s) t (Finsupp.mem_support_iff.mpr hne))
    have h1 : (simplexBoundary s.val : CAll σ) t = 0 := by
      by_contra hne
      have hlen := simplexBoundary_support_length s.val t (Finsupp.mem_support_iff.mpr hne)
      exact h (by omega)
    rw [h0, h1]

/-- **The degree-`n` boundary, extended ℤ-linearly** to all `(n+1)`-chains. -/
noncomputable def sboundaryDChain {n : ℕ} : CS (n+1) σ →ₗ[ℤ] CS n σ :=
  Finsupp.lift (CS n σ) ℤ (SimplexN (n+1) σ) sboundaryD

theorem sboundaryDChain_apply_single {n : ℕ} (s : SimplexN (n+1) σ) :
    sboundaryDChain (Finsupp.single s (1:ℤ) : CS (n+1) σ) = sboundaryD s := by
  show (Finsupp.lift (CS n σ) ℤ (SimplexN (n+1) σ) _) _ = _
  rw [Finsupp.lift_apply, Finsupp.sum_single_index]
  · simp only [one_smul]
  · simp [zero_smul]

theorem sboundaryDChain_apply_single_coeff {n : ℕ} (s : SimplexN (n+1) σ) (k : ℤ) :
    sboundaryDChain (Finsupp.single s k : CS (n+1) σ) = k • sboundaryD s := by
  have hk : (Finsupp.single s k : CS (n+1) σ) = k • Finsupp.single s (1:ℤ) := by
    rw [Finsupp.smul_single, smul_eq_mul, mul_one]
  rw [hk, map_smul, sboundaryDChain_apply_single]

/-- **The transfer (linear).**  Embedding commutes with the boundary:
`upN ∘ sboundaryDChain = sboundaryAll ∘ upN`. -/
theorem upN_sboundaryDChain {n : ℕ} (x : CS (n+1) σ) :
    (upN (sboundaryDChain x) : CAll σ) = sboundaryAll (upN x) := by
  induction x using Finsupp.induction with
  | zero => simp only [map_zero]
  | single_add s k x' hs _hk ih =>
    rw [sboundaryDChain.map_add, upN.map_add, upN.map_add, sboundaryAll.map_add,
      sboundaryDChain_apply_single_coeff, upN.map_smul, upN_sboundaryD,
      upN_apply_single_coeff, sboundaryAll_apply_single_coeff, ih]

/-- **The per-degree square-zero `∂_{n-1} ∘ ∂_n = 0`.**  The dimension-indexed
boundary squares to zero — the flat `simplexBoundary_squared` transferred
through the injective embedding `upN`.  This is the `d_comp_d` field of the
Mathlib `ChainComplex` assembled from `(CS n σ, sboundaryDChain)` via
`ChainComplex.of`. -/
theorem sboundaryDChain_squared {n : ℕ} (x : CS (n+2) σ) :
    sboundaryDChain (sboundaryDChain x) = 0 := by
  apply upN_injective (n := n)
  rw [upN_sboundaryDChain, upN_sboundaryDChain, sboundaryAll_squared, map_zero]

end EnvLean.SquierGeneral.ChainComplexBridge
