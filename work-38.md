# Work log — The spherical-6j projection: why the symmetric variety
# (work-36) and the F-symbol variety (work-37) meet in exactly one point
# (theory-1.md §25.3 / §12; work-37 §11(i) — the explicitly-named
# highest-leverage next move, the direct sequel to work-37)

`work-37` solved §25.3's **non-symmetric** F-symbol pentagon for rank 2 and
recovered, from scratch, the **Ostrik classification** — exactly **4 gauge-
inequivalent associators**: 2 pointed (λ = ±1, the trivial and the
**nontrivial Z/2 Dijkgraaf–Witten cocycle**) and 2 non-pointed
(**Fibonacci** a = 1/φ, **Yang–Lee** a = −φ).  Its headline *negative* result
was that work-36's **20-point symmetric** (tetrahedrally-invariant) pentagon
variety contains *none* of the three "rich" inhabitants (nontrivial cocycle,
Fibonacci, Yang–Lee) — they are "displaced" to the non-symmetric F-symbol
space.  work-37's phase gate (§11) named the direct sequel unambiguously:

> work-37 §11(i): *"(i) Build the spherical 6j from each associator; re-derive
> work-36's symmetric variety as the projection.  … construct the spherical
> 6j-symbol (the `S₄`-invariant tetrahedron weight), and verify it projects
> onto work-36's 20-point variety (trivial cocycle → trivial DW; the other 3
> → outside the slice).  … it would explain the 19 non-DW symmetric points
> (as `S₄`-invariant artefacts with no honest F-symbol lift).  Highest
> leverage — it unifies the two halves of §25.3."*

This log takes that sequel and **refutes the naive expectation** that the
projection is rich or "explains" the 19.  The projection is **trivial**:

> **Theorem (machine-checked, exp53, 32/32).**  The projection from the 4
> rank-2 F-symbol associators (work-37) to work-36's 20-point symmetric
> pentagon variety — i.e. the map *"view each associator as an edge-labelled
> tetrahedron weight `w_F` and ask whether it is constant on the geometric
> `S₄`-orbits of edge-colourings AND satisfies work-36's plain-sum 2↔3
> bipyramid AND is rational"* — has image of size **exactly one**.  Only the
> **trivial `Z/2` cocycle** (λ = +1) projects in: its `w_F = 1` on flat
> connections lands as the **trivial Dijkgraaf–Witten point** (support
> {0,5,8}, all +1), which *is* one of work-36's 20 points.  The other three
> associators — the nontrivial cocycle, Fibonacci, Yang–Lee — lie **entirely
> outside** the symmetric variety.  This **settles work-37's open question
> (§11(i))**: the **19 non-DW symmetric points of work-36 do NOT lift to
> rank-2 F-symbols**; they are genuine `S₄`-invariant artefacts.

The work-37 prediction is confirmed *precisely* — "trivial cocycle → trivial
DW; the other 3 → outside the slice; the 19 have no F-symbol lift" — and this
log **locates the mechanism**: two independent obstructions, one for the
pointed non-trivial theory and one for the non-pointed theories, both rooted
in a single structural fact that work-37's "the spherical 6j is the
`S₄`-invariant tetrahedron weight" phrasing had conflated.

> **The disentangling (the load-bearing finding).**  There are **two natural
> `S₄`-actions on the 6 edges of `K₄`**, and they are **different subgroups of
> `S₆`**:
> * the **geometric** `S₄` (vertex permutations acting on edges, order 24) —
>   this is the symmetry work-36 *assumed* when it wrote the pentagon on the
>   11 orbit-values `c₀..c₁₀`;
> * the **recoupling** group (the 6j column/row symmetries, order ≥ 12,
>   mapped to edges via the F-symbol channel identification
>   `(a,b,c,d,e,f)=(g₀₁,g₁₂,g₂₃,g₀₃,g₀₂,g₁₃)`) — this is the symmetry the
>   F-symbol / spherical 6j *actually* carries.
>
> They **intersect only in the identity** (exp53 A3: `|GEOM ∩ REC| = 1`), and
> the F-symbol's edge-role structure has geometric stabilizer of order only
> **2 of 24** (exp53 A4).  Consequently an F-symbol that is symmetric in its
> *own* (recoupling) sense need not — and generically does not — descend to a
> point of work-36's (geometric-)symmetric `c₀..c₁₀`-space.  work-37's
> "`S₄`-invariant tetrahedron weight" referred to the *recoupling* `S₄`; the
> symmetric variety lives in the *geometric* `S₄`-invariant slice; the
> identification of the two is the unstated assumption whose failure this log
> exposes.

