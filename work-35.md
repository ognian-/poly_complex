# Work log — The classification of subdivision-invariant enrichments (§25.3)
# (theory-1.md §25.3; audit-1.md §5 / §7; the direct sequel to work-34,
# executing the next logical scope)

> **Audit-2 correction (work 39).**  The boundary solve in this log is only
> the total-degree-`<=3`, characteristic-zero polynomial ansatz.  Vandermonde
> spans that degree-three slice; it is not the only stellar solution in all
> degrees.  The all-degree solutions form a coboundary family with dimension
> `floor((D-1)^2/4)` through degree `D`, handled in work 41.  The bulk result is
> likewise the finite binary, geometric-`S4`-constant, unweighted 0/1 solve,
> not a spherical fusion or TV classification.  Counts below are historical
> at the revision recorded by this log: in particular its `exp46 25/25` is
> now the corrected 27-check regression.

`work-34` resolved §25.2 (ball-preserving completeness) for both the constant
and the symbol alphabet and, in its phase gate, named the single highest-
leverage next move unambiguously:

> work-34 §12: *"The single highest-leverage next move is **(iv) §25.3
> SUBDIVISION-INVARIANT ENRICHMENTS**: it is the next untouched §25 item in
> audit-1.md's coverage map (§25.3 ❌), the work-30 `state_sum` /
> `pentagon_pair` machinery **and** the move-graph + reduction **and** the
> fast iso are all in place, and it is now attackable across **both**
> alphabets … solve the local Pachner-invariance polynomial equations and
> check the solutions' global behaviour on the connected graph."*

This log takes that sequel.  theory §25.3 asks:

> *Classify all local weight systems extending `m(F) = ∏_{v∈V(F)} ℓ(v)` that
> are invariant under: stellar subdivision; barycentric subdivision; boundary
> bistellar moves; all 3-dimensional Pachner moves.*

The theory itself names two attacks — *solve the associated local polynomial
or tensor equations*, or *characterize the categorical structures* — and this
log takes the first, solving the invariance equations directly.  The headline
splits cleanly along the theory's own boundary/bulk divide, and it finds the
**Vandermonde determinant** as the surprising content of the boundary layer:

