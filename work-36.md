# Work log — The full ℂ-valued pentagon variety (§25.3 part (i))
# (theory-1.md §25.3 / §12; audit-1.md §5; the direct sequel to work-35 §B,
# executing the next logical scope named in work-35's phase gate §11(i))

`work-35` solved §25.3's subdivision-invariance equations at the **boundary**
face-weight layer (exactly: the Vandermonde, alternating, so no symmetric
enrichment) and classified the **bulk** tetrahedral-weight pentagon (2↔3)
identity **exhaustively over the 0/1 alphabet** (exactly 9 solutions, the
`Z/2` Dijkgraaf–Witten flat-connection weight among them).  Its phase gate
(§11) named the single highest-leverage next move unambiguously:

> work-35 §11: *"(i) the full ℂ-valued pentagon variety — a Groebner
> description of the 11-unknown / 74-equation system, characterizing the
> continuous families and the further discrete solutions beyond 0/1 (= the
> rank-2 spherical-fusion classification; the natural follow-up to the §3
> exhaustive 0/1 layer).  It is the natural sequel: §25.3's boundary half is
> solved exactly (the Vandermonde) and its bulk 0/1 half is solved
> exhaustively (the 9); the remaining bulk ℂ-variety is the one untouched
> piece of the §25.3 classification, and it carries the richest mathematics."*

This log takes that sequel.  It builds the 74-equation pentagon ideal in
`ℚ[c₀,…,c₁₀]` (the 11 `S₄`-orbit-values of work-35 §B) and solves the variety
over the algebraic closure.  The headline **refutes** work-35's own
"almost certainly continuous families" conjecture (§6) — sharply and
precisely:

> **Theorem (machine-checked, exp51, 26/26).**  The ℂ-valued,
> **tetrahedrally-symmetric**, rank-2 pentagon variety is **0-dimensional**:
> it is a finite set of **exactly 20 points, ALL rational over ℚ (no
> irrational points, no continuous families)**.  The 20 decompose as
> **9 (the exp50 0/1 layer) + 4 (the 1/2-family, a `(ℤ/2)²` coset around the
> constant 1/2) + 7 (signed-integer `{-1,0,1}` points)**.  Under the **full-
> Pachner cut** (2↔3 pentagon AND the normalized 1↔4 identity) **15 of the 20**
> are full-Pachner invariants (the trivial `Z/2` DW weight and the entire
> 1/2-family among them); only the 5 "mixed-degenerate" points (and the zero
> weight) fail.  The **nontrivial `Z/2` DW cocycle** (`H³(Z/2)=Z/2`) **is NOT
> in the variety**: its 6j-symbol `W=(-1)^{g₀₁g₁₂g₂₃}` is not constant on
> `S₄`-orbits (it splits orbit 8), so the tetrahedral-symmetry assumption
> places it outside — resolving work-35's open scope (ii) as a precise
> negative.
>
> So §25.3's bulk question, solved over ℂ and under tetrahedral symmetry: the
> local weight systems extending the face-product and invariant under all
> Pachner moves form a **finite** set (15 full-Pachner solutions, not a
> continuum), all rational.  There are no Yang–Lee / Fibonacci-type points
> (those lack tetrahedral 6j-symmetry); the "richness" work-35 attributed to
> the bulk is, under tetrahedral symmetry, **discrete even over ℂ**.

> **Honest scope.**  This is §25.3 part (i) **solved over ℂ under the
> tetrahedral-symmetry assumption** (the assumption work-35 §B made: the
> weight `w` is constant on `S₄`-orbits, i.e. the 6j-symbol is fully
> tetrahedrally symmetric).  It does **not** solve the **non-symmetric**
> pentagon variety — the full F-symbol pentagon (where the 6j is not assumed
> symmetric), which is where the nontrivial `Z/2` DW cocycle, Yang–Lee, and
> Fibonacci actually live (§5, §6).  It does not impose the full fusion-
> category axiom set beyond pentagon + Pachner (the unit / orthogonality
> F-symbol identities — the natural next cut, §11).  Each is sized to one
> work log; none is started here.

Everything below was produced with **Environment A** (conda `apoly`: Python +
SymPy + **Sage**, the last providing the Singular Groebner / variety / primary-
decomposition engine the ℂ-variety genuinely requires — pure-SymPy Groebner on
11 cubic variables did not terminate in the time budget; see §9).  **No new
module and no source change**: the work is **one new experiment**
(`experiments/exp51_pentagon_variety.py`, 26/26 checks, runs in ≈ 4 s) built
self-containedly on work-35's pentagon machinery (re-derived here, not
imported, so the experiment is standalone).  **No change to any `apoly/`
module** — `pachner.py`, `completeness.py`, `core.py`, … are line-for-line
unchanged.  exp50 reproduces (20/20) unchanged.

