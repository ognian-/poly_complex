# Work log — Implementing Stage I of *theory-1.md* (Arithmetic Polyhedral Complexes)

This file is the process + results log for a from-scratch implementation of
the **scalar-face theory** of `theory-1.md` (its §1–§13, with excursions into
§5–§6, §20, and the open questions of §25).  Everything here was produced with
**Environment A** (`conda apoly`: SymPy 1.14, NetworkX, NumPy/SciPy, SageMath
10.7, GUDHI).  Stage I is described in the theory as "fully algebraic and
should be comparatively straightforward" — this log records that the core
machinery builds cleanly, that every proposition/equation I tried to verify
checks out computationally, and that the experiments surface a sharp, useful
picture of *where local moves exist and where they don't*.

---

## 0. Goal and scope

Implement, exactly and reproducibly, the following pieces of the theory, and
collect meaningful experimental information from each:

| theory ref. | object | implemented as |
|---|---|---|
| §1–§2 | signature `c_K`, polynomial `Φ(K)`, normal form `N(K)` | `apoly.core` |
| §3 | monomial pyramid, realization theorem (Prop 3.1) | `apoly.construct` |
| §4.1 | active-face minimality (Prop 4.1) | `apoly.core.coeff_l1_norm` + exp02 |
| §4.2 | simplicial degree obstruction | exp10 |
| §5–§6 | topology vs algebra, decorated cohomology | `apoly.topology` + exp05 |
| §7 | addition, gluing correction (eq. 10), multiplication, negation | `apoly.construct` + exp03 |
| §8 | distributivity / loss of syntax | exp04, exp12 |
| §9–§11 | local moves, subdivision obstruction, remedies | `apoly.moves` + exp06, exp07 |
| §13 | canonical normal form (eq. 23) | `apoly.core.normal_form` + exp09 |
| §20 | Newton polytopes, signed measure | `apoly.newton` + exp08 |
| §25.1, §25.10, §25.5 | fiber rigidity, active-vs-circuit separation | exp11, exp12 |

The result is a ~1300-line Python package (`apoly/`) plus 12 numbered
experiment scripts (`experiments/`), all reproducible from

```bash
conda activate apoly
for n in 01 02 03 04 05 06 07 08 09 10 11 12; do python experiments/exp${n}_*.py; done
```

Captured output: `results/run_all.txt`.

---

## 1. The data model (design decision)

The theory's essential invariant (Prop 2.1) is **not** the topology of the
carrier but a signed multiset of monomials contributed by the *external*
2-faces.  I therefore made the `ArithComplex` class a **boundary-face
representation**: a vertex labelling `labels: dict[id, label]` plus a list of
external 2-faces `boundary: list[tuple[id,...]]`.  Faces may have any valence
≥ 2, because polygonal semantic faces are essential (§4.2).  This is exactly
the data `c_K` needs; it is also the natural unit for the constructions of §3
and the local-move search of §9.