So §25.3's bulk classification, now **bridged**: work-36's 20-point symmetric
variety and work-37's 4-associator non-symmetric variety are related by a
projection whose image is **a single point** (the trivial DW weight).  The
"displacement" work-37 identified is not a projection artefact or a gap in
the bridge — it is a **genuine geometric fact**: the symmetric (geometrically
tetrahedrally-invariant) and the ordered-F-symbol pictures inhabit different
symmetry sectors of `{0,1}⁶`, and their overlap is exactly the trivial
(fully-symmetric) theory.

> **Honest scope.**  This log establishes the **image of the projection**
> (the quantity work-37 §11(i) actually asked about) by **obstruction** — it
> does *not* construct, from each associator, the full spherical 6j-symbol
> with its pivotal / twist data.  It does not need to: for the **pointed**
> theories (both `Z/2` cocycles) all quantum dimensions are 1, so the
> spherical 6j **is** the raw F-weight `w_F` and the analysis is exact; for
> the **non-pointed** theories (Fibonacci, Yang–Lee) the rationality
> obstruction alone is decisive (their 6j involve φ, work-36's 20 points are
> all rational).  Building each full spherical 6j is the natural remaining
> cut (§11, §G1) — it would *decorate* the picture (e.g. exhibit Fibonacci's
> quantum-trace normalization) but cannot change the projection's image,
> which is fixed by symmetry + rationality.

Everything below was produced with **Environment A** (conda `apoly`: Python +
SymPy + **Sage**, the Singular engine).  **No new module and no source
change**: the work is **one new experiment** (`experiments/exp53_spherical_6j_projection.py`,
32/32 checks, runs in ≈ 3.5 s) built self-containedly on the orbit machinery
of exp51 (work-36) and the F-symbols of exp52 (work-37), both re-derived
here.  **No change to any `apoly/` module.**  exp51 reproduces (26/26); exp52
reproduces (26/26).

---

## 0. Why this is the next logical scope

work-37's phase gate (§11) named the spherical-6j projection as the single
highest-leverage next move for four converging reasons, and the §25.3 thread
(work-35 → work-36 → work-37 → this log) demands it:

1. **It is the named direct sequel.**  work-37 §11(i) named it verbatim as
   "the natural bridge between this log and work-36," with the explicit
   prediction "trivial cocycle → trivial DW; the other 3 → outside the slice."
   This log takes that bridge and confirms + explains the prediction.
2. **It closes the §25.3 thread.**  work-35 solved the boundary (the
   Vandermonde); work-36 solved the bulk under `S₄`-symmetry (the 20);
   work-37 solved the bulk without symmetry (the 4 associators); the one
   piece not yet constructed is the *relation* between the symmetric 20 and
   the non-symmetric 4.  This log constructs and evaluates that relation.
3. **It settles the 19-point open question.**  Since work-36, the status of
   the 19 non-DW symmetric points (do any lift to honest F-symbols?) has been
   the open thread.  This log answers it: **no** — and pinpoints why.
4. **It is tractable without the full spherical-6j construction.**  The
   projection's image is fixed by two cheap, exact obstructions (symmetry for
   the pointed non-trivial theory; rationality for the non-pointed theories),
   so the question work-37 asked is answerable in one log without first
   building the pivotal/twist structure of each category.

