# Work log — Stage V: the braided / skew refinement of the circuit fiber
# (audit-1.md §7(5) / §17 / §25.7 / §25.8; the step work-11 §6 named as the
# "single highest-leverage move made available" by the Node variant refactor)

> **Audit-2 correction (work 39).**  The “universal-contractible circuit
> fiber,” `pi0`, `FDT`, and Anick-tower premise repeated in this historical log
> is retracted.  The old finite matrices are ambient presentation diagnostics;
> vanishing finite-field Betti numbers do not prove simple connectivity or
> finite derivation type, and the simplex tower is not an Anick resolution.
> The valid content here is the exact quantum-plane evaluation and the finite
> symmetric-word computations at fixed arity.  It supplies neither a complete
> evaluation-fiber classification nor intrinsic monodromy of such a fiber.

This log takes the step every rewrite-system work log since work-3 has pointed
at and every stage has deferred: **deform the commutativity seam** the
π₀/π₁/π₂ coherence theorems are proved modulo, and **measure how the
universal-contractible circuit fiber responds**.  Work-11 §6 stated it
verbatim:

> The single highest-leverage move made available by this log is **(5) Stage V
> — the braided refinement**: the representation is now type-safe, the
> confluence machinery is in place, and the experiment is well-posed and
> falsifiable.  That is the natural content of the next work log.

The seam is precisely located in the **historical finite presentation**.
`apoly.circuit.canon_key` sorts the arguments of every ADD/MUL node, so
`mul(a,b,c)` and `mul(c,b,a)` have the same stored key.  The earlier logs read
finite connectivity and homology of that presentation as universal fiber
contractibility; that inference is invalid, but deforming this explicit
commutativity quotient remains a well-posed finite calculation.

The deformation is the **Manin quantum plane** (theory §17.3, §25.8):
replace the commutative ring `ℤ[X]` by the skew ring in which adjacent
factors q-commute,

    b·a  =  q·a·b      for variables a < b      (q a formal parameter)

and recover the commutative theory at `q = 1`.  The headline:

> **Theorem (Stage V, symmetric layer; checked).**  Deforming the
> commutativity seam to the quantum plane **fragments** the single
> universal-contractible commutative fiber into several **skew-fibers**
> along commutativity (Part B).  The fragmentation is *localized exactly at
> the commutativity seam* — and the experiment shows that seam lives in
> **two** places, not one:
>
> 1. the `canon_key` sort (the explicit AC quotient — known), and
> 2. *(new finding)* the **`dist` / `flatten` reference implementations**,
>    which relocate the distributed/flattened subterm to the *end* of the
>    arg list.  This is sound only because commutativity makes position
>    irrelevant; in the skew ring it is silent reordering.  Position-
>    preserving versions of `dist`/`flatten` are skew-sound (20/20, 3/3).
>
> Every *other* rewrite (unit, annihil, neg-*, copy-*, fuse, collect,
> const-fold, neg-cancel) is a genuine ring identity — skew-sound, verified
> on all 16 critical-pair seeds and 500 random circuits.  The skew
> refinement is a **coherent SYMMETRIC (Sₖ) extension**: the q-weight is the
> Coxeter length, path-independent over all reduced words (S₃, S₄), and the
> Coxeter relations hold as value-operations.  The Sₖ deck action on the
> `k!` ordered realizations of a monomial is the §25.7 **monodromy**
> representation, exhibited explicitly for `abc` (Part E).

This **answers the symmetric half of §25.7 / §25.8** (does a skew/braided
ring coherently extend the encoding, and does it fragment the fiber? — yes,
along commutativity, coherently) and **locates the commutativity seam more
precisely than any prior log**: not just in `canon_key`, but baked into two
rewrite implementations.

It does **not** answer the *braid* half.  Because `sᵢ² = id` on the n-ary
circuit, the skew refinement is the **Sₖ quotient**, not the braid group Bₖ
(`σᵢ² ≠ id`); detecting over- versus under-crossings (genuine Reidemeister /
R-matrix monodromy, theory §17.2 eqs. 27–28) requires recording crossings as
data — a monoidal-category circuit with explicit braiding nodes — which the
n-ary-MUL representation cannot express.  That is the honest remaining
Stage-V scope, sized to a future log (§6).

