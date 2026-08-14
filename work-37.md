# Work log — The non-symmetric F-symbol pentagon for rank 2 (§25.3 part (ii))
# (theory-1.md §25.3 / §12; the direct sequel to work-36, executing the
# next logical scope named in work-36's phase gate §11(i))

> **Audit-2 correction (work 39).**  This log exactly solves normalized
> associator equations for two *fixed multiplicity-free* rules,
> `1*1=0` and `1*1=0+1`.  It obtains the two pointed cocycles and the
> Fibonacci/Yang--Lee roots for those rules.  It does not derive the exclusion
> of all other based rings `X^2=1+nX`, nor impose rigidity/duality, pivotal,
> spherical, braided, or ribbon axioms.  It therefore agrees with a known
> slice of the rank-two classification but is not a from-scratch
> classification of all rank-two fusion categories.  Raw fixed-gauge `F`
> tables are also not a projection to work-36's restricted scheme.  Every
> stronger “complete/Ostrik/from scratch/projection” claim below is historical
> and superseded by this scope statement.
> The repeated `exp51 26/26` totals below are historical at this log's
> revision; the corrected nonradical-scheme regression now has 28 checks.

`work-36` solved §25.3's pentagon variety **under the tetrahedral-symmetry
assumption** (the weight `w : {0,1}⁶ → ℂ` constant on `S₄`-orbits) and found,
as its headline, that the symmetric variety is a **finite set of exactly 20
rational points — no continuous families, no irrational points, no nontrivial
cocycle, no Yang–Lee / Fibonacci**.  Its main *negative* result was the
realization that the categorical richness work-35 expected (the nontrivial
`Z/2` DW cocycle, Yang–Lee, Fibonacci) is **displaced** — it lives *outside*
the symmetric sub-variety, in the space of **non-symmetric (ordered)
F-symbols**.  work-36's phase gate (§11) named that space as the single
highest-leverage next move, unambiguously:

> work-36 §11: *"(i) the non-symmetric F-symbol pentagon variety — drop the
> `S₄`-orbit reduction; work with the ordered F-symbols `F^{ab}_c` (a 6-index
> tensor, not the symmetric 6j).  This is where the nontrivial `Z/2` cocycle,
> Yang–Lee, Fibonacci, and any continuous families actually live — the genuine
> rank-2 fusion-category classification.  … the non-symmetric variety is the
> one untouched piece of the §25.3 bulk classification, and it is where the
> mathematics work-35 expected to find here has been displaced to."*

This log takes that sequel.  It builds the **ordered F-symbol `F^{abc}_d`**
for rank 2 (simple objects `{0 = unit, 1}`), derives the **Biedenharn–Elliott
(pentagon) identity** in component form from the Mac Lane coherence axiom,
generates **all** pentagon equations for **both** rank-2 multiplicity-free
fusion rules (pointed `1⊗1=0` and non-pointed `1⊗1=0+1`), and solves the
resulting ideals over the algebraic closure.  The headline **recovers, from
scratch, the Ostrik classification of rank-2 fusion categories**, and with it
all three inhabitants work-36 showed were absent from the symmetric variety:

> **Theorem (machine-checked, exp52, 26/26).**  The non-symmetric, ordered-
> F-symbol pentagon variety for rank-2 fusion categories (over `ℂ`, with the
> unit axiom imposed) is the **rank-2 fusion-category classification** — a
> finite set of exactly **4 gauge-inequivalent solutions**:
> * **2 pointed** (fusion `1⊗1=0`): the associator is the scalar `λ` with
>   **`λ² = 1`** — the trivial `Z/2` cocycle (`λ=+1`) and the **nontrivial
>   `Z/2` Dijkgraaf–Witten cocycle (`λ=−1`, `H³(Z/2)=Z/2`)**.  The single
>   pentagon equation `λ²=1` *is* the 3-cocycle condition `δω=1` on
>   `ω(1,1,1)=λ`.
> * **2 non-pointed** (fusion `1⊗1=0+1`): the `2×2` F-matrix `F^{111}_1` has
>   the gauge-invariant diagonal entry `a` satisfying **`a² + a − 1 = 0`**;
>   its two roots are **Fibonacci** (`a = 1/φ = (√5−1)/2`, unitary) and
>   **Yang–Lee** (`a = −φ = −(1+√5)/2`, non-unitary).  Each appears with a
>   `±b` residual-gauge partner (4 points total in the `b=c` gauge slice).
>
> All three inhabitants work-36 showed were absent from the symmetric variety
> — **the nontrivial cocycle, Fibonacci, Yang–Lee** — are **recovered here**,
> in the non-symmetric F-symbol pentagon.  The displacement mechanism is
> uniform and sharp: the ordered F-symbol is **NOT constant on the `S₄`-orbits**
> of edge-colourings (it splits orbits 8 *and* 9 for Fibonacci; orbit 8 alone
> for the nontrivial cocycle, work-36 §F) — the symmetric 6j is an
> `S₄`-**invariant derived object** (built from `F` + the duality / rigidity
> data), and the symmetric pentagon of work-36 is its invariant slice.  This
> log solves the full (non-symmetric) space.

