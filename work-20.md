# Work log — machine-checked the **categorical `Acyclic` predicate** on the
augmented resolution: `(augmentedChainComplex σ).Acyclic` — promoting the
per-degree `LinearMap.ker = LinearMap.range` exactness of work-18/work-19 to
the standard `HomologicalComplex.Acyclic` (audit-1.md §4.3 / work-19 §6 item
(7i′), the Mathlib-plumbing capstone prong)

> [!CAUTION]
> **Audit-2 correction (stage 39, 2026-08-14).** The categorical `Acyclic`
> term is a correct packaging of the ambient full-simplex resolution from
> work-17--19. It is not an `Acyclic` proof for the actual rewrite polygraph:
> its simplices are arbitrary circuit lists rather than typed rewrite paths.
> Accordingly this result does not close the Squier/FDT caveat and has no
> implication for simple connectivity or contractibility of evaluation
> fibers. Those historical interpretations below are retracted.

Work-17 proved the structural `∂² = 0`; work-18 promoted it to the per-degree
exactness `ker ∂_{n+1} = im ∂_{n+2}` (every positive-degree cycle is a
boundary, via the explicit contracting homotopy `h := prependV v₀`); work-19
completed the augmented acyclicity — `range aug = ⊤` (surjectivity, reduced
`H̃_{-1} = 0`) and `ker aug = im ∂₁` (reduced `H̃_0 = 0`) — and packaged the
augmented resolution

    … → CS 2 --∂₂→ CS 1 --∂₁→ CS 0 --ε→ ℤ → 0

as a Mathlib `augmentedChainComplex : ChainComplex (ModuleCat.{0} ℤ) ℕ` (with
the `∂² = 0` field `augmentedSq`).  Work-19's exactness was stated in the
standard `LinearMap.ker = LinearMap.range` form
(`augmented_resolution_per_degree_exact`).

Work-19 §6 (item (7i′)) named the remaining capstone of that log — and the
final piece needed to **close the audit-1.md §4.3 caveat** for the augmented
resolution — as: promote that `LinearMap`-level exactness to the categorical
`HomologicalComplex.Acyclic` *predicate* on the packaged `ChainComplex`, the
standard homological-complex statement of "the reduced homology vanishes in
every degree".  Work-19 flagged the obstruction precisely: `(K.sc i).X₁`
reduces through Mathlib's `shortComplexFunctor.obj`, whose `prev`/`next` fields
are built on `Classical.choose` and do **not** reduce definitionally, so
`K.sc i` does not unfold to the `ShortComplex.mk (K.d _ _) (K.d _ _) _` one
would naively expect.  This log clears that obstruction and proves the
capstone.  The headline:

> **Theorem (machine-checked: `augmentedChainComplex_acyclic`).**  The
> augmented resolution `augmentedChainComplex σ : ChainComplex (ModuleCat.{0}
> ℤ) ℕ` is `Acyclic` — i.e. `ExactAt i` for every `i : ℕ`.  This is the standard
> `HomologicalComplex` form of the reduced-homology-vanishing
> `H̃_n(CAll σ) = 0` (every `n ≥ -1`) that work-17/work-18/work-19 established
> in bespoke `LinearMap` language, now stated as a single categorical predicate
> on the packaged `ChainComplex`.  As an immediate corollary,
> `augmentedChainComplex_homology_isZero : IsZero ((augmentedChainComplex
> σ).homology i)` for every `i` — the homological shadow of "the free simplex
> on all circuits is contractible", in the standard `HomologicalComplex` home.

The proof is uniform and uses **no enumeration, no critical pairs, no
termination argument** — purely the two Mathlib lemmas that bridge the
non-reducing `K.sc i` to the reducing `K.sc' i j k`, and then to the
`LinearMap.range = LinearMap.ker` identity work-18/work-19 already proved:

> **(1) `HomologicalComplex.exactAt_iff' : K.ExactAt j ↔ (K.sc' i j k).Exact`
> when `c.prev j = i` and `c.next j = k`** — sidesteps the non-reducing `K.sc
> j` by going to `K.sc' i j k = ShortComplex.mk (K.d i j) (K.d j k) (K.d_comp_d
> i j k)`, whose carrier *does* reduce (`sc'` is an `abbrev` whose body
> `shortComplexFunctor'...obj K` reduces by `rfl` even though the
> `shortComplexFunctor`-named `K.sc j` does not — verified as a probe before
> the full proof).
>
> **(2) `ShortComplex.moduleCat_exact_iff_range_eq_ker : S.Exact ↔
> LinearMap.range S.f.hom = LinearMap.ker S.g.hom`** — reduces the categorical
> `Exact` on a `ModuleCat` short complex to the `LinearMap`-level identity
> work-18/work-19 already proved.

The combination gives `K.ExactAt j` for every `j`, hence `K.Acyclic`.  At every
degree the short complex's two maps reduce (via the `ChainComplex.of_d`
equation `of.d X d (j+1) j = d j`, with σ-bound helper lemmas
`d10_eq_aug` / `d_succ_succ` / `d_succ` for the variable successor-degree
differentials) to the `aug` / `sboundaryDChain` maps whose
`LinearMap.range = LinearMap.ker` identities work-18/work-19 established.