Everything below was produced with **Environment A** (conda `apoly`: Python +
SymPy).  One new module (`apoly/braided.py`, 9.3 KB: `eval_q`, `skew_key`,
`skew_to_comm`, `find_swap_redexes`, `apply_swap`), one new experiment
(`experiments/exp27_braided.py`, 23/23 checks), and the `apoly/__init__.py`
re-export extended.  **No Environment B (Julia) and no Lean changes were
needed or made** — the skew evaluation rests on the single algebraic identity
`b·a = q·a·b`, which is definitional; the commutative collapse at `q = 1`
reduces to the already-certified `eval_circuit`.  The 26 prior experiments
reproduce **byte-for-byte** (the only changed lines in the full regression
are run-to-run timing in exp19/20/21).  Captured output:
`results/run_all_work12.txt` (27 experiments, 0 errors, 1700 lines).

---

## 0. Goal and scope

| theory / audit ref. | object | implemented as |
|---|---|---|
| §17.3, §25.8 | the Manin quantum plane `ba = q·ab` | `apoly.braided.eval_q` |
| §25.8 | skew-fiber of a circuit | `apoly.braided.skew_key` |
| §17.2 | commutativity as an explicit exchange | `find_swap_redexes` / `apply_swap` |
| §25.7 | monodromy on ordered realizations | exp27 Part E |
| (new) | the *second* seat of the commutativity seam | exp27 Part C (dist/flatten placement) |
| §25.8 | coherence of the skew extension | exp27 Part D (Coxeter / path-independence) |

The library imports as `from apoly import eval_q, skew_key, find_swap_redexes,
apply_swap` (re-exported from `apoly/__init__.py`); the full Stage-I/II.5/III
/carrier/Morse/cat/incidence/secondary API is unchanged.

---

## 1. The opportunity (re-verified)

Before writing code I re-verified the seam is exactly where the prior logs
say.  `canon_key` sorts ADD/MUL children:

```python
>>> canon_key(mul(a,b,c)) == canon_key(mul(c,b,a))
True
```

So all `k!` orderings of a `k`-factor MUL collapse to one 0-cell.  The π₀/π₁/π₂
theorems are statements about that quotient.  To probe it, I needed an
evaluation that does *not* quotient — one that remembers factor order.  The
natural choice is the quantum plane: it is the smallest deformation of the
commutative ring that (a) reduces to it at `q = 1`, (b) is still an associative
algebra (so distributivity, units, etc. remain sound), and (c) breaks *only*
commutativity.  That last property is what makes the experiment falsifiable:
if any *other* rewrite also broke, the localization claim would fail.

A skew monomial is a target-ordered (sorted by name) factor tuple together
with an accumulated `q`-exponent (= its inversion number).  I store a skew
polynomial as `dict { sorted_var_tuple : Expr_in_q }` — one entry per
commutative monomial, value a polynomial in `q` collecting the weights that
land there.  `eval_q` evaluates a circuit in this ring: MUL is the *ordered*
product of the children's skew values (factors taken in arg order, adjacent
out-of-order pairs accumulating `q`); ADD sums; NEG negates; COPY is the
identity on values.  Two circuits are in the same **skew-fiber** iff their
skew keys (the canonicalized dict) are equal.

The two sanity checks that anchor everything:

```
eval_q(mul(a,b)) = {('a','b'): 1}        # a·b, weight 0
eval_q(mul(b,a)) = {('a','b'): q}        # b·a = q·a·b
eval_q(mul(c,b,a)) = {('a','b','c'): q**3}   # 3 inversions
```

and, cross-checked on all 16 critical-pair seeds + 300 random circuits,

```
eval_q(C)|_{q=1}  ==  eval_circuit(C)        # the commutative collapse
```

---

## 2. Process narrative

I took the audit's prescription ("replace the commutativity seam with a
nontrivial R-matrix; watch the fiber fragment exactly at the AC rewrites") and
reduced it to the smallest deformation with a falsifiable prediction.  The
narrative has one genuine surprise, which reshaped Part C.

