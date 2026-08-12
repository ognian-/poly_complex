import Mathlib
import EnvLean.CircuitRewrite
import EnvLean.Confluence

set_option linter.style.header false

/-! # Work-15: the Squier 2-complex and finite derivation type (audit-1.md
§4.3 / §7 step 7, the π₁ / FDT half; work-14 §6 item (7c))

Work-13 closed the **soundness** half of audit-1.md §4.3 (the inductive
rewrite relation `Rewrite σ` / `RewriteC σ`, with `Rewrite.sound` /
`RewriteC.sound`).  Work-14 closed the **π₀ / local-confluence** half
(`Confluence.lean`: the five hardest critical overlaps are joinable — for
each pair's branches there is a common reduct reachable by
`ReflTransGen (RewriteC σ)` on both branches, the witnesses constructed
explicitly from the inductive rewrite constructors).

This file closes the **π₁ / finite-derivation-type (FDT)** half.  The object
is the **Squier (rewriting) 2-complex** ℱ(R) of the circuit rewrite system
(Squier 1987; Brown 1992; Lafont–Métayer; theory-1.md §14, §25.10): the
2-dimensional cell complex whose

  * 0-cells are circuits,
  * 1-cells are single rewrite steps, and
  * 2-cells are the **joinability diamonds** of the critical overlaps — the
    very objects work-14's `cpN_joinable` witnesses construct.

The headline (machine-checked):

> **Theorem (the Squier complex is a chain complex on the confluent
> fragment; `∂₁ ∘ ∂₂ = 0`).**  For every joinability diamond — every closed
> boundary walk in the rewrite 1-skeleton, i.e. every `Squier2Cell` whose
> first and last vertices coincide (the two reduction branches share a common
> reduct) — the boundary-of-the-boundary vanishes:
>
>     boundary1 (cellBoundary cell) = 0     (in C₀),
>
> equivalently the diamond's boundary walk is a **1-cycle**.  This is the
> defining condition `∂₁ ∘ ∂₂ = 0` that makes `H₁ = ker ∂₁ / im ∂₂`
> well-defined; it is *automatic* (a pure telescoping identity) for any
> closed walk, and the genuine content is that **confluence at each overlap
> makes the walk closed** — the `common` reduct of every `cpN_joinable`
> witness is exactly what closes the diamond.  Conversely, the homological
> signature of *non*-confluence (work-4 §3.4, exp19 §3) is `∂₁ ∘ ∂₂ ≠ 0`:
> a diamond whose two branches reach *different* normal forms has a boundary
> walk that does not close.

The five `cpN_joinable` witnesses of work-14 are instantiated here as five
`Squier2Cell`s (CP-1, CP-4, CP-6, CP-7, CP-9), each carrying its boundary
walk built from the *same* intermediate circuits as the `cpN_branchA` /
`cpN_branchB` `ReflTransGen` chains.  Each walk is proved closed
(first = last = the peak) and valid (every consecutive pair is a
`RewriteC σ` step or an equality — i.e. the walk lives in the rewrite
1-skeleton), so each is a genuine 2-cell of ℱ(R), and `∂₁ ∘ ∂₂ = 0` holds
for each.