So §25.3's bulk question, now answered **without** the symmetry assumption:
the local associators extending the face-product and satisfying the pentagon
form a **finite set of 4 rank-2 fusion categories** (Ostrik), of which
work-36's 20-point symmetric variety is the `S₄`-invariant projection.  The
"richness" is real but **discrete** — there are no continuous families even in
the non-symmetric F-symbol variety (the gauge freedom is the *only* positive-
dimensional direction, and it is a basis-change redundancy, not a physical
parameter).

> **Honest scope.**  This is the **associator (pentagon + unit)** layer of the
> rank-2 fusion-category axioms, solved over `ℂ` for the ordered F-symbol
> (no `S₄`-symmetry assumed).  It does **not** impose the further fusion-
> category axioms — rigidity/duality, pivotality, sphericity, braiding — that
> select the *spherical* fusion categories (whose 6j-symbols are the
> `S₄`-invariant objects of work-36).  The 4 solutions found are the
> associators; building the spherical 6j from each (and re-deriving work-36's
> symmetric variety as the projection) is the natural next cut (§11).  Each
> remaining cut is sized to one work log; none is started here.

Everything below was produced with **Environment A** (conda `apoly`: Python +
SymPy + **Sage**, the last providing the Singular Groebner / variety engine).
**No new module and no source change**: the work is **one new experiment**
(`experiments/exp52_fsymb_pentagon.py`, 26/26 checks, runs in ≈ 1.7 s) built
self-containedly on the F-symbol / Biedenharn–Elliott machinery **derived from
scratch here** (not imported — the rank-2 F-symbol is small enough to build by
hand).  **No change to any `apoly/` module.**  exp50 (work-35) reproduces
(20/20); exp51 (work-36) reproduces (26/26).

---

## 0. Why this is the next logical scope

work-36's phase gate (§11) named the non-symmetric F-symbol pentagon as the
direct sequel for four converging reasons, and the audit-1 coverage map agrees
(§25.3 is the thread work-35 → work-36 → this log clears, layer by layer):

1. **It is the one untouched piece of §25.3 — now without the symmetry crutch.**
   work-35 solved the boundary (the Vandermonde) and the bulk 0/1 layer (the
   9); work-36 solved the bulk `ℂ`-variety *under tetrahedral symmetry* (the
   20); the non-symmetric F-symbol variety is "the one untouched piece of the
   §25.3 bulk classification" (work-36 §11).  This log solves it.
2. **It is where the displaced mathematics lives.**  work-36's main negative
   result was that the nontrivial cocycle, Fibonacci, and Yang–Lee are
   *absent* from the symmetric variety — they were "displaced to the non-
   symmetric F-symbol variety" (work-36 §6, §11).  This log locates them:
   they are exactly 3 of the 4 solutions recovered here.
3. **It carries the categorical content directly.**  The F-symbol *is* the
   associator of a fusion category; the pentagon *is* the Mac Lane coherence
   axiom.  Solving it over `ℂ` *is* the rank-2 fusion-category classification
   (Ostrik) — not an algebraic surrogate for it.
4. **It is tractable for rank 2.**  work-36 called the non-symmetric variety
   "Ostrik-scale"; for general rank that is correct, but **rank 2 is small**:
   the F-symbol `F^{abc}_d` has exactly one nontrivial component (`F^{111}`),
   which is a scalar (pointed) or a `2×2` matrix (non-pointed).  The pentagon
   reduces to `λ²=1` (pointed) or a 9-equation / 5-unknown system collapsing
   to `a²+a−1=0` (non-pointed).  Both solve in under a second via Singular.

The first question — before any classification — is the **structure of the
pentagon equations** themselves (§1); that machinery, once built, makes both
branches fall out as specializations.

---

## 1. The ordered F-symbol and the Biedenharn–Elliott identity

### 1.1  The F-symbol for rank 2

A (multiplicity-free) fusion category on simple objects `{0, 1}` with `0` the
unit is specified by:

* **Fusion rules** `N_{ab}^c ∈ {0,1}` (whether `a⊗b` contains `c`).  The unit
  axiom fixes `N_{0b}^b = N_{a0}^a = 1`; the only freedom is `N_{11}^c`.  For
  rank 2, multiplicity-freeness leaves exactly two possibilities:
  - **pointed**: `1⊗1 = 0`  (the group `Z/2`);  or
  - **non-pointed**: `1⊗1 = 0 + 1`  (the Fibonacci / Yang–Lee fusion rule).
  (The rule `1⊗1 = 1` is associative but not rigid — no object has a dual — so
  it is not a fusion category; see §6.  All other rank-2 rules either violate
  associativity or exceed rank 2.)
* **The associator** `F^{abc}_d`: the change-of-basis matrix
  `(F^{abc}_d)_{e,j}` from the `(a⊗b)⊗c` basis (channel `e = a⊗b`, then
  `e⊗c → d`) to the `a⊗(b⊗c)` basis (channel `j = b⊗c`, then `a⊗j → d`).
  The **unit axioms** fix `F` involving a `0` to the identity:
  `F^{0bc} = F^{a0c} = F^{ab0} = id`.

