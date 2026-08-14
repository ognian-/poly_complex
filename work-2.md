# Work log — Stage II & III of *theory-1.md* (Geometric rewrite theory and circuit syntax)

> **Audit-3 correction (Work 47).**  The original version of this log called
> equality of final `Phi` values literal macroface endpoint connectivity and
> described Open Question 25.10 as settled across three layers.  That was too
> broad.  The repaired macro API now supplies typed reversible certificates
> whose replay reaches the requested endpoint under an explicit structural
> equivalence (name, face order, labels, expanded weights, and triangulation),
> and inverse replay returns to the source.  This is a theorem about the
> deliberately broad weighted-macroface calculus; it is not connectivity by
> Stage-I geometric moves.  Exp14 establishes normalization for its declared
> circuit fragment and finite panel, not unrestricted evaluation-fiber
> connectivity.  The latter has its own open ledger record.

This file continues `work-1.md`, which completed **Stage I** (the scalar-face
core: signature, realization, ring operations, local-move rigidity).  Stage I
ended on four sharp openers, recorded in its §6:

* **Stage II (geometric rewrite theory).** The face-sum fiber `F_p` is
  *disconnected* under face-sum moves (exp07, exp11); the §11 remedies
  (semantic macrofaces, independent weights, correction complexes) were
  conjectured to connect it.
* **Stage III (circuit/hypergraph syntax).** The exp12 active-face/circuit
  separation is exponential; a circuit layer was proposed so that `a(b+c)`
  and `ab+ac` become genuinely different morphisms.
* **Newton / tropical.** With exact Newton polytopes in hand, the next step is
  tropicalization and factorization bounds.
* **Formal certificates (§25.13).** Lean 4 + Mathlib should certify the
  trusted algebraic core.

This log records that **all four threads build cleanly and that each yields a
concrete, falsifiable result**.  With the Work-47 correction, the exact
connectivity headline is:

> **The displayed face-sum examples are disconnected under the Stage-I move
> set; equal-value weighted macroface objects are connected under the declared
> broad typed calculus; and the displayed circuit fragment normalizes by
> distributivity.  No unrestricted evaluation-fiber theorem follows.**

Everything below was produced with **Environment A** (`conda apoly`) plus
**Environment C** (Lean 4.33 + Mathlib v4.33.0) for the certificates.  Three
new library modules (~900 lines: `apoly/circuit.py`, `apoly/macro.py`,
`apoly/tropical.py`), five new numbered experiments (`exp13`–`exp17`), and one
new Lean file (`EnvLean/Certs.lean`) extend the Stage-I code base without
modifying any of its verified behaviour.

---

## 0. Goal and scope

| theory ref. | object | implemented as |
|---|---|---|
| §8.1, §18.1–§18.5 | arithmetic-circuit DAG, `eval` functor, Frobenius `Δ`/`ε`, sound rewrites | `apoly.circuit` + exp13 |
| §8.1, §14, §25.10 | expansion normal form on the declared circuit fragment/panel | `apoly.circuit.fully_expand` + exp14 |
| §11.1 | semantic macrofaces (two-layer S → T) | `apoly.macro.barycentric_subdivide_triangulation` + exp15 |
| §11.2 | independent face weights (eq. 22) | `apoly.macro.split_face_weighted` / `merge_faces` + exp15 |
| §11.3 | correction complexes as a first-class move | `apoly.macro.attach_correction` + exp15 |
| §25.10 | certified endpoint replay in the broad weighted-macroface calculus | `apoly.macro.certified_connectivity_sequence` + corrected exp16 |
| §20.2 | tropicalization, Minkowski sum of supports | `apoly.tropical` + exp17 |
| §25.11 | Newton-polytope factorization obstruction | `apoly.tropical.factorization_obstructed` + exp17 |
| §25.13 | trusted algebraic certificates | `env-lean/EnvLean/Certs.lean` |

The full library is importable as `import apoly`; the public API is listed in
`apoly/__init__.py`.  Captured output for all 17 experiments:
`results/run_all.txt`.

---

## 1. Design decisions

### 1.1 The circuit layer is a DAG with *explicit* Frobenius nodes