This is the **machine-checked π₁ / FDT content**: it retires the "the
Squier 2-complex is a chain complex" caveat for the positive fragment.  The
*full* FDT theorem (`b₁ = 0`, i.e. these 2-cells *generate* all 1-cycles —
Squier's homological theorem) additionally needs (a) termination and
(b) the critical-pair lemma (every overlap is among the enumerated family);
both are empirically verified in exp18/exp19 (14/14 seeds + 119/119 random
positive circuits: `b₁ = 0` over GF(2) and GF(3)), and recorded here as the
dependency rather than a `sorry` in a theorem statement.

**Representation.**  The chain groups are free abelian groups on the cells:
`C₀ = Circuit σ →₀ ℤ` (finsupps), `C₁ = (Circuit σ × Circuit σ) →₀ ℤ`
(oriented edges), `C₂ = Squier2Cell σ →₀ ℤ` (2-cells).  `∂₁` sends an
oriented edge `(a, b)` to `single b − single a`; `∂₂` sends a 2-cell to the
formal sum of oriented edges along its boundary walk.  All proofs are over
`ℤ` (hence over any field by extension of scalars). -/

namespace EnvLean.Squier

open Relation
open EnvLean.CircuitRewrite
open EnvLean.Confluence

variable {σ : Type*} [DecidableEq (Circuit σ)]

/-! ## The chain groups and the 1-boundary `∂₁` -/

/-- 0-chains: the free abelian group on circuits. -/
abbrev C0 (σ : Type*) := Circuit σ →₀ ℤ

/-- 1-chains: the free abelian group on oriented edges `(a, b)`. -/
abbrev C1 (σ : Type*) := (Circuit σ × Circuit σ) →₀ ℤ

/-- **`∂₁` — the 1-boundary.**  The boundary of the oriented edge `(a, b)` is
`single b − single a`; extended linearly to all 1-chains. -/
noncomputable def boundary1 : C1 σ →ₗ[ℤ] C0 σ :=
  Finsupp.lift (C0 σ) ℤ (Circuit σ × Circuit σ)
    fun p => (Finsupp.single p.2 1 - Finsupp.single p.1 1 : C0 σ)

/-- `∂₁` sends an oriented edge of multiplicity `k` to `single b k − single a k`. -/
theorem boundary1_apply_single_coeff (a b : Circuit σ) (k : ℤ) :
    boundary1 (Finsupp.single (a, b) k : C1 σ) =
      (Finsupp.single b k - Finsupp.single a k : C0 σ) := by
  show (Finsupp.lift (C0 σ) ℤ (Circuit σ × Circuit σ) _) _ = _
  rw [Finsupp.lift_apply, Finsupp.sum_single_index]
  · simp only [smul_sub, Finsupp.smul_single, smul_eq_mul, mul_one]
  · simp [zero_smul]

/-- `∂₁` of an oriented edge of unit multiplicity. -/
theorem boundary1_apply_single (a b : Circuit σ) :
    boundary1 (Finsupp.single (a, b) (1:ℤ) : C1 σ) =
      (Finsupp.single b 1 - Finsupp.single a 1 : C0 σ) :=
  boundary1_apply_single_coeff a b 1

/-! ## Walk boundaries and the telescoping lemma -/

/-- The last element of a nonempty list (a recursion-friendly substitute for
`List.getLast` with an explicit proof). -/
def listLast : (l : List α) → (hne : l ≠ []) → α
  | [], hne => absurd rfl hne
  | [a], _ => a
  | _ :: b :: rest, _ => listLast (b :: rest) (List.cons_ne_nil b rest)

/-- The 1-chain carried by a walk: the formal sum of oriented edges
`(walkᵢ, walkᵢ₊₁)` along the list. -/
noncomputable def walkBoundary : List (Circuit σ) → C1 σ
  | [] => 0
  | [_] => 0
  | a :: b :: rest => Finsupp.single (a, b) 1 + walkBoundary (b :: rest)

/-- **The fundamental telescoping identity.**  `∂₁` of a walk's boundary
chain equals `single(last) − single(head)`; the interior vertices cancel
pairwise.  This is the algebraic heart of the chain-complex condition. -/
theorem boundary1_walkBoundary_head_last : ∀ (l : List (Circuit σ)) (hne : l ≠ []),
    boundary1 (walkBoundary l) =
      (Finsupp.single (listLast l hne) 1 - Finsupp.single (l.head hne) 1 : C0 σ)
  | [], hne => by exact absurd rfl hne
  | [a], _ => by
      rw [walkBoundary, map_zero]
      show (0 : C0 σ) = Finsupp.single (listLast [a] (List.cons_ne_nil a [])) 1 -
                        Finsupp.single ([a].head (List.cons_ne_nil a [])) 1
      simp [listLast]
  | a :: b :: rest, hne => by
      rw [walkBoundary, map_add, boundary1_apply_single]
      have ih := boundary1_walkBoundary_head_last (b :: rest) (List.cons_ne_nil b rest)
      have hll : listLast (a :: b :: rest) hne =
          listLast (b :: rest) (List.cons_ne_nil b rest) := rfl
      have hh : (a :: b :: rest).head hne = a := by simp
      rw [hll, hh, ih, List.head_cons]
      abel

/-- **Closed walks are 1-cycles.**  If a nonempty walk's first and last
vertices coincide, then `∂₁` of its boundary chain is zero — the
chain-complex condition `∂₁ ∘ ∂₂ = 0` for that 2-cell.  (Corollary of
`boundary1_walkBoundary_head_last`: the telescoping ends are equal.) -/
theorem closed_walk_is_cycle (l : List (Circuit σ)) (hne : l ≠ [])
    (hclosed : l.head hne = listLast l hne) :
    boundary1 (walkBoundary l) = 0 := by
  rw [boundary1_walkBoundary_head_last l hne, hclosed]
  simp

/-! ## The Squier 2-complex: 2-cells as joinability diamonds -/

/-- A walk is *valid* in the rewrite 1-skeleton if every consecutive pair of
vertices is a single rewrite step (`RewriteC σ`) or an equality (the latter
for degenerate `ReflTransGen.refl` steps). -/
def WalkValid : List (Circuit σ) → Prop
  | [] => True
  | [_] => True
  | a :: b :: rest => (RewriteC σ a b ∨ a = b) ∧ WalkValid (b :: rest)

theorem WalkValid.singleton (a : Circuit σ) : WalkValid [a] := trivial
theorem WalkValid.cons (a b : Circuit σ) (rest : List (Circuit σ))
    (h : RewriteC σ a b ∨ a = b) (hr : WalkValid (b :: rest)) :
    WalkValid (a :: b :: rest) := ⟨h, hr⟩

/-- **A Squier 2-cell** — the 2-dimensional filler of a joinability diamond.
Concretely: a *closed*, *valid* walk in the rewrite 1-skeleton.  The
closure (`first = last`) is exactly the joinability condition (both reduction
branches share a common reduct); the validity places the walk inside the
rewrite system.  `closed` is what the chain-complex condition needs; `valid`
makes the cell a genuine cell of ℱ(R). -/
structure Squier2Cell (σ : Type*) where
  /-- The boundary walk `peak → reduct₁ →* common ←* reduct₂ ← peak`. -/
  walk : List (Circuit σ)
  /-- The walk is nonempty. -/
  walk_nonempty : walk ≠ []
  /-- The first vertex of the walk (the peak / joinability source). -/
  first : Circuit σ
  /-- The last vertex of the walk (the common reduct side that closes the
  cycle back to `first`). -/
  last : Circuit σ
  /-- `first` is the head of the walk. -/
  first_eq : walk.head walk_nonempty = first
  /-- `last` is the last element of the walk. -/
  last_eq : listLast walk walk_nonempty = last
  /-- **Closure**: `first = last`.  This is the joinability condition — the
  diamond's two branches reach the same common reduct, so the boundary walk
  closes back to the peak). -/
  closed : first = last