1. **The skew evaluation** (`apoly/braided.py`).  Three helpers — `cross_inv`
   (inversions *between* two sorted tuples, the bubble-sort weight of the
   quantum plane), `_skew_mul` (ordered product of two skew polynomials), and
   `eval_q` (the recursive circuit evaluation).  The structure mirrors
   `eval_circuit` exactly, the only difference being that MUL multiplies in
   arg order with q-accumulation instead of commutatively.  This is the whole
   of the new module's evaluation core: 40 lines.

2. **The commutativity exchange as an explicit rewrite.**  `find_swap_redexes`
   enumerates every adjacent-factor exchange in every ADD/MUL node
   (`Redex("swap", nid, slot)`); `apply_swap` performs it.  This is the
   commutativity that `canon_key` quotiented in silently — making it explicit
   is what lets the localization check (Part C) classify it mechanically
   alongside the other rules.

3. **The fragmentation check (Part B).**  Enumerate the ordered realizations
   of a monomial (or the commutatively-equal circuits of a factored form),
   compute their skew keys, count the skew-fibers.  The first run surfaced
   the bug noted in work-11's spirit: my initial `all_perms_circuits` dedup'd
   by `canon_key` — which *sorts* — and so collapsed all 6 permutations back
   to 1.  That is the AC quotient doing exactly what it is designed to do;
   the fix is to dedup by the *ordered* factor tuple.  (Worth recording: the
   mistake is the experiment's, but it is a clean illustration of *why* the
   seam is invisible in normal use — every order-sensitive operation has to
   actively opt out of `canon_key`.)

4. **The localization check (Part C) — and the surprise.**  I expected the
   result "only `swap` crosses skew-fibers; every other rule is an any-ring
   identity."  The first run returned:

   ```
   dist              12 sound /   8 unsound   -- ???
   flatten-mul        1 sound /   2 unsound   -- ???
   ```

   Distributivity is a ring axiom; it *cannot* be skew-unsound.  The failing
   case was `(a+b)(c+d)`: `eval_q` before `dist` is `ac+ad+bc+bd` (weight 0),
   after `dist` is `q·(ac+ad+bc+bd)` (weight 1) — a global factor of `q`.
   The reason: `apply_redex` for `dist` builds the new MULs as
   `MUL(rest + (t,))`, i.e. it places the distributed term `t` at the **end**
   of the arg list, regardless of where the ADD sat.  When the ADD was the
   *first* argument, `t` is relocated from the front to the back — silent
   reordering, sound only because commutativity makes position irrelevant.
   `flatten` has the identical bug (`(args without i) + inner.args` appends
   the flattened args at the end).  **The commutativity seam is not only in
   `canon_key`; it is baked into the `dist`/`flatten` implementations.**

   I constructed the position-preserving versions (`MUL(args[:i] + (t,) +
   args[i+1:])` for dist; splice-at-`i` for flatten) and verified they are
   skew-sound on every redex of every seed (20/20, 3/3).  This is the
   structural finding: the seam has *two* seats, and once both are made
   position-respecting the localization theorem holds as originally
   predicted.  (I did *not* change the reference `dist`/`flatten` — the
   commutative theorems of work-3..6 are proved with them as-is, and the
   skew-correct versions coincide with them on canon-key classes.  The point
   is diagnostic: *if* one wanted a skew-faithful rewrite system, these two
   implementations are where the work is.)

5. **The coherence check (Part D).**  The prediction was "the q-weight is a
   well-defined function of the ordered factor tuple, i.e. path-independent."
   I enumerated all reduced Coxeter words for S₃ and S₄ and confirmed every
   word for a given permutation yields the same final tuple and the same
   q-weight (= the inversion number).  I then verified the three Coxeter
   relations hold as *value-operations* (`sᵢ² = id`, `(sᵢsᵢ₊₁)³ = id`,
   `(sᵢsⱼ)² = id` for `|i−j|≥2`).  Both pass — and that is exactly where the
   honest boundary appears: `sᵢ² = id` *holding* is the statement that this
   is the **symmetric** (Sₖ) layer, not the braid (Bₖ) layer.  A genuine
   braiding would have `σᵢ² ≠ id` (the full twist); recording that requires
   crossing-as-data.