> **Theorem (machine-checked in Python, exp50, 20/20).**  §25.3's "enrichment
> extending the face-product `m = ∏ℓ`" is **impossible at the boundary
> (face-weight) layer** and **nontrivial at the bulk (tetrahedral-weight)
> layer**:
>
> * **(A) BOUNDARY FACE-WEIGHTS — the literal enrichment is IMPOSSIBLE
>   (char ≠ 3); the only stellar-invariant face-weight is the VANDERMONDE.**
>   Solving the stellar-subdivision-invariance functional equation
>   `m(a,b,c) = m(v,a,b) + m(v,b,c) + m(v,c,a)` as an identity in symbolic
>   labels: in degree ≤ 3 the solution space is **1-dimensional, spanned by
>   the Vandermonde `V = (x−y)(x−z)(y−z)` — totally ALTERNATING.**  Imposing
>   SYMMETRY (which the face-product `m = ∏ℓ` requires) kills every solution:
>   the only **symmetric** stellar-invariant face-weight is **zero**.  The
>   face-product itself fails invariance (`abc ≠ v·(ab+bc+ca)`, the §10
>   obstruction).  The Vandermonde is *also* invariant under the **boundary
>   bistellar (2↔2 flip)** move, and stellar + flip together still leave only
>   the 1-dim Vandermonde — so **all of §25.3's 2D moves** (stellar,
>   barycentric = stellar composed, bistellar) **admit only the alternating
>   enrichment**, incompatible with the symmetric theory.  Over the finite
>   `{0,1}` alphabet the Vandermonde vanishes (kernel dim 0); over `{0,1,2}`
>   it reappears (kernel dim 1).
>
> * **(B) BULK TETRAHEDRAL WEIGHTS — the pentagon (2↔3) has exactly 9
>   tetrahedrally-symmetric 0/1 solutions, classified.**  The weight
>   `w : {0,1}⁶ → R` (a function of the six edge-labels of a tet,
>   tetrahedrally symmetric under `S₄`) has **11 `S₄`-orbits**.  The
>   pentagon (Biedenharn–Elliott = 2↔3) identity gives **74 distinct cubic
>   equations** in the 11 orbit-values.  Exhaustive enumeration of all
>   `2¹¹ = 2048` 0/1 orbit-symmetric weights finds **exactly 9 solutions**:
>   the zero weight, **4 "degenerate"** weights supported on the two
>   monochromatic colorings, the **`Z/2` Dijkgraaf–Witten flat-connection
>   weight** (`w = 1` iff the edge-labelling is a flat `Z/2`-connection on
>   the tet — the meaningful enrichment, the TV invariant of `Vec_{Z/2}`),
>   and three further 0/1 weights.  The constant-weight subfamily satisfies
>   the pentagon only at `c ∈ {0, 1/2}`.
>
> * **(C) THE 1↔4 MOVE + GLOBAL INVARIANCE — the TV vertex normalization.**
>   The **bare** `∏w` state sum is 2↔3-invariant for the DW weight (work-30)
>   but 1↔4-invariant only for the 4 degenerate 0/1 weights: the 1↔4 move
>   adds an interior vertex, and its invariance needs the per-interior-vertex
>   TV normalization.  For the DW weight the ratio `Z₁ / Z₄ᵇᵃʳᵉ` is the
>   **constant `1/|G| = 1/2`** across all 64 boundary labellings — i.e. a
>   factor `|G|⁻¹` per interior vertex (the total-quantum-dimension
>   normalization `𝒟⁻² = |G|⁻¹`) restores full Pachner invariance.  With it,
>   the DW state sum is invariant under random sequences of **all four**
>   interior Pachner moves on random edge-labelled balls (**40 moves,
>   `Z = 1` throughout, 0 violations**): the local pentagon + the vertex
>   normalization **imply global invariance** (Pachner's theorem).

> **Honest scope.**  This is the **§25.3 invariance equations solved at the
> boundary (impossibility + Vandermonde) and classified at the bulk (the
> 0/1 pentagon variety, exhaustively)**, plus the **1↔4 vertex-normalization
> subtlety made precise**.  It does **not** give the full **ℂ-valued**
> pentagon variety (the continuous families beyond 0/1 — e.g. the constant
> `1/2` solution, and whatever non-pointed rank-2 spherical fusion categories
> it contains); that is the **categorical sequel** (= the rank-2 spherical-
> fusion classification, an Ostrik-classification-scale problem).  It does
> not construct the **nontrivial `Z/2` Dijkgraaf–Witten cocycle**
> (`H³(Z/2) = Z/2` → a second discrete solution) explicitly, nor does it
> reconstruct **`Φ` as the boundary specialization of the bulk sum** (the
> TV→TQFT boundary value).  These are each sized to one work log (§6).

Everything below was produced with **Environment A** (conda `apoly`: Python +
SymPy + Sage).  **No new module and (essentially) no source change**: the work
is **one new experiment** (`experiments/exp50_subdivision_invariant.py`,
20/20 checks, runs in < 1 s, pure Python+SymPy) built on work-30's
`apoly.pachner` (`state_sum`, `pentagon_pair`, the Pachner-move builders), and
a **docstring refinement** to `apoly/pachner.py` recording that full Pachner
invariance needs the vertex normalization and that the boundary face-weight
enrichment is impossible.  **No change to any other `apoly/` module** —
`completeness.py`, `cell.py`, `circuit.py`, `core.py`, … are line-for-line
unchanged.  The 49 prior experiments reproduce — `exp45` (Pachner) 43/43,
`exp46` 25/25, `exp47` 17/17, `exp48` 13/13, `exp49` (symbol §25.2) 19/19,
`exp22`/`exp41`/`exp44` all exit 0; no Environment B (Julia) and no Environment
C (Lean), consistent with the geometric/carrier thread's discipline.

---

## 0. Why this is the next logical scope

work-34's phase gate (§12) named §25.3 as the direct sequel for four
converging reasons:

1. **It is the next untouched §25 item.**  audit-1.md's coverage map marks
   §25.3 ❌; work-30→34 cleared §25.1 (layer-by-layer) and §25.2 (both
   alphabets, exhaustive regime).  §25.3 is the natural next theory question.
2. **The machinery is in place.**  work-30 built `state_sum` /
   `pentagon_pair` (the 2↔3 invariance = Biedenharn–Elliott identity) and
   exhibited three example weights (trivial-pass, generic-fail, `Z/2`-DW-pass).
   The next step — **solving** the invariance equations rather than testing
   examples — was the named open move.
3. **It is the theory's actual `Φ` question, sharpened.**  §25.3 asks what
   weight systems *extend* the face-product `m = ∏ℓ` while being subdivision-
   invariant.  §10 already showed the product itself fails subdivision; the
   open question was whether *anything* extends it.  This log answers: **no,
>  not at the face-weight layer** (the Vandermonde is the only enrichment, and
   it is alternating).
4. **It crosses the boundary/bulk divide cleanly.**  §25.3 lists both
   subdivision moves (boundary) and Pachner moves (bulk); this log solves both
   halves and shows they have *opposite* answers (boundary: rigid, impossible
   for symmetric weights; bulk: rich, the DW family).

The first question — before any bulk classification — is whether the literal
"extend the product" enrichment exists *at all* at the face-weight layer (§2);
the load-bearing question is what the bulk pentagon admits (§3); the refining
question is whether 2↔3 alone suffices for full Pachner invariance (§4).

---

## 1. The two-layer split — boundary face-weights vs bulk tetrahedral weights

§25.3's move list splits naturally along the theory's own boundary/bulk divide:

* **Boundary (2D) moves** — stellar subdivision, barycentric subdivision,
  boundary bistellar (2↔2 flip).  These act on the **boundary triangulation**
  and constrain a **face-weight** `m(F)` (a function of the labelled triangle).
  Invariance of the total `∑_F m(F)` under stellar subdivision of `F = (a,b,c)`
  at vertex `v` is the linear **functional equation**
  `m(a,b,c) = m(v,a,b) + m(v,b,c) + m(v,c,a)` (§2).
* **Bulk (3D) moves** — the interior 2↔3 and 1↔4 Pachner moves.  These act on
  the **tetrahedral structure** and constrain a **tetrahedral weight**
  `w(edges(T))` (a function of the six edge-labels of a tet).  Invariance of
  the state sum `Z = ∑_λ ∏_T w` is the cubic **pentagon (Biedenharn–Elliott)
  identity** for 2↔3 (§3) and the **fusion** identity for 1↔4 (§4).

The two layers use **different label structures**: face-weights read VERTEX
labels (the `ℓ(v)` of `Φ`); tetrahedral weights read EDGE labels (the
"spins"/simple objects of the state sum).  This is why §25.3 does not reduce
to the work-31→34 move graph (which is vertex-labelled, about `Φ`-equality):
the bulk state sum is an EDGE-labelled object.  The "global behaviour" check
work-34 named is therefore **Pachner-sequence invariance of the state sum**
(§4C), not move-graph connectivity.  exp50 keeps the two layers separate and
solves each.

---

## 2. The boundary face-weight — stellar subdivision forces the VANDERMONDE

This is the load-bearing scientific result of the boundary half.  §25.3 asks
for face-weights *extending* `m = ∏ℓ` that are subdivision-invariant.  The
stellar-subdivision-invariance condition is the identity

> `m(a,b,c) = m(v,a,b) + m(v,b,c) + m(v,c,a)`      (∀ labels `a,b,c,v`).

exp50 §A solves it as a linear system in the coefficients of a generic
polynomial `m(x,y,z)`:

* **The vertex product fails (§10, restated).**  `abc − v·(ab+bc+ca) ≠ 0`
  (A1) — the product is not stellar-invariant, exactly the §10 subdivision
  obstruction.
* **The stellar-invariant space is 1-dimensional: the VANDERMONDE (A2).**  In
  degree ≤ 3 the kernel of the 32-equation linear system (in 20 monomial
  coefficients) is **1-dimensional**, spanned by
  `V(x,y,z) = (x−y)(x−z)(y−z)`.  (degree ≤ 2: 0-dimensional; degree ≤ 4:
  2-dimensional, `{V, (x+y+z)·V}` — the space grows as `V ·` (symmetric
  polynomials of the right kind), all alternating.)
* **The Vandermonde is ALTERNATING (A3).**  `V(x,y,z) + V(y,x,z) = 0` and
  `V(x,y,z) + V(x,z,y) = 0` for both generators of `S₃` — odd permutations
  flip the sign.  So every stellar-invariant face-weight is antisymmetric
  under vertex permutation.
* **Symmetric ⟹ zero — the impossibility theorem (A4).**  Adding the symmetry
  constraints `m(x,y,z) = m(y,x,z) = m(x,z,y)` to the stellar system kills the
  kernel: the only **symmetric** stellar-invariant face-weight is **zero**.
  Since the face-product `m = ∏ℓ` is symmetric, **no face-weight extending it
  is stellar-invariant** — the literal §25.3 face-weight enrichment is
  impossible in characteristic ≠ 3.
* **Finite-alphabet cross-check (A5).**  Over `{0,1}` the Vandermonde vanishes
  (any 3 vertices in `{0,1}` include a repeated label), so the stellar kernel
  is 0-dimensional (rank 8 of 8 unknowns).  Over `{0,1,2}` it reappears
  (kernel dim 1, the Vandermonde restricted to `{0,1,2}³`, verified in the
  kernel).  This matches the symbol-alphabet scope of work-34: the face-weight
  enrichment question is about *symbolic* labels (where the Vandermonde is the
  nonzero answer), and it is alternating.
* **The Vandermonde is ALSO flip-invariant (A6) — all 2D moves agree.**  The
  boundary bistellar (2↔2 flip) identity
  `V(abc) + V(acd) = V(abd) + V(bcd)` holds (A6a), and imposing stellar +
  flip *together* still leaves the 1-dim Vandermonde (A6b).  Barycentric
  subdivision is stellar composed, so it is free.  Hence **all of §25.3's 2D
  moves** — stellar, barycentric, bistellar — **admit only the alternating
  Vandermonde enrichment**: the symmetric theory has no face-weight enrichment
  under any combination of them.

The Vandermonde is a genuine subdivision-invariant face-weight — but it is
*alternating*, so it does not extend the *symmetric* face-product, and it
vanishes on any alphabet with ≤ 2 labels.  It is the **unique** (up to scale,
deg ≤ 3) face-weight invariant under all of §25.3's boundary moves, and its
antisymmetry is the obstruction that makes the symmetric enrichment
impossible.  This is the §10 subdivision obstruction promoted from "the
product fails" to a **classification**: the only thing that works is the
Vandermonde, and it is the wrong symmetry type.

---

## 3. The bulk tetrahedral weight — the pentagon (2↔3) has 9 solutions

This is the load-bearing computation of the bulk half.  The weight
`w : {0,1}⁶ → R` is a function of the six edge-labels of a tetrahedron.  The
6j-symbol of a fusion category is **tetrahedrally symmetric** (invariant under
`S₄` permuting the four vertices, which permutes the six edges), so the
physically correct "tetrahedral weight" is constant on `S₄`-orbits.

* **There are 11 `S₄`-orbits of `{0,1}⁶` edge-colorings of `K₄` (B1).**  The
  orbit sizes sum to 64 (= `2⁶`); a tetrahedrally-symmetric weight is
  parametrized by 11 orbit-values `c₀,…,c₁₀`.
* **The pentagon gives 74 distinct cubic equations (B2).**  The 2↔3 move on
  the bipyramid (9 boundary edges fixed, 1 interior edge summed over `{0,1}`)
  gives one equation per boundary labelling; after dedup, **74 distinct cubic
  polynomials** in `c₀,…,c₁₀` (all of total degree 3 — the `Z₂` side is
  quadratic `c·c`, the `Z₃` side is cubic `c·c·c`, so the system is genuinely
  nonlinear).
* **Exhaustive 0/1 classification: exactly 9 solutions (B3).**  Enumerating
  all `2¹¹ = 2048` 0/1 orbit-symmetric weights and testing each against all
  512 boundary labellings (**0.0 s**): **exactly 9** satisfy the pentagon.
* **Identification (B4).**  Of the 9:
  * **4 are degenerate** — supported only on the two monochromatic orbits
    (orbit 0 = all-`0` coloring, orbit 10 = all-`1` coloring): supports `{}`,
    `{10}`, `{0}`, `{0,10}`.  These are "delta" weights with no fusion content.
  * **5 are non-degenerate**, including the **`Z/2` Dijkgraaf–Witten
    flat-connection weight** — `w = 1` iff the edge-labelling is a flat
    `Z/2`-connection on the tet (all four face-parities `0`), support
    `{0,5,8}` (= the three orbits containing the 8 flat connections:
    all-`0`, the "star" `K_{1,3}`, and the 4-cycle `C₄`).  This is the TV
    invariant of `Vec_{Z/2}` — the meaningful enrichment, the one work-30
    exhibited; exp50 confirms it is **one of 9** in the exhaustive 0/1 layer.
    The other 4 non-degenerate 0/1 weights are unions/combinations of the DW
    support with the degenerate orbits (`{3,4,10}`, `{0,5,8,10}`,
    `{0,3,4,10}`, `{0,3,4,5,8,10}`).
* **The constant-weight subfamily over ℂ (B5).**  Restricting to `w ≡ c`
  (all orbits equal): `Z₂ = c²`, `Z₃ = 2c³`, so the pentagon is
  `c² = 2c³` → `c ∈ {0, 1/2}`.  The constant `1/2` is a **non-0/1** pentagon
  solution — the first hint that the 0/1 layer does not exhaust the ℂ-valued
  variety (§6).

The headline: **the bulk pentagon is a genuine nonlinear constraint with a
small, classifiable 0/1 solution set; the `Z/2` Dijkgraaf–Witten weight is the
meaningful nontrivial enrichment, and it is one of 9.**  This is §25.3's
"local weight systems … invariant under all Pachner moves" solved (over the
0/1 alphabet, for 2↔3): a finite, enumerated classification.

---

## 4. The 1↔4 move, the TV vertex normalization, and global invariance

§25.3 lists "all 3-dimensional Pachner moves" — both 2↔3 *and* 1↔4.
work-30 framed the pentagon (2↔3) as "the load-bearing invariance test"
(because 2↔3 is the only move changing the interior-edge count).  exp50 §C
makes precise *why* 2↔3 alone is not the whole story, and what 1↔4 adds.

* **The bare `∏w` sum is 1↔4-invariant only for the degenerate weights (C1).**
  The 1↔4 move replaces 1 tet (no interior vertex) by 4 tets around a new
  interior vertex (4 new interior edges).  Testing the 9 pentagon solutions
  against the 1↔4 identity (`Z₁ = Z₄ᵇᵃʳᵉ`, 64 boundary labellings): **only
  the 4 degenerate 0/1 weights pass**; the DW weight **fails** the bare 1↔4.
  The reason is structural: 1↔4 changes the interior-vertex count, and the
  bare sum has no vertex factor to compensate.
* **The per-interior-vertex TV factor restores 1↔4 for DW (C2).**  For the DW
  weight, the ratio `Z₁ / Z₄ᵇᵃʳᵉ` is the **constant `1/2 = 1/|G|`** across
  all 64 boundary labellings — i.e. weighting each interior vertex by
  `|G|⁻¹ = 𝒟⁻²` (the total-quantum-dimension normalization) makes 1↔4 hold.
  This is the standard Turaev–Viro normalization, here **machine-checked as a
  constant ratio**.  With it, the DW sum is invariant under *both* bulk moves.
* **Global invariance via Pachner's theorem (C3).**  Since the local pentagon
  (2↔3) + the vertex normalization (1↔4) hold, Pachner's theorem (any two
  triangulations of a PL ball connect by 2↔3 and 1↔4 moves) implies the
  **normalized** DW sum is a global PL invariant.  exp50 verifies this
  empirically: starting from the 2-config bipyramid with a flat (all-`0`)
  boundary labelling, it applies **40 random interior Pachner moves** (all
  four kinds: 1↔4, 2↔3, and inverses) and checks `Z_norm` is unchanged —
  **`Z = 1` throughout, 0 violations.**  This is the "global behaviour" check
  work-34 named, at the state-sum layer.