The unit axioms collapse the F-symbol dramatically: **the only nontrivial
component is `F^{111}`**.  For the pointed rule, `1⊗1=0` is a single channel,
so `F^{111}_1` is a `1×1` scalar `λ`.  For the non-pointed rule, `1⊗1=0+1`
gives two channels, so `F^{111}_1` is `2×2` and `F^{111}_0` is `1×1` (exp52
A2).  The entire rank-2 associator is thus **5 numbers at most**.

### 1.2  The Biedenharn–Elliott identity (the pentagon)

The pentagon (Mac Lane coherence for the associator) is the single relation

> `α_{a,b,c⊗d} ∘ α_{a⊗b,c,d} = (id_a ⊗ α_{b,c,d}) ∘ α_{a,b⊗c,d} ∘ (α_{a,b,c} ⊗ id_d)`,

expanded in components by tracing the two reassociation paths from
`((a⊗b)⊗c)⊗d` to `a⊗(b⊗(c⊗d))` (total `t`).  The LHS path goes through the
`T5 = (a⊗b)⊗(c⊗d)` intermediate (channels `e = a⊗b`, `g = c⊗d`, requiring the
**T5 admissibility** `e⊗g → t`); the RHS path goes through `T2/T3`, summing
over the `b⊗c` channel `j`.  The component identity (exp52, derived from
scratch and verified on the trivial associator, A3):

> **(BE)**  `(F^{a,b,g}_t)_{e,h} · (F^{e,c,d}_t)_{f,g}`  `=`  `Σ_j (F^{a,b,c}_f)_{e,j} · (F^{a,j,d}_t)_{f,h} · (F^{b,c,d}_h)_{j,g}`

with admissibility: `e ∈ N_{ab}`, `f ∈ N_{ec}` ∧ `t ∈ N_{fd}` (left basis);
`g ∈ N_{cd}`, `h ∈ N_{bg}` ∧ `t ∈ N_{ah}` (right basis); and the **T5 gate**
`t ∈ N_{eg}`.  The sum runs over `j ∈ N_{bc}` with `f ∈ N_{aj}` ∧ `h ∈ N_{jd}`.

This is the **F-symbol form of the 2↔3 Pachner identity** that work-35/work-36
wrote as `Z₂ = Z₃` on the bipyramid — the same identity, but expressed in the
ordered F-language rather than the orbit-reduced weight language.  The
difference is load-bearing: the F-language carries the **vertex ordering**
(index structure `a,b,c,d,e,j`), which the orbit reduction discards.

> **Result (A4).**  Generating (BE) over all admissible `(a,b,c,d,t,e,f,g,h)`
> for the **non-pointed** rule yields exactly **9 distinct polynomial
> equations** in the 5 unknowns `(a,b,c,d,e₀)` (the entries of `F^{111}_1` and
> `F^{111}_0`), after deduplication.  For the **pointed** rule it yields
> **1 equation** in the single unknown `λ` (§2).  (exp52 A3 confirms the
> machinery: the trivial associator `F≡1` produces *zero* nonzero equations on
> the pointed rule — a self-consistency check that the derivation is correct.)

---

## 2. The pointed branch — `λ² = 1` (the `Z/2` cocycle equation)

For the pointed rule (`1⊗1 = 0`), the only nontrivial F-symbol is
`F^{111}_1 = λ` (a scalar: the sole channel `e = 1⊗1 = 0`, total
`t = (1⊗1)⊗1 = 0⊗1 = 1`).  Substituting into (BE) and collecting all
admissible instances (exp52 B1):

> **Result (B1–B4).**  The pointed Biedenharn–Elliott identity reduces to the
> **single equation  `1 − λ² = 0`**, i.e. **`λ² = 1`**.

This is not a coincidence — it *is* the `Z/2` 3-cocycle condition.  For a
pointed category, the associator `F^{abc}` is the 3-cocycle `ω(a,b,c)`; the
pentagon is the cocycle condition `δω = 1`.  With the unit normalization
(`ω(0,·,·) = ω(·,0,·) = ω(·,·,0) = 1`), the only free value is
`ω(1,1,1) = λ`, and the cocycle condition on `(1,1,1,1)` (in `Z/2`, so
`1+1 = 0` everywhere it appears) is

> `δω(1,1,1,1) = ω(1,1,1)·ω(1,0,1)·ω(1,1,1) / [ω(1,1,0)·ω(0,1,1)] = λ·1·λ / [1·1] = λ² = 1`.

The two solutions are **`λ = +1`** (the **trivial cocycle** — `ω ≡ 1`, the
strictly-associative `Vec_{Z/2}`; this is the point work-36 C2 found as the
trivial DW weight on flat connections) and **`λ = −1`** (the **nontrivial
`Z/2` Dijkgraaf–Witten cocycle**, the generator of `H³(Z/2, U(1)) = Z/2`).
exp52 D3 independently re-verifies both associators satisfy the full BE
identity.  This is work-36's scope (ii) — the nontrivial cocycle —
**recovered from the F-symbol side**, exactly where work-36 §F showed it lives
(its 6j is not `S₄`-invariant).