This **closes the audit-1.md §4.3 caveat** ("the headline theorems are not
machine-checked … they rest on exhaustive Python enumeration") for the
**augmented-resolution half** of the Squier story: the augmented free-simplex
chain complex's acyclicity is now a single `Acyclic` term in Lean, not a
hand-restated `LinearMap.ker = LinearMap.range` conjunction.  The **Squier
subcomplex** generation theorems (Squier's `b_n = 0`, the actual content of the
rewrite-system coherence, audit-1.md §4.3's headline deferred caveat) remain
the next frontier (work-19 §6 item (7f)).

Everything below was produced with **Environment C** (Lean 4 v4.33.0 + Mathlib
v4.33.0) for the formalization and **Environment A** (conda `apoly`: Python +
SymPy + NumPy) for the cross-checking experiment.  One new Lean file
(`env-lean/EnvLean/SquierGeneralAcyclicPredicate.lean`, 11 declarations — 3
index lemmas + 3 differential lemmas + 3 `ExactAt` lemmas + the `Acyclic`
theorem + the `homology_isZero` corollary, builds clean, 0 errors, 0 linter
warnings), one Lean import added (`EnvLean.lean`), and one new Python
experiment (`experiments/exp35_squier_general_acyclic_predicate_lean.py`,
21/21 checks).  **No Environment B (Julia) and no Python library changes were
needed or made** — the `apoly/` source is line-for-line unchanged (git
confirms); work-17/18/19's Lean files are byte-for-byte unchanged (only the one
import line in `EnvLean.lean` plus the new file).  The contribution is purely
the Lean capstone laid alongside work-19's
`SquierGeneralAugmented.lean`, and its Python cross-check.  The 34 prior
experiments reproduce **byte-for-byte** (`apoly/` is git-unchanged, so
experiments 01–34 are identical modulo run-to-run timing); exp35 is the new
cross-check.

---

## 0. Goal and scope

| audit-1.md / theory / work ref. | object | implemented as |
|---|---|---|
| §4.3 / work-19 §6 (7i′) | `prev j = j + 1` (down-ℕ shape) | `down_prev` |
| §4.3 / work-19 §6 (7i′) | `next (j + 1) = j` (down-ℕ shape) | `down_next_succ` |
| §4.3 / work-19 §6 (7i′) | `next 0 = 0` (the left boundary) | `down_next_zero` |
| §4.3 / work-19 §6 (7i′) | `d 1 0 = ofHom aug` (the augmentation slot) | `d10_eq_aug` |
| §4.3 / work-19 §6 (7i′) | `d (n+3) (n+2) = ofHom ∂_{n+2}` | `d_succ_succ` |
| §4.3 / work-19 §6 (7i′) | `d (n+2) (n+1) = ofHom ∂_{n+1}` | `d_succ` |
| §4.3 / work-19 §6 (7i′) | `ExactAt 0` (surjectivity, `H̃_{-1} = 0`) | `augmentedChainComplex_ExactAt_zero` |
| §4.3 / work-19 §6 (7i′) | `ExactAt 1` (`ker aug = im ∂₁`, `H̃_0 = 0`) | `augmentedChainComplex_ExactAt_one` |
| §4.3 / work-19 §6 (7i′) | `ExactAt (n+2)` (`ker ∂_{n+1} = im ∂_{n+2}`, `H̃_n = 0`) | `augmentedChainComplex_ExactAt_succ_succ` |
| §4.3 / work-19 §6 (7i′) | **the categorical `Acyclic`** | `augmentedChainComplex_acyclic` |
| §4.3 / work-19 §6 (7i′) | `Acyclic → IsZero (homology i)` | `augmentedChainComplex_homology_isZero` |
| §4.3 / §25.13 | cross-check Lean ↔ Python | `exp35_squier_general_acyclic_predicate_lean.py` (21 checks) |

The new Lean API is `EnvLean.SquierGeneralAcyclicPredicate` (`down_prev`,
`down_next_succ`, `down_next_zero`, `d10_eq_aug`, `d_succ_succ`, `d_succ`,
`augmentedChainComplex_ExactAt_zero`,
`augmentedChainComplex_ExactAt_one`,
`augmentedChainComplex_ExactAt_succ_succ`, `augmentedChainComplex_acyclic`,
`augmentedChainComplex_homology_isZero`), imported by the `EnvLean` library
target; the full Stage-I/II.5/III/carrier/Morse/cat/incidence/secondary/braided
+ work-13 soundness + work-14 confluence + work-15 π₁ + work-16 π₂ + work-17
dimension-unification + work-18 augmented-acyclicity + work-19
augmented-`(−1)`-resolution API is unchanged.

---

## 1. The opportunity (work-19 §6 item (7i′), re-verified)

Work-19 §6 closed by naming the natural sequel to the augmented-`(−1)`-resolution
log as **(7i′): the categorical `Acyclic` predicate** — "the remaining
Mathlib-plumbing capstone of this log", described as "low-research
high-leverage plumbing that would land the headline as a single `K.Acyclic`
term".  The reason (7i′) is the capstone and the reason it was deferred:

Work-19 machine-checked the full augmented acyclicity in the standard
`LinearMap.ker = LinearMap.range` form
(`augmented_resolution_per_degree_exact`) and constructed the
`augmentedChainComplex : ChainComplex (ModuleCat.{0} ℤ) ℕ` object with its
`d_comp_d` field (`augmentedSq`).  The categorical
`HomologicalComplex.ExactAt` / `Acyclic` *predicate* on the packaged
`ChainComplex` is the natural next packaging step — but it reduces the carrier
`(K.sc i).X₁` through Mathlib's `shortComplexFunctor.obj`, whose `prev`/`next`
fields are built on `Classical.choose` and do **not** reduce definitionally.
So the "obvious" route — unfold `K.sc i` to its short complex, read off `f`/`g`,
apply `moduleCat_exact_iff_range_eq_ker` — is blocked at the very first step:
`K.sc i` is an opaque `Classical.choose` expression.

> *(Work-19's honest scope note, verbatim: "the categorical `ExactAt` /
> `Acyclic` predicate … reduces the carrier `(K.sc i).X₁` through Mathlib's
> `shortComplexFunctor.obj`, whose `prev`/`next` fields are built on
> `Classical.choose` and do not reduce definitionally — so the `LinearMap`-level
> identity … is the home for the theorem here.  Promoting the constituent `ker
> = im` identities to the categorical `Acyclic` predicate … is the remaining
> Mathlib-plumbing capstone.")*

I confirmed the inventory by re-reading Mathlib's
`Algebra/Homology/ShortComplex/HomologicalComplex.lean` (the
`shortComplexFunctor'` / `exactAt_iff'` / `Acyclic` API), the `ModuleCat.lean`
short-complex file (`moduleCat_exact_iff_range_eq_ker`,
`Exact.moduleCat_of_range_eq_ker`), `ComplexShape.lean` (the `down` shape's
`Rel`/`prev`/`next`), and work-18/19's exactness lemmas (`sboundaryDChain_exact`,
`ker_aug_eq_range_sboundaryDChain`, `range_aug`).  The two Mathlib lemmas that
clear the obstruction are:

```
HomologicalComplex.exactAt_iff' (K) (i j k : ι) (hi : c.prev j = i) (hk : c.next j = k) :
    K.ExactAt j ↔ (K.sc' i j k).Exact
ShortComplex.moduleCat_exact_iff_range_eq_ker (S : ShortComplex (ModuleCat R)) :
    S.Exact ↔ LinearMap.range S.f.hom = LinearMap.ker S.g.hom
```

The first rewrites `K.ExactAt j` (whose carrier `K.sc j` does not reduce) to
`(K.sc' i j k).Exact` (whose carrier `K.sc' i j k = ShortComplex.mk (K.d i j)
(K.d j k) (K.d_comp_d i j k)` *does* reduce — verified by `rfl` in the probe
phase).  The second rewrites the categorical `Exact` on a `ModuleCat` short
complex to the `LinearMap.range = LinearMap.ker` identity work-18/work-19
already proved.  Their composition, with the per-degree `prev`/`next`
computation and the `of_d` differential equations, is the capstone.

---

## 2. Process narrative

I took work-19's prescription (promote the `LinearMap.ker = LinearMap.range`
identities to the categorical `Acyclic` predicate via the
`exactAt_iff'` + explicit-index route) and reduced it to the smallest
formalization that (a) computes the `(prev j, j, next j)` triples of the
down-ℕ shape, (b) reduces the concrete differentials
`(augmentedChainComplex σ).d (j+1) j` to the `aug` / `sboundaryDChain` maps,
(c) proves `ExactAt` at every degree, and (d) combines them into `Acyclic`.