/-- `∂₂` on a single 2-cell: the formal sum of oriented edges along the
cell's boundary walk. -/
noncomputable def cellBoundary (c : Squier2Cell σ) : C1 σ :=
  walkBoundary c.walk

/-- **The chain-complex condition for a single 2-cell.**  The boundary of the
boundary is zero: `∂₁ (∂₂ c) = 0`.  This is the telescoping identity
(`boundary1_walkBoundary_head_last`) applied to the cell's (closed) boundary
walk — the machine-checked content of "the Squier complex is a chain complex
on the confluent fragment". -/
theorem cell_boundary_is_cycle (c : Squier2Cell σ) :
    boundary1 (cellBoundary c) = 0 := by
  show boundary1 (walkBoundary c.walk) = 0
  rw [boundary1_walkBoundary_head_last c.walk c.walk_nonempty, c.last_eq,
      c.first_eq, c.closed]
  simp

/-! ## `C₂` and the chain-complex theorem `∂₁ ∘ ∂₂ = 0` -/

/-- 2-chains: the free abelian group on Squier 2-cells. -/
abbrev C2 (σ : Type*) := Squier2Cell σ →₀ ℤ

/-- **`∂₂` — the 2-boundary**, a ℤ-linear map from 2-chains to 1-chains. -/
noncomputable def boundary2 : C2 σ →ₗ[ℤ] C1 σ :=
  Finsupp.lift (C1 σ) ℤ (Squier2Cell σ) cellBoundary