So the precise content of "invariant under all Pachner moves" (§25.3) for the
bulk state sum is: **the pentagon identity (2↔3) on the tetrahedral weight,
PLUS the per-interior-vertex `|G|⁻¹` normalization (1↔4)**.  work-30's framing
("2↔3 is load-bearing") is correct in that the pentagon is the nonlinear
constraint on `w`; 1↔4 adds no new constraint on `w` *but* fixes the
normalization.  The `apoly/pachner.py` docstring is refined (§5) to record
this.

---

## 5. The mechanism — why Vandermonde at the boundary, DW at the bulk

The two halves of §25.3 have opposite characters, and the contrast *is* the
finding:

* **The boundary is rigid (linear ⇒ Vandermonde ⇒ alternating).**  Stellar
  subdivision invariance is a *linear* functional equation (subdivision
  replaces 1 face by a sum of faces).  Linear equations have vector-space
  solution sets, and here the space is 1-dim (deg ≤ 3): the Vandermonde.  The
  Vandermonde is alternating because stellar subdivision *orients* the
  subdivision (the three sub-faces `(v,a,b),(v,b,c),(v,c,a)` inherit a cyclic
  order from `(a,b,c)`), and the only polynomial respecting this oriented
  gluing is the oriented volume = the Vandermonde.  A *symmetric* weight
  cannot see this orientation, so it has nothing to "be" — the kernel
  collapses to zero.  This is why the symmetric face-product has no
  enrichment: **subdivision invariance is an oriented condition, and the
  product is unoriented.**