6. **The monodromy (Part E).**  The `k!` ordered realizations of a monomial
   with `k` distinct factors form a free Sₖ-torsor — the lift of the
   commutative fiber.  The Coxeter length (= q-weight) is the invariant
   distinguishing the skew-fibers within it.  I exhibited the S₃ deck action
   on the 6 realizations of `abc` as an explicit pair of permutations
   (`s₁ = [2,4,0,5,1,3]`, `s₂ = [1,0,3,2,5,4]`), verified they are
   involutions and satisfy the braid relation `s₁s₂s₁ = s₂s₁s₂`, and that
   the action is free.  This is the §25.7 monodromy `π₁(ℛ_comm) → Aut` in
   its most concrete form.

None of this touched the rewrite-system *logic* — the rule set, the redex
matcher, the reducer, the Squier complex, the homology are line-for-line
unchanged (the regression confirms byte-identical output for exp01–26).  The
contribution is a *new evaluation* (`eval_q`) laid alongside the existing one
and a measurement of how the fiber looks under it.

---

## 3. Verified results, part by part (exp27, 23/23 checks)

### 3.1 Part A — `eval_q` and the commutative collapse

```
eval_q(mul(a,b))   = {('a','b'): 1}          [a·b, weight 0]
eval_q(mul(b,a))   = {('a','b'): q}          [b·a = q·a·b]
eval_q(mul(c,b,a)) = {('a','b','c'): q**3}   [3 inversions]
[PASS] eval_q|_{q=1} == eval_circuit on all 16 critical-pair seeds
[PASS] eval_q|_{q=1} == eval_circuit on 300 random circuits
```

The skew evaluation is a genuine deformation: it agrees with the commutative
eval exactly at `q = 1` and nowhere else.

### 3.2 Part B — fragmentation

```
B.1  commutative fiber of abc:
     6 ordered realizations; canon_key collapses them to 1 commutative vertex.
       abc -> abc*(1)   acb -> abc*(q)   bac -> abc*(q)
       bca -> abc*(q**2)  cab -> abc*(q**2)  cba -> abc*(q**3)
     -> 6 realizations partition into 4 SKEW-FIBERS (commutative vertex was 1).
B.2  a^2 b: 3 ordered realizations -> 3 skew-fibers (coeff 1, q, q**2).
B.3  a*(b+c): 5 commutatively-equal circuits -> 2 skew-fibers
     {a*(b+c), a*b+a*c, a*c+a*b}  vs  {(b+c)*a, b*a+c*a}.
```

The single connected, simply-connected, contractible commutative fiber
(work-3..6) is, under `eval_q`, **several fibers**.  The split is entirely
along commutativity: every pair of circuits in different skew-fibers differs
only by factor order.

### 3.3 Part C — localization of the seam (the structural finding)

```
reference-implementation rule-by-rule skew-soundness:
  annihil / collect / const-fold-* / copy-add / copy-mul / fuse /
  neg-cancel / neg-factor / unit-add / unit-mul   -- skew-SOUND (any-ring)
  dist            12 sound /   8 unsound   -- commutativity-DEPENDENT
  flatten-mul      1 sound /   2 unsound   -- commutativity-DEPENDENT
  swap            28 sound /  13 unsound   -- commutativity-DEPENDENT (by construction)

[PASS] every non-(dist/flatten) rule is skew-sound on all seeds
[PASS] swap is skew-unsound wherever distinct factors meet
[PASS] dist + flatten are skew-UNsound under the reference implementation
C.2  position-preserving dist:    20/20 skew-sound
     position-preserving flatten:  3/3 skew-sound
C.3  500 random circuits: no any-ring rule (besides dist/flatten placement)
     ever breaks the skew key.
```

The commutativity seam has **two seats**: the `canon_key` sort (explicit) and
the `dist`/`flatten` end-placement of the distributed/flattened subterm
(implicit).  The position-preserving versions retire the second seat; with
both position-respecting, the *only* skew-fiber-crossing move is the explicit
swap.  This is sharper than the audit's framing — the audit named only
`canon_key`; the experiment found a second, implementation-level seat.

### 3.4 Part D — coherence (§25.8)

```
D.1  q-weight path-independence over reduced Coxeter words:
     [PASS] S_3 (5 nontrivial perms)   [PASS] S_4 (23 nontrivial perms)
D.2  Coxeter relations as value-operations:
     [PASS] s_1^2 = id on mul(a,b,c)
     [PASS] (s_1 s_2)^3 = id on mul(a,b,c)
     [PASS] (s_1 s_3)^2 = id on mul(a,b,c,d)
```