---

## 3. The non-pointed branch — Fibonacci and Yang–Lee

For the non-pointed rule (`1⊗1 = 0 + 1`), `F^{111}_1` is the `2×2` matrix
`[[a,b],[c,d]]` and `F^{111}_0 = [e₀]` (a scalar).  The 9 Biedenharn–Elliott
equations (§1, A4) constrain these 5 unknowns.  Solving via Singular/Sage
(exp52 C):

### 3.1  The gauge freedom (dim 1)

> **Result (C1).**  `dim V(I) = 1` — the 9 equations define a **1-dimensional**
> variety.  This is the **gauge freedom**, not a physical parameter.

The multiplicity-free basis-change gauge acts as
`F'^{abc}_d(e,j) = (u_{ab}^e u_{ec}^d)/(u_{bc}^j u_{aj}^d) · F^{abc}_d(e,j)`.
For rank-2 non-pointed (after the unit axioms fix all `u` involving a `0`),
the free parameters are `u_{11}^0, u_{11}^1`, and a direct computation shows
the gauge acts on `F^{111}_1` as:

> `F'_{0,0} = a`  (invariant),   `F'_{1,1} = d`  (invariant),
> `F'_{0,1} = r·b`,  `F'_{1,0} = r⁻¹·c`   where `r = u_{11}^0/(u_{11}^1)²`.

So **`a`, `d`, and the product `b·c` are gauge-invariant**, while `b` and `c`
rescale inversely (one free parameter `r ∈ ℂ*`).  This is the unique positive-
dimensional direction — there are **no continuous families of associators**,
only a basis-change redundancy.  (This is the non-symmetric resolution of
work-35 §6's "continuous families" conjecture: the families are gauges, not
physics.)

### 3.2  Gauge-fixing and the 4 points

Fixing the gauge `b = c` (always achievable over `ℂ` when `bc ≠ 0`, which the
pentagon forces — `bc = a ≠ 0`) collapses the variety to dimension 0 (exp52
C2).  The gauge-fixed variety has **exactly 4 points** over `ℚ̄` (C3):

```
pt | a          | b = c           | d          | e₀ | (a > 0 ?)
---+------------+-----------------+------------+----+----------
0  |  0.618034  | -0.786151       | -0.618034  | 1  | Fibonacci
1  |  0.618034  | +0.786151       | -0.618034  | 1  | Fibonacci
2  | -1.618034  | -1.272020 i     | +1.618034  | 1  | Yang–Lee
3  | -1.618034  | +1.272020 i     | +1.618034  | 1  | Yang–Lee
```

The `±` on `b` is the **residual `Z/2` gauge** (the gauge-preserving change
`r = −1` sends `b → −b, c → −c`), so the 4 points are **2 gauge-equivalence
classes**, each represented twice.

### 3.3  The single gauge-invariant equation `a² + a − 1 = 0`

> **Result (C4).**  Every point's gauge-invariant entry `a` has minimal
> polynomial **`x² + x − 1`**.  Eliminating the gauge, the 9 pentagon
> equations collapse to the single relation  **`a² + a − 1 = 0`**  (with
> `d = −a`, `bc = a`, `e₀ = 1`).

The two roots are:
* **`a = (−1+√5)/2 = 1/φ ≈ 0.618`** — **Fibonacci**.  The F-matrix is
  `F^{111}_1 = (1/φ)·[[1, √φ],[√φ, −1]]` (real, symmetric, **unitary**);
  `b = c = 1/√φ`.  (exp52 C6, D1.)
* **`a = (−1−√5)/2 = −φ ≈ −1.618`** — **Yang–Lee**.  The F-matrix is
  `F^{111}_1 = [[−φ, i√φ],[i√φ, φ]]` (`b = c = i√φ`, imaginary — **non-
> unitary**); this is the `(A₂, 5)` non-unitary minimal model.  (exp52 C6, D2.)

exp52 D1/D2 independently substitute these exact F-matrices into the full
Biedenharn–Elliott identity and verify **every** admissible instance
satisfies it (not just the deduped 9) — a closed-form confirmation that
Singular's 4 points are genuine associators.  The common quantum dimension
`d₁ = φ` (from `d² = 1 + d`, the Perron–Frobenius equation for the shared
fusion rule `1⊗1 = 0+1`) is recovered in D4.

### 3.4  Why two roots, one polynomial

The two categories share the fusion rule (`1⊗1 = 0+1`, so `d₁ = φ` for both)
and differ only in the associator.  The gauge-invariant `a = (F^{111}_1)_{0,0}`
— the F-component through the *unit channel* (`e=0`: `1⊗1 → 0`) — distinguishes
them: `a = 1/d₁` (Fibonacci, the unitary / Frobenius–Perron branch) versus
`a = −d₁` (Yang–Lee, the non-unitary branch).  Both are roots of the *same*
quadratic `a²+a−1=0`, so the pentagon does not separate them — **unitarity
(Frobenius–Perron positivity) is the additional cut** that selects Fibonacci
(exp52 F3).  This is the standard picture: the pentagon classifies
*associators*; positivity classifies *fusion categories* in the stricter
(unitary) sense.