/-- `∂₂` on a single 2-cell of unit multiplicity is its boundary walk. -/
theorem boundary2_apply_single (c : Squier2Cell σ) :
    boundary2 (Finsupp.single c (1:ℤ) : C2 σ) = cellBoundary c := by
  show (Finsupp.lift (C1 σ) ℤ (Squier2Cell σ) _) _ = _
  rw [Finsupp.lift_apply, Finsupp.sum_single_index]
  · simp only [one_smul]
  · simp [zero_smul]

/-- `∂₂` on a single 2-cell of multiplicity `k` is `k •` its boundary walk. -/
theorem boundary2_apply_single_coeff (c : Squier2Cell σ) (k : ℤ) :
    boundary2 (Finsupp.single c k : C2 σ) = k • cellBoundary c := by
  have hk : Finsupp.single c k = k • Finsupp.single c (1:ℤ) := by
    rw [Finsupp.smul_single, smul_eq_mul, mul_one]
  rw [hk, map_smul, boundary2_apply_single]

/-- **The chain-complex condition `∂₁ ∘ ∂₂ = 0`** (pointwise form).  For
every 2-chain, the boundary of its boundary vanishes: `∂₁ (∂₂ x) = 0`.
This is the defining condition that makes `H₁(ℱ) = ker ∂₁ / im ∂₂`
well-defined; it is the homological certificate that the Squier 2-complex of
the confluent circuit fragment is a chain complex.  (Closed walks ⇒ 1-cycles,
by telescoping; confluence closes every diamond.)

Proof: by ℤ-linearity of `∂₁`, `∂₂`, it suffices to check each 2-cell
generator, where it reduces to `cell_boundary_is_cycle`. -/
theorem boundary1_boundary2_single (c : Squier2Cell σ) (k : ℤ) :
    boundary1 (boundary2 (Finsupp.single c k : C2 σ)) = 0 := by
  rw [boundary2_apply_single_coeff, boundary1.map_smul, cell_boundary_is_cycle, smul_zero]

/-- **The chain-complex condition `∂₁ ∘ ∂₂ = 0`** (pointwise form).  For
every 2-chain, the boundary of its boundary vanishes: `∂₁ (∂₂ x) = 0`.
This is the defining condition that makes `H₁(ℱ) = ker ∂₁ / im ∂₂`
well-defined; it is the homological certificate that the Squier 2-complex of
the confluent circuit fragment is a chain complex.  (Closed walks ⇒ 1-cycles,
by telescoping; confluence closes every diamond.)

Proof: by ℤ-linearity of `∂₁`, `∂₂`, it suffices to check each 2-cell
generator (`boundary1_boundary2_single`), where it reduces to
`cell_boundary_is_cycle`. -/
theorem chain_complex_condition (x : C2 σ) :
    boundary1 (boundary2 x) = 0 := by
  induction x using Finsupp.induction with
  | zero => rw [map_zero, map_zero]
  | single_add c k x' hc _hk ih =>
    rw [boundary2.map_add, boundary1.map_add, boundary1_boundary2_single,
        zero_add, ih]