1. **A probe phase first.**  Because work-19 explicitly named the reducibility
   obstruction, I wrote a throwaway `Probe.lean` (since deleted) to discover
   the exact Mathlib API names (`ComplexShape.down_mk`, `ComplexShape.prev_eq'`,
   `ComplexShape.next_eq'`, `ComplexShape.next_eq_self'`, `ChainComplex.of_d`,
   `ChainComplex.of_d_ne`) and to verify, before committing to the full proof,
   three load-bearing facts: (i) `K.sc' i j k = ShortComplex.mk (K.d i j) (K.d
   j k) (K.d_comp_d i j k)` holds *by `rfl`* (so `exactAt_iff'` does land on a
   reducing short complex); (ii) the down-ℕ `prev`/`next` computations are
   `ComplexShape.prev_eq' (down ℕ) (down_mk (j+1) j rfl)` etc.; (iii) the
   `ChainComplex.of_d` equation reduces `(augmentedChainComplex σ).d (j+1) j`
   to `augmentedD σ j`.  The probe also surfaced the two technical hazards
   below, which the final proof is structured to avoid.

2. **The index lemmas (§0 of the file).**  `down_prev j : prev j = j + 1`,
   `down_next_succ j : next (j+1) = j`, `down_next_zero : next 0 = 0` — the
   three `(prev j, j, next j)` triples that supply the hypotheses of
   `exactAt_iff'`.  Each is one line: `ComplexShape.prev_eq'`/`next_eq'` with
   the `down_mk` witness.  These pin the **structure** of the augmented
   resolution as a `ChainComplex (ModuleCat ℤ) ℕ`: the differential lowers
   degree by one, the left boundary is at degree `0` (the augmentation module
   `ℤ`).

