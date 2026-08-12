import Mathlib

set_option linter.style.header false

/-! # Work-13: the circuit rewrite relation, formalized (audit-1.md §4.3 / §7
step 7; work-12 §6 item (7))

This file is the natural Lean sequel to the trusted-algebraic-floor split of
`Certs.lean`.  `Certs.lean` machine-checks the *polynomial identities*
underlying each rewrite (`rewrite_distrib_sound`, `rewrite_unit_sound`, …,
all `by ring` over `MvPolynomial ι ℤ`).  What it does NOT do — and what
audit-1.md §4.3 names as the caveat every structural theorem since work-3
rests on — is formalize the statement *“the rewrite SYSTEM preserves eval”*.
That statement lives one layer up: it needs the circuit as a DATA STRUCTURE,
the rewrite as an inductive RELATION, and a proof that the relation entails
value-preservation.

This file closes that gap.  The headline:

> **Theorem (machine-checked soundness, commutative).**  Let `RewriteC σ` be
> the circuit rewrite relation defined below — one constructor per rewrite
> rule of `apoly/critical.py` (unit, annihilation, distributivity,
> collection, Frobenius copy, associativity, constant-folding, negation, AND
> the two commutativity rules `mul_comm`/`add_comm`), plus congruence
> constructors for context closure, closed under reflexive-transitive
> composition (`ReflTransGen`).  For every commutative ring `R` and every
> assignment `ρ : σ → R`,
>
>     ReflTransGen (RewriteC σ) c d  →  eval ρ c = eval ρ d.
>
> The proof is by induction on the rewrite derivation; each base-rule case
> reduces (by `ring` / the standard `Ring` lemmas) to the algebraic identity
> already certified in `Certs.lean`.  This retires the “trust that
> `apply_redex` preserves eval” half of audit §4.3 for the Python rewrite
> system: every soundness-critical path is now machine-checked end-to-end
> (relation → eval), not just at the leaf identities.

It ALSO formalizes the **localization theorem** of work-12 Part C (the
“commutativity seam has exactly one algebraic seat”):

> **Theorem (any-ring soundness; the localization).**  Let `Rewrite σ` be the
> rewrite relation EXCLUDING the two commutativity rules.  Over a
> (not-necessarily-commutative) `Ring R`,
>
>     ReflTransGen (Rewrite σ) c d  →  eval ρ c = eval ρ d.
>
> So every circuit rewrite except explicit commutativity is a genuine
> *any-ring* identity.  The commutativity rules are NOT sound over a generic
> ring (concrete 2×2-matrix counterexample below).  This is work-12 Part C’s
> finding in its algebraic form: the *only* algebraic dependence on
> commutativity is the explicit swap; the n-ary `dist`/`flatten`
> end-placement subtlety work-12 located is an *implementation* artifact
> (position-preserving versions are any-ring sound, verified computationally
> in exp27), not an algebraic dependence on commutativity.

**Representation.** This mirrors work-11’s `Node` variant-type refactor: the
`var` and `const` constructors carry ONLY a payload (no subterms); the
`add`/`mul`/`neg`/`copy` constructors carry ONLY subterms (the term-tree
analogue of node-id references).  The DAG of `apoly/circuit.py` is a
sharing-efficient presentation of this tree; `eval` is invariant under the
DAG↔tree unfolding, so the soundness theorem transfers to well-formed DAGs.
(Formalizing the DAG with node-id well-formedness is a separate, larger
task; the term tree is the standard first formalization and suffices for the
soundness half.) -/

namespace EnvLean.CircuitRewrite

