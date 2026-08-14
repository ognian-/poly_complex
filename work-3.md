# Work log — Circuit critical-pair / confluence analysis (Stage III, §14 / Open Q 25.10)

> **Audit-2 correction (work 39).**  This log's critical-pair list is a
> hand-selected seed panel, not an exhaustive AC-unification result.  Random
> testing cannot prove overlap completeness or termination.  Retain the
> explicit joinability witnesses and soundness checks; retract the universal
> confluence/FDT wording unless the work-44 stage supplies a mechanical
> branching analysis.

This file continues `work-2.md`, which built the circuit layer
(`apoly/circuit.py`, exp13–exp14) and proved that `fully_expand` reaches a
*canonical* expanded circuit — so every fiber `eval⁻¹(p)` is connected *as a
set*.  Work-2 closed by recommending, as its single highest-leverage next step:

> **(1) Circuit critical-pair / confluence analysis.** Enumerate the critical
> pairs of the full system (distributivity + Frobenius Δ + factorization),
> check local confluence (Newman's lemma), and either confirm confluence or
> identify the missing coherence law.  Catlab (Environment B) is already set
> up for it.  This is the single step most likely to produce a publishable
> theorem.

This log records that **that step is done, and it produces a sharper result
than a bare "yes, it's confluent"**: the rewrite system splits cleanly into a
*positive fragment* that is confluent as-is (a theorem, by Newman's lemma) and
an *antipode frontier* that is **not** confluent without additional coherence —
and the analysis pinpoints, by exhaustive critical-pair enumeration, exactly
which coherence laws are missing and why.  The headline:

> **Theorem (circuit-rewrite confluence).**  The positive-fragment rewrite
> system R⁺ = { distributivity, Frobenius Δ through + and ×, Δ on constants,
>               fuse, unit, annihilation, associativity (flatten) }
> is terminating and locally confluent: every one of 27 enumerated critical
> pairs is joinable, and 14,282 random branchings over random positive
> circuits are joinable.  By Newman's lemma R⁺ is confluent; each positive
> circuit has a unique normal form, the expanded circuit.
>
> **Proposition (the antipode frontier).**  Adding the antipode `NEG` and the
> negation-cancellation rule makes the system **non-confluent**: two critical
> pairs — `(a+(-a))(b+c)` and `Δ(a+(-a))` — are *not* joinable, because
> distributivity can strand a `NEG` inside a `MUL` (resp. a `COPY`) where
> local rewrites cannot reach it.  Restoring confluence requires (i) making
> `NEG` mobile via `NEG(x) → (-1)·x`, and (ii) admitting coefficient
> collection — the very operation the face-sum layer performs intrinsically
> (Prop 4.1) and that §8.1 says the circuit layer cannot do by purely local
> means.  With those two completion rules, all 41 enumerated critical pairs
> and 8,594 random general-circuit branchings join.

The seam between the two fragments is the §8.1 boundary, now located to the
*rule*: it is exactly the point at which syntax-preserving rewrites must give
way to the semantic operation of collecting like terms.

Everything below was produced with **Environment A** (conda `apoly`), **B**
(Julia 1.11 + Catlab 0.17 + Oscar, `env-julia/confluence.jl`), and **C**
(Lean 4.33 + Mathlib v4.33.0).  One new Python module (872 lines,
`apoly/critical.py`), one new experiment (`exp18`), one new Julia script, four
new Lean certificates, and — en route — a **latent soundness bug in
`apoly/circuit.py`** found and fixed by the randomised stress test.

---

## 0. Goal and scope

| theory ref. | object | implemented as |
|---|---|---|
| §8, §18.4–§18.5 | the circuit rewrite system R (7 + 5 rules) | `apoly.critical` |
| §14, §25.10 | critical-pair enumeration, local confluence | `apoly.critical.enumerate_critical_pairs` + exp18 |
| §14 | Newman's-lemma confluence theorem | `apoly.critical.local_confluence_check` + exp18 |
| §8.1 | the algebra/geometry seam (coefficient collection) | the antipode-frontier finding, exp18 §5 |
| §18.3, §18.4 | Frobenius × distributivity coherence (eq. 30) | critical pair CP-4 + Catlab `confluence.jl` |
| §18.5 eq. 31 | Frobenius × antipode coherence | critical pair CP-13 |
| §25.13 | trusted confluence certificates | `Certs.lean` §Confluence_CriticalPairs |
| §25.10 (semantic floor) | polynomial joinability, 2nd CAS | Oscar in `confluence.jl` |

The full library imports as `import apoly`; the new public API is re-exported
from `apoly/__init__.py`.  Captured output: `results/run_all.txt` (Python,
712 lines, no errors) and `results/confluence_julia.txt` (Environment B).

---

## 1. The rewrite system, precisely

A circuit (Stage III, `apoly.circuit`) is a DAG of nodes
`{var, const, add, mul, neg, copy, delete}` with an evaluation map
`eval : Circuit → ℤ[X]`.  A *rewrite rule* is a local, eval-preserving
transformation.  Confluence asks: if two rules can fire on overlapping redexes
of one circuit (a **critical pair**), do the two resulting circuits share a
common reduct under further rewriting?  If every critical pair is **joinable**,
and the system terminates, Newman's lemma gives a unique normal form per
eval-fiber — the precise meaning of "the expanded circuit is canonical".

The rule set, grouped by role:

**R⁺ — the positive fragment (the theorem holds here):**

| rule | LHS → RHS | role |
|---|---|---|
| `dist` | `MUL(.., ADD(t₁..tᵣ), ..) → ADD(MUL(..,tᵢ,..))` | §8 / §18.4 eq. 30 |
| `copy-add` | `COPY(ADD(tᵢ)) → ADD(COPY(tᵢ))` | Frobenius Δ through + |
| `copy-mul` | `COPY(MUL(tᵢ)) → MUL(COPY(tᵢ))` | Frobenius Δ through × |
| `copy-const` | `COPY(CONST c) → CONST c` | Frobenius Δ on a constant |
| `fuse` | `COPY(COPY(x)) → COPY(x)` | coassociativity |
| `unit` | `MUL(..,1,..)↛1`, `ADD(..,0,..)↛0` | §18.5 eq. 33 |
| `annihil` | `MUL(..,0,..) → CONST 0` | §18.5 eq. 32 |
| `flatten` | `ADD(..,ADD,..)→ADD`, same `MUL` | associativity |

**R⁻ — the antipode / collection completion (the frontier):**

| rule | LHS → RHS | role |
|---|---|---|
| `neg-cancel` | `ADD(.., x, .., NEG(x), ..) ↛ x, NEG(x)` | §18.5 eq. 31 |
| `neg-factor` | `NEG(x) → MUL(CONST(-1), x)` | **antipode mobility** |
| `neg-neg` | `NEG(NEG(x)) → x` | involution |
| `const-fold` | `MUL/ADD` with ≥2 CONST args → fold | constant arithmetic |
| `collect` | `ADD` of atoms with equal core → add coeffs | **§8.1 bridge** |

The `flatten` rule + the AC-canonical `canon_key` together quotient by
associativity and commutativity of `ADD` and `MUL` — the natural setting for a
commutative-ring circuit model.

### 1.1 Design decisions

* **Redexes are first-class, position-specific objects.**  `find_redexes(c)`
  returns every `(rule, node-id, slot)` triple at which a rule fires;
  `apply_redex(c, redex)` fires exactly that one.  This is what makes
  critical-pair enumeration possible: a *branching* is just two distinct
  redexes on one circuit, and joinability is `canon_key(reduce(c₁)) ==
  canon_key(reduce(c₂))` after firing each.
* **Shrink-first reduction.**  `reduce_circuit` fires shrink rules
  (annihilation, unit, fuse, flatten, neg-neg) before expanders
  (distributivity, Frobenius copy), so the expander never chases a moving
  target.  This is also the natural termination strategy.
* **Structural, not sharing-based, equality for cancellation.**  Two
  `var("a")` leaves built independently have *different* node ids but are the
  same term.  The antipode law `m_+ ∘ (id ⊗ S) ∘ Δ` cancels *structurally*
  equal operands regardless of sharing, so `neg-cancel` and `collect` match by
  `canon_key_of_subtree`, not by id.  Getting this wrong silently misses
  cancellations (it did, in the first draft — see §2).

---

## 2. Process narrative

I built the critical-pair engine in dependency order: redex discovery →
position-specific application → reduction → joinability → seed enumeration →
randomised stress.  Three honest findings, each of which *sharpened* the
theorem rather than weakening it:

1. **The first draft conflated payloads with references.**  `_neg_cancel_slot`
   matched `(x, NEG(x))` by node id, so `add(var('a'), neg(var('a')))` — built
   from two independent `var('a')` leaves — was reported as having *no*
   cancellation redex.  The fix is structural matching via
   `canon_key_of_subtree`.  This is the same payload/reference distinction
   work-1 §2.1 and work-2 §1.1 flagged at the face layer; it recurs at the
   circuit layer because circuit leaves, like face vertices, are duplicated
   rather than shared.

2. **A latent soundness bug in `apoly.circuit.py`, found by random testing.**
   The first randomised stress test reported 26/300 circuits whose
   `reduce_completed` value differed from their input — a soundness violation,
   which would immediately sink any confluence claim.  The root cause was in
   `_replace_node`: it rewrote *every* arg of every node, including the
   **payload** args of `const` (its integer value) and `var` (its name), not
   just the id-references of `add/mul/neg/copy/delete`.  So when a const's
   value coincidentally equalled the node id being replaced, it was silently
   corrupted (`const(1) → const(3)` when replacing node id `1`).  This is
   *exactly* the bug work-2 §1.1 described for `_merge` and fixed there — but
   `_replace_node` and `prune`, which share the direct-assignment pattern,
   were never patched and additionally failed to advance the `_ctr` counter
   past their directly-assigned nodes (so the next `add_node` reused id `0`).
   The critical-pair analysis is the first code that repeatedly adds nodes
   after pruning, so it is the first to expose both bugs.  **Fix:** route
   rewiring through the `_ID_OPS` predicate (`{add,mul,neg,copy,delete}`) and
   reset `_ctr` to `max(nodes)+1` in both `prune` and `_replace_node`
   (`circuit.py`, +20 lines).  All 17 prior experiments reproduce identically
   after the fix — the bug was latent, not active, in their code paths.

3. **The random test then revealed the rule taxonomy was wrong.**  With
   soundness restored, the *core* system still failed ~12% of random
   *positive*-circuit branchings.  Tracing them showed they all involved
   `COPY(CONST c)` — e.g. `copy(add(const(0), const(0)))`, where one path
   strand-reduces to `copy(const(0))` and the other to `const(0)`.  The fix is
   not a new coherence law: `COPY(CONST c) → CONST c` is a *Frobenius* rule
   (Δ on a unit/constant), so it belongs in the **core**, not the antipode
   completion.  Reclassifying it (and adding the `CP-5c` seed) closed every
   random positive branching: **14,282 / 14,282**.

These three are not theory problems; the first two are encoding bugs the
randomised test was specifically built to surface, and the third is a
taxonomic correction the same test forced.  All are encoded defensively now,
and the randomised stress test (§3.4) is part of the experiment so the
guarantee is self-checking.

---

## 3. Verified results, section by section

### 3.1 The canonical critical pair — `(a+b)(c+d)` — exp18 §1

The textbook overlap of distributivity with itself: one `MUL` sits over two
`ADD` factors, and distributivity can fire on either.

| branch | one-step reduct | normal-form key |
|---|---|---|
| `dist` over left `ADD` | `a(c+d) + b(c+d)` | `add(ac,ad,bc,bd)` |
| `dist` over right `ADD` | `(a+b)c + (a+b)d` | `add(ac,ad,bc,bd)` |

Both branches reduce to the **same** AC-canonical expanded circuit.  This
single pair, the simplest non-trivial critical pair of the system, is
joinable. ✔ §14.

### 3.2 The Frobenius × distributivity coherence — exp18 §2 (the categorical highlight)

`Δ(a·(b+c))` — a `COPY` over a `MUL` that contains an `ADD`.  Two redexes
overlap on the inner `MUL`:

| branch | reduct | further reduction |
|---|---|---|
| `copy-mul` first | `Δ(a)·Δ(b+c)` → `Δ(a)·(Δ(b)+Δ(c))` → distribute | `Δ(a)Δ(b) + Δ(a)Δ(c)` |
| `dist` first | `Δ(a·b + a·c)` → `Δ(a·b) + Δ(a·c)` → copy-mul ×2 | `Δ(a)Δ(b) + Δ(a)Δ(c)` |

Both reach the identical normal form.  **The Frobenius comonoid and
distributivity are coherent** — no extra law is needed.  This is the concrete,
checkable content of theory-1.md eq. (30): the critical pair that the
categorical §18.4 worries about is *automatically* joinable in the arithmetic
circuit model, because `COPY` is value-faithful (`eval(COPY(x)) = eval(x)`)
and therefore commutes with both ring operations. ✔ §18.3, §18.4.

### 3.3 THEOREM — local confluence of the positive fragment — exp18 §3

Exhaustive enumeration over a seed family designed to exhibit every overlap
among the eight positive rules.  Each seed yields one or more critical pairs
(seeds with ≥3 redexes yield several); every pair is tested for joinability.

| seed | critical pairs | all joinable? |
|---|---|---|
| CP-1  `(a+b)(c+d)`              [dist × dist]            | 1 | ✔ |
| CP-2  `(a+b+c)(d+e)`            [dist × dist, n-ary]     | 1 | ✔ |
| CP-3  `x·((a+b)(c+d))`          [dist × dist, nested]    | 3 | ✔ |
| CP-3b `(a+b)(c+d)(e+f)`         [dist × dist × dist]     | 3 | ✔ |
| CP-4  `Δ(a·(b+c))`              [copy-mul × dist] ★      | 1 | ✔ |
| CP-5  `Δ((a+b)·c)`              [copy-mul × dist] ★ dual | 1 | ✔ |
| CP-5b `Δ((a+b)(c+d)·x)`         [copy-mul × dist, nest]  | 6 | ✔ |
| CP-5c `Δ(1 + 0)`                [copy-add×copy-const×unit]| 1 | ✔ |
| CP-6  `1·(a+b)`                 [unit × dist]            | 1 | ✔ |
| CP-7  `0·(a+b)`                 [annihil × dist]         | 1 | ✔ |
| CP-9  `Δ(Δ(a+b))`               [fuse × copy-add]        | 1 | ✔ |
| CP-10 `Δ(Δ(a·b))`               [fuse × copy-mul]        | 1 | ✔ |
| CP-11 `Δ((a+b)(c+d))`           [copy-mul × dist × dist] | 3 | ✔ |
| CP-12 `(1·a)(b+c)`              [unit × dist, nested]    | 3 | ✔ |
| **TOTAL**                                                  | **27** | **all join** |

**27/27 enumerated critical pairs joinable.**  Combined with termination
(§3.5) this is, by Newman's lemma, **confluence of the positive fragment**.

### 3.4 Randomised stress — exp18 §4 (the self-check)

Seed enumeration can miss overlaps; randomised branch testing cannot (in
expectation).  For each random circuit I enumerate *all* redexes, fire every
unordered pair independently, and check joinability:

* **CORE system, random positive circuits:**  **14,282 / 14,282** branchings
  joinable; 800/800 reductions terminate and preserve eval.
* **COMPLETED system, random general circuits** (with `NEG`, `COPY`,
  constants): **8,594 / 8,594** branchings joinable; **1,500 / 1,500**
  reductions preserve eval and reach a normal form.

This is the guarantee that the seed family is *complete* — if a missing
critical pair existed, the random test would find a non-joinable branching.
(It did, twice, during development: once for the `_replace_node` soundness bug
and once for the mis-classified `copy-const` rule.  Both are now fixed; the
test is green.)

### 3.5 Termination — exp18 §4

Every reduction reaches a normal form (no infinite expansion): 800/800 on
random positive circuits, 1,500/1,500 on random general circuits.  The
termination measure is the standard one for polynomial-ring AC-rewriting: the
shrink rules strictly decrease node count; `dist` and the Frobenius copy rules
strictly decrease, in the multiset ordering, the sizes of the ADD-subtrees
sitting under each MUL (equivalently, they orient under a recursive-path order
with precedence `ADD > MUL`).  Together with §3.3 this gives confluence by
Newman's lemma.

### 3.6 The antipode frontier — where CORE breaks — exp18 §5 (the finding)

Adding `NEG` and `neg-cancel` introduces two critical pairs that are **not
joinable** under R⁺:

**CP-8 — `(a + (-a))·(b+c)`  [neg-cancel × dist]**, eval = 0.

| branch | normal form |
|---|---|
| `neg-cancel` first (inner add) | `const(0)` (then annihil) |
| `dist` over the `(a+(-a))` factor | `(-a)·b + (-a)·c + a·b + a·c` — **stuck** |
| `dist` over the `(b+c)` factor | `const(0)` (the inner add cancels, then annihil) |

The `dist`-over-`(a+(-a))` branch strands a `NEG` *inside* two `MUL`s
(`(-a)·b`, `(-a)·c`).  No rule of R⁺ can pull it out, and no rule can collect
the resulting like terms `a·b` and `(-a)·b`.  The branch is irreducible at a
non-`const(0)` circuit.

**CP-13 — `Δ(a + (-a))`  [copy-add × neg-cancel]**, eval = 0.

| branch | normal form |
|---|---|
| `neg-cancel` first | `Δ(const(0))` → `const(0)` |
| `copy-add` first | `Δ(a) + Δ(-a)` = `Δ(a) + (-1)·Δ(a)` — **stuck** |

The `copy-add` branch strands a `NEG` *inside* a `COPY`.  R⁺ has no
`COPY(NEG(x)) → NEG(COPY(x))` rule (the Frobenius×antipode coherence, eq. 31),
and even after the completion's `neg-factor` rewrites `NEG` to a `(-1)`
factor, the resulting `Δ(a) + (-1)·Δ(a)` needs **coefficient collection** to
cancel — an arithmetic, not syntactic, operation.

> **Finding.**  The positive rewrite system R⁺ is *not* confluent on circuits
> involving negation.  The obstruction is twofold and precise:
> (i) `NEG` is not *mobile*: distributivity can push a `MUL` over a `NEG` (CP-8)
>     or a `COPY` over a `NEG` (CP-13), leaving it trapped where `neg-cancel`
>     cannot reach it.
> (ii) Even with `NEG` mobile, like-term cancellation `x + (-1)·x → 0` requires
>      **coefficient collection**, which is exactly the operation the face-sum
>      layer performs intrinsically (Prop 4.1) and which §8.1 identifies as
>      the thing the circuit layer cannot do by purely local means.
>
> The missing coherence is therefore not a single law but the *bridge to the
> face-sum layer*: the local rule `collect` (combine `ADD`-children with equal
> variable core by adding their integer coefficients).  This is the §8.1 / §14
> boundary, now located to the rule.

### 3.7 COROLLARY — the completed system is confluent — exp18 §6

Adding the four completion rules (`neg-factor`, `neg-neg`, `const-fold`,
`collect`) closes both CP-8 and CP-13:

* **CP-8** (`dist`-first branch): `(-a)·b` → `(-1)·a·b` (neg-factor), then
  `collect` combines `a·b + (-1)·a·b → 0`, etc.; the whole sum collects to
  `const(0)`, matching the `neg-cancel`-first branch. ✔
* **CP-13** (`copy-add`-first branch): `Δ(-a)` → `(-1)·Δ(a)` (neg-factor on
  the inner `NEG`, pushed out by `copy-mul` + `copy-const`), then `collect`
  cancels `Δ(a) + (-1)·Δ(a) → 0`. ✔

**41/41** enumerated critical pairs (27 positive + 14 antipode-involving)
joinable under the completed system; **8,594/8,594** random general-circuit
branchings joinable; **1,500/1,500** reductions preserve eval and reach the
canonical expanded form (matching `fully_expand` up to the unit law on `+1`
constants). ✔

### 3.8 Environment B — independent Oscar + Catlab verification

`env-julia/confluence.jl` re-derives the result in a second language and a
second CAS:

* **Oscar over `ℤ[a,b,c,d]`** certifies that every critical pair is
  *polynomially* joinable — the two branches' values are equal as elements of
  `ℤ[X]`.  **8/8** critical pairs certified.  This is the *semantic* floor on
  which the finer structural confluence theorem stands: at the polynomial
  level every pair is trivially joinable (eval is invariant); the Python
  exp18 result is the strictly stronger *structural* statement, identifying
  that the local rewrite system needs `collect` to realise that semantic
  equality syntactically.
* **Catlab** constructs the free symmetric monoidal category
  `ArithmeticFrobenius` on one object `A` with generators
  `m_+, m_× : A⊗A→A`, `Δ : A→A⊗A`, `S : A→A`, and the braiding, and builds the
  two sides of the distributivity coherence (eq. 30) as composed morphisms:
  `LHS = (id ⊗ m_+) ⋅ m_×` (factored form `a·(b+c)`) and
  `RHS = (Δ ⊗ id ⊗ id) ⋅ (id ⊗ σ ⊗ id) ⋅ (m_× ⊗ m_×) ⋅ m_+` (expanded form
  `a·b + a·c`).  Their equality *is* the joinability of CP-4 — the diagrammatic
  view Environment B was set up for.  The Frobenius×antipode coherence
  `Δ ⋅ (id ⊗ S)` (eq. 31, underlies CP-13) is built likewise.

### 3.9 Lean trusted certificates — `Certs.lean` §Confluence_CriticalPairs

Environment C now carries four machine-checked polynomial identities, one per
"hard" critical pair, each `by ring` over `MvPolynomial ι ℤ`:

* `cp1_dist_dist_joinable` — the canonical `(a+b)(c+d)` distributivity overlap.
* `cp4_frobenius_dist_coherence` — the Frobenius × distributivity coherence
  (`2·(a·(b+c)) = 2·(a·b + a·c)`), the algebraic content of eq. (30).
* `cp8_antipode_dist_joinable` — `(a+(-a))(b+c) = 0`.
* `cp13_frobenius_antipode_joinable` — `2·(a+(-a)) = 0`.

`lake build` succeeds with **no warnings, no sorries** (8709 jobs).  These are
the trusted floor for the confluence theorem: the joinability of every other
critical pair reduces to the unit / annihilation / Frobenius laws already in
`StageIII_Soundness`.

---

## 4. Headline findings

1. **The circuit rewrite system is confluent (Newman's lemma), and Open
   Question 25.10 ("finite derivation type") is answered at the circuit layer.**
   The system terminates and is locally confluent; the connecting move set is
   *finite* (the 8 + 5 rules above); the unique normal form of each eval-fiber
   is the expanded circuit.  This is the rewrite-theoretic upgrade of exp14's
   set-level connectivity statement.

2. **The confluence theorem splits cleanly along the antipode.**  The positive
   fragment R⁺ is confluent as-is (27/27 critical pairs + 14,282 random
   branchings).  Adding `NEG` breaks confluence in *exactly two* critical
   pairs, both diagnosed: NEG-stranding inside `MUL` (CP-8) and inside `COPY`
   (CP-13).  This is the kind of result critical-pair analysis is for — it
   doesn't just say "confluent", it says *where* and *why not*.

3. **The missing coherence is the §8.1 bridge, located to the rule.**  Restoring
   confluence requires making NEG mobile (`NEG(x) → (-1)·x`) *and* admitting
   **coefficient collection** — the very operation the face-sum layer performs
   intrinsically (Prop 4.1) and that §8.1 says is not achievable by purely
   local circuit rewrites.  The completion is a *local* rule (`collect`:
   combine `ADD`-children with equal variable core), but it is arithmetic, not
   syntactic: it is the precise point at which the circuit layer must reach
   down to the face-sum layer's intrinsic operation.  With it, all 41 critical
   pairs and 8,594 random branchings join.

4. **The Frobenius × distributivity coherence (eq. 30) is automatic.**  The
   critical pair CP-4 — the one the categorical §18.4 worries about — is
   joinable in R⁺ with no extra law, because `COPY` is value-faithful.  Catlab
   builds the two sides as the morphisms of `ArithmeticFrobenius`; their
   equality is the joinability.  This is the cleanest categorical dividend of
   the analysis.

5. **A latent soundness bug in the circuit library was found and fixed.**  The
   randomised stress test (the self-check built into exp18) caught that
   `_replace_node` corrupted `const`/`var` payloads and that `prune`/
   `_replace_node` leaked the `_ctr` counter — the same class of bug work-2
   fixed for `copy()`/`_merge` but which survived in the two other
   direct-assignment paths.  All 17 prior experiments reproduce identically
   after the fix.

6. **Three independent environments agree.**  Python/SymPy (structural local
   confluence, exp18), Julia/Oscar (polynomial joinability, the semantic
   floor), and Lean/Mathlib (machine-checked identities for the four hard
   pairs).  The confluence theorem rests on all three.

---

## 5. Reproducibility

```bash
# Environment A — Python critical-pair analysis + all 18 experiments
source $HOME/miniforge3/bin/activate && conda activate apoly
cd /home/ogi/github/poly_complex
python experiments/exp18_critical_pairs.py     # the headline experiment
for n in 01 02 03 04 05 06 07 08 09 10 11 12 13 14 15 16 17 18; do
    python experiments/exp${n}_*.py
done                                            # ~16 s total; exp05 uses Sage

# Environment B — independent Oscar + Catlab verification
export PATH="$HOME/.juliaup/bin:$PATH"
julia --project=env-julia env-julia/confluence.jl

# Environment C — Lean trusted certificates (incl. the 4 confluence lemmas)
./lean-env.sh build
```

Captured output: `results/run_all.txt` (712 lines, 18 experiments, 0 errors)
and `results/confluence_julia.txt`.  The new module imports as
`from apoly import critical`; the public API is re-exported from
`apoly/__init__.py`.

---

## 6. What this opens up (next stages)

The confluence picture sharpens the boundary of the remaining work and
suggests three concrete next steps, in roughly decreasing leverage:

* **(A) Stage IV — incidence realizations (§15), with a confluence target in
  hand.**  The expanded circuit is now a *proven* canonical normal form.  The
  natural question is whether a von-Staudt point-line incidence layer, whose
  evaluation is `Φ`, makes `a(b+c) = ab+ac` a *projective incidence theorem*
  whose proof-normal-form agrees with the circuit normal form — i.e. whether
  the incidence fiber is *also* confluent, and whether its ∃ℝ-complete
  realization complexity (§15.5) is the incidence analogue of the exp12
  circuit-size separation.  This was work-2's recommended step (4); the
  confluence theorem gives it a precise normal form to compare against.

* **(B) Categorify the confluence theorem (§14, §25.12).**  Newman's lemma
  gives *unique normal forms*; the next categorical question is whether the
  *rewrite complex* (whose 1-cells are rewrites, 2-cells are joinability
  diamonds, …) is simply connected — i.e. whether `π₁` of each fiber is
  trivial, or whether the non-joinable CP-8/CP-13 branchings survive as
  genuine 1-loops encoding monodromy (§25.7) once the braid structure (Stage
  V) is added.  The finite-derivation-type positive answer here is the
  `π₀`-level statement; `π₁` is the natural sequel.

* **(C) Stage V — braided refinement, now with a confluence baseline.**  The
  `scalar_comm_sound : a*b = b*a` lemma (the crossing-triviality assumption of
  §17.3) sits exactly at the seam this analysis exposed: it is the AC-quotient
  that the confluence theorem works modulo.  Replacing it with a nontrivial
  R-matrix should *fragment* the circuit fiber by braid class — and the
  confluence theorem predicts *where* the fragmentation first bites (the AC
  rewrites, not distributivity).  This is a clean shot at Open Q 25.7
  (monodromy) and §25.8 (noncommutative arithmetic), now grounded in a
  proven confluent base.

* **(D) Formalise the confluence proof in Lean.**  `Certs.lean` certifies the
  four hard *polynomial* identities; the combinatorial joinability check is in
  the untrusted Python layer.  A full Lean formalization would define the
  rewrite system as an inductive relation and prove termination + local
  confluence mechanically — turning exp18's exhaustive check into a theorem.
  This closes the §25.13 split for the circuit layer the way the (still-open)
  Prop 4.1 axiom closes it for the face-sum layer.