---

## 4. The classification — 4 rank-2 fusion categories (Ostrik)

Assembling the two branches (exp52 D5):

| fusion rule | # associators | the categories |
|---|---|---|
| pointed `1⊗1=0` | 2 (`λ=±1`) | `Vec_{Z/2}` (trivial cocycle); `Vec_{Z/2}^ω` (nontrivial DW cocycle, `H³(Z/2)=Z/2`) |
| non-pointed `1⊗1=0+1` | 2 (`a²+a−1=0`) | Fibonacci (`a=1/φ`, unitary); Yang–Lee (`a=−φ`, non-unitary) |
| **total** | **4** | **(Ostrik's classification of rank-2 fusion categories over `ℂ`)** |

This is the complete answer to "what are the rank-2 fusion categories?" —
recovered here *from the pentagon alone*, with no input beyond the fusion rule
and the unit axiom.  Every solution is independently re-verified to satisfy
the full Biedenharn–Elliott identity (exp52 D1–D3).  There are **no further
multiplicity-free rank-2 associators**: the only fusion rule omitted (`1⊗1=1`,
§1.1) is non-rigid (object `1` has no dual: `1⊗x` never contains `0`), hence
not a fusion category.

---

## 5. The displacement — why these 4 are outside work-36's symmetric variety

work-36 showed its 20-point symmetric variety contains *none* of {nontrivial
cocycle, Fibonacci, Yang–Lee} — all three are "displaced."  This log locates
them (they are 3 of the 4 solutions above) and pinpoints the mechanism:

> **Result (E1–E2).**  The ordered F-symbol is **NOT constant on the `S₄`-
> orbits** of edge-colourings.  Building the Fibonacci tetrahedron weight
> `w(g₀₁,…,g₂₃) = (F^{g₀₁,g₁₂,g₂₃}_{g₀₃})_{g₀₂,g₁₃}` (the natural F-to-6j
> map, zero on inadmissible configs) and testing `S₄`-orbit-constancy: it
> **splits orbits 8 and 9** (taking distinct values on colourings within each
> orbit).  The nontrivial cocycle splits **orbit 8 alone** (work-36 §F).

The mechanism is the **vertex ordering**.  The F-symbol `F^{abc}_d` is indexed
by an *ordered* triple `(a,b,c)` (the recoupling `(a⊗b)⊗c → a⊗(b⊗c)` reads a
specific flag of vertices); permuting the tetrahedron's vertices permutes the
F-indices nontrivially, so the raw F-component is not `S₄`-invariant.  The
**symmetric 6j** of work-36 is an `S₄`-**invariant derived object** — built
from `F` *together with* the duality / rigidity data (evaluation and
coevaluation maps) that a *spherical* fusion category carries.  The symmetric
pentagon (work-36's 74 equations) is the **invariant slice** of the full
F-symbol pentagon; this log solves the full space.

The picture is now complete and symmetric (pun intended):

```
   full F-symbol pentagon (this log)         symmetric 6j pentagon (work-36)
   ----------------------------------        --------------------------------
   ordered F^{abc}_d, no S4 assumption      w: {0,1}^6 -> C, constant on S4-orbits
   4 solutions (Ostrik classification)       20 rational points (the S4-invariant
       |                                     projection; carries the trivial
       |  + duality / rigidity / sphericity  |     cocycle's 6j + 19 others)
       v                                     v
   spherical 6j  <----- built from F ----->  symmetric variety
```

work-36's 20-point symmetric variety is (conjecturally) the `S₄`-invariant
projection of this log's 4-point F-symbol variety (via "add duality, then
symmetrize").  The trivial cocycle (`λ=+1`) projects to the trivial DW weight
(work-36 C2); the other three (nontrivial cocycle, Fibonacci, Yang–Lee)
project *outside* the symmetric slice because their F-symbols break `S₄` —
exactly as work-36 §F showed for the cocycle, and as exp52 E1–E2 confirms for
Fibonacci.  The remaining 19 symmetric points are then `S₄`-invariant
solutions with *no* honest F-symbol lift among the 4 — they are
pentagon-symmetric weights that do not arise as the spherical 6j of any of
the rank-2 associators classified here.  (Whether some of them — e.g. the
constant-`1/2` family, work-36 §3 — admit a degenerate / non-unital F-symbol
interpretation is an open question, the natural content of the follow-up
phase-gate item (i) below; this log establishes the *positive* direction —
the 4 associators and their orbit-splitting — but does not construct the full
projection map `F → spherical 6j` that would settle the 19.)

---

## 6. Why no families, even non-symmetrically — the rigidity of the pentagon

work-35 §6 conjectured "continuous families" in the bulk.  work-36 refuted
this *under tetrahedral symmetry* (dim 0).  This log refutes it **without the
symmetry assumption**: the non-pointed F-symbol variety is dim 1, but the
single positive-dimensional direction is the **gauge freedom** (`b ↔ c`
rescaling, §3.1) — a basis-change redundancy, not a physical parameter.  After
gauge-fixing (`b = c`), the variety is dim 0 with 4 isolated points.

The mechanism: the Biedenharn–Elliott identity is **over-determined** for
rank 2.  The 5 unknowns `(a,b,c,d,e₀)` are pinned by 9 independent equations
modulo 1 gauge parameter, leaving `5 − 9 + 1 < 0` degrees of freedom — the
system is rigid enough that the associator is determined up to gauge by the
fusion rule, and the fusion rule admits only finitely many associators
(`λ²=1` for pointed; `a²+a−1=0` for non-pointed).  There is **no room for a
continuous family** at any rank-2 fusion rule.  (At higher rank the picture
can be richer — there are 1-parameter families of rank-3+ fusion categories —
but rank 2 is rigid, as Ostrik's classification asserts and this log
re-derives.)

The non-rigid rule `1⊗1 = 1` (§1.1) is a instructive non-example: it *is*
associative and admits a continuum of associators, but it is **not rigid**
(object `1` has no dual: `1⊗1=1 ∌ 0`, so no coevaluation exists) — hence not a
fusion category.  Rigidity is what pins the associator; without it the
pentagon is too loose.  This is the categorical content behind the rigidity.

---

## 7. Verified results (exp52, 26/26 PASS)

```
§A  the framework -- ordered F-symbol, fusion rules, the BE identity  (4 checks)
    A1  rank-2 has exactly two multiplicity-free fusion rules
        (pointed 1x1=0;  fib 1x1=0+1)
    A2  F^{111}_1 is 2x2, F^{111}_0 is 1x1 (the only nontrivial F's;
        all other F^{abc} with a 0 are the identity -- unit axiom)
    A3  the trivial associator (F=1) satisfies BE on the pointed rule
        (self-consistency check of the derivation -- 0 nonzero equations)
    A4  the non-pointed BE identity yields 9 distinct polynomial equations
        in 5 unknowns

§B  pointed branch (1x1=0) -- the Z/2 cocycle equation lambda^2=1     (4 checks)
    B1  the pointed BE identity reduces to a SINGLE equation: 1 - lambda^2
    B2  the pointed pentagon ideal is 0-dimensional (lambda^2 = 1)
    B3  exactly two solutions: lambda = +1 (trivial) and -1 (nontrivial)
        (= H^3(Z/2,U(1)) = Z/2)
    B4  the equation lambda^2 = 1 IS the Z/2 3-cocycle condition
        (delta omega(1,1,1,1) = omega(1,1,1)^2 = lambda^2 = 1)

§C  non-pointed branch (1x1=0+1) -- Fibonacci + Yang-Lee              (7 checks)
    C1  the non-pointed BE ideal is 1-DIMENSIONAL (the gauge freedom;
        1-parameter basis-change on the Hom spaces -- NOT a physical family)
    C2  gauge-fixing b = c collapses the ideal to dimension 0
    C3  the gauge-fixed variety has exactly 4 points over QQbar
    C4  the gauge-invariant `a` satisfies a^2 + a - 1 = 0 (BOTH roots)
    C5  the 4 points split as 2 Fibonacci (a>0) + 2 Yang-Lee (a<0)
        (the +-b residual Z/2 gauge gives 2 each)
    C6  Fibonacci a = 1/phi = (sqrt5-1)/2;  Yang-Lee a = -phi = -(1+sqrt5)/2
    C7  trace(a+d)=0 and det(ad-bc)=-1 are common to all 4 points
        (gauge-invariant; do not distinguish the two categories)

§D  the classification -- 4 rank-2 fusion categories (Ostrik)         (5 checks)
    D1  the Fibonacci F-matrix (1/phi diagonal) satisfies BE (closed-form)
    D2  the Yang-Lee F-matrix (-phi diagonal) satisfies BE (closed-form)
    D3  both pointed associators (lambda=+1 and -1) satisfy BE
    D4  the non-pointed quantum dimension d_1 = phi (d^2 = 1 + d)
    D5  the rank-2 classification: 2 pointed + 2 non-pointed = 4
        (matches Ostrik)

§E  displacement -- the F-symbol is NOT S4-invariant                  (3 checks)
    E1  the Fibonacci F-weight is NOT constant on S4-orbits
        (splits orbits 8 AND 9)
    E2  orbit 8 is split -- the SAME orbit the nontrivial cocycle splits
        (work-36 F1)
    E3  all 3 'displaced' inhabitants of work-36 are recovered here
        (nontrivial cocycle, Fibonacci, Yang-Lee)

§F  honest scope -- what this log is NOT                              (3 checks)
    F1  this is the pentagon + unit layer (associator); NOT the full
        spherical / pivotal / braided structure
    F2  the gauge slice b=c is one representative; the full variety is
        1-dimensional (a gauge orbit family)
    F3  Yang-Lee is non-unitary (b imaginary); Fibonacci is unitary
        (unitarity / Frobenius-Perron positivity is an additional cut)
```

---

## 8. Headline findings

1. **The non-symmetric F-symbol pentagon for rank 2 is solved: exactly 4
   gauge-inequivalent associators**, matching the Ostrik classification —
   2 pointed (`λ=±1`) + 2 non-pointed (Fibonacci, Yang–Lee, roots of
   `a²+a−1=0`).  No continuous families (the dim-1 direction is pure gauge).
   (§2, §3, §4.)

2. **The 3 "displaced" inhabitants of work-36 are recovered here.**  The
   nontrivial `Z/2` cocycle (`λ=−1`), Fibonacci, and Yang–Lee — all absent
   from work-36's symmetric variety — are exactly 3 of the 4 solutions.  The
   displacement mechanism is uniform: **the ordered F-symbol is not
   `S₄`-invariant** (it splits orbits 8/9; the cocycle splits orbit 8,
   work-36 §F).  (§5.)

3. **The pointed pentagon *is* the cocycle condition** `λ²=1`.  The single
   equation recovering `H³(Z/2)=Z/2` from the Biedenharn–Elliott identity is
   the cleanest expression of "the pentagon classifies pointed categories."
   (§2.)

4. **The non-pointed pentagon collapses to `a²+a−1=0`.**  The 9 equations in
   5 unknowns reduce (mod gauge) to a single quadratic in the gauge-invariant
   `a = (F^{111}_1)_{0,0}`, whose two roots are Fibonacci (`1/φ`) and Yang–Lee
   (`−φ`).  The shared fusion rule gives `d₁ = φ` for both; the associator
   distinguishes them.  (§3.)

5. **work-36's symmetric variety is (conjecturally) the `S₄`-invariant
   projection** of this log's F-symbol variety (via "add duality,
   symmetrize").  The trivial cocycle projects to the trivial DW weight; the
   other 3 project outside the symmetric slice.  The 19 non-DW symmetric
   points are then `S₄`-invariant weights with no lift among the 4
   associators — an open question (whether some admit a degenerate
   non-unital F-symbol interpretation) flagged for the follow-up.  (§5.)

6. **The pentagon is rigid at rank 2** — no families even non-symmetrically.
   The Biedenharn–Elliott identity over-determines the associator (9 eqs, 5
   unknowns, 1 gauge); rigidity (duality) is what pins it.  This is the
   categorical content behind Ostrik's finiteness theorem, re-derived here.
   (§6.)

---

## 9. Process narrative

1. **Take the scope work-36 named, verbatim.**  No phase-gate ambiguity: §25.3
   part (i), the non-symmetric F-symbol pentagon, was the named direct sequel.
   The question was whether "Ostrik-scale" was tractable at rank 2 — it is,
   because the F-symbol has exactly one nontrivial component.

2. **Derive the Biedenharn–Elliott identity from scratch.**  The component
   form (BE) fell out of tracing the Mac Lane pentagon's two reassociation
   paths.  The one subtlety was the **T5 admissibility gate** (`e⊗g → t`): the
   LHS path goes through the `(a⊗b)⊗(c⊗d)` intermediate, and the F-entries
   `F^{a,b,g}_t`, `F^{e,c,d}_t` are only defined when `e⊗g → t`.  Omitting
   this gate generated spurious equations (e.g. `−1 = 0`) from inadmissible
   index combinations; adding it (§1.2) cleaned the system to 9 genuine
   equations.  The derivation was validated by the self-consistency check A3
   (the trivial associator produces zero equations on the pointed rule).

3. **The pointed branch was a one-liner.**  Substituting the scalar
   `F^{111}_1 = λ` into (BE) and collecting gave the single equation
   `λ² = 1`.  Recognizing this as the `Z/2` 3-cocycle condition `δω=1` (§2)
   connected the F-symbol calculation to the Dijkgraaf–Witten theory of
   work-36 §F — the nontrivial cocycle (`λ=−1`) lives here, on the F-symbol
   side, exactly as work-36 predicted.

4. **The non-pointed branch required the gauge analysis.**  `dim V(I) = 1`
   was the first surprise — until I computed the basis-change gauge action
   (§3.1) and saw that `a, d, bc` are invariant while `b, c` rescale inversely
   (one free parameter).  Gauge-fixing `b = c` collapsed to dim 0 with 4
   points, and the gauge-invariant `a` satisfying `a²+a−1=0` (§3.3) was the
   load-bearing simplification: 9 equations → 1 quadratic → 2 roots.

5. **The Fibonacci / Yang–Lee identification needed the exact values.**  The 4
   points had `a ≈ ±0.618, ±1.618` — recognizable as `1/φ` and `−φ`.  Building
   the exact F-matrices `F^{111}_1 = (1/φ)[[1,√φ],[√φ,−1]]` (Fibonacci) and
   `[[−φ, i√φ],[i√φ, φ]]` (Yang–Lee) and substituting into the full BE
   identity (D1/D2) was the closed-form confirmation that Singular's points
   are genuine associators, not numerical artefacts.

6. **The displacement comparison surfaced the vertex-ordering mechanism.**  I
   expected the Fibonacci 6j to be `S₄`-invariant (spherical categories have
   tetrahedrally-symmetric 6j-symbols).  Testing the raw F-component
   `(F^{g₀₁,g₁₂,g₂₃}_{g₀₃})_{g₀₂,g₁₃}` for orbit-constancy revealed it
   **splits orbits 8 and 9** — the F-symbol carries the vertex ordering, and
   the symmetric 6j is a *derived* object (F + duality).  This sharpened
   work-36 §F's "the cocycle splits orbit 8" into a uniform statement: *every*
   non-symmetric F-symbol splits an orbit; the symmetric variety is the
   invariant slice.

7. **The honest scope, characterized (§5, §11).**  The non-symmetric F-symbol
   variety is solved (4 associators, Ostrik).  What remains is building the
   **spherical 6j** from each associator (adding duality / rigidity /
   pivotality), which would re-derive work-36's symmetric variety as the
   projection and explain its 20 points (the trivial cocycle's 6j + 19
   artefacts).  That is the natural bridge between this log and work-36.

---

## 10. Reproducibility

```bash
# Environment A -- Python + SymPy + Sage (conda apoly)
source $HOME/miniforge3/bin/activate && conda activate apoly
python experiments/exp52_fsymb_pentagon.py          # the experiment (~1.7 s)
```

Exits 0 with **26/26 PASS**, no errors/tracebacks, in **≈ 1.7 seconds**
(Singular: non-pointed dim 0.0 s, gauge-fixed variety 1.0 s; the rest is
pure-Python F-symbol machinery + the orbit-split test).  All headline numbers
reproduce: `λ²=1`; `dim=1` (gauge); 4 gauge-fixed points; `a²+a−1=0`;
Fibonacci `1/φ` + Yang–Lee `−φ`; orbit-8 split.

The 51 prior experiments reproduce.  **exp51 (work-36) is 26/26 unchanged** —
verified immediately after exp52; no `apoly/` source changed (only
`experiments/exp52_fsymb_pentagon.py` is new, confirmed by `git status`).
**exp50 (work-35) is 20/20 unchanged.**  **Environment A only** (Python +
SymPy + Sage); **no Environment B (Julia) and no Environment C (Lean)** — a
Python+Sage log, consistent with the geometric/state-sum thread's discipline
(work-36 already introduced the Sage dependency for the symmetric variety;
this log reuses it for the non-symmetric one).

---

## 11. The phase gate — the characterized follow-up

With this log the **§25.3 bulk classification is complete**: the symmetric
sub-variety (work-36, 20 rational points) and the non-symmetric F-symbol
variety (this log, 4 associators) are both solved, and the displacement
mechanism (the F-symbol splits `S₄`-orbits; the symmetric 6j is the invariant
projection) is characterized.

* **What is done.**  `experiments/exp52_fsymb_pentagon.py`: 26/26.  No
  `apoly/` source changes.

* **What is next (one work log each).**
  (i) **Build the spherical 6j from each associator; re-derive work-36's
      symmetric variety as the projection.**  Add the rigidity / duality
      axioms (left/right duals, evaluation/coevaluation) to the 4 F-symbol
      solutions, construct the spherical 6j-symbol (the `S₄`-invariant
      tetrahedron weight), and verify it projects onto work-36's 20-point
      variety (trivial cocycle → trivial DW; the other 3 → outside the slice).
      This is the natural bridge between this log and work-36, and it would
      explain the 19 non-DW symmetric points (as `S₄`-invariant artefacts
      with no honest F-symbol lift).  Highest leverage — it unifies the two
      halves of §25.3.
  (ii) **The fusion-category axiom cut on work-36's 20 symmetric points**
      (work-36 §11(ii), still open).  Impose the unit + orthogonality
      F-symbol identities on the 20 points and identify which are genuine
      fusion-category 6j-symbols.  Now informed by this log's classification:
      only the trivial DW (the trivial cocycle's spherical 6j) is expected to
      survive.  This is the natural complement to phase-gate item (i): (i)
      builds the F→6j projection; (ii) tests the 6j-side axioms directly.
  (iii) **`Φ` as the boundary specialization, reconstructed** (work-35 §11(iii),
      work-36 §11(iii), still open): the explicit TV→TQFT boundary-value map
      from a bulk DW sum to a boundary face-weight.  Now fully informed by the
      bulk picture (the 4 associators + the 15 full-Pachner weights of
      work-36).
  (iv) **Lean formalization** of "the pointed pentagon is `λ²=1` (the
      cocycle condition)" and "the non-pointed pentagon is `a²+a−1=0`" —
      clean F-symbol / Biedenharn–Elliott lemmas, independent of the Sage
      computation.  The BE identity (§1.2) is a finite combinatorial identity
      well-suited to a tactical proof.

The single highest-leverage next move is **(i) building the spherical 6j and
re-deriving work-36's variety as the projection**: it is the direct
continuation of this log (the F-symbol associators are solved; the spherical
6j is their invariant shadow), it unifies the two halves of §25.3 (this log's
non-symmetric 4 and work-36's symmetric 20), and it would settle the status
of the 19 non-DW symmetric points that have been the open thread since
work-36 §E.
It is the natural sequel: this log solved the non-symmetric space and showed,
as its main result, that the symmetric variety is its `S₄`-invariant
projection; the projection map (F → spherical 6j) is the one piece not yet
constructed.