---

## 0. Why this is the next logical scope

work-35's phase gate (§11) named the ℂ-valued variety as the direct sequel for
four converging reasons, and the audit-1 coverage map agrees:

1. **It is the one untouched piece of §25.3.**  work-35 solved the boundary
   (the Vandermonde) and the bulk 0/1 layer (the 9); the bulk ℂ-variety is
   "the one untouched piece of the §25.3 classification" (work-35 §11).
   audit-1.md marks §25.3 ❌ at the start of the geometric thread; work-35 →
   work-36 clear it layer by layer.
2. **The machinery and the ideal are in place.**  work-35 §B already built the
   74 distinct cubic pentagon equations in the 11 orbit-values `c₀,…,c₁₀` and
   observed the system is "highly structured."  The named open move was to
   **solve** that ideal over ℂ rather than enumerate its 0/1 slice.
3. **It carries the categorical content.**  The ℂ-variety is, per the theory's
   own second attack (§25.3: "characterize the relevant categorical
   structures … as special cases of spherical or fusion-category state sums"),
   the locus where the rank-2 fusion-category 6j-symbols live.  Solving it
   settles which categorical structures the tetrahedrally-symmetric theory
   admits.
4. **It is a clean, falsifiable question.**  work-35 §6 conjectured the
   variety contains "continuous families and further discrete solutions (the
   nontrivial `Z/2` DW cocycle, the Yang–Lee / Fibonacci non-pointed
   categories)."  That conjecture is **checkable** by a single dimension
   computation plus a variety enumeration — exactly what this log does — and
   the answer (§1, §5, §6) is the load-bearing scientific content.

The first question — before any classification — is the **dimension** of the
variety (§1); that single number (0) reshapes every subsequent claim.

---

## 1. The ideal — and the dimension-0 surprise