The first question — before any projection — is the **structural** one: are
the "`S₄`" of work-36 (geometric, on the orbit-values) and the "`S₄`" of
work-37 (the F-symbol's natural symmetry) actually the *same* group acting on
the 6 edges?  §1 shows they are not.

---

## 1. Two natural S₄-actions on the 6 edges of K₄

The tetrahedron `K₄` has 6 edges.  Two genuinely different order-24-ish
symmetry groups act on them, and conflating them is the single source of the
"displacement."

### 1.1  The geometric S₄ (what work-36 assumed)

A permutation of the 4 *vertices* induces a permutation of the 6 edges
(`edge (ij) ↦ edge (π(i)π(j))`).  This gives a faithful action of `S₄` on 6
points — the **geometric** tetrahedral group, order **24** (exp53 A1).  Its
orbits on `{0,1}⁶` are exactly the **11 edge-colouring orbits** that work-36
writes its pentagon on (the `c₀..c₁₀`).  "Symmetric" in work-36 means
"invariant under *this* group."

### 1.2  The recoupling group (what the F-symbol carries)

The F-symbol `F^{abc}_d(e,j)` is indexed by an *ordered* recoupling
`(a⊗b)⊗c → a⊗(b⊗c)`.  Identified with the tetrahedron's edges via the
**channel reading**
`(a,b,c,d,e,j) = (g₀₁, g₁₂, g₂₃, g₀₃, g₀₂, g₁₃)`,
the 6j's classical symmetries (column swaps `S₃` + row swap) become a group
of edge-permutations — the **recoupling** group.  The column/row subgroup
generated here has order **12** (exp53 A2); it is a subgroup of the full
24-element 6j-symmetry group.  Crucially:

> **Result (A3).**  The geometric `S₄` (order 24) and the recoupling group
> (order 12) **intersect only in the identity** (`|GEOM ∩ REC| = 1`).  They
> are different subgroups of `S₆`, with different orbit structures on
> `{0,1}⁶` (11 vs 13 orbits).

### 1.3  Why the F-reading breaks the geometric symmetry

The channel reading distinguishes the 6 edges into three roles — the
**Hamiltonian path** `{01,12,23}`, the **total** edge `{03}`, and the two
**channel** edges `{02,13}`.  The geometric `S₄`-stabilizer of this role-
decomposition has order only **2** (exp53 A4: just `id` and the simultaneous
reversal `0↔3, 1↔2`).  So the F-symbol's index structure **breaks 22 of the
24** geometric symmetries before any arithmetic is written down.  This is the
load-bearing reason an F-symbol is generically *not* a point of work-36's
`c₀..c₁₀`-space.

---

## 2. Obstruction I — symmetry: the orbit-splitting

The most direct test: take each associator's **F-based edge weight**
`w_F(g) = (F^{g₀₁,g₁₂,g₂₃}_{g₀₃})_{g₀₂,g₁₃}` (0 if inadmissible), and ask
whether it is constant on the 11 geometric `S₄`-orbits.

> **Result (B1–B4).**  Exactly **one** of the 4 associators is geometric-
> `S₄`-invariant; the other three split orbits:
>
> | associator | orbits split | source |
> |---|---|---|
> | trivial `Z/2` (λ=+1) | none — fully invariant | (the unique exception, §3) |
> | nontrivial `Z/2` (λ=−1) | **orbit 8** | reproduces work-36 §F |
> | Fibonacci (a=1/φ) | **orbits 8, 9** | reproduces work-37 §E |
> | Yang–Lee (a=−φ) | **orbits 8, 9** | same mechanism as Fibonacci |
>
> The orbit-8 split of the nontrivial cocycle and the orbit-{8,9} split of
> Fibonacci are *exactly* the splits work-36 §F and work-37 §E located — now
> seen as instances of the single structural fact of §1 (the F-reading is not
> geometric-symmetric).

None of the three non-invariant weights defines a point of the
`c₀..c₁₀`-space at all — they take *different* values on colourings within a
single geometric orbit, so no 11-tuple extracts.  This is **Obstruction I**,
and for the **nontrivial cocycle** it is already decisive: the cocycle is
pointed (all quantum dimensions 1), so its spherical 6j *is* `w_F`, and
Obstruction I alone excludes it.

---

## 3. The unique point of contact — the trivial cocycle → trivial DW

> **Result (C1–C3).**  The trivial `Z/2` cocycle's `w_F` is the indicator of
> the flat-connection condition (`g_{ij} = x_i + x_j mod 2`), value 1 on
> admissible, 0 else.  Its support is the three orbits **{0, 5, 8}** (the
> flat connections, up to global flip and `S₄`), all values **+1**.  This
> 11-tuple `(1,0,0,0,0,1,0,0,1,0,0)` **is** one of work-36's 20 variety
> points — the **trivial Dijkgraaf–Witten weight** that work-36 C2 identified.

This is the **sole point of contact** between the two classifications.  It is
the unique associator that is simultaneously (a) constant (hence invariant
under *both* `S₄`'s), (b) pointed (hence satisfies the plain-sum pentagon,
§4), and (c) rational.  Every other associator fails at least one of these.

---

## 4. Obstruction II — the plain-sum bipyramid is the pointed specialization

work-36's pentagon is the **plain-sum 2↔3 bipyramid identity**
`w(T₀₁₂₃)·w(T₀₁₂₄) = Σ_{g₃₄} w(T₀₁₃₄)·w(T₁₂₃₄)·w(T₀₂₃₄)` (no quantum-
dimension weights on the internal-edge sum).  This is the equation the
6j-symbol of a *pointed* spherical category satisfies — but **not** the
equation a non-pointed category's raw F-symbol satisfies.

### 4.1  The F-symbol satisfies the pentagon in *channel* form, not edge form

The Biedenharn–Elliott identity (the actual pentagon the associator obeys) is
written in **channel/recoupling variables**, not edge variables:

> `(F^{a,b,g}_t)_{e,h} · (F^{e,c,d}_t)_{f,g} = Σ_j (F^{a,b,c}_f)_{e,j} · (F^{a,j,d}_t)_{f,h} · (F^{b,c,d}_h)_{j,g}`.

> **Result (E1).**  The Fibonacci F-symbol satisfies the channel-form
> Biedenharn–Elliott identity on **all 47 admissible index tuples** (a
> re-verification of work-37 D1, in the recoupling variables).  It is a
> genuine associator — the pentagon holds.

But the plain-sum bipyramid is the *edge-variable* form, and the two forms
coincide **only when all quantum dimensions are 1** (pointed categories):
then the F-symbol *is* the 6j and the channel sum *is* the plain edge-sum.
For non-pointed categories the Turaev–Viro state sum places a
quantum-dimension weight `d_{g₃₄}` (and boundary θ-weights) on the sum, and
work-36's plain-sum equation is simply the wrong equation for them.

### 4.2  The pointed / non-pointed split, measured

> **Result (E2–E4).**  Plain-sum bipyramid violations, by associator:
>
> | associator | violations | worst `|Z₂−Z₃|` |
> |---|---|---|
> | trivial `Z/2` (λ=+1) | **0** | 0 |
> | nontrivial `Z/2` (λ=−1) | **0** | 0 |
> | Fibonacci (a=1/φ) | 23 | 1.000 |
> | Yang–Lee (a=−φ) | 23 | 5.236 |
>
> **Both pointed** associators (dims all 1) satisfy the plain-sum bipyramid
> cleanly; **neither non-pointed** associator does (23 violations each).

So for Fibonacci and Yang–Lee there is a **second**, independent obstruction:
even setting symmetry aside, their F-symbol does not satisfy work-36's
equation.  And this obstruction has an even cheaper, fully decisive form:

### 4.3  Rationality — the airtight cut for the non-pointed theories

> **Result (D1–D2).**  Fibonacci's nonzero `w_F`-values lie in
> `ℚ(√5) ⊋ ℚ` (`{1, 1/φ, −1/φ, 1/√φ, …}`); Yang–Lee's lie in
> `ℚ(√5, i√φ)`.  Both are **irrational**.  work-36 proved (its B2/G1) that
> **all 20** of its variety points are **rational over `ℚ`**.  Hence
> Fibonacci's and Yang–Lee's 6j-symbols — however normalized by dimension
> factors (which only adjoin further powers of φ) — **cannot be among the
> 20**, by rationality alone.

This is the airtight version of Obstruction II for the non-pointed theories:
it does not depend on the symmetry analysis, the bipyramid count, or the
spherical-6j normalization.  The nontrivial cocycle, by contrast, *is*
rational `{−1,0,1}` (D3) — it is excluded by Obstruction I (symmetry), not by
rationality.

---

## 5. The resolution — the projection's image is a single point

Assembling the obstructions:

> **Result (F1–F4).**  Of the 4 rank-2 associators, **exactly one** — the
> trivial `Z/2` cocycle — projects into work-36's symmetric variety (as the
> trivial DW point).  The other three are excluded:
>
> | associator | excluding obstruction | decisive test |
> |---|---|---|
> | nontrivial `Z/2` (λ=−1) | **I (symmetry)** — splits orbit 8 | B2 (pointed, so 6j = w_F) |
> | Fibonacci (a=1/φ) | **II (rationality)** — `w_F ∈ ℚ(√5)` | D1 (work-36's 20 pts all ∈ ℚ) |
> | Yang–Lee (a=−φ) | **II (rationality)** — `w_F ∈ ℚ(√5, i√φ)` | D2 |
>
> The **19 non-DW symmetric points** of work-36 **do not lift** to any
> rank-2 F-symbol: the projection's image is exactly `{trivial DW point}`.

This **confirms work-37's prediction precisely** ("trivial cocycle → trivial
DW; the other 3 → outside the slice; the 19 are `S₄`-invariant artefacts with
no honest F-symbol lift") and **explains the mechanism**: the displacement is
not a gap in the bridge but the consequence of (i) the geometric and
recoupling `S₄`'s being different subgroups of `S₆`, and (ii) the plain-sum
bipyramid being the pointed specialization of the pentagon.

The picture is now closed and symmetric:

```
   work-37: non-symmetric F-symbol pentagon          work-36: symmetric pentagon variety
   ---------------------------------------          --------------------------------------
   ordered F^{abc}_d, no symmetry assumed            w:{0,1}^6->C, constant on GEOMETRIC S4-orbits
   4 associators (Ostrik)                             20 rational points (the geometric-S4 slice)
       |                                                  ^
       |  project: w_F(g) = F^{g01,g12,g23}_{g03}(g02,g13)   |
       |  ask: geometric-S4-invariant AND plain-sum AND Q ?  |
       v                                                  |
   IMAGE = { trivial DW point (support {0,5,8}, all +1) } ---+
            (the ONLY rank-2 associator invariant under BOTH S4's,
             pointed, and rational -- the trivial Z/2 cocycle)

   the other 3 associators:
     nontriv cocycle  -- excluded by Obstruction I  (splits orbit 8; pointed, so 6j=w_F)
     Fibonacci        -- excluded by Obstruction II (w_F in Q(sqrt5); work-36's 20 pts all in Q)
     Yang-Lee         -- excluded by Obstruction II (w_F in Q(sqrt5, i*sqrt(phi)))
```

---

## 6. Why the projection is trivial — the categorical content

The triviality is not an artefact of rank 2 being small; it reflects two
genuine structural facts about how fusion categories sit inside the
tetrahedrally-symmetric weight systems:

**(a) The associator carries a vertex ordering; the symmetric 6j does not.**
The F-symbol `F^{abc}_d` is the recoupling matrix for an *ordered* triple
`(a,b,c)`; its index structure distinguishes a Hamiltonian path through the
tetrahedron and thereby breaks the geometric `S₄` down to a `Z/2` (§1.3).
The *spherical* 6j of a spherical category is symmetric, but under the
**recoupling** `S₄` (the 6j column/row group) — a *different* subgroup of
`S₆` that meets the geometric `S₄` only in the identity (§1.2).  So "the
spherical 6j is tetrahedrally symmetric" and "the spherical 6j is a point of
work-36's variety" describe symmetries under *different* groups; only a
weight symmetric under *both* (i.e. under their join) can be in the
intersection, and at rank 2 only the trivial (constant) weight qualifies.

**(b) The plain-sum pentagon is the pointed specialization.**  work-36's
identity `Z₂ = Σ Z₃` has no quantum-dimension weights.  That is the correct
2↔3 relation for a *pointed* spherical category (all `d_a = 1`, so the
F-symbol equals the 6j and the channel sum equals the edge-sum).  A
non-pointed category's TV state sum weights the internal-edge sum by
`d_{g₃₄}` (and the boundary by θ-symbols); its F-symbol satisfies the
**channel-form** Biedenharn–Elliott identity (E1: 47/47) but *not* the
plain-sum bipyramid (E4: 23 violations).  So the non-pointed associators are
excluded twice over — by rationality (their 6j are irrational, work-36's
points are rational) and by the equation itself.

The trivial `Z/2` cocycle is the unique theory that slips through both
filters: it is constant (symmetric under everything), pointed (satisfies the
plain-sum pentagon), and rational.  It is the trivial theory in essentially
every sense, and its appearance as the sole point of contact is the
quantitative expression of that triviality.

---

## 7. Verified results (exp53, 32/32 PASS)

```
§A  two natural S4-actions on the 6 edges of K4                      (4 checks)
    A1  geometric S4 (vertex perms on edges) has order 24
    A2  recoupling (6j col/row) group has order 12 on edges
    A3  geometric != recoupling; they meet only in {id}
        (|intersect| = 1 -- the two natural S4 <= S6 are DIFFERENT)
    A4  the F-reading's edge-role structure breaks 22 of 24 geometric
        symmetries (stabilizer = 2/24)

§B  geometric-S4 symmetry of the F-based edge weight w_F              (4 checks)
    B1  trivial Z/2 cocycle splits NO orbits (fully invariant)
    B2  nontrivial Z/2 cocycle splits orbit 8 (reproduces work-36 F)
    B3  Fibonacci splits orbits 8 AND 9 (reproduces work-37 E)
    B4  Yang-Lee splits orbits 8 AND 9 (same mechanism)

§C  the trivial cocycle projects to the trivial DW point              (3 checks)
    C1  w_F supported on orbits {0,5,8} (the flat connections)
    C2  all supported values are +1 (the trivial DW weight)
    C3  this 11-tuple IS a point of work-36's 20-point variety
        (the SOLE point of contact)

§D  the two obstructions for the non-trivial associators              (3 checks)
    D1  Fibonacci's 6j takes IRRATIONAL values (involves sqrt(5))
    D2  Yang-Lee's 6j takes IRRATIONAL values (sqrt(5) and i)
    D3  the nontrivial cocycle IS rational {-1,0,1} but asymmetric (Obs. I)

§E  channel-form BE pentagon (YES) vs plain-sum bipyramid (pointed)   (5 checks)
    E1  Fibonacci F-symbol satisfies the channel-form BE pentagon
        (47 admissible index tuples, all PASS -- re-verifies work-37 D1)
    E2  plain-sum bipyramid violations: triv 0, nontriv 0, Fib 23, YL 23
    E3  BOTH pointed associators satisfy the plain-sum bipyramid (dim=1)
    E4  NEITHER non-pointed associator does (needs dim-weighted TV sum)

§F  resolution -- the projection F -> symmetric variety is trivial    (4 checks)
    F1  exactly ONE of the 4 associators projects into the symmetric variety
    F2  that one is the trivial Z/2 cocycle -> the trivial DW point
    F3  the 19 non-DW symmetric points do NOT lift to rank-2 F-symbols
        (image of projection = {trivial DW point})
    F4  work-37's 'displacement' is a genuine geometric fact, not a gap

§G  honest scope -- what this log is NOT                              (3 checks)
    G1  characterizes the PROJECTION; does not build each full spherical 6j
        (with pivotal/twist data) -- not needed; image is fixed by
        symmetry + rationality
    G2  identifies the dim-weighted TV bipyramid as the equation Fib/YL DO
        satisfy, but does not solve it here
    G3  no claim about ranks > 2 (where continuous families exist; rank 2
        is rigid -- Ostrik)
```

---

## 8. Headline findings

1. **The projection from the 4 rank-2 F-symbol associators to work-36's
   20-point symmetric variety has image of size exactly one** — only the
   trivial `Z/2` cocycle projects in, as the trivial DW point.  The other
   three (nontrivial cocycle, Fibonacci, Yang–Lee) lie entirely outside.
   (§5.)

2. **work-37's prediction is confirmed precisely, and the mechanism is
   located.**  The "displacement" is not a projection gap but the consequence
   of two structural facts: (i) the geometric `S₄` (work-36's symmetry) and
   the recoupling `S₄` (the F-symbol's symmetry) are **different subgroups of
   `S₆`**, meeting only in the identity (Obstruction I); (ii) work-36's
   plain-sum bipyramid is the **pointed specialization** of the pentagon, and
   the non-pointed associators are irrational to boot (Obstruction II).
   (§1, §4, §6.)

3. **The 19 non-DW symmetric points of work-36 do not lift to rank-2
   F-symbols** — they are genuine `S₄`-invariant artefacts.  This settles the
   open thread since work-36 §E.  (§5, F3.)

4. **The two `S₄`'s are disentangled.**  work-37's "the spherical 6j is the
   `S₄`-invariant tetrahedron weight" referred to the *recoupling* `S₄`; the
   symmetric variety lives in the *geometric* `S₄`-invariant slice; the
   identification of the two is the unstated assumption whose failure this log
   exposes.  The F-reading's edge-role structure breaks 22 of 24 geometric
   symmetries before any arithmetic is written.  (§1.)

5. **The plain-sum bipyramid is the pointed specialization.**  Both `Z/2`
   cocycles satisfy it (0 violations); Fibonacci and Yang–Lee do not (23 each)
   — they satisfy the **channel-form** Biedenharn–Elliott identity (47/47) but
   require the quantum-dimension-weighted Turaev–Viro sum.  (§4.)

6. **§25.3 is now bridged.**  work-36 (symmetric, 20) and work-37 (non-
   symmetric, 4) are related by a projection whose image is a single point.
   The two halves of §25.3 are unified — and the unification shows their
   overlap is exactly the trivial theory.  (§5, §6.)

---

## 9. Process narrative

1. **Take the scope work-37 named, verbatim.**  §11(i): build the spherical
   6j from each associator, re-derive work-36's variety as the projection,
   explain the 19.  The honest first move was to ask whether the projection is
   even *well-defined as a map into the symmetric space* — i.e. whether the
   F-symbol's edge weight `w_F` is geometric-`S₄`-invariant.

2. **The orbit-split test was the breakthrough.**  Computing `w_F` on all 64
   edge-colourings and testing constancy on the 11 geometric orbits gave the
   clean split: trivial cocycle invariant; nontrivial cocycle splits orbit 8
   (reproducing work-36 §F); Fibonacci and Yang–Lee split orbits 8, 9
   (reproducing work-37 §E).  These splits were *already known* individually —
   the contribution here is seeing them as one phenomenon and asking *why*.

3. **The "why" surfaced the two `S₄`'s.**  Asking why the F-symbol breaks
   geometric symmetry led to computing both the geometric `S₄` (order 24) and
   the recoupling group (order 12) on the 6 edges — and finding they meet only
   in the identity (A3).  The F-reading's tiny geometric stabilizer (2/24,
   A4) then made the orbit-splitting inevitable rather than mysterious.
   work-37's phrase "the `S₄`-invariant tetrahedron weight" had conflated the
   recoupling and geometric `S₄`'s; disentangling them is the load-bearing
   finding.

4. **The plain-sum bipyramid count separated pointed from non-pointed.**
   Testing `w_F` against work-36's exact pentagon equation gave 0 violations
   for both `Z/2` cocycles but 23 for Fibonacci and Yang–Lee.  This was the
   hint that the plain-sum identity is the *pointed* specialization — and the
   channel-form Biedenharn–Elliott re-verification (E1, 47/47) confirmed the
   Fibonacci F-symbol *is* a genuine associator (it satisfies the pentagon in
   its own variables), so the 23 violations mean the *equation* is wrong for
   it, not the associator.

5. **Rationality closed the non-pointed case airtightly.**  The dimension-
   weighted bipyramid (the equation Fibonacci *does* satisfy) is normalization-
   fiddly, so rather than nail it, I used the cheap decisive cut: work-36
   proved all 20 of its points are rational; Fibonacci's and Yang–Lee's 6j are
   irrational (they involve φ); hence they are excluded regardless of
   normalization or symmetry.  This made the result rigorous *without*
   constructing the full spherical 6j — exactly the move that keeps the log
   to one experiment.

6. **The honest scope, characterized (§5, §11).**  The projection's image is
   fixed (one point).  What remains is (i) building each full spherical 6j
   (with pivotal/twist data) to *decorate* the picture (it cannot change the
   image), and (ii) solving the **dimension-weighted** Turaev–Viro bipyramid
   — the natural "non-pointed symmetric variety" in which Fibonacci and
   Yang–Lee *do* live as irrational points.  That is the true sequel: a third
   variety, complementing the symmetric (work-36) and the non-symmetric-F
   (work-37), capturing the non-pointed spherical categories on their own
   terms.

---

## 10. Reproducibility

```bash
# Environment A -- Python + SymPy + Sage (conda apoly)
source $HOME/miniforge3/bin/activate && conda activate apoly
python experiments/exp53_spherical_6j_projection.py          # the experiment (~3.5 s)
```

Exits 0 with **32/32 PASS**, no errors/tracebacks, in **≈ 3.5 seconds**
(Singular: symmetric-variety rebuild 0.5 s; the rest is pure-Python orbit /
F-symbol / bipyramid machinery).  All headline numbers reproduce: trivial
cocycle → support {0,5,8}, in variety; nontrivial splits orbit 8; Fibonacci /
Yang–Lee split orbits 8,9 and give 23 plain-sum bipyramid violations; channel-
form BE 47/47; geometric∩recoupling = {id}.

The 52 prior experiments reproduce.  **exp52 (work-37) is 26/26 unchanged** —
verified immediately after exp53; no `apoly/` source changed (only
`experiments/exp53_spherical_6j_projection.py` is new, confirmed by
`git status`).  **exp51 (work-36) is 26/26 unchanged.**  **Environment A
only** (Python + SymPy + Sage); **no Environment B (Julia) and no Environment
C (Lean)** — a Python+Sage log, consistent with the §25.3 thread's discipline
(work-36 introduced the Sage dependency for the symmetric variety; work-37
reused it for the non-symmetric F-symbol; this log reuses it for the
projection).

---

## 11. The phase gate — the characterized follow-up

With this log the **§25.3 thread is closed**: work-35 (boundary), work-36
(symmetric bulk, 20), work-37 (non-symmetric bulk, 4), and work-38 (the
projection, image = 1) together give a complete picture of the rank-2
subdivision-invariant weight systems.  The projection is trivial, the
displacement is explained, and the 19 are characterized as artefacts.

* **What is done.**  `experiments/exp53_spherical_6j_projection.py`: 32/32.
  No `apoly/` source changes.

* **What is next (one work log each).**
  (i) **The dimension-weighted Turaev–Viro bipyramid variety — the
      "non-pointed symmetric" space.**  Replace work-36's plain-sum identity
      by the TV 2↔3 relation (internal-edge sum weighted by `d_{g₃₄}`, boundary
      by θ-symbols), keep the geometric-`S₄`-invariance, and solve over `ℚ̄`.
      This is the variety in which Fibonacci and Yang–Lee *do* live (as
      irrational points) — the natural third variety complementing the
      symmetric (work-36) and the non-symmetric-F (work-37).  It would exhibit
      the rank-2 spherical fusion categories as a *symmetric* object for the
      first time.  Highest leverage — it is the variety Obstruction II points
      at.
  (ii) **Build the full spherical 6j of each associator (pivotal + twist).**
      Add the rigidity/duality data to the 4 F-symbols, construct the
      recoupling-`S₄`-symmetric spherical 6j-symbol explicitly, and verify it
      lives in the variety of (i).  This *decorates* the projection (it cannot
      change the image, fixed here by symmetry + rationality) but would make
      the recoupling-`S₄` symmetry of the F-symbol explicit and verify the
      two-`S₄` disentangling of §1 on the constructed object.
  (iii) **The two-`S₄` obstruction as a general theorem.**  The fact that the
      geometric and recoupling `S₄`'s are different subgroups of `S₆` (meeting
      only in the identity) is rank-independent — it holds for any tetrahedral
      state sum.  Formalizing it (and the consequence "a recoupling-symmetric
      6j descends to a geometric-symmetric point iff it is constant") would
      explain why symmetric state-sum classifications systematically miss the
      non-trivial associators at *every* rank, not just rank 2.
  (iv) **Lean formalization** of "the trivial `Z/2` cocycle is the unique
      rank-2 associator whose F-weight is geometric-`S₄`-invariant" and "the
      geometric and recoupling `S₄`'s on 6 edges intersect trivially" — clean
      finite-group / orbit-computation lemmas, independent of the Sage work.

The single highest-leverage next move is **(i) the dimension-weighted
Turaev–Viro bipyramid variety**: it is the variety Obstruction II explicitly
identifies as the correct home for the non-pointed theories, it is the
natural completion of the §25.3 thread (the "symmetric" picture that *does*
contain Fibonacci and Yang–Lee), and it is well-posed — the TV 2↔3 relation
with quantum-dimension weights is classical, and the `S₄`-invariant slice is a
finite-dimensional ideal over `ℚ̄` solvable by the same Singular machinery
work-36 and work-37 already employ.
It is the direct sequel: this log showed the *plain-sum* symmetric variety
(work-36) meets the F-symbol variety in one point because the plain-sum
equation is the pointed specialization; the *dimension-weighted* symmetric
variety is where the non-pointed associators finally appear as symmetric
objects.