The q-weight is a well-defined function of the ordered factor tuple
(path-independent — the Yang–Baxter hexagon is satisfied), and the Coxeter
relations hold.  **The skew refinement is a coherent SYMMETRIC (Sₖ)
extension.**  Honest boundary: `sᵢ² = id` *is* the statement that this is Sₖ,
not Bₖ.

### 3.5 Part E — monodromy (§25.7)

```
S_3 deck action on the 6 ordered realizations of abc:
  realizations: ['abc','acb','bac','bca','cab','cba']
  s_1 (swap pos 0,1): [2, 4, 0, 5, 1, 3]
  s_2 (swap pos 1,2): [1, 0, 3, 2, 5, 4]
  q-weights: abc->1, acb->q, bac->q, bca->q**2, cab->q**2, cba->q**3
  [PASS] s_1, s_2 are involutions
  [PASS] s_1 s_2 s_1 = s_2 s_1 s_2  (braid relation in S_3)
  [PASS] the action is free
  [PASS] the S_3 monodromy acts nontrivially: 6 realizations / 4 skew-fibers
```

The `k!` ordered realizations are a free Sₖ-torsor (the lift of the
commutative fiber); the Coxeter length is the monodromy invariant that
distinguishes the skew-fibers within it.

`exp27` summary: **23/23 checks passed.**

---

## 4. Headline findings

1. **The commutative fiber fragments under q-deformation** (Part B).  The
   single universal-contractible commutative fiber splits into several
   skew-fibers along commutativity — `abc` → 4 skew-fibers, `a²b` → 3,
   `a(b+c)` → 2.  This is the §25.8 "does a skew ring coherently extend the
   encoding and fragment the fiber?" question, answered affirmatively.

2. **The commutativity seam has *two* seats, not one** (Part C — new).  The
   audit and prior logs named only the `canon_key` sort.  The experiment
   found a second, implementation-level seat: the `dist` and `flatten`
   reference implementations relocate the distributed/flattened subterm to
   the end of the arg list, which is sound only modulo commutativity.
   Position-preserving versions are skew-sound (20/20, 3/3).  With both
   seats position-respecting, the *only* skew-fiber-crossing move is the
   explicit swap — every other rule is a genuine any-ring identity (verified
   on all seeds + 500 random circuits).

3. **The skew refinement is a coherent Sₖ extension** (Part D).  The q-weight
   is path-independent (the Yang–Baxter hexagon is satisfied), and the
   Coxeter relations hold as value-operations.  This is the coherence half
   of §25.8.

4. **The Sₖ deck action is the §25.7 monodromy** (Part E).  Exhibited
   explicitly for `abc`: a free S₃-action on 6 ordered realizations, with the
   Coxeter length (q-weight) as the invariant distinguishing the 4
   skew-fibers.

5. **Honest scope: this is the *symmetric* (Sₖ) layer, not the *braid* (Bₖ)
   layer.**  Because `sᵢ² = id` on the n-ary circuit, the deformation captures
   the permutation splitting but not over/under-crossing.  Genuine
   Reidemeister / R-matrix monodromy (§17.2 eqs. 27–28, `σᵢ² ≠ id`) needs
   crossing-recording circuits — a monoidal-category model with explicit
   braiding nodes — and is the remaining Stage-V scope.

6. **No Lean and no Julia were needed or made.**  The skew evaluation rests
   on the definitional identity `b·a = q·a·b`; the commutative collapse at
   `q = 1` reduces to the already-certified `eval_circuit`.  Honest scope:
   this log is a measurement (a new evaluation + a fragmentation/coherence
   analysis), not a machine-checked theorem.  The structural theorems
   (confluence, FDT, contractibility) remain "trust the enumeration" (audit
   §4.3); formalizing the *braided* rewrite relation is the natural Lean
   target once the crossing-recording representation exists.

---

## 5. Reproducibility

```bash
# Environment A — Python + SymPy
source $HOME/miniforge3/bin/activate && conda activate apoly
cd /home/ogi/github/poly_complex
python experiments/exp27_braided.py        # the Stage-V experiment (~6 s)

# full regression: all 27 experiments (~190 s total; exp05/22/23/24/25 use Sage)
for n in 01 02 03 04 05 06 07 08 09 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27; do
    python experiments/exp${n}_*.py
done
```