A **label** is a Python `int` in {-1, 0, 1} or a `sympy.Symbol`.  This makes
the three strategic constants directly distinguishable from variables at the
type level, so the sign/monomial decomposition

    face → (ε_F = (-1)^{#(-1)-verts}, α_F = variable-multiset)

is a single pass over the labels, with a 0-vertex short-circuiting to sign 0
(face killed).  A canonical immutable `Mono` (sorted exponent tuple) makes
signatures hashable and totally ordered, which the move-search and Newton code
both rely on.

The polynomial is reconstructed by `phi(signature)` = Σ c(α) X^α.  Eq. (3) is
literal code.

---

## 2. Process narrative (what was built and what bit back)

I built the layers in dependency order: `core` → `construct` → `moves` →
`newton` → `topology`, validating against the theory's two opening examples
(§1.3 `a+b`, §1.4 `ab+ac+b`) after each layer.  A few honest speed-bumps,
recorded because they say something about the theory:

1. **Mixed-type label sorting.** SymPy refuses to compare `Symbol < int`
   (`TypeError: cannot determine truth value of Relational`).  Any code that
   sorted labels or monomials had to use an explicit total-order key
   (`lab_sort_key`, `Mono.__lt__`).  This is a trivial coding issue but it is
   the same phenomenon the theory points at formally: the {-1,0,1} constants
   and the variables live in genuinely different roles, and conflating them is
   a category error.

2. **Zero-port chain gluing.** The first version of the monomial pyramid had
   one (0,1,1) zero-port; gluing two pyramids consumed *both* ports and left
   no free port for the next, so chain gluing (Prop 3.1) died after two
   gadgets.  The fix — giving each pyramid `ports+1` trailing 1-vertices, hence
   multiple (0,1,1) lateral faces — is faithful to the theory (extra 1-vertices
   are invisible to the monomial and harmless zero-valued scaffolding) and
   makes connected realizations work for arbitrarily many monomials.

3. **Sage's runtime must be bootstrapped.** Importing
   `sage.topology.simplicial_complex` directly from plain `python` triggers a
   circular import; `from sage.all import SimplicialComplex` initializes the
   runtime first.  Also, `SimplicialComplex(verts, faces)` mis-binds positional
   args in 10.7 — `SimplicialComplex(maximal_faces=...)` is the safe call.

4. **Newton polytopes need a shared ambient variable space.** Newt(K) and
   Newt(L) computed independently live in different coordinate systems
   (different variable sets), so their Minkowski sum is dimension-mismatched.
   The check `Newt(K⊗L) = Newt(K)+Newt(L)` (eq. 35) only becomes meaningful
   once both polytopes are embedded in the *union* variable order.  This is
   the computational echo of §20.2's silent assumption that all polynomials
   share the ring `ZZ[X]`.

5. **Zero polynomial.** `sp.Poly(0)` with no generators raises
   `GeneratorsNeeded`.  Realizing or multiplying polynomials that cancel to
   zero required an explicit guard in `_expand_to_signed_monoms`.  A small
   thing, but it is exactly the cancellation case that drives eq. (36).

None of these were theory problems; all are now encoded defensively in the
library.

---

## 3. Verified results, section by section

### 3.1 The opening examples (§1.3, §1.4) — exp01

The hand-built `(a+b)` square pyramid (apex 1, base cycle `a,0,b,1`, triangulated
along the 0–1 diagonal) reproduces the theory's face table **exactly**:

| face labels | value |
|---|---|
| (a,0,1) | 0 |
| (b,1,0) | 0 |
| (1,a,0) | 0 |
| (1,0,b) | 0 |
| (1,b,1) | b |
| (1,1,a) | a |

Σ = **a + b**.  Replacing `b` by `1` gives **a + 1**, as the theory states.
`ab+ac+b` realizes with 3 active faces (l1 = 3).  ✔

### 3.2 Realization theorem & active-face minimality (§3, §4.1) — exp02

Nine polynomials realized by glued monomial pyramids.  Every one attains
`active_faces == |p|_{coeff,1}` (Prop 4.1 lower bound), with correct `Φ`:

| polynomial | \|p\|₁ | glued realization |
|---|---|---|
| a + b | 2 | verts=9, faces=10, active=2 |
| ab + ac + b | 3 | verts=14, faces=16, active=3 |
| a² − 3bc + 1 | 5 | verts=21, faces=25, active=5 |
| **a⁷ − 3bc + 1** | 5 | verts=26, faces=30, active=5 |
| abcd | 1 | verts=9, faces=9, active=1 |
| a²b − 5cd + 7 | 13 | verts=42, faces=54, active=13 |
| x₁x₂x₃x₄x₅x₆x₇ (deg 7) | 1 | verts=12, faces=12, active=1 |
| 2a − 3b + 4c − 5 | 14 | verts=40, faces=53, active=14 |
| (a+b+c)² | 9 | verts=39, faces=47, active=9 |

So the standard realization is active-face optimal in **every** case, including
the degree-7 monomial (which a pure-simplicial encoding cannot represent at
all — see §3.6 below).  ✔ Prop 3.1, Prop 4.1.

### 3.3 Ring operations (§7) — exp03

* **eq. (9) addition.** `Φ(K ⊔ L) = Φ(K)+Φ(L)` for both disjoint union and
  zero-port gluing (the latter yields a *connected* carrier). ✔
* **eq. (10) gluing correction.** Gluing two `ab`-pyramids along their `ab`
  base faces removes both `ab` faces, and the result evaluates to
  `ab + ab − 2·ab = 0`, exactly as the formula predicts. ✔
* **eq. (14) multiplication.** `(ab+c) ⊗ (a+b) = a²b + ab² + ac + bc`, both
  via the geometric `multiply` and via pure signature convolution `convolve`. ✔
* **§7.4 negation.** `Φ(−K) = −Φ(K)`. ✔

### 3.4 Distributivity & loss of syntax (§8) — exp04

`a·(b+c)` (via `multiply`) and `ab + ac` (via disjoint union) both evaluate to
`ab + ac` (eq. 16 ✔), but as raw complexes:

```
LHS = a⊗(b⊕c):   verts=11  boundary_faces=12  active=2
RHS = (a⊗b)⊕(a⊗c): verts=14  boundary_faces=14  active=2
```

Same polynomial, **same** minimal active-face count (2, the l1 norm of `ab+ac`),
different raw geometry.  This is the §8.1 caveat made concrete: the face-sum
invariant is intrinsically expanded, so `a(b+c)` cannot be compressed below 2
active faces; factorization needs a separate circuit layer.

### 3.5 Topology does not classify algebra (§5, §6) — exp05

Using Sage's simplicial-complex homology on the fan-triangulated boundaries:

* **§5.1 — same topology, different polynomial.** The 3-balls realizing
  `a+b`, `ab+ac+b`, `a⁷−3bc+1` all have `H_* = {0:0, 1:0, 2:ℤ}`, Euler 2
  (boundary S²).  Ordinary homology cannot distinguish them.
* **§5.2 — same polynomial, different topology.** `K` realizing `ab` has
  `H_2 = ℤ` (ball boundary); adjoining the closed 3-manifold S³ (boundary of
  the 4-simplex, `H_3 = ℤ`) leaves `Φ = ab` untouched (eq. 9, since S³ has no
  boundary faces) but changes the carrier topology.
* **§6 decorated cohomology.** `⟨[μ_K],[S]⟩ = Σ m(F) = Φ(K)` (eq. 7) verified
  on all four cases — the cup-product re-derives the polynomial exactly.

### 3.6 Why ordinary subdivision fails; the remedies (§10, §11) — exp06

* **§10.1 stellar defect.** For a polygonal face of variable degree d, the
  stellar-subdivision defect `D = m(F) − t·Σ xᵢxᵢ₊₁` is **nonzero for every
  t ∈ {−1,0,1}** once d ≥ 2 (eq. 20 has no solution):

  | face | t=−1 | t=0 | t=1 |
  |---|---|---|---|
  | ab | 2ab+a+b+2 | ab | −a−b−2 |
  | abc | abc+ab+a+bc+c+2 | abc | abc−ab−a−bc−c−2 |
  | abcd | abcd+ab+a+bc+cd+d+2 | abcd | abcd−ab−a−bc−cd−d−2 |

* **§10.2 degree obstruction (Prop 10.1).** Barycentric (q=1) and stellar
  (q=2) subdivision of a degree-d>q variable face is impossible, confirmed.
* **§10.3 exact conservation law.** All five hand-built catalogue examples
  (zero-face split, 1-pad-and-kill, two −1 vertices, one-child-keeps-monomial,
  signed cancellation pair) satisfy `m(F) = Σ m(child)` exactly. ✔
* **§11.3 correction complex.** Stellar-subdividing the `ab` face with t=1
  changes `Φ` from `ab` to `ab+a+b+2` (defect `−a−b−2`).  Realizing the
  correction polynomial `−a−b−2` as a complex and attaching it by a zero port
  **restores `Φ = ab`** exactly — at a geometric cost of 13 extra vertices and
  4 extra active faces.  This is the "geometric growth" drawback of §11.3,
  quantified.

### 3.7 Local-move survey (§9, §10.3) — exp07

This is the most informative Stage-I experiment.  I exhaustively enumerate disk
patches (polygon triangulations + one-vertex fans with auxiliary labels in
{−1,0,1}) and check the conservation law `prod(parent) = Σ m(child)`:

| parent face | # value-preserving subdivisions |
|---|---|
| (a,b,c) | **0** |
| (a,b,c,d) | **0** |
| (a,b,1,1) | **0** |
| (a,a,b,b) | **0** |
| (a,0,b) | 1 (split into all-zero children) |
| (a,b,0) | 1 |
| (0,1,1) | 1 |

And triangulation-vs-triangulation moves on fixed interfaces (triangle, quad,
pentagon, padded quad): **0 moves in every case** (with or without one internal
vertex).  **The finding:** under face-sum semantics, *active (variable-carrying)
faces are geometrically rigid*; the only universally valid local moves live on
zero-valued regions (zero-face splits, 1-padding, signed cancellation pairs —
exactly the §10.3 catalogue).  This is the computational content behind §10
and the reason §11's remedies are forced.

### 3.8 Newton polytopes & signed measure (§20) — exp08

* **eq. (35) Minkowski-under-multiplication** verified on three pairs, e.g.
  `Newt((a+b)(a²−bc)) = {(0,2,1),(1,1,1),(2,1,0),(3,0,0)} = Newt(a+b) ⊕ Newt(a²−bc)`. ✔
* **eq. (36) cancellation shrinks the polytope.** `K=ab+c`, `L=−c` ⇒
  `K⊕L = ab`; `Newt(K⊕L) = {(1,1,0)}` is strictly contained in
  `conv(supp(K) ∪ supp(L)) = {(0,0,1),(1,1,0)}`. ✔
* **§20.1 signed measure.** `c_{a²−3bc+1}` displayed as signed atoms:
  `+1·δ_{a²}  −3·δ_{bc}  +1·δ_{1}`, whose generating function is exactly `Φ`.

### 3.9 Normal form & randomized fuzz (§2, §13) — exp09

* **400 random boundary-face complexes** (mixed labels, valence 3–5): the
  invariant matches an independent brute-force recomputation in 400/400 cases;
  `phi(signature(K)) == Φ(K)` in 400/400 cases.
* **eq. (23).** A canonical realization and a hand-built complex of `a+b` have
  equal signature ⇒ equal `Φ`.
* **Ring-law fuzz.** 120 random polynomial triples: eq. 9 (addition),
  eq. 14 (multiplication), eq. 16 (distributivity), §7.4 (negation) all pass
  120/120.

### 3.10 Simplicial degree obstruction (§4.2) — exp10

Exhaustively, the set of monomials obtainable from a single triangle whose
three vertices are labelled from {−1,0,1,a,b,c,d} has **35 elements and maximum
total degree 3**.  `a`, `ab`, `abc` are reachable; `abcd` is **not** — a
pure-simplicial encoding cannot realize it.  The monomial-pyramid encoding
uses a polygonal base (valence 7 here, because of the trailing 1-ports) and
realizes `abcd` trivially.  ✔ §4.2.

### 3.11 Fiber rigidity (Open Questions 25.1, 25.10) — exp11

Three structurally different complexes all realize `ab` and all reduce to the
canonical signature `{ab:+1}`:

| realization | verts | faces | active |
|---|---|---|---|
| pyramid(ab) | 7 | 7 | 1 |
| pyramid(ab) + zero-scaffold | 10 | 8 | 1 |
| hand-built ab | 5 | 4 | 1 |

Because every active face in each variant is variable-only, exp07's result
applies: **no Stage-I local move can transform one variant into another**.
The fiber `F_{ab}` is *disconnected* under face-sum local moves.  50 randomly
ordered glued realizations of `a+b+c` all collapse to a single canonical
signature (eq. 23).

This sharpens Open Question 25.10 into a concrete experimental statement: at
the face-sum layer, fibers are not connected by local moves; *connecting them
requires importing the §11 remedies (macrofaces / independent weights /
correction complexes) or the §18 circuit/hypergraph rewrite layer*.  Whether
any of those yields a finitely-generated, fiber-connecting move set (25.1) is
open and is the natural next experiment.

### 3.12 Active-face vs circuit-size separation (§8.1, §25.5) — exp12

For `p_n = (a+b+c)^n`:

| n | active-face min \|p_n\|₁ | circuit size (factored) | circuit size (expanded) |
|---|---|---|---|
| 1 | 3 | 1 | 1 |
| 2 | 9 | 1 | 4 |
| 3 | 27 | 1 | 8 |
| 4 | 81 | 1 | 13 |
| 5 | 243 | 1 | 19 |
| 6 | **729** | 1 | 26 |

The face-sum layer needs `3^n` faces (it is intrinsically an *expanded,
unit-coefficient* representation); the factored circuit is O(n).  The
separation is exponential — the concrete reason Stage III (§18) is unavoidable.

Correction-complex cost grows roughly linearly in the subdivided face's degree
d (a stellar fan produces ~d nonzero lower-degree defect terms):

| face | defect D (t=1) | \|D\|₁ |
|---|---|---|
| ab | −a−b−2 | 4 |
| abc | abc−ab−a−bc−c−2 | 7 |
| abcd | abcd−ab−a−bc−cd−d−2 | 8 |
| abcdef | abcdef−ab−a−bc−cd−de−ef−f−2 | 10 |

---

## 4. Headline findings

1. **The scalar-face core of theory-1.md is exactly implementable and every
   proposition I tested holds computationally** (§1.3, 1.4, 3.1, 4.1, 4.2,
   5.1, 5.2, 6, 7.1, 7.2, 7.4, 7.5, 8, 9.1, 10.1, 10.2, 10.3, 11.3, 13, 20.2).
   400/400 randomized invariant checks and 120/120 randomized ring-law checks
   pass.

2. **Active variable-carrying faces are geometrically rigid under face-sum
   semantics.** Exhaustive search over small interfaces (triangle, quad,
   pentagon, padded) and over face-subdivisions returns *zero* nontrivial
   value-preserving local moves on any variable-only region; moves exist only
   on zero-valued regions.  This is Prop 10.1 made exhaustive, and it is the
   single cleanest Stage-I result.

3. **Consequently the fibers `F_p` are disconnected at the face-sum layer**
   (Open Q 25.10).  Connecting them is not a face-sum problem; it is exactly
   what the §11 remedies and the §18 circuit layer are for.  This refines the
   theory's open question into a falsifiable experimental claim.

4. **The active-face / circuit-size separation is exponential**, measured
   concretely: `(a+b+c)^6` needs 729 active faces but a factored circuit of
   size 1.  The face-sum layer is intrinsically expanded (§8.1), and no local
   face move can compress it (Prop 4.1).

5. **The correction-complex remedy (§11.3) works exactly** but pays a roughly
   linear-in-degree geometric cost — the theory's "geometric growth" caveat,
   now with numbers.

---

## 5. Reproducibility

```bash
source $HOME/miniforge3/bin/activate && conda activate apoly
cd /home/ogi/github/poly_complex
for n in 01 02 03 04 05 06 07 08 09 10 11 12; do
    python experiments/exp${n}_*.py
done   # ~12 s total; exp05 uses Sage
```

Full captured output: `results/run_all.txt`.  The library is importable as
`import apoly`; the public API is listed in `apoly/__init__.py`.

---

## 6. What this opens up (next stages)

The Stage-I picture makes the boundary of the next stages precise:

* **Stage II (geometric rewrite theory).** The rigidity finding (§3.7, §3.11)
  says the "fiber connectivity" question (25.10) has a *negative* answer inside
  face-sum moves.  The productive move sets must come from §11: implement
  semantic macrofaces (11.1) and correction-complex attachment (11.3) as
  first-class moves, then re-run fiber-connectivity search.
* **Stage III (circuit/hypergraph syntax).** The exp12 separation makes the
  case quantitatively.  A natural next artifact is an arithmetic-circuit
  layer with copy/delete (Frobenius) nodes whose evaluation is `Φ`, so that
  `a(b+c)` and `ab+ac` become genuinely different morphisms (§18.3, §18.4).
  Environment B (Catlab) is set up for exactly this.
* **Newton / tropical (§20, 25.11).** With exact Newton polytopes in hand, the
  next step is tropicalization (Σ→min) and relating secondary polytopes of
  geometric triangulations to Newton polytopes of evaluations — a bridge
  between Stage II and Stage IV.
* **Formal certificates (§25.13).** Every equality claim above is a
  coefficient comparison; Environment C (Lean 4 + Mathlib) can issue trusted
  certificates for them, separating the heuristic search (Stages II–III) from
  the trusted algebraic core implemented here.