The substrate is exactly work-35 §B's.  The weight `w : {0,1}⁶ → R` is a
function of the six edge-labels of a tetrahedron; tetrahedral symmetry (the
6j-symbol's `S₄`-invariance) collapses the 64 edge-colourings to **11 orbits**
`c₀,…,c₁₀`.  The 2↔3 Pachner move on the bipyramid (9 boundary edges fixed,
the single interior edge summed over `{0,1}`) gives the **Biedenharn–Elliott
(pentagon) identity**, one cubic equation per boundary labelling; after
deduplication, **74 distinct cubic polynomials** in `c₀,…,c₁₀` (work-35 B2,
re-verified A1).  These generate the pentagon ideal

> `I = ⟨ 74 cubics ⟩ ⊂ ℚ[c₀,…,c₁₀]`.

The natural first computation is the **dimension** of `V(I)` (the Krull
dimension of the quotient ring) — a single number telling us whether the
variety is a finite point set (dim 0), a curve (dim 1), a surface (dim 2), … .

> **Result (A2).  `dim V(I) = 0`.**  Singular (via Sage) returns `dim(I) = 0`
> **instantly** (0.0 s).  The degrevlex Groebner basis is **small** (54
> polynomials) and also **instant** (A3) — confirming work-35's "the system is
> highly structured."  The primary decomposition (A4, 0.9 s) is **20 maximal
> ideals, all 0-dimensional** — i.e. the radical of `I` cuts out **20 isolated
> points** (each a maximal ideal = one point).

This is the headline, and it **refutes work-35 §6's conjecture before any
point is enumerated**: under the tetrahedral-symmetry assumption, the
ℂ-valued pentagon variety has **no continuous families at all** — it is a
finite set of isolated points.  The constant-1/2 solution work-35 found (B5)
is an **isolated point**, not the tip of a family.  The "richness" work-35
attributed to the bulk (§5: "cubic ⇒ fusion categories ⇒ the DW family") is,
under tetrahedral symmetry, **discrete**.

(The pure-SymPy `groebner` on the same 11-cubic system did **not** terminate
in a 15-minute budget — see §9.  The ℂ-variety computation genuinely requires
a real Groebner engine; Singular via Sage is the right tool, and Environment A
explicitly includes Sage.  This is the one place this log departs from
work-35's "pure Python+SymPy" discipline, and it is forced by the mathematics.)

---

## 2. The 20 points — and their classification

With `dim V(I) = 0`, the variety is exactly its (finite) set of points.
Enumerating over `ℚ̄` (the algebraic closure, A4 → B1):

> **Result (B1, B2).  `V(I)(ℚ̄)` has exactly 20 points, and every coordinate
> of every point lies in ℚ — there are NO irrational points.**  (B2)

The rationality (B2) is itself a result: it rules out, *a priori*, any point
whose 6j-symbol involves `√2`, `φ = (1+√5)/2`, or any algebraic irrational —
i.e. it rules out the Yang–Lee category (dimension the real root of
`x³−x−1`), Fibonacci (`φ`), Ising (`√2`), and every non-tetrahedrally-
symmetric 6j.  The mechanism is §6: those categories' F-symbols are **not**
fully tetrahedrally symmetric, so they were never in this variety; the
symmetry assumption is a filter that happens to leave only rational points.

The 9 exp50 0/1 points are recovered as a subset (B3), and every enumerated
point is independently re-verified to satisfy all 74 pentagon equations (B4).
The 20 points classify cleanly by the value-ring of their coordinates (C1):

| bucket | #pts | coordinates live in | includes |
|---|---|---|---|
| **0/1** | **9** | `{0,1}` | the exp50 layer; the trivial `Z/2` DW weight (support `{0,5,8}`) |
| **1/2-family** | **4** | `{±1/2}` | the constant `1/2` + 3 sign-twists (a `(ℤ/2)²` coset, §3) |
| **signed-int** | **7** | `{-1,0,1}` | a symmetric sign-twist of the DW on flat connections (support `{0,5,8}`, `c₅=−1`); six relatives |

The trivial `Z/2` Dijkgraaf–Witten flat-connection weight `c=(1,0,0,0,0,1,0,0,1,0,0)` (support `{0,5,8}`, the 8 flat `Z/2`-connections) is present (C2) — the load-bearing 0/1 point of work-35, now confirmed as one of exactly 20 ℂ-valued solutions, not a 0/1 curiosity.  The constant-1/2 weight (C3) is present as an **isolated** point.  And there is a **signed** point with the *same* support `{0,5,8}` as the trivial DW but with `c₅=−1` (C5) — a tetrahedrally-symmetric sign-twist of the DW on the "star"-type flat connections (orbit 5 = the 4 flat connections with exactly one vertex labelled 1).

The full 20-point table (point, support, 1↔4 ratio) is:

```
bucket | point (c0..c10)                          | support          | Z1/Z4
-------+------------------------------------------+------------------+-------
01     | (0,0,0,0,0,0,0,0,0,0,0)                  | []               | -       (zero)
01     | (1,0,0,0,0,0,0,0,0,0,0)                  | [0]              | {1}     ν=1
01     | (0,0,0,0,0,0,0,0,0,0,1)                  | [10]             | {1}     ν=1
01     | (1,0,0,0,0,0,0,0,0,0,1)                  | [0,10]           | {1}     ν=1
01     | (1,0,0,0,0,1,0,0,1,0,0)                  | [0,5,8]          | {1/2}   ν=2  <- trivial DW
01     | (0,0,0,1,1,0,0,0,0,0,1)                  | [3,4,10]         | {1/2}   ν=2
01     | (1,0,0,1,1,1,0,0,1,0,1)                  | [0,3,4,5,8,10]   | {1/2}   ν=2
01     | (1,0,0,0,0,1,0,0,1,0,1)                  | [0,5,8,10]       | {1/2,1} -      (mixed)
01     | (1,0,0,1,1,0,0,0,0,0,1)                  | [0,3,4,10]       | {1/2,1} -      (mixed)
half   | (1/2,1/2,1/2,1/2,1/2,1/2,1/2,1/2,1/2,1/2,1/2)       | all 11 | {1/2}   ν=2  <- constant 1/2
half   | (1/2,1/2,-1/2,1/2,1/2,-1/2,1/2,1/2,1/2,1/2,1/2)     | all 11 | {1/2}   ν=2
half   | (1/2,1/2,1/2,1/2,-1/2,1/2,1/2,-1/2,1/2,1/2,1/2)     | all 11 | {1/2}   ν=2
half   | (1/2,1/2,-1/2,1/2,-1/2,-1/2,1/2,-1/2,1/2,1/2,1/2)   | all 11 | {1/2}   ν=2
int    | (1,0,0,0,0,-1,0,0,1,0,0)                 | [0,5,8]          | {1/2}   ν=2  <- symmetric DW-twist
int    | (0,0,0,1,-1,0,0,0,0,0,1)                 | [3,4,10]         | {1/2}   ν=2
int    | (1,0,0,1,-1,1,0,0,1,0,1)                 | [0,3,4,5,8,10]   | {1/2}   ν=2
int    | (1,0,0,1,1,-1,0,0,1,0,1)                 | [0,3,4,5,8,10]   | {1/2}   ν=2
int    | (1,0,0,1,-1,-1,0,0,1,0,1)                | [0,3,4,5,8,10]   | {1/2}   ν=2
int    | (1,0,0,1,-1,0,0,0,0,0,1)                 | [0,3,4,10]       | {1/2,1} -      (mixed)
int    | (1,0,0,0,0,-1,0,0,1,0,1)                 | [0,5,8,10]       | {1/2,1} -      (mixed)
```

(See §4 for the `Z1/Z4` ratio column = the full-Pachner cut.)

---

## 3. The 1/2-family — a `(ℤ/2)²` coset, not a continuum

The four 1/2-family points (C4) are the constant `1/2` weight plus three
sign-twists, and they form a clean **`(ℤ/2)²` coset**:

* the sign of `(c₂, c₅)` flips together, and
* the sign of `(c₄, c₇)` flips together,

giving exactly `2² = 4` points.  This is the structure work-35 B5 glimpsed
(the constant subfamily `c² = 2c³` ⟹ `c ∈ {0, 1/2}`): the `1/2` is real, but
it is **not** a 1-parameter family — it is the basepoint of a 4-element
**discrete** coset.  There is no continuous `(Z/2)²`-family of 6j-symbols
here; the sign choices are isolated points of the (dim-0) variety.

All four 1/2-family points are full-Pachner invariants (ratio `1/2`,
normalization `ν = 2`, §4) — they are genuine state-sum weights, not artefacts
of the pentagon-only test.  Categorically they are *not* unital fusion-
category 6j-symbols (the weight is never `1`, so no spin can be a strict
unit); they are "semisimple-algebra" / non-unital solutions — the constant
`1/2` is the TV weight of a 2-dimensional semisimple algebra (the dual/
Fourier-sector of the pointed theory).  The full fusion-category axiom cut
(unit + orthogonality) is the open sequel (§11).

---

## 4. The full-Pachner cut — 15 of 20 are full-Pachner invariants

§25.3 asks for weights invariant under **all** Pachner moves, not just 2↔3.
work-35 §C showed the bare `∏w` sum is 2↔3-invariant iff `w` satisfies the
pentagon, but 1↔4-invariant only for the degenerate monochromatic weights; the
1↔4 move adds an interior vertex, and its invariance needs the per-interior-
vertex Turaev–Viro normalization `ν = |G|` (= `𝒟²`).  work-35 verified this
for the single DW weight (C2: `Z₁/Z₄ᵇᵃʳᵉ = 1/2` constant ⟹ `ν=2`).

exp51 §E **extends this to all 20 points**: for each, compute the set of
`Z₁/Z₄ᵇᵃʳᵉ` ratios over the 64 boundary labellings of the 1↔4 move.  A point
is **full-Pachner-normalizable** iff this set is a singleton (constant ratio)
— then normalizing each interior vertex by `ν = 1/ratio` restores 1↔4, and
combined with the pentagon (which all 20 satisfy) gives full Pachner
invariance (Pachner's theorem).

> **Result (E1, E2).  Exactly 15 of the 20 are full-Pachner-normalizable.**
> Only **two** normalization constants appear: `ν ∈ {1, 2}`.
> * `ν = 1` (3 points): the monochromatic-support weights `[0],[10],[0,10]`
>   — totally degenerate (the state sum is a single configuration).
> * `ν = 2` (12 points): the trivial DW, its color-complement `[3,4,10]`,
>   the full-support `[0,3,4,5,8,10]`, the **entire 1/2-family (4 points)**,
>   and the **5 signed-integer** weights with non-mixed support — i.e. every
>   non-degenerate pentagon solution.
> `ν = 2 = |Z/2|` is exactly the Turaev–Viro total-quantum-dimension²
> normalization for `G = Z/2`, appearing here uniformly across the whole
> non-degenerate ℂ-valued layer.

The **5 failures** (E3) are the "mixed-degenerate" supports — `[0,5,8,10]`,
`[0,3,4,10]` (in both the 0/1 and signed variants) and the zero weight.  These
have a `Z₁/Z₄` ratio that **varies** with the boundary labelling, so no
constant normalization makes them 1↔4-invariant: they are 2↔3 solutions that
are *not* extendable to full Pachner invariants.  They are pentagon artefacts,
not honest topological state sums.

So the §25.3 bulk question, answered over ℂ and under tetrahedral symmetry:
**the local weight systems invariant under all Pachner moves form a finite set
of 15 normalized solutions** (3 degenerate + 12 non-degenerate), all rational,
with the single normalization `ν = 2` on the non-degenerate sector.  This is
the ℂ-valued refinement of work-35's 0/1 classification.

---

## 5. The nontrivial `Z/2` DW cocycle is OUTSIDE the variety — resolving scope (ii)

work-35 §11 named, as open scope (ii), *"the nontrivial `Z/2` Dijkgraaf–Witten
cocycle (`H³(Z/2) = Z/2`) — construct its 6j-symbol explicitly and verify it
is a further pentagon solution."*  exp51 §F settles this — as a **precise
negative**:

The nontrivial class of `H³(Z/2, U(1)) = Z/2` has the representative
`ω(a,b,c) = (−1)^{abc}` (the cup product of three `H¹`-generators; verified
`δω = 1`, a genuine cocycle, and non-trivial in cohomology).  The
Dijkgraaf–Witten weight on the **ordered** tetrahedron `[0,1,2,3]` is

> `W([0123]) = ω(g₀₁, g₁₂, g₂₃) = (−1)^{g₀₁·g₁₂·g₂₃}`

where `g_{ij} ∈ Z/2` are the edge labels.  This depends on the **vertex
ordering** (it reads the flag `0→1→2→3`).  The question is whether `W` is
constant on the `S₄`-orbits of the induced edge-colouring (the requirement for
membership in the tetrahedrally-symmetric variety).  Computing `W` for all 16
vertex-labelings and grouping by orbit (F1):

```
orbit 0  (all-0,                 size 1):  W = {1}        <- constant
orbit 5  (star / one vertex = 1, size 4):  W = {1}        <- constant
orbit 8  (two opposite 0-edges,  size 3):  W = {-1, +1}   <- SPLIT
```

> **Result (F1, F2).  The nontrivial cocycle 6j is NOT `S₄`-invariant: it
> splits orbit 8.**  Hence the nontrivial `Z/2` DW cocycle is **outside the
> tetrahedrally-symmetric variety** — its 6j carries the vertex ordering, and
> the symmetry assumption filters it out.

The contrast with the **trivial** cocycle (`ω ≡ 1`) is sharp (F3): the trivial
cocycle gives `W = 1` on every flat connection, hence `W` is constant on every
orbit (support exactly `{0,5,8}`) — the trivial DW *is* in the variety (it is
C2's point).  So **the trivial cocycle is the only pointed `Z/2` theory in the
symmetric variety**; its nontrivial twin lives outside.

This resolves work-35's scope (ii) without constructing the cocycle's 6j
*inside* the symmetric model (which is impossible): the nontrivial cocycle
requires **breaking** the tetrahedral symmetry — distinguishing a vertex
ordering — and therefore inhabits the **non-symmetric** F-symbol pentagon
variety, not this one.  The signed point `c₅ = −1` on support `{0,5,8}` (C5)
is a *different* animal: a tetrahedrally-symmetric sign-twist of the trivial DW
on the star-type flat connections, not a cocycle.

---

## 6. Why no families, no Yang–Lee, no Fibonacci — the rigidity mechanism

work-35 §6 conjectured the ℂ-variety contains "continuous families and further
discrete solutions (the nontrivial `Z/2` DW cocycle, the Yang–Lee / Fibonacci
non-pointed categories)."  This log refutes **all three** under the
tetrahedral-symmetry assumption, and the mechanism is the same in each case:

* **No continuous families (§1).**  `dim V(I) = 0`: the 74 cubics, though
  genuinely nonlinear, cut out a 0-dimensional scheme.  The pentagon is rigid
  enough that there is no free parameter — every solution is isolated.  (The
  constant `1/2` is isolated; the "family" one might expect around it is the
  4-element discrete `(Z/2)²` coset of §3, not a continuum.)

* **No nontrivial `Z/2` DW cocycle (§5).**  Its 6j is not `S₄`-invariant.

* **No Yang–Lee / Fibonacci (§2, B2).**  These non-pointed rank-2 fusion
  categories have **irrational** 6j-symbols (Yang–Lee: dimension the real root
  of `x³−x−1`; Fibonacci: `φ = (1+√5)/2`) and — crucially — their F-symbols
  are **not fully tetrahedrally symmetric**.  Both properties exclude them
  from this variety: there are no irrational points (B2), and the symmetry
  assumption is precisely the filter they fail.  They inhabit the
  **non-symmetric** F-symbol pentagon variety.

The common thread: **the tetrahedral-symmetry assumption is very rigid.**  It
collapses the 64 colourings to 11 orbits (an 8× reduction) and forces the 6j
to be `S₄`-invariant; the pentagon then pins down a finite rational point set.
Relaxing the assumption — passing to the full F-symbol pentagon (the
6j-symbol *not* assumed symmetric, indexed by ordered triples of simple
objects) — is where the rich categorical structure (continuous families,
non-pointed categories, the nontrivial cocycle) actually lives.  **That**
non-symmetric variety is the Ostrik-classification-scale problem work-35 named
as the categorical sequel; this log solves the *symmetric* sub-variety
exhaustively and shows, as its main negative result, that the symmetric
sub-variety is exactly the finite rational skeleton (§7, §11).

---

## 7. Verified results (exp51, 26/26 PASS)

```
§A  the ideal -- dimension 0, 20 rational points, instant Groebner   (4 checks)
    A1  the pentagon ideal has 74 distinct cubic generators
    A2  the variety is 0-DIMENSIONAL (no continuous families)  -- dim(I) = 0
    A3  degrevlex Groebner basis is small and instant  -- 54 polys, 0.00s
    A4  primary decomposition = 20 maximal ideals (one per point)

§B  variety over QQbar -- exactly 20 points, ALL rational            (4 checks)
    B1  the variety has exactly 20 points over QQbar
    B2  every point is rational over Q (NO irrational points)
        => no Yang-Lee / Fibonacci-type points (those lack tetrahedral symmetry)
    B3  the 9 exp50 0/1 points are a subset (the 0/1 layer is recovered)
    B4  every enumerated point satisfies all 74 pentagon equations

§C  classification -- 9 (0/1) + 4 (1/2-family) + 7 (signed integer)  (5 checks)
    C1  the 20 points split as 9 + 4 + 7
    C2  the trivial Z/2 DW weight (support {0,5,8}) is among the 20
    C3  the constant-1/2 weight is a variety point (isolated, dim-0)
        => NOT a continuous family (refutes work-35 §6)
    C4  the 1/2-family is a (Z/2)^2 = 4-element coset around constant 1/2
    C5  there is a signed flat-connection point (support {0,5,8}, c5=-1)

§D  symmetry -- color-complement orbits and the (Z/2)^2 twist        (3 checks)
    D1  color-complement Z/2 acts on the 20 points with 13 orbits
        (7 size-2 pairs + 6 fixed points = 20)
    D2  6 fixed points + 7 complement-pairs
    D3  the involution pairs orbit 0<->10, 5<->4, 8<->3
        (perm = [10,9,7,8,5,4,6,2,3,1,0]; orbit 6 self-complement)

§E  the full-Pachner cut -- 2<->3 pentagon AND 1<->4 normalized      (4 checks)
    E1  15 of the 20 pentagon solutions are full-Pachner-normalizable
    E2  only two normalization constants appear: nu in {1, 2}
        (nu=1: monochromatic-degenerate; nu=2: DW / 1/2-family / signed)
    E3  the 5 non-Pachner points are the mixed-degenerate + zero
    E4  the trivial DW and the entire 1/2-family are full-Pachner (ratio 1/2)

§F  the nontrivial Z/2 DW cocycle is NOT tetrahedrally symmetric     (3 checks)
    F1  the nontrivial cocycle W=(-1)^{g01 g12 g23} is NOT S4-invariant
        (orbit 8 takes W-values {-1, +1} -- split)
    F2  => the nontrivial Z/2 DW cocycle is OUTSIDE the symmetric variety
    F3  the trivial cocycle (omega=1) IS symmetric -- support {0,5,8}
        => trivial DW is the only pointed Z/2 theory in the symmetric variety

§G  honest scope -- what this log is NOT                             (3 checks)
    G1  the variety has NO irrational points (verified in B2)
        => the non-tetrahedrally-symmetric variety is the open sequel
    G2  this is the pentagon + Pachner layer; NOT the full fusion-category
        axiom set (unit / orthogonality identities are the next cut)
    G3  the nontrivial cocycle would require breaking tetrahedral symmetry
```

---

## 8. Headline findings

1. **The ℂ-valued pentagon variety (tetrahedrally symmetric, rank-2) is
   0-dimensional: exactly 20 rational points.**  `dim V(I) = 0`; primary
   decomposition = 20 maximal ideals; `V(I)(ℚ̄)` = 20 points, all in `ℚ²⁰`.
   No continuous families, no irrational points (§1, §2).

2. **This refutes work-35 §6's "almost certainly continuous families"
   conjecture — sharply and precisely.**  Under the tetrahedral-symmetry
   assumption, the variety is a finite rational skeleton.  Each conjectured
   inhabitant (continuous families, the nontrivial `Z/2` cocycle, Yang–Lee /
   Fibonacci) requires *breaking* that symmetry; the mechanism is uniform
   (§5, §6).

3. **The 20 points classify as 9 (0/1) + 4 (1/2-family) + 7 (signed).**  The
   exp50 0/1 layer is recovered verbatim; the new content is the 1/2-family
   (a `(ℤ/2)²` coset around the constant `1/2`, §3) and 7 signed-integer
   weights (incl. a symmetric sign-twist of the DW on flat connections, §2).

4. **15 of 20 are full-Pachner invariants; the normalization is uniformly
   `ν = 2` on the non-degenerate sector.**  Extending work-35 §C (the single
   DW weight) to all 20: the `Z₁/Z₄` ratio is constant for 15 points (⟂ full
   Pachner via Pachner's theorem) and varies for 5 (the mixed-degenerate +
   zero).  `ν = 2 = |Z/2|` is the TV total-quantum-dimension² normalization,
   appearing uniformly across the whole non-degenerate ℂ-layer (§4).

5. **The nontrivial `Z/2` DW cocycle is outside the variety** (resolves
   work-35 scope (ii) as a negative).  Its 6j `W=(−1)^{g₀₁g₁₂g₂₃}` splits
   orbit 8, so it is not `S₄`-invariant; the trivial cocycle alone is in the
   variety (§5).

6. **The tetrahedral-symmetry assumption is the rigidity.**  It collapses the
   64 colourings to 11 orbits and forces `S₄`-invariance; the pentagon then
   pins a finite rational set.  The rich categorical structure (families,
   non-pointed categories, the nontrivial cocycle) lives in the
   **non-symmetric** F-symbol variety — the open sequel (§6, §11).

---

## 9. Process narrative

1. **Take the scope work-35 named, verbatim.**  No phase-gate ambiguity: §25.3
   part (i), the ℂ-valued pentagon variety, was the named direct sequel.  The
   ideal (74 cubics, 11 unknowns) was already built by work-35 §B; the open
   move was to *solve* it over ℂ.

2. **The dimension was the first computation, and it was the headline.**  The
   natural first question about any variety is its dimension.  I tried
   pure-SymPy `groebner` first (work-35's discipline was "pure Python+SymPy");
   it did **not** terminate in a 15-minute budget on the 11-cubic system.
   Switching to Singular via Sage (`from sage.all import QQ, PolynomialRing`),
   `I.dimension()` returned `0` **instantly**, and the degrevlex Groebner basis
   (54 polys) and primary decomposition (20 maximal ideals) followed in under
   a second each.  This was the first surprise, and it refuted work-35 §6
   before any point was enumerated: **no continuous families**.

3. **The variety enumeration settled rationality, and ruled out the
   categorical inhabitants.**  `I.variety(ring=QQbar)` returned exactly 20
   points; checking every coordinate lay in `ℚ` (B2) was a one-liner and gave
   the second headline: **no irrational points** ⟹ no Yang–Lee / Fibonacci
   (those have irrational, non-symmetric 6j-symbols).  The 9 exp50 0/1 points
   were confirmed as a subset (B3); each of the 20 was re-verified against all
   74 equations (B4).

4. **The classification fell out by value-ring.**  Bucketing the 20 points by
   where their coordinates live (`{0,1}`, `{±1/2}`, `{-1,0,1}`) gave the clean
   9+4+7 split (C1) with no remainder.  The 1/2-family's `(Z/2)²` coset
   structure (C4) was visible immediately from the sign patterns; the signed
   flat-connection point `c₅=−1` (C5) stood out as the obvious "DW-with-a-
   twist" candidate.

5. **The full-Pachner cut generalized work-35 §C mechanically.**  work-35 had
   computed the `Z₁/Z₄` ratio for the single DW weight and found the constant
   `1/2`.  Lifting that computation to all 20 points (one `for` loop over the
   points, the same 64-boundary-labelling inner loop) gave the 15-vs-5 split
   (E1) and the uniform `ν=2` on the non-degenerate sector (E2).  This is the
   ℂ-valued refinement of work-35's "the pentagon is load-bearing; 1↔4 fixes
   the normalization" framing, now confirmed across the whole layer.

6. **The nontrivial-cocycle question surfaced as a *symmetry* question.**  I
   initially expected to *find* the nontrivial cocycle among the 20 (it was
   work-35's scope (ii), and the signed point `c₅=−1` looked like a candidate).
   Constructing the cocycle weight `W=(−1)^{g₀₁g₁₂g₂₃}` and testing its
   `S₄`-orbit-constancy revealed the truth: **it splits orbit 8**, so it is
   not tetrahedrally symmetric and cannot be in the variety.  This turned
   scope (ii) from "construct it" into "explain why it is absent" — a cleaner,
   more honest result.  The signed point `c₅=−1` is a *symmetric* object
   (genuinely in the variety), not a cocycle.

7. **The honest scope, characterized (§6, §11).**  The symmetric variety is
   solved exhaustively (20 points, classified, full-Pachner cut).  What
   remains is the **non-symmetric** F-symbol pentagon — where the cocycle,
   Yang–Lee, Fibonacci, and any continuous families live.  That is the
   Ostrik-classification-scale problem, sized to one (ambitious) work log;
   the prerequisite is dropping the `S₄`-symmetry reduction and working with
   the ordered F-symbols directly.

---

## 10. Reproducibility

```bash
# Environment A -- Python + SymPy + Sage (conda apoly)
source $HOME/miniforge3/bin/activate && conda activate apoly
python experiments/exp51_pentagon_variety.py          # the experiment (~4 s)
```

Exits 0 with **26/26 PASS**, no errors/tracebacks, in **≈ 4 seconds** (Sage/
Singular: dimension 0.0 s, Groebner 0.0 s, primary decomposition 0.9 s, QQbar
variety 1.8 s; the rest is pure-Python orbit machinery + the 20-point 1↔4
ratio sweep).  All headline numbers reproduce: `dim = 0`; 20 points; all
rational; 9+4+7 split; `(Z/2)²` 1/2-coset; 15 full-Pachner / `ν ∈ {1,2}`;
cocycle splits orbit 8.

The 50 prior experiments reproduce.  **exp50 (work-35) is 20/20 unchanged** —
verified immediately after exp51; no `apoly/` source changed (only
`experiments/exp51_pentagon_variety.py` is new, confirmed by `git status`).
`exp45` (Pachner) 43/43, `exp46` 25/25, `exp47` 17/17, `exp48` 13/13, `exp49`
19/19 all unchanged.  **Environment A only** (Python + SymPy + Sage); **no
Environment B (Julia) and no Environment C (Lean)** — a Python+Sage log,
consistent with the geometric/state-sum thread's discipline.  (The Sage
dependency is forced: pure-SymPy Groebner on 11 cubic variables did not
terminate in budget; Singular is the right engine, and Environment A includes
it — the topology experiments work-7/8 already use it.)

---

## 11. The phase gate — the characterized follow-up

With this log the **§25.3 bulk ℂ-variety is solved exhaustively under
tetrahedral symmetry** (20 rational points, classified 9+4+7, 15 full-Pachner
with uniform `ν=2` normalization), and **work-35's scope (ii) (the nontrivial
`Z/2` cocycle) is resolved as a precise negative** (outside the symmetric
variety; its 6j is not `S₄`-invariant).

* **What is done.**  `experiments/exp51_pentagon_variety.py`: 26/26.  No
  `apoly/` source changes.

* **What is next (one work log each).**
  (i) **The non-symmetric F-symbol pentagon variety.**  Drop the `S₄`-orbit
      reduction; work with the ordered F-symbols `F^{ab}_c` (a 6-index tensor,
      not the symmetric 6j).  This is where the nontrivial `Z/2` cocycle,
      Yang–Lee, Fibonacci, and any continuous families actually live — the
      genuine rank-2 fusion-category classification (Ostrik-scale; the theory's
      own second attack on §25.3).  The pentagon here is the Biedenharn–Elliott
      identity on the full F-tensor; the unit + duality axioms select the
      honest fusion categories.  Highest mathematical content; the natural
      sequel to this log's "the symmetric sub-variety is the finite rational
      skeleton."
  (ii) **The fusion-category axiom cut on the 20 symmetric points.**  Impose
      the unit + orthogonality F-symbol identities (beyond pentagon + Pachner)
      on the 20 points and identify exactly which are genuine (unital, rigid)
      fusion-category 6j-symbols.  Expected to select the pointed `Z/2`
      (trivial DW) and its degenerations, and to *exclude* the 1/2-family (no
      unit) — a clean internal classification.  Lower cost than (i); a natural
      "internal" follow-up.
  (iii) **`Φ` as the boundary specialization, reconstructed** (still open from
      work-35 §11(iii)): the explicit TV→TQFT boundary-value map from a bulk
      DW sum to a boundary face-weight, bridging work-35's two halves.  Now
      informed by the exact bulk-variety picture (the 15 full-Pachner weights).
  (iv) **Lean formalization** of "the pentagon ideal is 0-dimensional" and
      "the trivial cocycle is the only `S₄`-symmetric pointed `Z/2` theory" —
      clean Pachner-rewrite-system lemmas, independent of the Sage
      computation.

The single highest-leverage next move is **(i) the non-symmetric F-symbol
pentagon variety**: it is the direct continuation of this log (the symmetric
sub-variety is solved; the non-symmetric variety is the named open locus where
*all* the categorical richness lives), it is where work-35's scope (ii) — the
nontrivial cocycle — actually resides, and it carries the theory's own second
attack on §25.3 ("characterize the categorical structures … as fusion-category
state sums").  It is the natural sequel: this log solved the symmetric
skeleton and showed, as its main result, that the skeleton is exactly the
finite rational part; the non-symmetric variety is the one untouched piece of
the §25.3 bulk classification, and it is where the mathematics work-35
expected to find here has been displaced to.