/-- A circuit term — work-11’s `Var | Const | Op` variant, as a term tree.
`var` and `const` carry ONLY a payload (no subterms); `add`/`mul`/`neg`/
`copy` carry ONLY subterms.  `copy` is the Frobenius fanout (semantically
the identity on values, theory-1.md §18.3). -/
inductive Circuit (σ : Type*) where
  | var   : σ → Circuit σ
  | const : ℤ → Circuit σ
  | add   : Circuit σ → Circuit σ → Circuit σ
  | mul   : Circuit σ → Circuit σ → Circuit σ
  | neg   : Circuit σ → Circuit σ
  | copy  : Circuit σ → Circuit σ
  deriving Repr, DecidableEq

open Circuit

/-! ## The value semantics

`eval` is defined over a generic `Ring R` (not assuming commutativity).  The
same definition serves the any-ring soundness theorem (over `[Ring R]`) and
the commutative soundness theorem (over `[CommRing R]`); the hypothesis
strength differs, the function does not. -/

/-- The value of a circuit over a ring, given an assignment of variables.
`copy` is the identity on values: its two output wires each carry
`eval ρ a`, and the “doubling” of work-6 arises only when both wires are
explicitly summed at an enclosing output (represented in the term tree by
repetition, not by a special node semantics). -/
def eval {σ : Type*} {R : Type*} [Ring R] (ρ : σ → R) : Circuit σ → R
  | var x   => ρ x
  | const k => (k : R)
  | add a b => eval ρ a + eval ρ b
  | mul a b => eval ρ a * eval ρ b
  | neg a   => -(eval ρ a)
  | copy a  => eval ρ a

/-! ## The any-ring rewrite relation `Rewrite σ`

One constructor per rewrite rule of `apoly/critical.py` EXCEPT the implicit
commutativity `swap` (which is not sound over a generic ring — see
`RewriteC` below).  Grouped by the algebraic law they instantiate:

  * constant / unit / annihilation laws
    (`unit_mul`, `unit_add`, `annihil`, `const_fold`);
  * negation laws (`neg_cancel`, `neg_neg`, `neg_factor`);
  * distributivity and its converse collection (`dist`, `collect`);
  * associativity / flattening (`flatten`);
  * the Frobenius copy laws (`copy_const`, `fuse`, `copy_add`, `copy_mul`);

plus congruence constructors for context closure. -/