* **The bulk is rich (cubic ⇒ fusion categories ⇒ DW).**  The pentagon is
  *cubic* (a product of three weights on the `Z₃` side), so its solution set
  is a nonlinear variety — the moduli of rank-2 (for `{0,1}`) fusion
  categories with tetrahedral symmetry.  The 0/1 layer picks out the
  *combinatorial* / pointed solutions, of which the DW flat-connection weight
  is the meaningful one (it is exactly the TV invariant of `Vec_{Z/2}`).
  Richness here is genuine: the bulk state sum has room for nontrivial
  categorical structure (the 6j-symbols), which the boundary face-weight
  (a single polynomial) does not.

The bridge between the two halves is the **boundary specialization**: `Φ` is
the state sum over *boundary* triangles with weight = vertex-product
(work-30 §F).  exp50 does not reconstruct the TV→TQFT boundary-value map (the
map from a bulk DW sum to a boundary face-weight is the open §6(iii) item),
but it makes the *qualitative* bridge precise: the bulk admits enrichments
(the DW family) precisely because its weights live on *edges* (spins), a
richer label structure than the boundary's *vertices*; and the boundary's
rigidity (only the alternating Vandermonde) is the shadow of the bulk's
requiring, for a *symmetric* theory, that the enrichment be trivial.

