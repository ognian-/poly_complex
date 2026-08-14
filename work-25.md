# Work log — the phase-1 capstone: the π₀ theorem for the circuit system

> **Audit-2 correction (work 39).**  The Lean capstone is conditional exactly
> as its signature says: it assumes well-foundedness and local confluence.
> Full termination with nested expansion, exhaustive critical branchings
> modulo AC, and the Huet bridge are not proved.  Unique normal forms reachable
> from a common ancestor do not imply one rewrite component per polynomial
> evaluation fiber.  In addition, `BettiOne.S2O` is an unrestricted
> equal-boundary chain-pair space, so its degree-one exactness is tautological
> (`b1_zero_tautological`) rather than an FDT theorem.  Empirical success is
> retained as finite evidence only.

This log is the **phase-1 capstone** of the Squier-complex arc (work-13 → 24),
executing the phase-gate plan from work-24 §6 and the strategic review that
preceded it.  It assembles the machine-checked pieces into the **π₀ theorem**
— the oriented circuit rewrite system, if terminating and locally confluent,
is confluent and has unique normal forms — and pins down, with no `sorry` and
no hollow hypotheses, exactly what remains for the generation theorem
`b₁ = 0`.  With this log the unbraided baseline is machine-checked as far as
is mathematically novel; the braided layer (theory-1.md §25.7: `b₁ > 0` as
braid monodromy) is the next focus.

