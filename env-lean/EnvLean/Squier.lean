import Mathlib
import EnvLean.CircuitRewrite
import EnvLean.Confluence

set_option linter.style.header false

/-! # Work-15: closed-walk chains (historically called the Squier 2-complex)

**Audit-2 correction (stage 39).**  This file does **not** formalise the
Squier rewriting 2-complex and does not prove a π₁ or finite-derivation-type
(FDT) theorem.  The earlier work-15 description is retracted.

The exact formal object is an ambient closed-walk chain complex:

  * `C1 σ` is free on every ordered pair of circuits, not on occurrences of
    one-step rewrites.  It therefore contains non-rewrite edges and does not
    distinguish parallel rules or redex positions with the same endpoints.
  * `WalkValid` describes forward rewrite walks, but `Squier2Cell` has no
    `WalkValid` field.  Its data only say that an arbitrary circuit list is
    nonempty and has equal endpoints.
  * `cell_boundary_is_cycle` and `chain_complex_condition` are consequently
    pure telescoping identities for arbitrary closed vertex walks.  They do
    not show that the walks are rewrite diamonds or that a critical-pair
    family generates all rewrite-path relations.

The concrete `cpN_cell` values below are closed lists, but their definitions
do not carry proofs that consecutive pairs are rewrite edges or that the
lists encode the two typed branches of the corresponding joinability
diagram.  In particular, closing a list by returning to its peak introduces
an ordered-pair generator independently of whether that reverse traversal is
a rewrite.

Thus matrix observations such as `b1 = 0` in finite experiments are finite
homology evidence for the implemented approximation only.  They do not
compute the fundamental group and do not establish FDT.  A genuine
polygraphic model must retain rule/redex occurrences as 1-cells and typed
pairs of parallel rewrite paths as 2-cells.

The algebra proved here remains valid: `∂₁` sends `(a,b)` to `[b]-[a]`,
`∂₂` sums the ordered pairs along a closed list, and `∂₁ ∘ ∂₂ = 0`
over `ℤ` by telescoping. -/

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

/-! ## Closed-walk generators (not typed Squier 2-cells) -/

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

/-- A closed-walk-shaped generator, retained under the historical name
`Squier2Cell` for API compatibility.  It contains no `WalkValid` proof and
no pair of typed parallel rewrite paths.  Consequently an inhabitant is not,
by itself, a 2-cell of a Squier/polygraphic rewriting complex. -/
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
  /-- **Closure**: `first = last`.  This makes the list telescope to a cycle;
  without rewrite-path data it is not a joinability certificate. -/
  closed : first = last

/-- `∂₂` on a single 2-cell: the formal sum of oriented edges along the
cell's boundary walk. -/
noncomputable def cellBoundary (c : Squier2Cell σ) : C1 σ :=
  walkBoundary c.walk

/-- The boundary of a closed-list generator is a 1-cycle.  This is exactly
the endpoint-cancellation lemma `boundary1_walkBoundary_head_last`; it uses
no rewrite relation, confluence, critical-pair coverage, or FDT hypothesis. -/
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

/-- The ambient closed-list boundary satisfies `∂₁ ∘ ∂₂ = 0` on a
single generator, by telescoping and linearity.  This does not identify
`C1`/`C2` with the cells of a rewrite complex. -/
theorem boundary1_boundary2_single (c : Squier2Cell σ) (k : ℤ) :
    boundary1 (boundary2 (Finsupp.single c k : C2 σ)) = 0 := by
  rw [boundary2_apply_single_coeff, boundary1.map_smul, cell_boundary_is_cycle, smul_zero]

/-- The ambient closed-list boundary satisfies `∂₁ ∘ ∂₂ = 0` on every
2-chain.  The result is a valid integral chain identity, but is not a
statement about π₁, FDT, or completeness of rewrite 2-cells. -/
theorem chain_complex_condition (x : C2 σ) :
    boundary1 (boundary2 x) = 0 := by
  induction x using Finsupp.induction with
  | zero => rw [map_zero, map_zero]
  | single_add c k x' hc _hk ih =>
    rw [boundary2.map_add, boundary1.map_add, boundary1_boundary2_single,
        zero_add, ih]

end EnvLean.Squier

/-! ## Work-15 appendix: closed lists named after five critical overlaps

These values are closed-list generators associated informally with five
critical overlaps.  The structure stores neither `WalkValid` nor the two
`ReflTransGen (RewriteC σ)` branches from `Confluence.lean`; the cycle
theorems below therefore follow solely from list closure.  They must not be
read as machine-checked Squier cells or as a critical-pair/FDT certificate. -/

namespace EnvLean.Squier.CriticalCells

open Relation EnvLean.CircuitRewrite EnvLean.Confluence
open Circuit

variable {σ : Type*} [DecidableEq (Circuit σ)]

/-! ### CP-6 `1·(b+c)` — unit × distributivity (no AC) -/

/-- The peak `1·(b+c)`, the two one-step reducts (`unit_mul_l` vs `dist_l`),
and the common reduct `b+c` discussed by work-14.  This value merely lists
the peak and reduct-shaped vertices and closes back to the peak; its closure
field is not a proof of the external joinability paths. -/
noncomputable def cp6_cell (b c : Circuit σ) : Squier2Cell σ where
  walk := [mul (const 1) (add b c), add b c,
           add (mul (const 1) b) (mul (const 1) c), mul (const 1) (add b c)]
  walk_nonempty := List.cons_ne_nil _ _
  first := mul (const 1) (add b c)
  last := mul (const 1) (add b c)
  first_eq := by simp
  last_eq := by simp [listLast]
  closed := rfl

/-- The closed CP-6-labelled list has telescoping boundary. -/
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

/-! ### Simultaneous telescoping result

The five `cpN_cell_is_cycle` theorems combine the same closed-list
telescoping fact.  The independent joinability theorems in `Confluence.lean`
remain useful, but they are not fields of these values and the result below
does not connect their typed paths to these list edges. -/

/-- All five overlap-labelled closed lists have telescoping boundary. -/
theorem critical_overlaps_cells_are_cycles :
    (∀ b c : Circuit σ, boundary1 (cellBoundary (cp6_cell b c)) = 0)
    ∧ (∀ b c : Circuit σ, boundary1 (cellBoundary (cp7_cell b c)) = 0)
    ∧ (∀ a b : Circuit σ, boundary1 (cellBoundary (cp9_cell a b)) = 0)
    ∧ (∀ a b c : Circuit σ, boundary1 (cellBoundary (cp4_cell a b c)) = 0)
    ∧ (∀ a b c d : Circuit σ, boundary1 (cellBoundary (cp1_cell a b c d)) = 0) :=
  ⟨cp6_cell_is_cycle, cp7_cell_is_cycle, cp9_cell_is_cycle, cp4_cell_is_cycle,
   cp1_cell_is_cycle⟩

end EnvLean.Squier.CriticalCells