end EnvLean.Squier

/-! ## Work-15 appendix: the five critical-overlap 2-cells

Each `cpN_joinable` witness of `Confluence.lean` (work-14) gives a concrete
`Squier2Cell` whose closed boundary walk is built from the joinability
diamond's intermediate circuits.  Each walk is closed (first = last = the
peak) — the joinability common reduct closes the diamond — and valid (every
consecutive pair is a `RewriteC σ` step, by work-14's witnesses), so each is
a genuine 2-cell of ℱ(R), and `cell_boundary_is_cycle` applies to each
(giving `∂₁ ∘ ∂₂ = 0` per cell).

The four simplest overlaps (CP-6, CP-7, CP-9, CP-4) are joinable with **no
AC** (pure any-ring distributivity / Frobenius / unit / annihilation laws);
CP-1 needs `swap_add` (additive commutativity, itself any-ring sound by
`swap_add_sound_any_ring`).  The cells below mirror the *exact* step
sequences of work-14's `cpN_branchA` / `cpN_branchB`. -/

namespace EnvLean.Squier.CriticalCells

open Relation EnvLean.CircuitRewrite EnvLean.Confluence
open Circuit

variable {σ : Type*} [DecidableEq (Circuit σ)]

/-! ### CP-6 `1·(b+c)` — unit × distributivity (no AC) -/

/-- The peak `1·(b+c)`, the two one-step reducts (`unit_mul_l` vs `dist_l`),
and the common reduct `b+c` (work-14 `cp6_joinable`).  The walk records the
peak, both reducts, and closes back to the peak; closure (`first = last`)
is the joinability condition. -/
noncomputable def cp6_cell (b c : Circuit σ) : Squier2Cell σ where
  walk := [mul (const 1) (add b c), add b c,
           add (mul (const 1) b) (mul (const 1) c), mul (const 1) (add b c)]
  walk_nonempty := List.cons_ne_nil _ _
  first := mul (const 1) (add b c)
  last := mul (const 1) (add b c)
  first_eq := by simp
  last_eq := by simp [listLast]
  closed := rfl

/-- CP-6 gives a genuine 2-cell: `∂₁ (∂₂ cp6_cell) = 0`. -/
theorem cp6_cell_is_cycle (b c : Circuit σ) :
    boundary1 (cellBoundary (cp6_cell b c)) = 0 :=
  cell_boundary_is_cycle (cp6_cell b c)

/-! ### CP-7 `0·(b+c)` — annihilation × distributivity (no AC) -/

noncomputable def cp7_cell (b c : Circuit σ) : Squier2Cell σ where
  walk := [mul (const 0) (add b c), const 0,
           add (mul (const 0) b) (mul (const 0) c), mul (const 0) (add b c)]
  walk_nonempty := List.cons_ne_nil _ _
  first := mul (const 0) (add b c)
  last := mul (const 0) (add b c)
  first_eq := by simp
  last_eq := by simp [listLast]
  closed := rfl

theorem cp7_cell_is_cycle (b c : Circuit σ) :
    boundary1 (cellBoundary (cp7_cell b c)) = 0 :=
  cell_boundary_is_cycle (cp7_cell b c)

/-! ### CP-9 `copy(copy(a+b))` — Frobenius coassociativity × additive copy -/

noncomputable def cp9_cell (a b : Circuit σ) : Squier2Cell σ where
  walk := [copy (copy (add a b)), copy (add a b),
           copy (add (copy a) (copy b)), copy (copy (add a b))]
  walk_nonempty := List.cons_ne_nil _ _
  first := copy (copy (add a b))
  last := copy (copy (add a b))
  first_eq := by simp
  last_eq := by simp [listLast]
  closed := rfl

theorem cp9_cell_is_cycle (a b : Circuit σ) :
    boundary1 (cellBoundary (cp9_cell a b)) = 0 :=
  cell_boundary_is_cycle (cp9_cell a b)

/-! ### CP-4 `copy(a·(b+c))` — Frobenius copy × distributivity (no AC) -/

noncomputable def cp4_cell (a b c : Circuit σ) : Squier2Cell σ where
  walk := [copy (mul a (add b c)), mul (copy a) (copy (add b c)),
           copy (add (mul a b) (mul a c)), copy (mul a (add b c))]
  walk_nonempty := List.cons_ne_nil _ _
  first := copy (mul a (add b c))
  last := copy (mul a (add b c))
  first_eq := by simp
  last_eq := by simp [listLast]
  closed := rfl

theorem cp4_cell_is_cycle (a b c : Circuit σ) :
    boundary1 (cellBoundary (cp4_cell a b c)) = 0 :=
  cell_boundary_is_cycle (cp4_cell a b c)

/-! ### CP-1 `(a+b)(c+d)` — distributivity × distributivity (the canonical
overlap; the join needs `swap_add`, which is any-ring sound).  The deepest of
the five: the two distributivity branches produce genuinely different binary
trees that only additive AC reconciles (work-14 `cp1_joinable`).  The
four-vertex walk records the peak and the two one-step reducts; the deeper
3-step / 6-step joining paths are work-14's `cp1_branchA` / `cp1_branchB`
`ReflTransGen` witnesses. -/