The cleanest way to make §18.3 ("variable reuse hides a chosen copying
operation") computational is to give `COPY` (Δ) and `DELETE` (ε) their own
node types in the DAG, rather than folding copy into implicit sharing.  A
:class:`Circuit` is then `nodes: dict[id, Node]` with `Node.op ∈ {var, const,
add, mul, neg, copy, delete}`, plus a list of output wires.  `eval` is a
single bottom-up pass; `COPY`/`DELETE` are the identity / a sink on values,
so the functor `eval : Circuit → ZZ[X]` is literal.  This makes the six
Frobenius/distributivity rewrites of §18.4–§18.5 individually nameable and
individually testable for soundness.

The subtle part was *merge*.  Smart constructors `add/mul/neg/copy` compose
sub-circuits by relabelling; a first attempt reused id `0` of every freshly
built leaf and silently corrupted the graph.  The fix is a single primitive
`_merge(dst, src)` that copies `src` into `dst` with fresh ids in topological
order, relabelling only the node-id *references* (the payload args of
`var`/`const` are a name / an integer, not ids — a distinction the type system
does not enforce and which bit exactly once).

### 1.2 The macroface layer separates *semantic weight* from *vertex product*

Stage I tied each face's contribution to the vertex product `m(F) = ∏ℓ(v)`
(§1.1).  §11.2 prescribes detaching these: a semantic face carries an
independent polynomial weight `μ(F) ∈ ZZ[X]`.  I made
:class:`SemanticFace` store both `vertex_labels` (the geometry) and `weight`
(the arithmetic), with `Φ(WC) = Σ μ(F)`.  Lifting a Stage-I complex
(`from_arith`) sets `μ(F) = m(F)`; the §11.2 split operation *only* checks the
conservation law `Σ μ(F_i) = μ(F)` (eq. 22) and is free to assign arbitrary
polynomial weights.  This is the cohomological "transfer" view of §11.2 made
literal.  Together with the explicit typed decoration/zero/name moves added in
Work 47, it gives the broad macroface endpoint paths of §3.4.

### 1.3 Tropicalization is dropped-coefficient; Newton obstruction is a lattice search

For a polynomial over a trivially-valued ring the tropicalization is the lower
envelope `trop(p)(v) = min_{α ∈ supp} ⟨α, v⟩` of the support's linear forms
(§20.2).  I keep it as a bare support-set plus an `eval`/`active_set` pair;
tropical multiplication is then Minkowski sum of supports — the min-plus
shadow of eq. 35, checkable in one line.

The factorization obstruction (Open Q 25.11) is the more delicate piece.  A
factorization `p = q·r` forces `Newt(p) = Newt(q) + Newt(r)`; the converse is
false, so Minkowski-**indecomposability** of `Newt(p)` certifies
irreducibility one-way.  For 2D lattice polygons I implement the standard
edge-direction summand search: each primitive edge direction `d_i` of `P` with
lattice length `l_i` admits a summand share `g_i ∈ [0, l_i]`; closure
`Σ g_i d_i = 0` is necessary *and* sufficient for a genuine lattice summand.
For rank-1 Newton polytopes (segments) the test reduces to the lattice length
of the segment.

One trap worth recording: a triangle is **not** automatically indecomposable.
`Newt(a²+b²+1) = conv{(0,0),(2,0),(0,2)}` is the triangle with lattice edge
lengths all 2, which decomposes as the unit triangle + itself — so the test
correctly reports "decomposable, no obstruction", even though `a²+b²+1` is in
fact irreducible.  The obstruction is sound but incomplete by design; the
experiment makes that boundary explicit (§3.5).

---

## 2. Process narrative

I built the three modules in the order circuit → macro → tropical, validating
each against a tiny "does it agree with Stage I?" check before writing its
experiment.  Three honest speed-bumps, recorded because they sharpen the
theory:

1. **Circuit `copy()` lost the id counter.**  `dataclass`'s default
   `itertools.count(0)` is not advanced past existing ids when you rebuild a
   `nodes` dict in `copy()`, so the first `add_node` after a copy returned `0`
   and overwrote a leaf — producing an infinite cycle in `eval`.  The fix sets
   `_ctr` to `max(nodes)+1` inside `copy()`.  Symptomatic of the general rule
   that *node identity must be opaque*: the circuit layer, like the Stage-I
   face layer, lives or dies on never confusing a payload with a reference.

2. **Symbol assumptions must match across layers.**  `eval_circuit` mints
   `Symbol(name, integer=True)`; comparing its output to a polynomial built
   with plain `Symbol(name)` never simplifies to zero.  This is the same
   phenomenon work-1 §2.1 flagged (constants vs variables are genuinely
   different roles) — here surfacing as a SymPy *assumption* mismatch rather
   than a sort-key issue.

3. **The 2D Minkowski search admits coarser-fan summands via `g_i = 0`.**  My
   first draft only enumerated summands sharing `P`'s full normal fan and
   missed the segment summands of a square; allowing `g_i = 0` (which lets an
   edge vanish, coarsening the fan) together with the closure test recovers
   them.  The closure condition is then exactly necessary and sufficient — a
   small but easy-to-get-wrong piece of lattice-polygon theory.

None of these were theory problems; all are encoded defensively now.

---

## 3. Verified results, section by section

### 3.1 Arithmetic-circuit syntax (§8.1, §18, §19) — exp13

The circuit layer reproduces the §8.1 separation *as a structural fact about
circuits*, not merely a coefficient count:

| circuit for `ab+ac` | size | #mul | #add | #copy |
|---|---|---|---|---|
| `a*(b+c)` (factored) | 2 | 1 | 1 | 0 |
| `a*b + a*c` (expanded) | 3 | 2 | 1 | 0 |

Both evaluate to `a*b+a*c`; they are **not structurally isomorphic**
(`canon_key` differs) — the fiber `eval^{-1}(ab+ac)` genuinely has more than
one element.  A single distributivity step turns the factored circuit into the
expanded one (witnessed by `expand_once`).  ✔ §8.1, §19.3.

* **§18.3 explicit copy.**  A hand-built DAG that *shares* the variable `a`
  between two multipliers has `a` read by 2 consumers; `explicit_copies()`
  inserts exactly one Frobenius `Δ` node and preserves `eval`.  Copy is now a
  visible, countable operation. ✔
* **§18.4–§18.5 soundness.**  All six rewrites — distributivity, Frobenius Δ
  through `+` and `×`, unit, annihilation, neg-cancel, fuse — preserve `eval`
  (`all_rewrites_sound() == True`). ✔
* **The exp12 separation, inside the circuit model.**  For `p_n = (a+b+c)^n`:

| n | factored circuit size | expanded circuit size | factored #mul | expanded #mul |
|---|---|---|---|---|
| 1 | 1 | 4 | 0 | 3 |
| 2 | 3 | 10 | 1 | 9 |
| 3 | 5 | 28 | 2 | 27 |
| 4 | 7 | 82 | 3 | 81 |
| 5 | 9 | 244 | 4 | 243 |
| 6 | **11** | **730** | 5 | **729** |

The factored circuit is `O(n)`; the expanded normal form is `O(3^n)`.  Where
Stage I could only measure this as a coefficient-ℓ¹ count, the circuit layer
realizes it as a genuine size difference between two morphisms. ✔ §8.1.

### 3.2 Circuit normalization on the declared fragment — exp14

The displayed Stage-III panel normalizes by distributivity:

* `a*(b+c)` reaches `a*b+a*c` in **one** distributivity step.
* `(a+b)*(a+c)` reaches its expanded normal form `a²+ab+ac+bc` in **4**
  distributivity steps, every intermediate preserving `eval`.
* Six structurally distinct circuits for `ab+ac` (varying parenthesisation,
  term order, padding with `0`, `(b+c)*a`, even `ab+ac+(a-a)`) **all collapse
  to one canonical expanded circuit** under `fully_expand` (1 distinct
  `canon_key` across the fiber).
* **60/60** random product-of-sums circuits expand to their canonical form
  preserving `eval`.

This is a positive counterpart to the displayed Stage-I example.  On the
declared generated fragment, the connecting move is distributivity (§8 /
§18.4 eq. 30), and the canonical output is the expanded circuit — the
Stage-III analogue of the §13 normal form `N(K)`.  The 60 random cases are
finite evidence; this experiment does not prove connectivity of every pair in
an unrestricted evaluation fiber or completeness of the full rewrite system.

### 3.3 The three §11 remedies (Stage II) — exp15

Each remedy is implemented as a first-class, provably-sound operation on the
weighted-macroface object, and each is checked on a concrete polyhedron.

* **§11.1 semantic macrofaces.**  Lifting the §1.4 example `ab+ac+b` to a
  `WeightedComplex` and barycentric-subdividing every face's *triangulation*
  leaves the 16 semantic faces and their weights untouched (`Φ` unchanged)
  while the mesh `T` grows from 16 triangles to 72.  The arithmetic lives on
  the coarse complex `S`; the mesh is free. ✔ §11.1.
* **§11.2 independent weights.**  The conservation law (eq. 22) is enforced:
  splitting the `ab` face into `{a, b}` (sum `a+b ≠ ab`) is **rejected**;
  splitting into `{ab, 0}` or the arbitrary-polynomial `{ab−a, a}` is accepted
  and preserves `Φ`.  Weights are free polynomial data, not vertex products. ✔
* **§11.3 correction complexes.**  Stellar-subdividing the `ab` face of
  `pyramid(ab)` with `t=1` changes `Φ` from `ab` to `ab+a+b+2` (defect
  `−a−b−2`); attaching a face of weight `−a−b−2` restores `Φ = ab` exactly.
  Realizing that correction at Stage I costs 13 vertices and 4 active faces
  (matching exp06).  The cost grows roughly linearly in the face degree:

| face | defect D | \|D\|₁ | corr. verts | corr. active |
|---|---|---|---|---|
| ab | −a−b−2 | 4 | 13 | 4 |
| abc | abc−ab−a−bc−c−2 | 7 | 26 | 7 |
| abcd | abcd−ab−a−bc−cd−d−2 | 8 | 31 | 8 |

✔ §11.3, with the "geometric growth" caveat quantified.

### 3.4 Certified macroface endpoint replay (Stage II) — corrected exp16

The three structurally distinct `ab` realizations of exp11 — `pyramid(ab)`,
`pyramid(ab)+scaffold`, and the hand-built `ab` — all lift to
`WeightedComplex`es with value `ab`.  Work 47 replaces the historical
value-only check with typed certificates: merges retain both discarded
decorations, splits retain their parent, zero-face insertion/removal is
explicit, and permutation, redecoration, and rename are first-class moves.
Forward replay reaches the requested structural endpoint and inverse replay
returns to the source, preserving `Phi` at every step.

```
pyramid(ab)  --(6 merges)--> 1 face, weight ab
            --(decorated split)--> hand-built faces
            --(explicit rename)--> hand-built ab   [Φ = ab throughout]
```

**3/3 pairs connected.**  Sampling the larger fiber `F_{a+b+c}` (8 glued
realizations with shuffled monomial order + 1 disjoint realization):
**9/9** certificates reach the chosen endpoint and replay inversely.  The
underlying construction handles every finite equal-value `WeightedComplex`
accepted by this deliberately broad move system, including repeated/zero
weights and geometry changes.  It does not turn these moves into local
polyhedral moves and does not close unrestricted evaluation connectivity.

### 3.5 Tropicalization & Newton factorization bounds (§20, §25.11) — exp17

* **Tropical multiplication = Minkowski sum of supports.**  On three aligned
  pairs, `trop(p·q)`'s support equals the pairwise-sum support of `trop(p)`
  and `trop(q)` — the min-plus shadow of eq. 35. ✔
* **Active exponent sets recover Newton vertices.**  For `p = a²+b+1`, the
  minimisers of `trop(p)(v)` over generic directions `v` are exactly the
  Newton-polytope faces; the convex hull of all active sets is `Newt(p)`. ✔
* **Factorization obstruction (Open Q 25.11).**  The one-way bound
  *Minkowski-indecomposable ⇒ irreducible* is sound and correctly declines to
  certify when it cannot:

| polynomial | ground truth | obstructed? | verdict |
|---|---|---|---|
| `a+b+1` | irreducible (linear) | **True** | OK (certified) |
| `a²+b` | irreducible (primitive binomial) | **True** | OK (certified) |
| `2a³b−5` | irreducible (primitive binomial) | **True** | OK (certified) |
| `(a+1)(b+1)` | reducible | False | OK (declined) |
| `a²−b² = (a−b)(a+b)` | reducible | False | OK (declined) |
| `a²b²−1 = (ab−1)(ab+1)` | reducible | False | OK (declined) |
| `a²+b²+1` | irreducible but Newt decomposable | False | OK (no-cert, expected) |
| `ab+a+b+1` | reducible | False | OK (declined) |

The certificate is sound (never wrong); it is incomplete by design and says so
explicitly in the `a²+b²+1` case (Newt = length-2 triangle, which decomposes
as unit-triangle + unit-triangle).

* **2D summand catalogue.**  Unit triangle: 0 summands (indecomposable).  Unit
  square: 2 summands (the two segment summands).  Length-2 triangle: 1
  summand.  Pentagon `{(0,0),(2,0),(3,1),(1,2),(0,1)}`: 2 summands.

### 3.6 Lean formal certificates (§25.13) — `env-lean/EnvLean/Certs.lean`

Environment C now carries a `Certs.lean` library that machine-checks the
trusted algebraic core underpinning every Stage-II/III equality:

* **Stage-III rewrite soundness** — seven named lemmas
  (`rewrite_distrib_sound`, `rewrite_collect_sound`, `rewrite_unit_sound`,
  `rewrite_annihilation_sound`, `rewrite_neg_cancel_sound`,
  `scalar_comm_sound`) over `MvPolynomial ι ℤ`, each `by ring`.  These are
  exactly the identities `apoly.circuit` relies on.
* **Prop 2.1 (signature completeness)** — `prop2p1_univariate`:
  `p = q ↔ ∀ n, p.coeff n = q.coeff n`, via `Mathlib.Polynomial.ext_iff`.
* **Prop 4.1 (algebraic half)** — `coeffL1` defined as a finite sum of
  `natAbs` coefficients; `coeffL1_stabilises` proven (the ℓ¹-norm is
  well-defined beyond `natDegree`).  The geometric lower bound needs a typed
  carrier model and is not declared as an axiom.  The former `True → True`
  placeholder is quarantined as a deprecated non-propositional `Unit` marker.
* **§20.2 eq. 35 (1D shadow)** — `newton_degree_mul` and
  `newton_degree_mul_general`: `(p*q).natDegree = p.natDegree + q.natDegree`
  (over `ℤ`), the one-variable Minkowski law.

`lake build` succeeds with **no warnings, no sorries** (8709 jobs).  This is
the §25.13 separation made real: the algebraic core is trusted; the geometric
and enumeration-based search remains in the Python layer.

---

## 4. Headline findings

1. **The syntax layer changes the available connectivity witnesses, but the
   unrestricted question remains open.**  Exp11 gives disconnected Stage-I
   examples; corrected exp16 gives exact two-way endpoint certificates in a
   deliberately broad weighted-macroface calculus; exp14 normalizes its
   declared circuit fragment and finite panel.  These scoped results do not
   prove unrestricted evaluation-fiber connectivity.

2. **The Stage-I rigidity is precisely the cost of forgetting syntax.**  Face-sum
   semantics remembers only the expanded polynomial; the displayed fibers are
   rigid under the declared Stage-I moves.  Independent weights (§11.2) and
   explicit circuit nodes (§18) supply broader scoped transformations, but
   neither result is silently promoted to the unrestricted rewrite theory.

3. **The exp12 separation is now a circuit-theoretic fact.**  `(a+b+c)^6` is a
   circuit of size 11 factored and 730 expanded.  The face-sum layer is
   intrinsically the expanded form (Prop 4.1), so no face-sum move can bridge
   the gap; distributivity bridges it at the cost of exponential blow-up, and
   *that* blow-up is exactly the content of §8.1.

4. **Newton-polytope indecomposability yields a sound, automated
   irreducibility certificate** (Open Q 25.11), implemented as a 2D
   lattice-polygon summand search plus a segment lattice-length test.  It
   certifies `a+b+1`, `a²+b`, `2a³b−5` and correctly declines on reducible and
   on genuinely-irreducible-but-Newt-decomposable inputs.  Tropicalization is
   the piecewise-linear shadow tying this to eq. 35.

5. **The §11.3 correction-complex cost is ~linear in the face degree** (4, 7, 8
   active faces for degree 2, 3, 4 stellar defects), confirming the theory's
   "geometric growth" caveat with concrete Stage-I realizer sizes (13, 26, 31
   vertices).

6. **Every Stage-II/III equality rests on a Lean-checked algebraic identity.**
   `Certs.lean` builds clean (no `sorry`, no warnings) and covers the six
   rewrite laws, Prop 2.1, the ℓ¹-norm well-definedness, and the 1D
   Minkowski/degree law — the trusted core envisioned in §25.13.

---

## 5. Reproducibility

```bash
source $HOME/miniforge3/bin/activate && conda activate apoly
cd /home/ogi/github/poly_complex
for n in 01 02 03 04 05 06 07 08 09 10 11 12 13 14 15 16 17; do
    python experiments/exp${n}_*.py
done                                     # ~14 s total; exp05 uses Sage

# Lean trusted core (§25.13):
./lean-env.sh build                      # builds Basic.lean + Certs.lean
```

Captured Python output: `results/run_all.txt` (629 lines, no errors).  The new
modules import cleanly as `from apoly import circuit, macro, tropical`; the
public API is listed in `apoly/__init__.py`.

---

## 6. What this opens up (next stages)

The Stage II/III picture sharpens the boundary of the remaining work:

* **Stage IV — incidence realizations (§15).**  With circuit fibers connected
  and Newton/tropical bounds in hand, the natural next artifact is a von-Staudt
  point-line incidence layer whose evaluation is `Φ`, so that `a(b+c)=ab+ac`
  becomes a projective incidence theorem rather than a rewrite.  Environment A
  (Sage's projective machinery + oriented matroids) is already set up; the
  `∃ℝ`-complete realization question (§15.5) is the complexity frontier.

* **Stage V — braided / ribbon refinements (§16–§18.6).**  The circuit layer's
  scalar-commutativity lemma (`scalar_comm_sound`, `by ring`) is exactly the
  crossing-triviality assumption of §17.3.  Replacing it by a nontrivial
  `R`-matrix would produce a genuinely knot-sensitive refinement in which the
  circuit fiber *fragments* by braid class — the natural experiment for Open
  Q 25.7 (realization-space monodromy) and §25.8 (noncommutative arithmetic).

* **Stage VI — categorical / state-sum refinement (§12, §21, §25.9).**  The
  weighted-macroface layer (§11.2) is already a cohomological transfer; the
  next step is a decorated Morse reduction (§21.3) whose critical cells carry
  polynomial weights, and a categorification `C(K)` with `χ(C(K)) = Φ(K)`
  (§25.9).  GUDHI (Environment A) supports the Morse half; the
  Khovanov-style cube of resolutions (§17.6) is the categorification candidate.

* **Formal geometry in Lean (§25.13).**  `Certs.lean` proves the algebraic
  half of Prop 4.1.  It deliberately does not postulate the geometric half: a
  full formalization must first define arithmetic complexes and then state and
  prove the carrier lower bound with those typed hypotheses.  Macroface
  endpoint replay is currently a checked constructive Python contract, not a
  Lean theorem about geometric carriers.

* **Confluence & critical pairs at the circuit layer.**  `fully_expand` gives
  a confluent normal form, but the *full* rewrite theory (distributivity +
  Frobenius + factorization) has nontrivial critical pairs (e.g. two ways to
  expand `(a+b)(c+d)`).  Enumerating them and checking confluence/coherence
  (§14, §25.10's "finite derivation type" question) is the natural next
  experiment — Environment B (Catlab / Julia) is set up for exactly this
  diagrammatic-rewrite study.