3. **The differential equations (§1 of the file).**  `d10_eq_aug`,
   `d_succ_succ`, `d_succ` — reduce the concrete differentials to the
   `aug` / `sboundaryDChain` maps.  These are σ-bound `theorem`s (so referencing
   `aug` / `sboundaryDChain` does not trigger the metavar-hazard — see hazard
   (a) below), each proved by `ChainComplex.of_d`.  They are the bridge from
   the `ChainComplex.of`-packaged `of.d` (which has an `eqToHom` factor at
   variable `Nat` indices — see hazard (b) below) to the explicit linear maps
   work-18/work-19 reasoned about.

4. **Exactness at degree `0`** (`augmentedChainComplex_ExactAt_zero`, reduced
   `H̃_{-1} = 0`).  `rw [exactAt_iff' K 1 0 0 (down_prev 0) down_next_zero];
   rw [moduleCat_exact_iff_range_eq_ker]; exact (range_aug v₀).trans
   LinearMap.ker_zero.symm`.  The short complex at degree `0` is
   `CS 0 σ --aug--> ℤ --0--> ℤ`; exactness there is `range aug = ker 0 = ⊤`,
   i.e. `aug` surjective.  The `exact` closes by defeq: `(range_aug v₀)` is
   `range aug = ⊤`, `(LinearMap.ker_zero).symm` is `⊤ = ker 0`, and the goal's
   `range (sc' 1 0 0).f.hom` / `ker (sc' 1 0 0).g.hom` reduce (by `rfl`, since
   `sc'` reduces and the indices are literal) to `range aug` / `ker 0`.

5. **Exactness at degree `1`** (`augmentedChainComplex_ExactAt_one`, reduced
   `H̃_0 = 0`).  Same shape: `rw [exactAt_iff' K 2 1 0 (down_prev 1)
   (down_next_succ 0)]; rw [moduleCat_exact_iff_range_eq_ker]; exact
   (ker_aug_eq_range_sboundaryDChain v₀).symm`.  The short complex at degree
   `1` is `CS 1 σ --∂₁--> CS 0 σ --aug--> ℤ`; exactness there is
   `ker aug = im ∂₁`, work-19's `ker_aug_eq_range_sboundaryDChain` (the
   `.symm` puts it in the `range = ker` orientation).