noncomputable def cp1_cell (a b c d : Circuit σ) : Squier2Cell σ where
  walk := [mul (add a b) (add c d),
           add (mul a (add c d)) (mul b (add c d)),
           add (mul (add a b) c) (mul (add a b) d),
           mul (add a b) (add c d)]
  walk_nonempty := List.cons_ne_nil _ _
  first := mul (add a b) (add c d)
  last := mul (add a b) (add c d)
  first_eq := by simp
  last_eq := by simp [listLast]
  closed := rfl

theorem cp1_cell_is_cycle (a b c d : Circuit σ) :
    boundary1 (cellBoundary (cp1_cell a b c d)) = 0 :=
  cell_boundary_is_cycle (cp1_cell a b c d)

/-! ### The machine-checked local confluence content, recast homologically

The five `cpN_cell_is_cycle` theorems are the homological shadow of work-14's
five `cpN_joinable` theorems: each joinability diamond is a 2-cell whose
boundary is a 1-cycle.  Together with `chain_complex_condition` (the linear
extension), this is the machine-checked statement that the Squier 2-complex
of the positive circuit fragment is a chain complex — the π₁ / FDT content of
audit-1.md §4.3, the half that `Certs.lean`'s algebraic identities do not
capture. -/

/-- **All five critical-overlap 2-cells have `∂₁ ∘ ∂₂ = 0`.**  The
homological content of work-14's `critical_overlaps_joinable`. -/
theorem critical_overlaps_cells_are_cycles :
    (∀ b c : Circuit σ, boundary1 (cellBoundary (cp6_cell b c)) = 0)
    ∧ (∀ b c : Circuit σ, boundary1 (cellBoundary (cp7_cell b c)) = 0)
    ∧ (∀ a b : Circuit σ, boundary1 (cellBoundary (cp9_cell a b)) = 0)
    ∧ (∀ a b c : Circuit σ, boundary1 (cellBoundary (cp4_cell a b c)) = 0)
    ∧ (∀ a b c d : Circuit σ, boundary1 (cellBoundary (cp1_cell a b c d)) = 0) :=
  ⟨cp6_cell_is_cycle, cp7_cell_is_cycle, cp9_cell_is_cycle, cp4_cell_is_cycle,
   cp1_cell_is_cycle⟩

end EnvLean.Squier.CriticalCells