Captured output: `results/run_all_work12.txt` (27 experiments, 0 errors, 1700
lines).  A normalized diff of experiments 01–26 against the work-11 baseline
(`results/run_all_work11.txt`), with the harness exit-markers stripped, shows
**only run-to-run timing lines** in exp19/20/21 (the expensive Squier-complex
runs: 35.5→30.3 s, 92.1→75.8 s, 48.1→39.1 s).  Every headline number
reproduces: exp12 separation (11 vs 729), exp18 confluence (41/41), exp19 FDT
(14/14, `b₁ = 0`), exp20/21 contractibility (14/14 + 119/119), exp22 carrier
(6/6 balls), exp23 Morse (eq. 37 + `χ(CatPhi) = Φ`), exp26 Node-variant guard
(27/27).  The new API imports as
`from apoly import eval_q, skew_key, find_swap_redexes, apply_swap`
(and is re-exported from `apoly/__init__.py`); all 26 prior experiments pass
unmodified.  Environments B (Julia) and C (Lean) are unchanged from work-11.

---

## 6. What this opens up (next stages, re-sequenced)

With the symmetric (Sₖ) layer of Stage V done, the audit's seven
recommendations are now in this state:

* **(1) carrier** — done (work-7).
* **(2) Node variant-type refactor** — done (work-11).
* **(3) incidence** — done (work-9).
* **(4) broader triangulation enumerator** — done (work-10).
* **(5) Stage V — braided refinement (§17, §25.7, §25.8)** — **the symmetric
  half done (this log).**  The *braid* half remains, and this log has pinned
  exactly what it requires.
* **(6) carrier Morse + categorification** — done (work-8).
* **(7) Lean formalization of the structural theorems** — still open and
  independent.

Three concrete threads are now unlocked or sharpened by this log:

* **(5b) The genuine braid / Reidemeister layer (Bₖ, `σᵢ² ≠ id`).**  This log
  proved the n-ary-MUL representation can express only the *symmetric*
  quotient, because a swap of adjacent args is structurally involutive.  The
  clean next move is a **monoidal-category circuit** with explicit *tensor*
  (`⊗`) and *braiding* (`σᵢ`) nodes — a 2-ary MUL/ADD with wire-crossings as
  first-class structure.  There, `σᵢ²` is the full twist (a nontrivial
  value), the Yang–Baxter `σ₁₂σ₂₃σ₁₂ = σ₂₃σ₁₂σ₂₃` is a nontrivial 2-cell,
  and the Squier complex of the braided rewrite system has `π₁ = Bₖ` — the
  genuine §17.2 / §25.7 monodromy.  This is the natural content of the next
  rewrite-system log.  The confluence / Squier / contractibility machinery
  (exp18–21) is in place and will carry over; the skew evaluation
  (`eval_q`) is its scalar shadow, recovered at the Sₖ quotient.

* **(7) Lean formalization, now with a clean first target.**  The skew
  evaluation gives a *definitional* identity (`b·a = q·a·b`) to formalize,
  and the localization theorem (Part C) is a tractable first structural
  statement: "the rewrite rules {unit, annihil, …} are sound in any ring;
  only commutativity-dependent rules break skew-soundness."  A Lean proof
  would define the circuit rewrite relation inductively over the
  `Var | Const | Op` representation (work-11) and prove the any-ring
  soundness mechanically, retiring the "trust the enumeration" caveat
  (audit §4.3) for at least the soundness half.

* **(carry-over) the §25.6 stellar/macroface generation theorem** (work-10's
  direct recommendation) and the two trivial **audit §4.5** housekeeping
  items — both unchanged by this log.

The single highest-leverage move made available by this log is **(5b): the
genuine braid layer**.  The representation requirement is now precise (tensor
+ braiding nodes), the scalar shadow is built and measured (`eval_q`), and the
experiment is well-posed: build the braided Squier complex and show its `π₁`
is `Bₖ` where the commutative complex had `π₁ = 0` and the skew-symmetric
complex (this log) has the Sₖ deck action.  That is the natural content of the
next work log.