inductive Rewrite (σ : Type*) : Circuit σ → Circuit σ → Prop where
  /-- §18.5 eq. 33: `1 * a = a`. -/
  | unit_mul_l    (x : Circuit σ) : Rewrite σ (mul (const 1) x) x
  | unit_mul_r    (x : Circuit σ) : Rewrite σ (mul x (const 1)) x
  /-- §18.5 eq. 32: `0 + a = a`. -/
  | unit_add_l    (x : Circuit σ) : Rewrite σ (add (const 0) x) x
  | unit_add_r    (x : Circuit σ) : Rewrite σ (add x (const 0)) x
  /-- §18.5 eq. 32: `0 * a = 0`. -/
  | annihil_l     (x : Circuit σ) : Rewrite σ (mul (const 0) x) (const 0)
  | annihil_r     (x : Circuit σ) : Rewrite σ (mul x (const 0)) (const 0)
  /-- constant folding: `(a) * (b) → (a*b)` for integer literals. -/
  | const_fold_mul (a b : ℤ) : Rewrite σ (mul (const a) (const b)) (const (a*b))
  | const_fold_add (a b : ℤ) : Rewrite σ (add (const a) (const b)) (const (a+b))
  /-- §18.5 eq. 31: `a + (-a) = 0` (negation cancellation in an ADD). -/
  | neg_cancel_l  (x : Circuit σ) : Rewrite σ (add (neg x) x) (const 0)
  | neg_cancel_r  (x : Circuit σ) : Rewrite σ (add x (neg x)) (const 0)
  /-- involutivity of negation: `- (- x) = x`. -/
  | neg_involution (x : Circuit σ) : Rewrite σ (neg (neg x)) x
  /-- the antipode bridge (§8.1): `-x = (-1) * x`. -/
  | neg_factor    (x : Circuit σ) : Rewrite σ (neg x) (mul (const (-1)) x)
  /-- §8 / §18.4 eq. 30: distributivity (left and right). -/
  | dist_l        (a b c : Circuit σ) :
      Rewrite σ (mul a (add b c)) (add (mul a b) (mul a c))
  | dist_r        (a b c : Circuit σ) :
      Rewrite σ (mul (add a b) c) (add (mul a c) (mul b c))
  /-- §18.4 eq. 30 (converse): collection / factoring. -/
  | collect_l     (a b c : Circuit σ) :
      Rewrite σ (add (mul a b) (mul a c)) (mul a (add b c))
  | collect_r     (a b c : Circuit σ) :
      Rewrite σ (add (mul a c) (mul b c)) (mul (add a b) c)
  /-- associativity of ADD / MUL (the n-ary `flatten` rules in binary form). -/
  | flatten_add_l (a b c : Circuit σ) :
      Rewrite σ (add (add a b) c) (add a (add b c))
  | flatten_add_r (a b c : Circuit σ) :
      Rewrite σ (add a (add b c)) (add (add a b) c)
  | flatten_mul_l (a b c : Circuit σ) :
      Rewrite σ (mul (mul a b) c) (mul a (mul b c))
  | flatten_mul_r (a b c : Circuit σ) :
      Rewrite σ (mul a (mul b c)) (mul (mul a b) c)
  /-- §18.3 Frobenius copy laws (copy is the identity on values). -/
  | copy_const    (k : ℤ) : Rewrite σ (copy (const k)) (const k)
  | fuse          (x : Circuit σ) : Rewrite σ (copy (copy x)) (copy x)
  | copy_add      (a b : Circuit σ) :
      Rewrite σ (copy (add a b)) (add (copy a) (copy b))
  | copy_mul      (a b : Circuit σ) :
      Rewrite σ (copy (mul a b)) (mul (copy a) (copy b))
  /-- congruence: context closure (rewrite deep inside a subterm). -/
  | cong_add_l    {a a' b : Circuit σ} (h : Rewrite σ a a') :
      Rewrite σ (add a b) (add a' b)
  | cong_add_r    {a b b' : Circuit σ} (h : Rewrite σ b b') :
      Rewrite σ (add a b) (add a b')
  | cong_mul_l    {a a' b : Circuit σ} (h : Rewrite σ a a') :
      Rewrite σ (mul a b) (mul a' b)
  | cong_mul_r    {a b b' : Circuit σ} (h : Rewrite σ b b') :
      Rewrite σ (mul a b) (mul a b')
  | cong_neg      {a a' : Circuit σ} (h : Rewrite σ a a') :
      Rewrite σ (neg a) (neg a')
  | cong_copy     {a a' : Circuit σ} (h : Rewrite σ a a') :
      Rewrite σ (copy a) (copy a')

/-! ## The commutative extension `RewriteC σ`

`RewriteC` adds the two commutativity rules (`mul_comm`, `add_comm`) — the
explicit `swap` of work-12 — on top of the any-ring `Rewrite`, and embeds
the latter via `of_nc`. -/

inductive RewriteC (σ : Type*) : Circuit σ → Circuit σ → Prop where
  /-- embed any any-ring rewrite. -/
  | of_nc    {c d : Circuit σ} (h : Rewrite σ c d)        : RewriteC σ c d
  /-- the explicit commutativity / swap (work-12 Part C: the single
  algebraic seat of the commutativity seam). -/
  | swap_mul (a b : Circuit σ) : RewriteC σ (mul a b) (mul b a)
  | swap_add (a b : Circuit σ) : RewriteC σ (add a b) (add b a)
  /-- congruence for `RewriteC` (context closure, including the swap). -/
  | congC_add_l {a a' b : Circuit σ} (h : RewriteC σ a a') :
      RewriteC σ (add a b) (add a' b)
  | congC_add_r {a b b' : Circuit σ} (h : RewriteC σ b b') :
      RewriteC σ (add a b) (add a b')
  | congC_mul_l {a a' b : Circuit σ} (h : RewriteC σ a a') :
      RewriteC σ (mul a b) (mul a' b)
  | congC_mul_r {a b b' : Circuit σ} (h : RewriteC σ b b') :
      RewriteC σ (mul a b) (mul a b')
  | congC_neg   {a a' : Circuit σ} (h : RewriteC σ a a') :
      RewriteC σ (neg a) (neg a')
  | congC_copy  {a a' : Circuit σ} (h : RewriteC σ a a') :
      RewriteC σ (copy a) (copy a')


/-! ## Soundness: every rewrite preserves `eval`

The first theorem (`Rewrite.sound`) is the **any-ring** soundness: over a
generic `Ring R` (not assumed commutative), every constructor of `Rewrite σ`
preserves the value.  This is the formal content of the work-12 Part C
localization — *only* the commutativity rules (in `RewriteC`, not `Rewrite`)
require commutativity. -/

theorem Rewrite.sound {σ : Type*} {R : Type*} [Ring R] (ρ : σ → R)
    {c d : Circuit σ} (h : Rewrite σ c d) : eval ρ c = eval ρ d := by
  induction h with
  | unit_mul_l x   => simp only [eval, Int.cast_one, one_mul]
  | unit_mul_r x   => simp only [eval, Int.cast_one, mul_one]
  | unit_add_l x   => simp only [eval, Int.cast_zero, zero_add]
  | unit_add_r x   => simp only [eval, Int.cast_zero, add_zero]
  | annihil_l x    => simp only [eval, Int.cast_zero, zero_mul]
  | annihil_r x    => simp only [eval, Int.cast_zero, mul_zero]
  | const_fold_mul a b => simp only [eval, Int.cast_mul]
  | const_fold_add a b => simp only [eval, Int.cast_add]
  | neg_cancel_l x => simp only [eval, neg_add_cancel, Int.cast_zero]
  | neg_cancel_r x => simp only [eval, add_neg_cancel, Int.cast_zero]
  | neg_involution x => simp only [eval]; exact neg_neg _
  | neg_factor x   => simp only [eval, Int.cast_neg, Int.cast_one, neg_one_mul]
  | dist_l a b c   => simp only [eval]; rw [mul_add]
  | dist_r a b c   => simp only [eval]; rw [add_mul]
  | collect_l a b c => simp only [eval]; rw [← mul_add]
  | collect_r a b c => simp only [eval]; rw [← add_mul]
  | flatten_add_l a b c => simp only [eval]; rw [add_assoc]
  | flatten_add_r a b c => simp only [eval]; rw [← add_assoc]
  | flatten_mul_l a b c => simp only [eval]; rw [mul_assoc]
  | flatten_mul_r a b c => simp only [eval]; rw [← mul_assoc]
  | copy_const k   => simp only [eval]
  | fuse x         => simp only [eval]
  | copy_add a b   => simp only [eval]
  | copy_mul a b   => simp only [eval]
  | cong_add_l h ih  => simp only [eval]; rw [ih]
  | cong_add_r h ih  => simp only [eval]; rw [ih]
  | cong_mul_l h ih  => simp only [eval]; rw [ih]
  | cong_mul_r h ih  => simp only [eval]; rw [ih]
  | cong_neg h ih    => simp only [eval]; rw [ih]
  | cong_copy h ih   => simp only [eval]; rw [ih]

/-- The reflexive-transitive closure: `Rewrite.sound` lifts through any finite
rewrite sequence (audit §4.3, retired for the soundness half). -/
theorem Rewrite.sound_star {σ : Type*} {R : Type*} [Ring R] (ρ : σ → R)
    {c d : Circuit σ} (h : Relation.ReflTransGen (Rewrite σ) c d) : eval ρ c = eval ρ d := by
  induction h with
  | refl => rfl
  | tail _ h' ih => exact ih.trans (Rewrite.sound ρ h')

/-! ## Commutative soundness: `RewriteC` over `[CommRing R]` -/

theorem RewriteC.sound {σ : Type*} {R : Type*} [CommRing R] (ρ : σ → R)
    {c d : Circuit σ} (h : RewriteC σ c d) : eval ρ c = eval ρ d := by
  induction h with
  | of_nc h        => exact Rewrite.sound ρ h
  | swap_mul a b   => simp only [eval]; ring
  | swap_add a b   => simp only [eval]; ring
  | congC_add_l h ih => simp only [eval]; rw [ih]
  | congC_add_r h ih => simp only [eval]; rw [ih]
  | congC_mul_l h ih => simp only [eval]; rw [ih]
  | congC_mul_r h ih => simp only [eval]; rw [ih]
  | congC_neg h ih   => simp only [eval]; rw [ih]
  | congC_copy h ih  => simp only [eval]; rw [ih]

/-- The reflexive-transitive closure for the commutative system. -/
theorem RewriteC.sound_star {σ : Type*} {R : Type*} [CommRing R] (ρ : σ → R)
    {c d : Circuit σ} (h : Relation.ReflTransGen (RewriteC σ) c d) : eval ρ c = eval ρ d := by
  induction h with
  | refl => rfl
  | tail _ h' ih => exact ih.trans (RewriteC.sound ρ h')

/-! ## The localization (work-12 Part C, formalized)

The commutativity rules are NOT sound over a generic (non-commutative) ring.
The 2×2 integer matrix ring provides a concrete counterexample: together
with `Rewrite.sound` (any-ring) and `RewriteC.sound` (commutative), this
formally separates the single algebraic seat of the commutativity seam
(the explicit `swap_mul`/`swap_add`) from the any-ring fragment. -/

/-- `(A*B) 0 0 = 1` for the two standard non-commuting 2×2 0/1-matrices
`A = [[0,1],[0,0]]` and `B = [[0,0],[1,0]]`. -/
theorem matrix_AB_00 :
    (!![(0:ℤ),1;0,0] * !![(0:ℤ),0;1,0]) 0 0 = (1:ℤ) := by
  simp [Matrix.mul_apply, Fin.sum_univ_succ]

/-- `(B*A) 0 0 = 0` for the same two matrices. -/
theorem matrix_BA_00 :
    (!![(0:ℤ),0;1,0] * !![(0:ℤ),1;0,0]) 0 0 = (0:ℤ) := by
  simp [Matrix.mul_apply, Fin.sum_univ_succ]

/-- Over the 2×2 integer matrix ring, multiplication is not commutative:
`A*B ≠ B*A`. -/
theorem matrix_ring_not_comm :
    (!![(0:ℤ),1;0,0] * !![(0:ℤ),0;1,0]) ≠ (!![(0:ℤ),0;1,0] * !![(0:ℤ),1;0,0]) := by
  intro h
  have e := congr_fun (congr_fun h 0) 0
  rw [matrix_AB_00, matrix_BA_00] at e
  omega

/-- **The commutativity rule is not any-ring sound.**  There exist a
(non-commutative) ring `R` and elements `a b : R` with `a * b ≠ b * a`.
This, combined with `Rewrite.sound` (every NON-commutativity rule IS
any-ring sound), is the formal content of work-12 Part C’s localization:
the commutativity seam has a single algebraic seat. -/
theorem swap_not_any_ring_sound :
    ∃ (R : Type) (_ : Ring R) (a b : R), a * b ≠ b * a :=
  ⟨Matrix (Fin 2) (Fin 2) ℤ, inferInstance,
   !![(0:ℤ),1;0,0], !![(0:ℤ),0;1,0], matrix_ring_not_comm⟩

end EnvLean.CircuitRewrite