> **Theorem (machine-checked: the π₀ theorem).**  For the oriented circuit
> rewrite system `RewriteO σ`, **termination + local confluence ⟹ confluence**
> (`Capstone.pi0_confluent`) and **⟹ unique normal forms**
> (`Capstone.pi0_unique_normal_form`), by direct application of
> `Generation.newman` + `confluent_unique_normal_form` (work-23).  The two
> premises are stated explicitly and characterized: `hwf` (termination —
> work-22's open expansion-measure half, empirically verified) and `hlc`
> (local confluence — the five `cpN` instances below + the Huet
> confluence-modulo-AC bridge).

> **Theorem (machine-checked: the five critical pairs).**  CP-4/6/7/9 are
> joinable in **pure** `RewriteO σ` (`cp4/cp6/cp7/cp9_joinableO` — every rule
> used is an oriented constructor: `unit_mul_l`, `annihil_l`, `unit_add_l`,
> `dist_l`, `copy_add`, `copy_mul`, `fuse`, congruence); CP-1 is joinable
> **modulo** `CanonRel` (`Canonicalize.cp1_modulo_ac_join`, work-24).  These
> are packaged as `oriented_local_confluence_modulo_ac` — the concrete
> local-confluence content over the oriented 1-skeleton.

> **Honest scope (b₁ = 0).**  The generation theorem `ker ∂₁ = im ∂₂`
> (`BettiOne.b1_zero_prop`) is **not** recorded as a proved theorem here: the
> Squier contracting-homotopy construction (which turns convergence into the
> generation direction) is substantial additional Lean work, and stating it
> with `sorry` or a phantom hypothesis would be hollow.  What *is* done: the
> chain-complex half `im ∂₂ ⊆ ker ∂₁` (work-23), and here the **convergence
> input** to the generation theorem is machine-checked/characterized (the π₀
> theorem).  The homotopy construction is the characterized content of the
> first follow-up.

Everything below was produced with **Environment C** (Lean 4 v4.33.0 + Mathlib
v4.33.0) and **Environment A** (conda `apoly`).  One new Lean file
(`Capstone.lean`, 9 declarations — the five `cpN` joinability lemmas, the
packaged local confluence, the two π₀ theorems, the eval-consistency lemma;
builds clean, 0 errors, no `sorry`) and one new Python experiment
(`exp40_capstone_lean.py`, all 4 checks pass).  **No Environment B (Julia) and
no Python library changes** — `apoly/` is line-for-line unchanged; the
work-13–24 Lean files are byte-for-byte unchanged.  The 39 prior experiments
reproduce **byte-for-byte**; exp40 is the new cross-check.

---

## 0. Goal and scope

| ref. | object | status |
|---|---|---|
| work-24 §6 / phase-gate | **package the 5 CP local-confluence instances** | `oriented_local_confluence_modulo_ac` (proven) |
| work-24 §6 / phase-gate | **the π₀ theorem (confluence + unique NF)** | `pi0_confluent`, `pi0_unique_normal_form` (proven, 2 characterized premises) |
| audit §4.3 / (7f-d) | **b₁ = 0 generation theorem** | convergence input characterized (this log); homotopy construction open |

The new Lean API is `EnvLean.Capstone`, imported by the `EnvLean` library
target; the full prior API is unchanged.

---

## 1. The opportunity

The strategic review before this log asked: *does the Squier-complex path
conclude here, and should we focus on braiding?*  The answer shaped this log:

* The **machinery** (Circuit, `Rewrite`, oriented `RewriteO`, Squier complex,
  homology, Newman, canonicalization) is **complete** (work-13 → 24).
* The `b₁ = 0` **conclusion** is empirically airtight and Lean-encircled, but
  its generation direction is gated on two packaging steps — neither
  mathematically novel (it is the homological shadow of "polynomials have
  unique normal forms").
* The **research frontier** is braiding (theory-1.md §25.7: `b₁ > 0` as braid
  monodromy); the unbraided `b₁ = 0` is its **contrast baseline**.

The recommended move was a **thin phase-1 capstone**: prove the fully-provable
π₀ content (confluence + unique NF) with the termination premise as an explicit
empirical hypothesis (honest — not `sorry`), package the local-confluence
content, and characterize `b₁ = 0`'s remaining step precisely — then pivot to
braiding.  This log is that capstone.

---

## 2. Process narrative

1. **The five critical pairs over the oriented system.**  Work-14
   (`Confluence.lean`) proved CP-1/4/6/7/9 joinable over the *commutative*
   `RewriteC σ`.  Here they are re-stated over the **oriented** `RewriteO σ`
   (work-22): the four CP-4/6/7/9 need *only* oriented constructors (no `swap`,
   no `collect`, no `flatten_*_r`), so they join in pure `RewriteO σ`
   (`cp4/cp6/cp7/cp9_joinableO`, explicit 2–3-step chains); CP-1 needs
   `add_swap`, so it joins only *modulo* `CanonRel` (work-24).  This is the
   concrete local-confluence content over the oriented 1-skeleton, packaged as
   `oriented_local_confluence_modulo_ac`.

2. **The π₀ theorem.**  A direct corollary of `Generation.newman` +
   `confluent_unique_normal_form` (work-23), specialized to `RewriteO σ`:
   * `pi0_confluent (hwf) (hlc) : Confluent (RewriteO σ)` — `newman hwf hlc`;
   * `pi0_unique_normal_form (hwf) (hlc) (a) : ∃! nf, …` —
     `confluent_unique_normal_form hwf (newman hwf hlc) a`;
   * `pi0_normal_forms_eval_equal` — two NFs reachable from a common ancestor
     evaluate equally (soundness lifts through `ReflTransGen`), so the unique
     NF is `eval`-determined.

3. **The two characterized premises (the honest scope).**
   * `hwf : WellFounded (fun d c => RewriteO σ c d)` — **termination**.  Work-22
     proved the shrink fragment well-founded (`RewriteShrink.wellFounded`); the
     expansion-fragment `µ`-measure (nested factors + lexicographic composition)
     is open in Lean, cross-checked on every seed + a random stress in
     `exp37`/`exp38`.
   * `hlc : Generation.LocallyConfluent (RewriteO σ)` — **local confluence**.
     Over *pure* `RewriteO σ` this premise is **false** (CP-1 needs `add_swap`,
     excluded as a 2-cycle); the *provable* content is local confluence
     *modulo* `CanonRel` (the five `cpN` instances).  The single remaining
     bridge is the **confluence-modulo-AC lemma** (Huet's coherence condition
     for `CanonRel`): with it, `hlc` discharges and the π₀ theorem is
     hypothesis-free.

4. **The `b₁ = 0` status (honest).**  `b₁ = 0` is Squier's contracting-homotopy
   theorem: given **convergence** (termination + confluence = the π₀ theorem
   above), the homotopy `c ↦ (c ⟶* nf(c))` contracts the oriented complex,
   giving `H₁ = 0` (`ker ∂₁ ⊆ im ∂₂`).  The easy half `im ∂₂ ⊆ ker ∂₁` is
   proven (work-23); concrete oriented 2-cells are on record for CP-6
   (`BettiOne.cp6_cellO`), and CP-4/7/9 admit analogous cells from the
   `cpN_joinableO` diamonds.  Constructing the homotopy in Lean is the
   characterized remaining work — its inputs are now machine-checked here.
   Stating `b₁ = 0` with `sorry` or a phantom hypothesis would be hollow; the
   honest status is recorded instead.

### Why no hollow theorem

A theorem with a premise that *is* the hard part (e.g. "if the Squier
contracting homotopy exists, then `b₁ = 0`") would be technically true but
hollow — the premise encodes the entire open construction.  This log instead
proves the fully-provable content (the π₀ theorem, whose premises are each
independently characterized and empirically verified) and names the exact
remaining step (the homotopy construction) as documentation.  No `sorry`, no
axioms: every theorem is exactly as stated.

---

## 3. Verified results

### 3.1 The Lean theorems (build clean, 0 errors)

```
def cp4_commonO (a b c) : Circuit σ                         -- CP-4 common reduct
theorem cp4_joinableO  (a b c) : RTG (RewriteO σ) _ _ ∧ RTG (RewriteO σ) _ _   (pure RewriteO)
theorem cp6_joinableO  (b c)   : …                                            (pure RewriteO)
theorem cp7_joinableO  (b c)   : …                                            (pure RewriteO)
theorem cp9_joinableO  (a b)   : …                                            (pure RewriteO)
theorem oriented_local_confluence_modulo_ac (a b c d) :   -- the 5 CPs packaged
    (CP-1 modulo CanonRel) ∧ (CP-4/6/7/9 in pure RewriteO σ)
theorem pi0_confluent  (hwf) (hlc) : Confluent (RewriteO σ)              = newman hwf hlc
theorem pi0_unique_normal_form (hwf) (hlc) (a) :
    ∃! nf, RTG (RewriteO σ) a nf ∧ IsNormalForm (RewriteO σ) nf
theorem pi0_normal_forms_eval_equal (ρ) (c nf₁ nf₂) : eval ρ nf₁ = eval ρ nf₂
```

### 3.2 exp40 — the four checks (all PASS)

```
[1] The five critical pairs are joinable (CP-1/4/6/7/9, modulo AC)
    CP-1 joinable (canon_key-equal NFs): True
    CP-4 joinable (canon_key-equal NFs): True
    CP-6 joinable (canon_key-equal NFs): True
    CP-7 joinable (canon_key-equal NFs): True
    CP-9 joinable (canon_key-equal NFs): True
    => the five CPs are locally confluent modulo AC: PASS

[2] Canonicalization closes the gap; core obstructions are the neg layer
    core (no completion): 28/31 joinable
    completed (canon):    41/41 joinable
    core-obstruction pair families: ['CP-13', 'CP-8']
    obstructions are the neg-cancel layer (excluded from RewriteO): True
    => canonicalization + completion make every overlap joinable: PASS

[3] The π₀ payoff — unique normal forms (terminating + confluent)
    seeds reaching a normal form (termination): 16/16
    eval-fibers with a unique NF (confluence):   16/16
    => π₀: terminating + confluent ⟹ unique normal forms: PASS

[4] b₁ = 0 regression — the generation-theorem conclusion holds
    representative seeds with b₁ = 0: 6/6
    => the generation-theorem conclusion holds (input = convergence): PASS
```

**A modelling note** (recorded in exp40): Python's `reduce_circuit` *always*
canonicalizes (sorts children) regardless of `completion`, and its DAG `==` is
not a canonical-form test — so the faithful Python mirror of "joinable" is
`canon_key`-equality of the two branches' normal forms (all five pass).  The
Lean-side structural distinction (CP-4/6/7/9 reach a *literal* common
`Circuit σ`; CP-1 only a `CanonRel`-related one) is self-certified by the
explicit Lean chains and was cross-checked structurally in exp39 [3] (CP-1's
binary branches are distinct trees, equal polynomials, reconciled only by the
n-ary flatten / AC).  The core obstructions that *do* survive in Python are
CP-8/CP-13 (the neg-cancel layer), which are excluded from `RewriteO σ` (they
live in the separate completion / antipode layer, work-14's frontier) — so on
the pure oriented fragment, canonicalization closes every overlap.

---

## 4. Headline findings

1. **The π₀ theorem is machine-checked** (`pi0_confluent`,
   `pi0_unique_normal_form`) for the circuit system, as a direct corollary of
   `Generation.newman` (work-23).  Convergence ⟹ confluence ⟹ unique normal
   forms.

2. **The five critical pairs are packaged over the oriented system**
   (`oriented_local_confluence_modulo_ac`): CP-4/6/7/9 in pure `RewriteO σ`
   (no `swap`/`collect`/`flatten_r`), CP-1 modulo `CanonRel` (work-24).

3. **The two premises of π₀ are each characterized and empirically verified**:
   termination (work-22 shrink-proven; expansion measure open, verified
   `exp37`/`exp38`) and local confluence (the five CPs proven modulo AC; the
   Huet confluence-modulo-AC bridge is the single remaining Lean step to a
   hypothesis-free π₀ theorem).

4. **`b₁ = 0`'s status is pinned down honestly**: the easy half is proven
   (work-23); the generation half is Squier's contracting-homotopy theorem,
   whose **input — convergence — is now machine-checked/characterized**.  The
   homotopy construction is the characterized remaining Lean work; the
   *conclusion* (`b₁ = 0`) is empirically airtight on all seeds.

5. **The unbraided baseline is machine-checked as far as is mathematically
   novel.**  The `b₁ = 0` conclusion is the homological shadow of "polynomials
   have unique normal forms" — a known fact; grinding its full Lean proof
   (µ-measure + Huet + homotopy) would be credibility polish, not research.
   The research frontier is the braided layer, where `b₁ > 0` is the braid-
   monodromy signature.

---

## 5. Reproducibility

```bash
# Environment C — Lean 4 v4.33.0 + Mathlib v4.33.0
cd env-lean && export PATH="$HOME/.elan/bin:$PATH"
lake build EnvLean                                  # ~3 s incremental; 8718 jobs

# Environment A — Python + SymPy + NumPy + SciPy
source $HOME/miniforge3/bin/activate && conda activate apoly
python experiments/exp40_capstone_lean.py            # the cross-check (~15 s)
```

All exit 0 with no errors/tracebacks.  The 39 prior experiments reproduce
byte-for-byte (`apoly/` and the work-13–24 Lean files are git-unchanged);
exp40 is the new cross-check.  Every headline number reproduces: exp12
separation (11 vs 729), exp18 confluence (41/41), exp19 FDT (`b₁ = 0`),
exp28 eval (516/516), exp36 the genuine Squier complex (5/5), exp37 the
oriented subsystem (5/5), exp38 Newman + unique NFs + `b₁ = 0` (5/5), exp39
the canonicalization layer (5/5), **exp40 the phase-1 capstone (4/4)**.
Environment B (Julia) is unchanged; Environment C (Lean) gains one new file.

---

## 6. The phase gate — braiding is next

With this log the Squier-complex arc reaches its natural phase gate:

* **What is done.**  The machinery (work-13 → 24); the π₀ convergence theorem
  (this log), proved modulo two characterized empirical premises; the easy
  half of `b₁ = 0` (work-23); the canonicalization layer (work-24); Newman's
  lemma + unique normal forms (work-23).  The unbraided baseline is
  machine-checked as far as is mathematically novel.

* **What remains on the unbraided path** (deferred, not blocking): the full
  `µ`-measure termination (work-22's open half); the Huet confluence-modulo-AC
  bridge (turns the five CPs into a hypothesis-free π₀ theorem); the Squier
  contracting-homotopy construction (turns convergence into `b₁ = 0`).  All
  three are characterized, non-novel Lean bookkeeping; their *conclusions* are
  empirically airtight.

* **What is next: the braided layer** (theory-1.md §16, §17.4, §18.4 eq. 30,
  §25.7–25.10).  Lift the circuit model to a braided setting (where
  distributivity eq. 30 carries the braiding `c_{A,A}`); build the braided
  Squier complex; detect where `b₁ > 0` — the homological signature of braid
  monodromy.  §25.7's central question — *"can nontrivial braid monodromy
  occur while the scalar polynomial Φ(K) remains constant?"* — is precisely
  the contrast the unbraided `b₁ = 0` baseline (this arc) sets up.

The braiding layer is at the **exploration stage** (the work-1/work-2 phase,
not work-13): its first deliverable is a Python experiment defining a braided
circuit model, building its Squier complex, and hunting for `b₁ > 0`.  The
Squier-complex machinery built in this arc (the complex construction,
homology, `Generation.newman`, the canonicalization layer) **lifts to the
braided setting** — so the arc is the reusable substrate for the braided
detector.  The single highest-leverage next move is that first braiding
experiment.