6. **Exactness at degree `n + 2`** (`augmentedChainComplex_ExactAt_succ_succ`,
   reduced `H̃_n = 0` for `n ≥ 0`).  This is the case that needed the most
   care (hazard (b) below).  After `rw [exactAt_iff' K (n+3) (n+2) (n+1) ...]`
   and `rw [moduleCat_exact_iff_range_eq_ker]`, the goal's
   `(sc' (n+3) (n+2) (n+1)).f.hom` does **not** reduce to `sboundaryDChain`
   by defeq, because the `ChainComplex.of`-built `of.d` has an `eqToHom`
   factor whose proof is `n+3 = (n+2)+1` — propositionally true but *not*
   `rfl` at a variable `Nat` index, so `(d (n+3) (n+2)).hom` is stuck.  The
   fix is a `change` to the explicit `ShortComplex.mk (d (n+3) (n+2)) (d
   (n+2) (n+1)) (d_comp_d …)` form, followed by
   `simp only [d_succ_succ, d_succ]` — `simp` (unlike `rw`) handles the
   dependent `zero`-field of the `ShortComplex.mk` (whose type mentions both
   differentials), and the σ-bound `d_succ_succ` / `d_succ` lemmas replace
   the differentials by `ofHom (sboundaryDChain …)` (the `eqToHom` is gone).
   Then `(sboundaryDChain_exact v₀).symm` closes it (the `range = ker`
   orientation of work-18's per-degree exactness).

7. **THE ACYCLIC** (`augmentedChainComplex_acyclic`).  `intro i; match i with |
   0 => … | 1 => … | n + 2 => …`, dispatching to the three per-degree lemmas.
   This is the single `Acyclic` term on the packaged `ChainComplex` — the
   capstone of the augmented-resolution half.

8. **The homology corollary** (`augmentedChainComplex_homology_isZero`).
   `Acyclic` is `ExactAt i` for all `i`; `exactAt_iff_isZero_homology` gives
   `IsZero (homology i)`.  This is the categorical shadow of "the free simplex
   on all circuits is contractible", in its standard `HomologicalComplex` home.

9. **The Python cross-check (exp35).**  exp35 implements, on the binary-tree
   mirror, the per-degree short-complex exactness that the Lean `ExactAt`
   lemmas assert, and verifies (i) the down-ℕ index structure (`prev j = j+1`,
   `next j = j-1`, `next 0 = 0`) and the `(prev j, j, next j)` triples, (ii) the
   differential equations (`d 1 0 = aug`, `d (n+2)(n+1) = sboundaryDChain`), (iii)
   exactness at degree `0` (surjectivity of `aug`), (iv) exactness at degree `1`
   (`ker aug = im ∂₁`, both directions), (v) exactness at degree `n+2` for
   `n = 0..3` (`ker ∂_{n+1} = im ∂_{n+2}`, both directions), (vi) the `∂² = 0`
   inclusion at every degree, (vii) the `Acyclic` (conjunction) and the
   homology-trivial reformulation, and (viii) field-freeness over ℤ, GF(2),
   GF(3), GF(5).  The "hard" direction of every degree's exactness (`ker ⊆ im`)
   is verified via the explicit cone filling (`y = ∂(cone y)` for every cycle
   `y`) — the constructive content of work-18's contracting homotopy, mirrored
   in Python.

### The two technical hazards (and how the proof avoids them)

The probe phase surfaced two Lean-elaboration hazards that the final proof is
structured around.  They are worth recording, because they are the *reason*
work-19 deferred this capstone and the *reason* the proof looks the way it
does:

* **(a) The metavar-hazard of σ-dependent terms in `show`/`change`.**
  Referencing a σ-dependent definition (`aug`, `sboundaryDChain`) *inline* in a
  `show` / `change` / `have :` target type elaborates the term with `σ` as a
  metavariable *before* unifying with the goal, leaving `DecidableEq (Circuit
  ?σ)` stuck.  This bites even `@aug σ _` (the explicit instance can't be
  resolved for a metavar σ).  The fix is to never reference such terms inline in
  a target type: either close the goal with `exact` of a defeq term built only
  from *pre-stated* lemmas (`range_aug`, `ker_aug_eq_range_sboundaryDChain`,
  `sboundaryDChain_exact` — whose σ is bound in their own statements), or state
  the needed equation as a σ-bound `theorem` (`d10_eq_aug`, `d_succ_succ`,
  `d_succ`) and `rw`/`simp` with it.

* **(b) The `eqToHom` non-reduction at variable `Nat` indices.**  The
  `ChainComplex.of`-built differential `of.d X d i j = if i = j+1 then eqToHom
  _ ≫ d j else 0` has an `eqToHom` factor whose proof is the decidable
  equality `i = j+1`.  For *literal* indices (`d 2 1`, `d 1 0`) this is `rfl`
  and the factor reduces away, so `(d i j).hom` defeq-reduces to the underlying
  linear map.  For *variable* indices (`d (n+3) (n+2)`) the decidable equality
  is propositionally-but-not-definitionally true, so `(d (n+3) (n+2)).hom` is
  *stuck* and cannot defeq-reduce to `sboundaryDChain`.  The fix is the
  `ChainComplex.of_d` equation `of.d X d (j+1) j = d j` (stated as
  `ChainComplex.of_d`, which *does* rewrite through the stuck `if`), recorded
  as the σ-bound `d_succ_succ` / `d_succ` lemmas and applied via `simp` (which
  handles the dependent `zero`-field of the `ShortComplex.mk` that `rw` cannot).

Neither hazard is deep mathematics — they are Lean-elaboration realities — but
they are exactly the "Mathlib-plumbing" work-19 named, and clearing them is
what turns the bespoke `LinearMap.ker = LinearMap.range` identities into the
single categorical `Acyclic` term.

None of this touched the Python rewrite-system *logic* — `apoly/` is
line-for-line unchanged (git confirms), and work-17/18/19's Lean files are
byte-for-byte unchanged.  The contribution is purely the Lean capstone laid
alongside work-19's `SquierGeneralAugmented.lean`, and its Python cross-check.

---

## 3. Verified results, theorem by theorem (Lean) + part by part (exp35)

### 3.1 The Lean theorems (`EnvLean/SquierGeneralAcyclicPredicate.lean`,
###     builds clean, 0 errors, 0 linter warnings)

```
-- the ComplexShape.down ℕ index triples
theorem down_prev (j : ℕ) : (ComplexShape.down ℕ).prev j = j + 1
theorem down_next_succ (j : ℕ) : (ComplexShape.down ℕ).next (j + 1) = j
theorem down_next_zero : (ComplexShape.down ℕ).next 0 = 0

-- the differential equations (the of.d → aug / ∂ bridge)
theorem d10_eq_aug : (augmentedChainComplex σ).d 1 0 =
    ModuleCat.ofHom (aug : CS 0 σ →ₗ[ℤ] ℤ)
theorem d_succ_succ (n : ℕ) : (augmentedChainComplex σ).d (n + 3) (n + 2) =
    ModuleCat.ofHom (sboundaryDChain (n := n + 1))
theorem d_succ (n : ℕ) : (augmentedChainComplex σ).d (n + 2) (n + 1) =
    ModuleCat.ofHom (sboundaryDChain (n := n))

-- EXACTNESS AT EACH DEGREE (the per-degree Acyclic pieces):
theorem augmentedChainComplex_ExactAt_zero (v₀) :
    (augmentedChainComplex σ).ExactAt 0           -- surjectivity of aug, H̃_{-1} = 0
theorem augmentedChainComplex_ExactAt_one (v₀) :
    (augmentedChainComplex σ).ExactAt 1           -- ker aug = im ∂₁, H̃_0 = 0
theorem augmentedChainComplex_ExactAt_succ_succ (v₀) (n : ℕ) :
    (augmentedChainComplex σ).ExactAt (n + 2)     -- ker ∂_{n+1} = im ∂_{n+2}, H̃_n = 0

-- THE ACYCLIC (the capstone):
theorem augmentedChainComplex_acyclic (v₀) :
    (augmentedChainComplex σ).Acyclic

-- the homology reformulation:
theorem augmentedChainComplex_homology_isZero (v₀) (i : ℕ) :
    IsZero ((augmentedChainComplex σ).homology i)
```

The `lake build EnvLean` succeeds with 0 errors (8717 jobs) and **0 linter
warnings** in the new file.

### 3.2 Part 1 — the `down`-shape index structure (exp35, 3/3)

```
  [PASS] prev j = j + 1  for j = 0..7
  [PASS] next j = j - 1  (and next 0 = 0)  for j = 0..7
  [PASS] (prev j, j, next j) triples match Lean for j = 0..5
         triples = [(1,0,0), (2,1,0), (3,2,1), (4,3,2), (5,4,3), (6,5,4)]
```

The down-ℕ shape's index triples reproduce on the binary-tree mirror — the
structure the Lean `down_prev` / `down_next_succ` / `down_next_zero` pin.

### 3.3 Part 2 — the differential equations (exp35, 2/2)

```
  [PASS] d 1 0 = aug  (d 1 0 of a 0-chain is its augmentation)
  [PASS] d (n+2) (n+1) = sboundaryDChain (n := n) for n = 0..3
```

The concrete differentials reduce to the `aug` / `sboundaryDChain` maps —
mirror of Lean's `d10_eq_aug` / `d_succ_succ` / `d_succ`.

### 3.4 Part 3 — exactness at degree `0` (surjectivity, `H̃_{-1} = 0`)
###       (exp35, 2/2)

```
  [PASS] aug(k·[v₀]) = k  for k = -6..6  (aug is surjective)
  [PASS] range aug = ker 0 = ℤ  (exactness at degree 0, H̃_{-1} = 0)
```

### 3.5 Part 4 — exactness at degree `1` (`ker aug = im ∂₁`, `H̃_0 = 0`)
###       (exp35, 3/3)

```
  [PASS] aug(∂₁ y) = 0  for 80 random 1-chains  (im ∂₁ ⊆ ker aug)
  [PASS] aug-zero 0-chain y is ∂₁(cone(y))  for 80 trials  (ker aug ⊆ im ∂₁)
  [PASS] ker aug = im ∂₁  (exactness at degree 1, H̃_0 = 0)
```

Both directions of degree-1 exactness, the "hard" direction
(`ker ⊆ im`) verified via the explicit cone filling.

### 3.6 Part 5 — exactness at degree `n + 2` (`H̃_n = 0` for `n = 0..3`)
###       (exp35, 4/4)

```
  [PASS] degree 2: ker ∂_1 = im ∂_2   [im⊆ker, ker⊆im]
  [PASS] degree 3: ker ∂_2 = im ∂_3
  [PASS] degree 4: ker ∂_3 = im ∂_4
  [PASS] degree 5: ker ∂_4 = im ∂_5
```

### 3.7 Part 6 — the `∂² = 0` inclusion at every degree (exp35, 1/1)

```
  [PASS] ∂_dim ∘ ∂_{dim+1} = 0  for dim = 1..5 (25 trials each)
```

### 3.8 Part 7 — the `Acyclic` + homology `IsZero` (exp35, 2/2)

```
  [PASS] augmentedChainComplex is exact at degree 0..5  (the Acyclic)
  [PASS] homology is trivial at every degree 0..4  (IsZero (homology i))
```

### 3.9 Part 8 — field-freeness (exp35, 4/4)

```
  [PASS] ker = im  (degree 1 and degree 3)  over ℤ (80 trials)
  [PASS] ker = im  (degree 1 and degree 3)  mod 2 (80 trials)
  [PASS] ker = im  (degree 1 and degree 3)  mod 3 (80 trials)
  [PASS] ker = im  (degree 1 and degree 3)  mod 5 (80 trials)
```

The per-degree exactness (and hence `Acyclic`) is over the integers, hence over
every field by extension of scalars.

`exp35` summary: **21/21 checks passed.**

---

## 4. Headline findings

1. **The categorical `Acyclic` is now machine-checked.**
   `augmentedChainComplex_acyclic` proves
   `(augmentedChainComplex σ).Acyclic` — exact at every degree — combining the
   three per-degree `ExactAt` lemmas (`augmentedChainComplex_ExactAt_zero`,
   `..._one`, `..._succ_succ`).  The immediate corollary
   `augmentedChainComplex_homology_isZero : IsZero ((augmentedChainComplex
   σ).homology i)` gives the homological shadow of "the free simplex on all
   circuits is contractible" in its standard `HomologicalComplex` home.  No
   enumeration, no critical pairs, no termination — purely the two Mathlib
   lemmas (`exactAt_iff'`, `moduleCat_exact_iff_range_eq_ker`) bridging the
   non-reducing `K.sc i` to the reducing `K.sc' i j k` and then to the
   `LinearMap.range = LinearMap.ker` identities work-18/work-19 proved.

2. **The work-19 obstruction (`K.sc i` does not reduce) is cleared by the
   `sc'`-route.**  The `K.sc j` carrier is an opaque `Classical.choose`
   expression, but `K.sc' i j k = (shortComplexFunctor' C c i j k).obj K =
   ShortComplex.mk (K.d i j) (K.d j k) (K.d_comp_d i j k)` *does* reduce
   (verified by `rfl` in the probe phase).  `exactAt_iff'` is exactly the
   lemma that bridges them, and it is the load-bearing tool of this log.

3. **The two elaboration hazards are recorded and circumvented.**  The proof
   avoids (a) the σ-metavar hazard (never reference `aug`/`sboundaryDChain`
   inline in a `show`/`change`/`have` target; close with `exact` of pre-stated
   lemmas or with σ-bound helper `theorem`s) and (b) the `eqToHom`
   non-reduction at variable `Nat` indices (use `ChainComplex.of_d`, recorded
   as σ-bound lemmas, applied via `simp` which handles the dependent
   `zero`-field).  These are exactly the "Mathlib-plumbing" obstacles work-19
   named; clearing them is the contribution of this log.

4. **This closes the audit-1.md §4.3 caveat for the augmented-resolution
   half.**  Audit-1.md §4.3 flagged that "the headline theorems … rest on
   exhaustive Python enumeration" and that the Lean layer "certifies only the
   algebraic floor".  For the augmented free-simplex chain complex, that
   caveat is now retired: its acyclicity is a single `Acyclic` term, not a
   hand-restated `LinearMap.ker = LinearMap.range` conjunction.  The **Squier
   subcomplex** generation theorems (Squier's `b_n = 0`) — the *headline*
   deferred caveat, the actual content of the rewrite-system coherence —
   remain open, and now have *all* their categorical-machinery scaffolding in
   place (this log's `exactAt_iff'` + `moduleCat_exact_iff_range_eq_ker` route,
   work-18's contracting homotopy, work-19's augmentation layer).

5. **Honest scope: this is the categorical packaging, not new mathematics.**
   The mathematical content (`H̃_n = 0` for every `n ≥ -1`) is work-17/18/19's;
   this log's contribution is landing it as the standard
   `HomologicalComplex.Acyclic` predicate on the packaged `ChainComplex`, which
   is exactly the "low-research high-leverage plumbing" work-19 §6 item (7i′)
   prescribed.  The leverage is real: it removes a caveat the audit named, it
   lands the headline as a single term in its standard home, and it leaves the
   `exactAt_iff'` + `moduleCat_exact_iff_range_eq_ker` route as a reusable
   template for the Squier-subcomplex sequel.

---

## 5. Reproducibility

```bash
# Environment C — Lean 4 v4.33.0 + Mathlib v4.33.0
cd /home/ogi/github/poly_complex/env-lean
export PATH="$HOME/.elan/bin:$PATH"
lake build EnvLean                                  # ~5 s incremental; 8717 jobs

# Environment A — Python + SymPy + NumPy
source $HOME/miniforge3/bin/activate && conda activate apoly
cd /home/ogi/github/poly_complex
python experiments/exp35_squier_general_acyclic_predicate_lean.py   # the cross-check (~6 s)

# full regression: all 35 experiments (~270 s total; exp05/22/23/24/25 use Sage)
for n in 01 02 03 04 05 06 07 08 09 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31 32 33 34 35; do
    python experiments/exp${n}_*.py
done
```

All 35 exit 0 with no errors/tracebacks.  A normalized diff of experiments
01–34 against the work-19 baseline — stripping the harness exit-markers and
section banners — is **empty modulo run-to-run timing strings** (the `apoly/`
source is git-unchanged, and work-17/18/19's Lean files are byte-for-byte
unchanged, so experiments 01–34 are identical); exp35 is the new cross-check.
Every headline number reproduces: exp12 separation (11 vs 729), exp18
confluence (41/41), exp19 FDT (14/14 + 119/119, `b₁ = 0`), exp20/21
contractibility (14/14 + 119/119, `b₂ = 0`), exp22 carrier (6/6 balls), exp23
Morse (eq. 37 + `χ(CatPhi) = Φ`), exp26 Node-variant guard (27/27), exp27 braided
refinement (23/23), exp28 Lean soundness (15/15), exp29 Lean local confluence
(23/23), exp30 Lean Squier 2-complex (28/28), exp31 Lean Squier 3-skeleton
(19/19), exp32 Lean general simplicial identity (37/37), exp33 Lean augmented
acyclicity / contracting homotopy (53/53), exp34 Lean augmented
`(−1)`-resolution / augmentation layer (42/42), **exp35 Lean categorical
`Acyclic` predicate (21/21)**.  Environment B (Julia) is unchanged; Environment
C (Lean) gains the one new file and the one new import.

---

## 6. What this opens up (next stages, re-sequenced)

With the circuit rewrite relation an inductive predicate in Lean (work-13), the
soundness / π₀ / π₁ / π₂ halves machine-checked (work-13/14/15/16), the general
simplicial identity `∂² = 0` unified across all dimensions (work-17), the
augmented acyclicity / contracting homotopy machine-checked (work-18), the
augmented `(−1)`-resolution / full reduced homology `H̃_n = 0` for `n ≥ -1`
machine-checked (work-19), and **the categorical `Acyclic` predicate on the
packaged `ChainComplex` machine-checked (this log)**, the audit's seven
recommendations are in this state:

* **(1) carrier** — done (work-7).
* **(2) Node variant-type refactor** — done (work-11).
* **(3) incidence** — done (work-9).
* **(4) broader triangulation enumerator** — done (work-10).
* **(5) Stage V — braided refinement (§17, §25.7, §25.8)** — symmetric half
  done (work-12); the **braid half (Bₖ, `σᵢ² ≠ id`)** remains.
* **(6) carrier Morse + categorification** — done (work-8).
* **(7) Lean formalization of the structural theorems** — **soundness (work-13),
  π₀ (work-14), π₁ (work-15), π₂ (work-16), the dimension-unification (work-17),
  the augmented acyclicity / contracting homotopy (work-18), the augmented
  `(−1)`-resolution / full reduced homology vanishing (work-19), and now the
  categorical `Acyclic` predicate on the packaged `ChainComplex` (this log) all
  done**.  The augmented free-simplex half is now categorical-machinery-complete.
  What remains is the *generation* theorems on the **Squier subcomplex**
  (Squier's homological theorems: `b_n = 0`, `Exact` of the Squier
  `ChainComplex`), which now have *all* their exactness + categorical-predicate
  infrastructure in place.

Three concrete threads are now unlocked or sharpened by this log:

* **(7f) Squier's homological theorems in Lean — THE generation theorems.**
  This is now the **single highest-leverage Lean thread**, and the categorical
  machinery is complete.  Work-18/19 proved `ker ⊆ im` (the "hard" half of
  exactness) *on the ambient free simplex* `CAll σ`, with the contracting
  homotopy furnishing the explicit preimage of every cycle; this log packaged
  that into `(augmentedChainComplex σ).Acyclic`.  The *Squier* complex's
  exactness (`b_n = 0`, the headline deferred caveat of audit §4.3) is the same
  `ker ⊆ im` statement on a *subcomplex* of `CAll σ` — the critical-pair
  2-cells generate all 1-cycles, the syzygy 3-cells generate `ker ∂₂`, …
  (Squier's theorem).  The remaining work is the **subcomplex argument**:
  (a) termination (partially mechanized in `Confluence.lean`), (b) the
  critical-pair / syzygy enumeration lemmas (every cycle decomposes into
  critical-pair diamonds), and (c) the resulting `Exact` of the Squier
  `ChainComplex`.  This log's route — `exactAt_iff'` +
  `moduleCat_exact_iff_range_eq_ker` on a packaged `ChainComplex` — is the
  *exact template* for the Squier sequel: package the Squier complex as a
  `ChainComplex (ModuleCat ℤ) ℕ`, prove its `d_comp_d`, and apply the same
  per-degree `ExactAt` + `Acyclic` route, with the contracting homotopy
  replaced by the *critical-pair filling* (the Squier complex is exact
  *because* the rewrite system is terminating and locally confluent).

* **(5b) The genuine braid / Reidemeister layer (Bₖ).**  Unchanged by this log:
  work-12 proved the n-ary-MUL representation can express only the symmetric
  (Sₖ) quotient.  The now-machine-checked, categorical `Acyclic` augmented
  complex gives a precise homological detector for where the AC quotient would
  fragment under a genuine braid: a non-trivial `σᵢ²` is exactly a 1-cycle not
  filled by the joinability 2-cells (`b₁ > 0`), or a 2-cycle not filled by the
  syzygy 3-cells (`b₂ > 0`) — *i.e. a failure of the very `Acyclic` predicate
  this log machine-checks on the free simplex*.  The `ChainComplex` +
  `Acyclic`-predicate infrastructure (work-17/18/19/20) carries over verbatim
  to the braided sequel, where the (augmented) homology is the detector of
  nontrivial braid monodromy, and the failure of `Acyclic` is the obstruction
  to the universal-contractible baseline.

* **(carry-over) the §25.6 stellar/macroface generation theorem**
  (work-10's direct recommendation) and the two trivial **audit §4.5**
  housekeeping items — both unchanged by this log.  (The `verts_cycle_canon`
  dead code in `apoly/core.py` and the `homology_of_seeds` `__all__` omission
  remain; the docstring was corrected in work-11.)

With the categorical `Acyclic` predicate machine-checked on the augmented
free-simplex `ChainComplex` (this log), the single highest-leverage move made
available is **(7f): Squier's homological theorems on the subcomplex** — the
generation theorems that turn the empirically-verified `b_n = 0` into
machine-checked `Acyclic` of the Squier `ChainComplex`.  The categorical
machinery is now complete: the `exactAt_iff'` + `moduleCat_exact_iff_range_eq_ker`
route (this log), the contracting homotopy (work-18), and the augmentation
layer (work-19) are all in their standard home, and the Squier sequel reuses
the route verbatim with the critical-pair filling in place of the free cone.
Alternatively, **(5b) the braided layer** remains the natural research
frontier, with the now-categorically-`Acyclic` augmented complex as its
homological detector.  Either is the natural content of the next Lean log.
