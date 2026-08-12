# Work log — formalizing the circuit rewrite relation: machine-checked
# soundness and the localization of the commutativity seam
# (audit-1.md §4.3 / §7 step 7; work-12 §6 item (7))

This log takes the step the retrospective audit ranks as **independent of the
whole rewrite-system frontier** and which **every structural theorem since
work-3 has rested on as an unverified assumption**: define the circuit rewrite
relation in Lean as an inductive predicate and prove, mechanically, that it
preserves `eval`.  Audit §4.3 states the caveat verbatim:

> The headline theorems — confluence (w3), finite derivation type (w4),
> contractibility (w5/w6) — are **not** machine-checked.  They rest on
> exhaustive Python enumeration over hand-picked seeds + pseudo-random
> stress … .  The four "hard critical pair" lemmas certify that the two
> branches of each pair agree *as polynomials* — which is trivially true
> (every rewrite preserves `eval`) and is *not* the structural joinability
> that is the actual content of confluence.

And audit §7(7) prescribes the fix:

> Define the circuit rewrite relation as an inductive relation; prove
> termination + local confluence + `b_d = 0` mechanically.  Retires the
> "trust the enumeration" caveat (§4.3) …  Independent of (1)–(6) and can
> run in parallel from w3's option (D) onward.

Work-12 §6 item (7) sharpened it into a **clean first target** now that the
representation is type-safe (work-11) and the localization theorem is
identified (work-12 Part C):

> A Lean proof would define the circuit rewrite relation inductively over the
> `Var | Const | Op` representation (work-11) and prove the any-ring
> soundness mechanically, retiring the "trust the enumeration" caveat
> (audit §4.3) for at least the soundness half.

This log takes that step.  The headline:

> **Theorem (machine-checked soundness).**  The circuit rewrite relation is
> now an inductive predicate `Rewrite σ : Circuit σ → Circuit σ → Prop` in a
> new Lean file (`EnvLean/CircuitRewrite.lean`), one constructor per rewrite
> rule of `apoly/critical.py` (unit, annihilation, distributivity,
> collection, Frobenius copy, associativity, constant-folding, negation),
> plus congruence constructors for context closure, plus the reflexive-
> transitive closure.  Two soundness theorems are proved by induction on the
> derivation, every base case reducing to a `Ring`/`CommRing` lemma:
>
> * **`Rewrite.sound`** over a generic `[Ring R]` — the **any-ring**
>   soundness.  Every constructor of `Rewrite σ` (which excludes
>   commutativity) preserves `eval`, in any ring, commutative or not.  This
>   is the formal content of work-12 Part C's localization.
> * **`RewriteC.sound`** over `[CommRing R]` — the **commutative**
>   soundness, adding the two commutativity rules `swap_mul`/`swap_add`.
>
> * **`swap_not_any_ring_sound`** — the commutativity rule is *not* any-ring
>   sound: a concrete 2×2 integer-matrix counterexample (`A·B ≠ B·A`)
>   witnesses that `swap` genuinely requires commutativity.
>
> Taken together these formally locate the commutativity seam at **exactly
> one algebraic seat** (`swap`) and retire audit §4.3's "trust that
> `apply_redex` preserves eval" for the soundness half: every soundness-
> critical path is now machine-checked end-to-end (relation → eval), not
> just at the leaf identities of `Certs.lean`.

This **retires audit-1.md §4.3** for the soundness half and **completes
audit-1.md §7(7)'s "soundness half" target**.  It is the last of the audit's
seven "sized to one work log" recommendations to remain open: steps 1, 3, 4, 6
were taken in work-7/9/10/8; step 2 in work-11; step 5's symmetric half in
work-12; and **step 7's soundness half here**.  (Step 5's braid half and
step 7's confluence/π₁/π₂ halves remain — see §6.)