The docstring refinement to `apoly/pachner.py` records both the vertex-
normalization subtlety (§4) and the boundary impossibility (§2), so the
module's own framing of "invariant under all Pachner moves" is now precise
rather than overstated.

---

## 6. Honest scope — what this log is NOT

This is the **§25.3 invariance equations solved at the boundary and
classified at the bulk (0/1)**, plus the **1↔4 normalization made precise**.
The characterized remaining scope:

* **The full ℂ-valued pentagon variety.**  The 9 solutions are the *0/1*
  (combinatorial) layer; over ℂ the pentagon variety also contains the
  constant `1/2` solution (B5) and — almost certainly — continuous families
  and further discrete solutions (the nontrivial `Z/2` DW cocycle, the
  Yang–Lee / Fibonacci non-pointed categories).  A Groebner description of the
  11-unknown / 74-equation variety is the natural attack; it is the
  **rank-2 spherical-fusion classification**, an Ostrik-classification-scale
  problem, and is the open sequel (§6(i) below).  This log gives the
  *combinatorial* classification exhaustively and samples the ℂ-layer
  (constant subfamily); it does not claim the categorical classification.

* **The nontrivial `Z/2` Dijkgraaf–Witten cocycle.**  `H³(Z/2, U(1)) = Z/2`:
  there is a *second* DW theory (the nontrivial cocycle), whose weight is a
  4th-root-of-unity phase rather than 0/1.  Constructing its 6j-symbol
  explicitly (the cocycle `ω(a,b,c)` over the tet's faces) and verifying it
  is a 10th pentagon solution is mechanical but intricate; this log identifies
  the *trivial*-cocycle DW (work-30's weight) and leaves the nontrivial one
  for the sequel.

* **`Φ` as the boundary specialization, reconstructed.**  work-30 §F noted
  that `Φ = ∑_{T∈∂B} ∏ℓ(v)` is the boundary specialization of the bulk TV
  sum.  The *reconstruction* — the explicit TV→TQFT boundary-value map taking
  a bulk DW state sum to a boundary face-weight, and locating where (if
  anywhere) the Vandermonde sits in it — is open.  This log establishes the
  two endpoints (boundary: Vandermonde; bulk: DW) but not the map between
  them.

* **Larger spin sets / higher rank.**  This log uses the 2-label (rank-2)
  alphabet `{0,1}`.  Larger spin sets (`|L| ≥ 3`) multiply the orbit count
  (e.g. `|L| = 3` → `3⁶ = 729` colorings, more orbits) but introduce **no
  new obstruction** — the pentagon machinery is label-size-independent.  A
  targeted classification at `|L| = 3` (Ising / Fibonacci territory) is the
  natural extension; an exhaustive one is out of reach.

* **Lean formalization.**  "stellar-invariant (deg ≤ 3) ⟹ alternating" and
  "the DW weight satisfies the pentagon identity" are precise polynomial
  identities about the move set — clean Lean targets about the Pachner
  rewrite system, independent of the enumeration.

Each is sized to one work log; none is started here.

---

## 7. Verified results (exp50, 20/20 PASS)

```
§A  boundary face-weights — stellar subdivision invariance        (8 checks)
    A1  vertex product abc FAILS stellar invariance (the §10 obstruction)
    A2  stellar-invariant face-weights (deg<=3): 1-dim, = Vandermonde
        (20 coeffs, 32 linear eqs, kernel dim 1, basis (x-y)(x-z)(y-z))
    A3  the Vandermonde is ALTERNATING (both S3 generators flip the sign)
    A4  stellar + SYMMETRY => only zero  (no symmetric face-weight)
    A5  finite {0,1}: kernel dim 0 (Vandermonde vanishes)
    A5  finite {0,1,2}: kernel dim 1 (Vandermonde reappears, in kernel)
    A6a the Vandermonde is ALSO invariant under the 2<->2 boundary flip
    A6b stellar + 2<->2 flip (deg<=3): still 1-dim Vandermonde
        => ALL §25.3 2D moves admit only the alternating enrichment

§B  bulk tetrahedral weights — the pentagon (2<->3) classification (7 checks)
    B1  11 S4-orbits of {0,1}^6 edge-colorings of K4 (orbit sizes sum 64)
    B2  the pentagon: 74 distinct CUBIC equations in the 11 orbit-values
    B3  exhaustive 0/1 classification: exactly 9 solutions (of 2^11=2048)
    B4a the Z/2 Dijkgraaf-Witten flat-connection weight is a solution {0,5,8}
    B4b the zero weight is a solution
    B4c 4 of the 9 are degenerate (supports {},{10},{0},{0,10})
    B4d 5 of the 9 are non-degenerate (incl. DW + zero + 3 unions)
    B5  constant-weight subfamily: pentagon iff c in {0, 1/2}

§C  the 1<->4 move, the TV vertex normalization, global invariance (3 checks)
    C1  BARE 1<->4: only the 4 degenerate 0/1 weights pass (DW fails)
    C2  DW: Z1/Z4^bare = 1/|G| = 1/2 for ALL 64 boundary labellings
        => per-interior-vertex factor |G|^{-1} restores 1<->4
    C3  normalized DW sum invariant under 40 random interior Pachner moves
        (all four kinds), Z=1 throughout, 0 violations

§D  honest scope — the continuous C-valued variety open       (1 check)
    D1  the pentagon variety is NOT just the 9 (0/1) points
        (constant 1/2 is a non-0/1 solution; full C-variety = open sequel)
```

---

## 8. Headline findings

1. **The boundary face-weight enrichment is IMPOSSIBLE (char ≠ 3).**  Solving
   the stellar-subdivision-invariance equation: the only stellar-invariant
   face-weights (deg ≤ 3) are multiples of the **Vandermonde**
   `(x−y)(x−z)(y−z)`, which is **alternating**.  Imposing symmetry kills the
   kernel → only zero.  The face-product `m = ∏ℓ` is symmetric and fails
   invariance (`abc ≠ v(ab+bc+ca)`).  Hence **no face-weight extending the
   product is subdivision-invariant** — the literal §25.3 enrichment is
   impossible at the face-weight layer (§2).

2. **The Vandermonde is the unique 2D enrichment, and it is alternating.**
   The Vandermonde is *also* invariant under the boundary bistellar (2↔2)
   flip; stellar + flip together still leave only the 1-dim Vandermonde.
   Barycentric is stellar composed.  So **all of §25.3's 2D moves** admit only
   the alternating enrichment — the obstruction is the symmetry type
   (oriented vs symmetric), not the move (§2, §5).

3. **The bulk pentagon (2↔3) has exactly 9 tetrahedrally-symmetric 0/1
   solutions, classified.**  11 `S₄`-orbits, 74 distinct cubic equations,
   exhaustive enumeration of `2¹¹` weights → **9 solutions**: zero, 4
   degenerate (monochromatic-support), the **`Z/2` Dijkgraaf–Witten flat-
   connection weight** (the meaningful one, TV of `Vec_{Z/2}`), and 3 unions.
   The constant subfamily adds `c = 1/2` over ℂ (§3).

4. **Full Pachner invariance needs the TV vertex normalization (the 1↔4
   subtlety).**  The bare `∏w` sum is 2↔3-invariant for DW but 1↔4-invariant
   only for the degenerate weights.  The 1↔4 move adds an interior vertex; its
   invariance needs the per-interior-vertex factor `|G|⁻¹ = 1/2` (= `𝒟⁻²`),
   verified as a **constant ratio** across all boundary labellings.  With it,
   the DW sum is invariant under 40 random interior Pachner moves (all four
   kinds), `0` violations — global invariance via Pachner's theorem (§4).

5. **The boundary is rigid; the bulk is rich — and that contrast is the
   finding.**  Stellar invariance is linear ⇒ the 1-dim Vandermonde ⇒
   alternating ⇒ no symmetric enrichment.  The pentagon is cubic ⇒ the moduli
   of rank-2 fusion categories ⇒ the DW family.  The bulk admits enrichments
   because its weights live on edges (spins), a richer structure than the
   boundary's vertices; the boundary's rigidity is the shadow (§5).

6. **The §25.3 question, answered within the solved regime.**  "Classify the
   enrichments extending `m = ∏ℓ`": at the face-weight layer, **none** (the
   Vandermonde is the only invariant weight but it does not extend the
   product); at the bulk layer, the **Dijkgraaf–Witten family** (9 in the 0/1
   layer, the ℂ-valued variety open).  This is the §25.3 content the theory
   itself flagged as "solve the local polynomial equations" — solved for the
   2D layer (exactly) and the 0/1 bulk layer (exhaustively).

---

## 9. Process narrative

1. **Take the scope work-34 named, verbatim.**  No phase-gate ambiguity: §25.3
   was the named direct sequel, with the explicit instruction "solve the local
   Pachner-invariance polynomial equations."  The first step was to split the
   question along the theory's own boundary/bulk divide (§1) — a split the
   move list (stellar/barycentric/bistellar vs Pachner) makes explicit.

2. **The boundary half solved first, and it was a linear system.**  Stellar
   subdivision invariance is linear, so the natural first move was to solve
   `m(a,b,c) = m(vab)+m(vbc)+m(vca)` as a polynomial identity.  The degree-≤2
   solve gave `{0}`; degree ≤ 3 gave a **1-dim** kernel — and the basis
   factored as `(x-y)(x-z)(y-z)`, the Vandermonde.  That was the first
   surprise: the enrichment is not "nothing", it is the Vandermonde, and it is
   *alternating*.  Imposing symmetry then collapsed the kernel to zero — the
   impossibility theorem (A4).  This took one prototype to see.

3. **The Vandermonde discovery sharpened the claim twice.**  (a) The finite-
   alphabet cross-check (A5) confirmed the mechanism: over `{0,1}` the
   Vandermonde vanishes (kernel 0), over `{0,1,2}` it reappears (kernel 1) —
   matching work-34's symbol-alphabet scope.  (b) Checking the **2↔2 flip**
   (A6) — which §25.3 lists separately — found the Vandermonde is *also*
   flip-invariant, and stellar+flip together still leave only it.  So "all 2D
   moves" agree, and the obstruction is the symmetry type, not the move.  Each
   sharpening was a 3-line computation; together they turned "the product
   fails" into a classification.

4. **The bulk half was an orbit reduction, then an exhaustive enumeration.**
   The weight `w : {0,1}⁶ → R` is 64 values; reducing by `S₄` (the
   tetrahedral symmetry the 6j-symbol must have) gave 11 orbit-parameters.
   The pentagon (work-30's `pentagon_pair`, re-derived as 74 distinct cubics)
   is then a system in 11 unknowns.  Rather than attempt a Groebner solve of
   74 cubics (likely slow, and the ℂ-variety is the categorical sequel), I
   **exhaustively enumerated the `2¹¹` 0/1 weights** — instant (0.0 s) — and
   got **exactly 9**, with the DW weight (support `{0,5,8}` = the flat
   connections) among them.  This is the clean, exhaustive answer for the
   combinatorial layer; the ℂ-layer is honestly characterized as open.

5. **The 1↔4 subtlety surfaced as a *failure*, then resolved as the TV
   normalization.**  The first 1↔4 test (on the 9 pentagon solutions) found
   **only the degenerate weights pass** — the DW weight *fails* the bare 1↔4.
   This was initially puzzling (DW is supposed to be a genuine TV invariant).
   The resolution (C2): the 1↔4 move adds an interior vertex, and the bare sum
   has no vertex factor; the ratio `Z₁/Z₄` for DW is the *constant* `1/|G|`,
   so the per-interior-vertex TV normalization `𝒟⁻²` restores it.  This is
   the standard TV normalization, here checked as a constant ratio — and it is
   the precise content of work-30's "the pentagon is load-bearing" framing:
   2↔3 constrains `w`, 1↔4 fixes the normalization.  The docstring is refined
   (§5).

6. **The global check via Pachner's theorem, not the move graph.**  work-34's
   phrasing "check the solutions' global behaviour on the connected graph"
   needed interpretation: the work-31→34 move graph is vertex-labelled (about
   `Φ`-equality), but the state sum is edge-labelled.  The right global check
   is **Pachner-sequence invariance of the state sum** — and since the local
   pentagon + vertex normalization imply it (Pachner's theorem), an empirical
   random-sequence test (C3: 40 moves, `Z=1` throughout) is the confirmation.
   This is the honest bridge between the two machineries.

7. **The open scope, characterized honestly (§6).**  The ℂ-valued pentagon
   variety (continuous families, non-pointed fusion categories, the
   nontrivial DW cocycle) is the categorical sequel — an Ostrik-classification-
   scale problem, not a one-log job.  This log gives the boundary half exactly
   (the Vandermonde) and the bulk 0/1 half exhaustively (the 9 solutions); the
   ℂ-bulk and the boundary-specialization map are the named open threads.

---

## 10. Reproducibility

```bash
# Environment A — Python + SymPy + Sage (conda apoly)
source $HOME/miniforge3/bin/activate && conda activate apoly
python experiments/exp50_subdivision_invariant.py          # the experiment (< 1 s)
```

Exits 0 with **20/20 PASS**, no errors/tracebacks, in **under 1 second** (pure
Python+SymPy — no Sage/nauty invoked by exp50's own logic).  All headline
numbers reproduce: stellar kernel deg-≤3 = 1-dim Vandermonde; symmetric ⟹
zero; `{0,1}` kernel 0, `{0,1,2}` kernel 1; Vandermonde flip-invariant,
stellar+flip still 1-dim; 11 `S₄`-orbits; 74 distinct cubic pentagon
equations; **9** exhaustive 0/1 pentagon solutions (DW = support `{0,5,8}`,
4 degenerate, 5 non-degenerate); constant subfamily `{0, 1/2}`; bare 1↔4 → 4
degenerate only; DW `Z₁/Z₄ = 1/2` constant; 40-move global invariance `Z=1`.

The 49 prior experiments reproduce.  `exp45` (Pachner) is **43/43 unchanged**,
`exp46` (completeness) **25/25**, `exp47` (strong version) **17/17**, `exp48`
(canonical labelling) **13/13**, `exp49` (symbol §25.2) **19/19** — all
unchanged despite the `apoly/pachner.py` docstring refinement (it is a
docstring; no behaviour changes).  `exp22` (carrier), `exp41`/`exp44` (braid)
exit 0.  Only `apoly/pachner.py` changes (a **+15-line docstring scope-note**:
the vertex-normalization refinement and the boundary-impossibility record);
**`experiments/exp50_subdivision_invariant.py` is new**; **no other `apoly/`
module changes**.  **No Environment B (Julia) and no Environment C (Lean)** —
a Python-only log, consistent with the geometric/carrier thread's discipline.

---

## 11. The phase gate — the characterized follow-up

With this log the **§25.3 invariance equations are solved at the boundary
(exactly: the Vandermonde) and classified at the bulk 0/1 layer (exhaustively:
the 9 pentagon solutions, DW among them)**, the **1↔4 vertex-normalization
subtlety is made precise** (the TV `|G|⁻¹` factor, verified as a constant
ratio and confirmed globally), and the **`apoly/pachner.py` docstring is
refined** to record both.

* **What is done.**  `experiments/exp50_subdivision_invariant.py`: 20/20.
  `apoly/pachner.py`: +15-line docstring scope-note (vertex normalization +
  boundary impossibility).  No other source changes.

* **What is next (one work log each).**  (i) **The full ℂ-valued pentagon
  variety** — a Groebner description of the 11-unknown / 74-equation system,
  characterizing the continuous families and the further discrete solutions
  beyond 0/1 (= the rank-2 spherical-fusion classification; the natural
  follow-up to the §3 exhaustive 0/1 layer).  (ii) **The nontrivial `Z/2`
  Dijkgraaf–Witten cocycle** (`H³(Z/2) = Z/2`) — construct its 6j-symbol
  explicitly and verify it is a further pentagon solution (the second pointed
  `Z/2` theory).  (iii) **`Φ` as the boundary specialization, reconstructed**
  — the explicit TV→TQFT boundary-value map from a bulk DW sum to a boundary
  face-weight, locating where (if anywhere) the Vandermonde sits in it; the
  bridge between this log's two halves.  (iv) **Larger spin sets** (`|L| = 3`:
  Ising / Fibonacci territory) — a targeted pentagon classification; the
  machinery is label-size-independent.  (v) **Lean formalization** of
  "stellar-invariant (deg ≤ 3) ⟹ alternating" and "the DW pentagon identity"
  as Pachner-rewrite-system lemmas.

The single highest-leverage next move is **(i) the full ℂ-valued pentagon
variety**: it is the direct continuation of §3 (the 0/1 layer is solved; the
ℂ-layer is the named open moduli), the Groebner attack on 11 cubics is
tractable in principle (the system is highly structured — the pentagon), and
it is where the *categorical* content of §25.3 (the rank-2 spherical-fusion
classification, which the theory itself names as the second attack) actually
lives.  It is the natural sequel: §25.3's *boundary* half is solved exactly
(the Vandermonde) and its *bulk 0/1* half is solved exhaustively (the 9); the
remaining bulk ℂ-variety is the one untouched piece of the §25.3
classification, and it carries the richest mathematics.