Everything below was produced with **Environment C** (Lean 4 v4.33.0 +
Mathlib v4.33.0) for the formalization and **Environment A** (conda `apoly`:
Python + SymPy + NumPy) for the cross-checking experiment.  One new Lean file
(`env-lean/EnvLean/CircuitRewrite.lean`, 317 lines, 8 soundness/localization theorems + 1 `eval` definition + 3 inductive types (`Circuit`, `Rewrite`, `RewriteC`), builds clean, one Lean import added (`EnvLean.lean`), one new Python
experiment (`experiments/exp28_lean_soundness.py`, 476 lines, 15/15 checks).
**No Environment B (Julia) and no Python library changes were needed or
made** — the `apoly/` source is line-for-line unchanged; the contribution is
purely the Lean formalization layer and its Python cross-check.  The 27 prior
experiments reproduce **byte-for-byte**; exp28 is the new cross-check.
Captured output: `results/run_all_work13.txt` (28 experiments, 0 errors,
1929 lines).

---

## 0. Goal and scope

| audit-1.md / theory / work ref. | object | implemented as |
|---|---|---|
| §4.3 / §7(7) | the circuit as a Lean data structure | `Circuit σ` inductive (mirrors work-11's variant) |
| §7(7) | the inductive rewrite relation | `Rewrite σ`, `RewriteC σ` |
| §7(7) | `Rewrite → eval-preserving` | `Rewrite.sound`, `RewriteC.sound` (+ `*_star` RT closures) |
| work-12 Part C | the localization (only `swap` needs comm) | `Rewrite.sound` over `[Ring R]` + `swap_not_any_ring_sound` |
| §4.3 | cross-check Lean ↔ Python implementation | `exp28_lean_soundness.py` (15 checks) |

The new Lean API is `EnvLean.CircuitRewrite` (`Circuit`, `eval`, `Rewrite`,
`RewriteC`, the four soundness theorems, the matrix lemmas), imported by the
`EnvLean` library target; the full Stage-I/II.5/III/carrier/Morse/cat/
incidence/secondary API is unchanged.

---

## 1. The opportunity (audit-1.md §4.3 / §7(7), re-verified)

Before writing Lean I re-verified that the gap is exactly where the audit
says.  `Certs.lean` (435 lines, unchanged by this log) machine-checks the
*algebraic identities* each rewrite rests on — `rewrite_distrib_sound`,
`rewrite_unit_sound`, `cp1_dist_dist_joinable`, …, all `by ring` over
`MvPolynomial ι ℤ`.  What it does **not** contain is the statement that
matters for the structural theorems: *the rewrite relation preserves `eval`*.
That statement is one type level up.  It needs the circuit as a term, the
rewrite as a relation between terms, and a proof that the relation entails
value-preservation.  None of those exist in `Certs.lean`; the audit's
"trust the enumeration" caveat is the consequence — every Python
`apply_redex` call is *asserted* sound, never *proved* sound against a
formal relation.

Work-12 made the gap tractable in two ways.  First, work-11 retired the
payload/reference hazard by making `Node` a genuine variant (`Var(name) |
Const(value) | Op(op, args)`), so the Lean mirror is clean: payload-carrying
constructors and op-carrying constructors are different types, and there is
no id/payload conflation to model.  Second, work-12 Part C identified the
**localization theorem** as the natural first structural statement — "every
rewrite except explicit commutativity is an any-ring identity" — and verified
it computationally (exp27).  Formalizing *that* is simultaneously (a) a
soundness theorem (every rewrite preserves `eval`) and (b) a localization
theorem (only `swap` needs commutativity), in one inductive relation.

I confirmed the rule inventory is exactly the 16 rules of
`apoly/critical.py` (`SHRINK ∪ EXPAND ∪ COMPLETION ∪ {copy-const}`) plus the
commutativity `swap` from work-12's `apoly.braided`, and that each has a
clean algebraic identity as its soundness proof (none requires anything
beyond the `Ring`/`CommRing` axioms).  That bounded the formalization to one
file.

---

## 2. Process narrative

I took the audit's prescription (`Var | Const | Op` + inductive rewrite
relation + mechanical soundness) and work-12's localization target, and
reduced them to the smallest formalization that (a) machine-checks the
soundness of the whole system and (b) cleanly separates the any-ring rules
from the commutativity rules.

1. **The representation.**  A term-tree inductive `Circuit σ` mirrors
   work-11's variant *faithfully at the constructor level*: `var`/`const`
   carry **only** a payload (no subterms); `add`/`mul`/`neg`/`copy` carry
   **only** subterms (the term-tree analogue of id-references).  The choice
   of *tree* over *DAG* is deliberate and documented in the file: the Python
   circuit is a sharing-efficient DAG, but `eval` is invariant under the
   DAG↔tree unfolding (an n-ary `ADD/MUL` is the left-fold of binary
   `add/mul`), so a soundness theorem over the tree transfers to well-formed
   DAGs.  Formalizing the DAG with node-id well-formedness is a separate,
   larger task; the tree is the standard first formalization and suffices
   for the soundness half.  Part E of exp28 verifies the transfer
   computationally (516/516).

2. **The any-ring rewrite relation `Rewrite σ`.**  One constructor per
   Python rule, grouped by algebraic law: constant/unit/annihilation
   (`unit_mul_l/r`, `unit_add_l/r`, `annihil_l/r`, `const_fold_mul/add`),
   negation (`neg_cancel_l/r`, `neg_involution`, `neg_factor`),
   distributivity & collection (`dist_l/r`, `collect_l/r`), associativity
   (`flatten_add_l/r`, `flatten_mul_l/r`), the Frobenius copy laws
   (`copy_const`, `fuse`, `copy_add`, `copy_mul`), plus six congruence
   constructors (`cong_add_l/r`, `cong_mul_l/r`, `cong_neg`, `cong_copy`)
   for context closure.  **No commutativity constructor** — by design: the
   whole point of separating `Rewrite` from `RewriteC` is that `Rewrite` is
   the any-ring fragment.  (One subtlety caught during development: the
   constructor names `neg_neg`, `mul_comm`, `add_comm` collide with the
   Mathlib lemmas of the same name inside the namespace; renamed to
   `neg_involution`, `swap_mul`, `swap_add` to disambiguate.)

3. **The commutative extension `RewriteC σ`.**  `RewriteC` embeds `Rewrite`
   via `of_nc` and adds the two commutativity rules `swap_mul`/`swap_add`
   (work-12's explicit `swap`), plus its own congruence family.  This is the
   full commutative rewrite system the Python `apply_redex` + `apply_swap`
   implements.

4. **The soundness proofs.**  `Rewrite.sound` is proved over `[Ring R]` —
   **not** `[CommRing R]` — by induction on the rewrite derivation.  Each
   base case unfolds `eval` (`simp only [eval]`) and closes with the
   standard `Ring` lemma: `one_mul`/`mul_one`/`zero_add`/`add_zero` for the
   unit rules (after folding the integer cast via `Int.cast_one`/
   `Int.cast_zero`), `zero_mul`/`mul_zero` for annihilation,
   `Int.cast_mul`/`Int.cast_add` for constant folding, `neg_add_cancel`/
   `add_neg_cancel` for negation cancellation, `neg_neg` for involutivity,
   `Int.cast_neg`/`Int.cast_one`/`neg_one_mul` for the antipode bridge
   (`-x = (-1)·x`), `mul_add`/`add_mul` (and their converses) for
   distributivity/collection, `add_assoc`/`mul_assoc` (and converses) for
   flattening.  The copy laws reduce to `eval (copy a) = eval a`
   definitionally.  The congruence cases use the induction hypothesis.  The
   key point: **none of these lemmas assumes commutativity**, so the proof
   goes through over a generic `Ring R`.  (The `ring` tactic, which assumes
   `[CommRing]`, is used only for the `swap_mul`/`swap_add` cases of
   `RewriteC.sound` — exactly the two cases that *need* commutativity.)
   The reflexive-transitive closures `Rewrite.sound_star`/`RewriteC.sound_star`
   lift the one-step theorems through `Relation.ReflTransGen` by a one-line
   induction (`ih.trans (sound ρ h')`).

5. **The localization counterexample.**  To make the separation *sharp* — not
   just "`Rewrite.sound` holds over `[Ring R]`" but "`swap` *cannot* be in
   `Rewrite` because it is false over a generic ring" — I formalized the
   concrete 2×2 integer-matrix counterexample.  `matrix_AB_00` and
   `matrix_BA_00` compute `(A·B) 0 0 = 1` and `(B·A) 0 0 = 0` for the two
   standard non-commuting 0/1-matrices (`A = [[0,1],[0,0]]`,
   `B = [[0,0],[1,0]]`); `matrix_ring_not_comm` concludes `A·B ≠ B·A`; and
   `swap_not_any_ring_sound` packages it as the existential "there exist a
   non-commutative ring `R` and `a b : R` with `a·b ≠ b·a`."  Together with
   `Rewrite.sound`, this is the formal statement that the commutativity seam
   has exactly one algebraic seat.

6. **The Python cross-check (exp28).**  Rather than leave the Lean ↔ Python
   correspondence informal, exp28 verifies it directly: (A) the rule-set
   correspondence table (every Python rule ↔ a Lean constructor, with `swap`
   the sole `RewriteC`-only rule); (B) commutative soundness (every
   `apply_redex` preserves `eval_circuit`, 996/996 — the computational
   shadow of `RewriteC.sound`); (C) localization (every rule preserves
   `eval_q` identically in `q` except `swap`, the shadow of `Rewrite.sound`
   over `[Ring R]`, *plus* a faithful reproduction of work-12's
   placement-dependence finding for `dist`/`flatten-mul`); (D) the matrix
   counterexample (numpy cross-check of `matrix_AB_00`/`matrix_BA_00`/
   `matrix_ring_not_comm`); (E) the tree↔DAG eval bridge (516/516).

None of this touched the Python rewrite-system *logic* — `apoly/` is
line-for-line unchanged.  The contribution is purely the Lean formalization
layer laid alongside the existing `Certs.lean` and its Python cross-check.

---

## 3. Verified results, theorem by theorem (Lean) + part by part (exp28)

### 3.1 The Lean theorems (`EnvLean/CircuitRewrite.lean`, builds clean)

```
inductive Circuit (σ)        -- var | const | add | mul | neg | copy  (work-11 variant)
def eval {R} [Ring R] (ρ)    -- the value over a generic (non-comm) ring

inductive Rewrite (σ)        -- 26 base constructors + 6 congruence (NO commutativity)
inductive RewriteC (σ)       -- Rewrite + swap_mul/swap_add + congruence

theorem Rewrite.sound      [Ring R]    : Rewrite σ c d      → eval ρ c = eval ρ d
theorem Rewrite.sound_star [Ring R]    : ReflTransGen (Rewrite σ) c d → eval ρ c = eval ρ d
theorem RewriteC.sound     [CommRing R]: RewriteC σ c d     → eval ρ c = eval ρ d
theorem RewriteC.sound_star[CommRing R]: ReflTransGen (RewriteC σ) c d → eval ρ c = eval ρ d

theorem matrix_AB_00         : (A·B) 0 0 = 1     (A = !![0,1;0,0], B = !![0,0;1,0])
theorem matrix_BA_00         : (B·A) 0 0 = 0
theorem matrix_ring_not_comm : A·B ≠ B·A
theorem swap_not_any_ring_sound : ∃ R [Ring R] (a b : R), a * b ≠ b * a
```

All proofs are by induction on the rewrite derivation; each base case is a
one-line `Ring`/`CommRing` lemma.  The `lake build EnvLean` succeeds with 0
errors (8710 jobs).

### 3.2 Part A — rule-set correspondence (exp28, 5/5)

```
  Python rule      Lean constructor                   relation
  unit-mul         unit_mul_l / unit_mul_r            Rewrite
  unit-add         unit_add_l / unit_add_r            Rewrite
  annihil          annihil_l / annihil_r              Rewrite
  const-fold-mul   const_fold_mul                     Rewrite
  const-fold-add   const_fold_add                     Rewrite
  neg-cancel       neg_cancel_l / neg_cancel_r        Rewrite
  neg-neg          neg_involution                     Rewrite
  neg-factor       neg_factor                         Rewrite
  dist             dist_l / dist_r                    Rewrite
  collect          collect_l / collect_r              Rewrite
  flatten-add      flatten_add_l / flatten_add_r      Rewrite
  flatten-mul      flatten_mul_l / flatten_mul_r      Rewrite
  copy-const       copy_const                         Rewrite
  fuse             fuse                               Rewrite
  copy-add         copy_add                           Rewrite
  copy-mul         copy_mul                           Rewrite
  swap             swap_mul / swap_add                RewriteC (comm only)
  [PASS] every Python rule (16) is mapped to a Lean constructor
  [PASS] the Lean map adds exactly one rule (swap) beyond the Python rule set
  [PASS] the RewriteC-only rule is `swap`
  [PASS] all non-swap rules map to the any-ring relation Rewrite
```

### 3.3 Part B — commutative soundness (exp28, 1/1)

```
  commutative soundness: 996/996 redex applications preserve eval_circuit
  [PASS] every apply_redex preserves eval_circuit (seeds + 400 random circuits)
```

This is the computational shadow of `RewriteC.sound`: every Python rewrite,
applied to every findable redex on every seed + 400 random circuits,
preserves `eval_circuit`.  (The Lean theorem proves the same statement for
the formal relation; this verifies the Python implementation matches it.)

### 3.4 Part C — localization (exp28, 5/5) — the heart

```
  reference-impl any-ring (skew-q) soundness, rule by rule:
    annihil/collect/const-fold-*/copy-*/fuse/neg-*/unit-*   any-ring SOUND  (all n/n)
    dist               71 /   92   placement-DEPENDENT (work-12)
    flatten-add        64 /   64   any-ring SOUND
    flatten-mul        71 /   84   placement-DEPENDENT (work-12)
  [PASS] every rule in ANY_RING_REF_SOUND is skew-sound in the reference impl
  [PASS] dist/flatten-mul show the work-12 placement dependence (reference impl)

  swap (commutativity): 13/41 applications change eval_q
  [PASS] swap is any-ring-UNsound (the single algebraic seat of commutativity)

  position-preserving dist/flatten (= the Lean binary representation):
    dist           20 / 20   skew-sound
    flatten-mul     3 /  3   skew-sound
  [PASS] position-preserving dist/flatten-mul are any-ring sound (placement was the only issue)
  [PASS] the commutativity seam has exactly ONE algebraic seat (swap only)
```

This is the computational shadow of `Rewrite.sound` over `[Ring R]`.  A rule
is any-ring sound iff it preserves `eval_q` *identically in q* (not just at
`q = 1`); the experiment confirms every rule does **except `swap`**, which
genuinely exchanges factors.  Crucially, the experiment also **reproduces
work-12 Part C's structural finding**: the n-ary reference implementations of
`dist` and `flatten-mul` show a placement dependence (they relocate the
distributed/flattened MUL factor to the *end* of the arg list), which is an
*implementation* artifact of the n-ary representation — **not** an algebraic
dependence on commutativity.  The position-preserving versions (= the Lean
binary constructors `dist_l`/`flatten_mul_l`, which have no "end of arg list"
to relocate to) are any-ring sound.  This is the precise sense in which the
Lean binary representation *sidesteps* the work-12 placement subtlety: binary
`dist` is inherently position-preserving.  (`flatten-add` is sound even in
the reference impl, because reordering ADD arguments is harmless in any ring
— the sum is commutative regardless.)

### 3.5 Part D — the matrix counterexample (exp28, 3/3)

```
  A·B = [[1, 0], [0, 0]]    [matches Lean matrix_AB_00]
  B·A = [[0, 0], [0, 1]]    [matches Lean matrix_BA_00]
  [PASS] A·B ≠ B·A          [matches Lean matrix_ring_not_comm]
```

numpy cross-check of the Lean witness matrices.  This is the computational
ground of `swap_not_any_ring_sound`.

### 3.6 Part E — the tree↔DAG eval bridge (exp28, 1/1)

```
  [PASS] binary-tree eval == n-ary-DAG eval_circuit (516/516: seeds + 500 random)
```

The Lean `eval` is defined on a binary tree; the Python `eval_circuit` on an
n-ary DAG.  The bridge (an n-ary `ADD/MUL` is the left-fold of binary
`add/mul`) holds on every seed and 500 random circuits, so the Lean
soundness theorem transfers to the Python DAG.  This is what makes the
representation choice (tree over DAG) honest.

`exp28` summary: **15/15 checks passed.**

---

## 4. Headline findings

1. **The circuit rewrite system preserves `eval` — now machine-checked.**
   `Rewrite.sound` / `RewriteC.sound` prove, by induction on the inductive
   rewrite relation, that every rewrite preserves the value.  This retires
   audit §4.3's "trust that `apply_redex` preserves eval" caveat for the
   soundness half: the soundness-critical path is now end-to-end machine-
   checked (relation → eval), not just at the leaf identities of
   `Certs.lean`.

2. **The localization theorem (work-12 Part C) is machine-checked.**
   `Rewrite.sound` holds over a generic `[Ring R]` — *every* constructor of
   `Rewrite` (which excludes commutativity) is an any-ring identity.  The
   commutativity rules `swap_mul`/`swap_add` live in the separate `RewriteC`
   and are *not* any-ring sound (`swap_not_any_ring_sound`, witnessed by the
   2×2 matrix counterexample).  This formally locates the commutativity seam
   at exactly one algebraic seat — sharpening work-12's computational
   finding into a theorem.

3. **The Lean binary representation sidesteps the work-12 placement
   subtlety.**  Work-12 found that the n-ary reference implementations of
   `dist`/`flatten-mul` relocate a MUL factor to the end of the arg list — a
   second, implementation-level seat of the commutativity seam.  The Lean
   binary constructors `dist_l`/`flatten_mul_l` are *inherently*
   position-preserving (there is no arg list to relocate within), so they
   fall in the any-ring-sound bucket directly; exp28 confirms the
   position-preserving Python versions match them (20/20, 3/3).  The
   placement dependence is thus localized to the *n-ary implementation*,
   invisible to the formal binary relation — a clean division between the
   algebra (any-ring sound) and the presentation (placement-dependent).

4. **The representation transfer (tree ↔ DAG) is verified.**  The Lean
   soundness theorem is over a term tree; the Python implementation is an
   n-ary DAG.  exp28 Part E confirms the two `eval`s agree on every seed +
   500 random circuits (516/516), so the theorem transfers.  This is what
   licenses the tree-over-DAG choice and keeps the formalization honest.

5. **No Julia and no Python library changes were needed or made.**  The
   `apoly/` source is line-for-line unchanged; the contribution is purely
   the new Lean file and its Python cross-check.  Honest scope: this log is
   the **soundness half** of audit §7(7) — it machine-checks that the
   rewrite relation preserves `eval`.  The **confluence half** (local
   confluence → Newman's lemma → unique normal forms) and the **π₁/π₂
   halves** (`b₁ = 0` → finite derivation type; contractibility of the
   Squier tower) remain "trust the enumeration": they require formalizing
   the critical-pair overlap structure and the Squier complex, which is the
   natural sequel (§6).

---

## 5. Reproducibility

```bash
# Environment C — Lean 4 v4.33.0 + Mathlib v4.33.0
cd /home/ogi/github/poly_complex/env-lean
export PATH="$HOME/.elan/bin:$PATH"
lake build EnvLean                                  # ~5 s incremental; 8710 jobs

# Environment A — Python + SymPy + NumPy
source $HOME/miniforge3/bin/activate && conda activate apoly
cd /home/ogi/github/poly_complex
python experiments/exp28_lean_soundness.py          # the cross-check (~5 s)

# full regression: all 28 experiments (~190 s total; exp05/22/23/24/25 use Sage)
for n in 01 02 03 04 05 06 07 08 09 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28; do
    python experiments/exp${n}_*.py
done
```

Captured output: `results/run_all_work13.txt` (28 experiments, 0 errors,
1929 lines).  A normalized diff of experiments 01–27 against the work-12
baseline (`results/run_all_work12.txt`) — stripping the harness exit-markers
and any run-to-run timing — is **empty**: experiments 01–27 reproduce
byte-for-byte, confirming the formalization layer is purely additive.
Every headline number reproduces: exp12 separation (11 vs 729), exp18
confluence (41/41), exp19 FDT (14/14 + 120/120, `b₁ = 0`), exp20/21
contractibility (14/14 + 119/119), exp22 carrier (6/6 balls), exp23 Morse
(eq. 37 + `χ(CatPhi) = Φ`), exp26 Node-variant guard (27/27), exp27 braided
refinement (23/23).  Environments B (Julia) is unchanged; Environment C
(Lean) gains the one new file and the one new import.

---

## 6. What this opens up (next stages, re-sequenced)

With the circuit rewrite relation now an inductive predicate in Lean and the
soundness half machine-checked, the audit's seven recommendations are in
this state:

* **(1) carrier** — done (work-7).
* **(2) Node variant-type refactor** — done (work-11).
* **(3) incidence** — done (work-9).
* **(4) broader triangulation enumerator** — done (work-10).
* **(5) Stage V — braided refinement (§17, §25.7, §25.8)** — symmetric half
  done (work-12); the **braid half (Bₖ, `σᵢ² ≠ id`)** remains and is the
  natural next *rewrite-system* thread (work-12 §6 item 5b: a
  monoidal-category circuit with explicit tensor + braiding nodes, whose
  Squier complex has `π₁ = Bₖ`).
* **(6) carrier Morse + categorification** — done (work-8).
* **(7) Lean formalization of the structural theorems** — **soundness half
  done (this log)**; the **confluence / π₁ / π₂ halves** remain and now have
  their infrastructure.

Three concrete threads are now unlocked or sharpened by this log:

* **(7b) The confluence half — local confluence in Lean.**  With the
  inductive rewrite relation `RewriteC σ` now defined and `eval`-soundness
  machine-checked, the natural next Lean target is **local confluence**:
  define the critical-pair overlap structure (two redexes whose redex sites
  overlap) as an inductive predicate, prove each enumerated pair is joinable
  (a `ReflTransGen (RewriteC σ)` exists on both branches), and conclude
  confluence by Newman's lemma (given termination, which is the one missing
  piece — a well-founded measure on circuits, e.g. the size of the
  `fully_expand` normal form).  This would retire audit §4.3's "trust the
  enumeration" caveat for exp18 (41/41 critical pairs) and turn the π₀
  theorem into a machine-checked result.  The four hard critical pairs are
  already certified algebraically in `Certs.lean` (`cp1`, `cp4`, `cp8`,
  `cp13`); the structural joinability is the new content.  This is the
  natural content of the next Lean log.

* **(5b) The genuine braid / Reidemeister layer (Bₖ).**  Unchanged by this
  log: work-12 proved the n-ary-MUL representation can express only the
  *symmetric* (Sₖ) quotient.  The clean next move is a monoidal-category
  circuit with explicit tensor (`⊗`) and braiding (`σᵢ`) nodes; there
  `σᵢ²` is the full twist, the Yang–Baxter hexagon is a nontrivial 2-cell,
  and the Squier complex has `π₁ = Bₖ`.  The Lean infrastructure built here
  (`Circuit` inductive, `eval`, inductive rewrite relation, soundness by
  `Ring`/`CommRing` lemmas) is the template the braided formalization would
  follow — with the braiding rewrites' soundness resting on the
  non-commutative `Rewrite.sound` of this log (the scalar shadow `eval_q`
  is recovered at the Sₖ quotient).

* **(carry-over) the §25.6 stellar/macroface generation theorem**
  (work-10's direct recommendation) and the two trivial **audit §4.5**
  housekeeping items — both unchanged by this log.  (The `verts_cycle_canon`
  dead code in `apoly/core.py` and the `homology_of_seeds` `__all__`
  omission remain; the docstring was corrected in work-11.)

The single highest-leverage move made available by this log is **(7b): local
confluence in Lean**.  The inductive rewrite relation is now defined and
sound; the critical-pair structure is the natural next predicate; the
algebraic certificates are in `Certs.lean`; and the experiment (exp18) is
already in place as the oracle.  Formalizing local confluence would retire
audit §4.3 for the π₀ half exactly as this log retired it for the soundness
half — turning the project's most-deferred caveat into a machine-checked
theorem.  That is the natural content of the next Lean log.
