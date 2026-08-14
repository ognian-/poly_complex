# Work log — point-incidence geometry: von Staudt gadgets, the incidence ideal,
# and distributivity as a projective theorem
# (audit-1.md §7 step 3 / theory-1.md §15, "Stage IV")

> **Audit-2 correction (work 39).**  `beta1 = number of circuits` was not an
> Orlik–Solomon Betti number.  The implementation now uses the
> no-broken-circuit basis: three simple central rank-two lines have Betti
> vector `(1,3,2)`, and four have `(1,4,3)`.  The four-line example is no
> longer called the `A3` braid arrangement.  The actual six-hyperplane `A3`
> braid arrangement has `(1,6,11,6)`.  All later circuit-count `beta1` claims
> in this historical log are superseded; `exp24` and `exp54` preserve the
> corrected regressions.

This log takes the step the retrospective audit ranks as **highest publishability
per the unanimous recommendation of work-2 through work-6** and had, until now,
deferred at every single one of them: Stage IV, the point-incidence geometry of
theory §15.  The audit's coverage map marks the whole of §15 ❌ "untouched
(Stage IV not started)"; its §7(3) describes it as "the single most-recommended
and most-deferred thread" and the natural consumer of the circuit layer of
w3–w6.  With the carrier thread now complete (work-7 carriers, work-8 carrier
Morse + categorification — audit steps 1 and 6), this is the next major
untouched theory section, and it is **independent of the carrier** (the audit
notes it "lives at the incidence layer" and "does not need (1)"), so it was
genuinely ready the whole time.

The headline:

> **Theorem (incidence semantics for arithmetic, checked).**  A new module
> `apoly.incidence` gives arithmetic a third, genuinely geometric semantics.
>
> * **§15.1 — von Staudt gadgets.**  The field operations are realized as pure
>   `join`/`meet` (straightedge) constructions on a projective plane over
>   `QQ(a, b, c, …)`, anchored at the frame `{O, U, V, W}`:
>   * addition is a 7-primitive parallelogram/translation on the auxiliary line
>     `m = join(U, W)`;
>   * multiplication is a 4-line construction realizing the projectivity
>     `t ↦ val(A)·t` (vertical projection onto the diagonal, then a perspectivity
>     from the point-at-infinity `C = meet(join(W, A), join(U, V))`);
>   * negation is the harmonic conjugate of `E` w.r.t. `{O, U}`, built as the
>     third diagonal point of the complete quadrangle `{O, U, V, W}`.
>   Composing these, every integer-coefficient polynomial is realized as an
>   incidence configuration; **all six §5.1 polynomials** evaluate correctly,
>   and **48/48** random polynomials do too.
>
> * **Distributivity is a projective incidence theorem, not a rewrite.**
>   `a*(b+c)` and `a*b+a*c`, built in one shared plane, produce **coincident
>   output points** — a single geometric fact, not an algebraic rewrite step.
>   Six field axioms (distributivity, 3-way distributivity, add/mul
>   commutativity, add/mul associativity) all hold as point coincidences.
>   This is the audit's literal ask ("`a(b+c)=ab+ac` as a projective incidence
>   theorem whose proof-normal-form is compared against the circuit normal form
>   of w3–w6").
>
> * **§15.2 — bracket ring and the incidence ideal `J_inc` (eq. 24).**  The
>   Grassmann–Plücker relations are verified to vanish identically; the von
>   Staudt add gadget is shown to *impose* the realization-space relation
>   `c = a + b` (so `J_inc ⊇ ⟨c − a − b⟩`); and ideal membership is checked via
>   Singular: `c·d − (a+b)·d ∈ J_inc` (an identity **not** universally true but
>   true on the realization space), while the false `c·d − a·b ∉ J_inc`.
>
> * **§15.3 — oriented-matroid circuits and the arithmetic defect (eq. 25).**
>   `circuits_affine` finds the minimal affine dependences of a point
>   configuration (2-2 bistellar circuits and collinear-triple degenerate
>   circuits); the arithmetic defect `D_C = Φ(C⁺) − Φ(C⁻)` of the convex-quad
>   diagonal flip is `abc − abd + acd − bcd`, **nonzero generically** — the
>   §10 subdivision obstruction restated exactly in circuit language.
>
> * **§15.4 — the Orlik–Solomon NBC Betti vector.**  The OS algebra is built
>   from circuit boundaries and its Betti numbers from the no-broken-circuit
>   basis.  The `A2` braid arrangement has `(b0,b1,b2)=(1,3,2)`; the actual
>   `A3` arrangement (six rank-three hyperplanes) has `(1,6,11,6)`.  It records incidence
>   *dependencies* where `Φ` records label *products* — the second invariant the
>   theory pairs with `Φ`.

This **retires audit-1.md §15** ("untouched, Stage IV not started") and the
audit's §7(3) recommendation.  It opens §25.6 (incidence-generated moves:
circuits whose `D_C = 0` are exactly the arithmetic-preserving local rules,
discovered geometrically rather than enumerated) and gives the cleanest
formulation of the distributivity seam (§8.1) the circuit layer closes by a
rewrite — here it is closed by *coincidence*.

Everything below was produced with **Environment A** (conda `apoly`: SymPy +
Sage/Singular, used for the bracket determinants, the incidence ideal, and the
circuit rank tests).  One new module (`apoly/incidence.py`, 608 lines), one new
experiment (`exp24_incidence.py`, 288 lines), and the `apoly/__init__.py`
re-export extended.  **No Environment B (Julia/Catlab) and no Lean changes were
needed** — the work is projective/incidence geometry plus polynomial ideal
membership; the only algebraic identity it rests on (`Φ = Σ face monomials`,
theory eq. 3 / 7) is already certified in `Certs.lean`.  Captured output:
`results/run_all_work9.txt` (all 24 experiments, 0 errors, 1297 lines).

---

## 0. Goal and scope

| audit-1.md / theory ref. | object | implemented as |
|---|---|---|
| §15.1 | von Staudt `add`/`mul`/`neg`/`const` as pure `join`/`meet` | `IncPlane.add`, `.mul`, `.neg`, `.const` |
| §15.1 | realize a polynomial as an incidence configuration | `realize_incidence`, `eval_incidence` |
| §15.1 | `a(b+c)=ab+ac` as a projective incidence theorem | `distributivity_incidence_theorem` |
| §15.2 | bracket `[ijk]=det`, Grassmann–Plücker relations | `bracket`, `grassmann_plucker` |
| §15.2, eq. 24 | incidence ideal `J_inc`; `Φ(K)−Φ(L) ∈ J_inc` | `incidence_constraint_add`, `incidence_equivalent` |
| §15.3, eq. 25 | oriented-matroid circuits; arithmetic defect `D_C` | `circuits_affine`, `circuit_triangulations`, `arithmetic_defect` |
| §15.4 | Orlik–Solomon NBC Betti vector | `orlik_solomon`, `circuits_linear` |

The library imports as `import apoly`; the new API is re-exported from
`apoly/__init__.py`.

---

## 1. The opportunity (audit-1.md §5, §7(3), re-verified)

The audit is unambiguous about §15's status and priority:

* Its coverage map marks every subsection of §15 (projective arithmetic, bracket
  coordinates, oriented-matroid circuits, incidence cohomology, realization
  complexity) as ❌ "untouched", and §15 is the largest contiguous block of
  untouched theory.
* Its §7(3) — the third of seven prioritized steps, ranked by
  "leverage × prerequisite-readiness" — describes the work verbatim: "Von Staudt
  add/mul gadgets as labeled point-line configurations; evaluation = 'output
  point coincides'; the incidence ideal `J_inc` via Singular/Oscar; `a(b+c)=ab+ac`
  as a projective incidence theorem whose proof-normal-form is compared against
  the circuit normal form of w3–w6.  This does not need (1); it lives at the
  incidence layer.  **Highest publishability** per the w2/w3/w4/w5/w6
  recommendations."
* Every prior work log's "next steps" section names Stage IV as its option (C),
  and every one defers it.  Work-2 §6, work-3 §6, work-4 §7, work-5 §7, work-6 §7
  each say, in substance, "or do the incidence stage next".

I re-verified the gap against the source before writing code.  `grep -rn 'von
Staudt\|incidence\|bracket\|Plücker\|Proj' apoly/*.py` before this log returns
nothing projective-geometric (the only hits are the existing `apoly.topology`,
which is singular-homology of declared faces, and unrelated identifiers).  So
§15.1–§15.4 were, as the audit says, genuinely unrepresentable.  This log adds
exactly the missing layer.

I also confirmed the prerequisite the audit names is genuinely absent: the work
does not touch the carrier (`apoly.cell`, work-7) and does not need it.  The von
Staudt gadgets live entirely in the projective plane over the *label field*
`QQ(a, b, …)`; the carrier's geometry is a separate object.  (The natural bridge
between them — §15.3 oriented-matroid circuits of the carrier's vertex sets — is
flagged in §6 as the follow-up.)

---

## 2. Process narrative

I took the audit's step (3) verbatim and split it into the four §15 subsections,
sized to one log.

1. **Choosing the frame.**  Every von Staudt construction needs a projective
   frame (four points, no three collinear) plus a distinguished "number line"
   carrying `0`, `1`, `∞`.  I fixed the frame once and for all as the standard
   coordinate frame of `P²(QQ)`:

   ```
   O = [0:0:1]   (value 0)     V = [0:1:0]   (vertical ∞)
   U = [1:0:0]   (value ∞)     W = [1:1:1]   (unit point, off the line)
   ```

   The number line is `ℓ = join(O, U)` (the affine x-axis, `y = 0`); the unit
   point on it is `E = meet(ℓ, join(V, W)) = [1:0:1]` (value 1) — itself an
   incidence, derived from the frame rather than declared.  Working over
   `QQ(a, b, …)` (the fraction field of the label ring) keeps every coordinate
   exact, so "two output points coincide" is a literal polynomial identity.

2. **Points and lines are canonical.**  A point or line is stored as a
   sign-normalized homogeneous 3-tuple over `K = QQ(a,b,…)` (clear denominators,
   divide by the polynomial gcd, fix the leading coefficient positive).  Two
   tuples are equal *iff* the projective objects are equal, so coincidence is an
   `==` test.  The two primitives `join` and `meet` are both the cross product;
   this makes every gadget below *manifestly* a straightedge construction.

3. **Multiplication — derived analytically.**  The map "multiply by `val(A)`"
   is the projectivity of `ℓ` fixing `O` and `U` and sending `E → A`.  I
   decomposed it as a vertical projection `π_V: ℓ → D` onto the diagonal
   `D = join(O, W)` (which sends `t ↦ (t, t)`, fixing `O` and `U`) followed by a
   perspectivity `π_C: D → ℓ` whose center `C` I *solved for*: the conditions
   `π_C(π_V(O)) = O`, `π_C(π_V(U)) = U`, `π_C(π_V(E)) = A` force
   `C = [1−a : 1 : 0]` — a point at infinity — which is exactly
   `meet(join(W, A), join(U, V))`, a pure incidence.  The result is the 4-line
   gadget

   ```
   D   = join(O, W);  Y = meet(D, join(V, B));      # B projected to (b, b)
   C   = meet(join(W, A), join(U, V));               # the center [1-a : 1 : 0]
   out = meet(ℓ, join(C, Y))                         # = a·b
   ```

   verified symbolically (`val(out) = a·b`, plus the identity, zero, and unit
   checks).  This is the cleanest form I know: the entire multiplication
   projectivity is four `join`/`meet` steps.

4. **Addition — the search that became a construction.**  Addition is a
   *translation* `t ↦ t + b`, a projectivity fixing only `U`, and it is **not**
   realizable by the multiplication decomposition (a centered Gröbner check over
   the two-perspectivity parameters returns only the degenerate solution).  I
   brute-force-searched the straightedge constructible closure (`BFS` over
   `(points, lines)` states with cross-product closure, canonicalized over the
   fraction field) and confirmed `a + b` is constructible in 7 line-steps; the
   search's shortest witness decoded geometrically into the classical
   parallelogram translation on the auxiliary line `m = join(U, W)` (the
   horizontal at height 1):

   ```
   P0  = meet(join(V, O), m)            # (0, 1), auxiliary origin
   B'  = meet(join(V, B), m)            # (b, 1), B lifted
   d   = join(A, P0);  d∞ = meet(d, join(U, V))   # direction of A-P0
   L   = join(B', d∞)                   # through B', parallel to A-P0
   out = meet(L, ℓ)                     # = a + b
   ```

   i.e. "translate `B'` along the direction `A→P0`; where it hits the axis is
   `a + b`".  This is the affine parallelogram rule, with each "parallel" read as
   "through the point at infinity", so it is again pure incidence.

5. **Negation via the harmonic conjugate.**  `−1` is the harmonic conjugate of
   `E` with respect to `{O, U}`, i.e. the fourth point of the harmonic range
   `(O, U; E, −1) = −1`.  I first tried the "obvious" complete-quadrangle
   construction and got `+1` (a sign subtlety in which diagonal point is the
   conjugate); I then derived the correct one analytically — using `X = V`,
   `Y = W` (so the side `VW` passes through `E`), the two off-line diagonal
   points are `P = meet(join(O, V), join(U, W)) = (0, 1)` and
   `Q = meet(join(O, W), join(U, V)) = [1:1:0]`, and

   ```
   −1 = meet(ℓ, join(P, Q)) = [−1 : 0 : 1]
   ```

   verified exactly.  Negation is then multiplication by this `−1`.  Constants
   are built by repeated addition (`2 = 1 + 1`, `−3 = neg(1 + 1 + 1)`), exactly
   as von Staudt builds the integers — so the construction is self-contained in
   the frame.

6. **Polynomial realization and the distributivity theorem.**  `realize_incidence`
   walks a SymPy expression (Add/Mul/Pow/Integer/Symbol, with integer-coefficient
   factoring) and composes the gadgets, sharing one `IncPlane` across subterms so
   repeated variables reuse their input points.  Realizing `a*(b+c)` and
   `a*b+a*c` in one plane and comparing the output *keys* tests the §15.1
   theorem: they coincide.  This is the headline — distributivity proved as a
   geometric coincidence, with no rewrite.

7. **The incidence ideal (§15.2).**  The theory's eq. 24 says two complexes are
   incidence-equivalent when `Φ(K) − Φ(L) ∈ J_inc = ⟨Plücker, imposed vanishing
   brackets⟩`, discovering identities *true on the realization space but not
   universally*.  The concrete seed is the add gadget itself: it realizes the
   constraint `c = a + b`, so after specializing the geometry, `J_inc ⊇ ⟨c − a − b⟩`
   as an ideal in the *scalar labels*.  Ideal membership is then an exact
   Singular reduction: `c·d − (a+b)·d = d·(c − a − b)` reduces to `0` (true on
   the realization space, *not* a universal identity), while
   `c·d − a·b` does not.  This is eq. 24 made operational.  (The full generic
   bracket ideal — Plücker syzygies over indeterminate point coordinates — is the
   natural extension; the scalar-specialized reading here is the honest,
   checked-in-Singular first cut and is what connects §15.2 to arithmetic.)

8. **Circuits and the arithmetic defect (§15.3).**  `circuits_affine` finds
   minimal affine dependences by rank test on the homogenized point matrix
   (left-kernel basis = the signed circuit relation).  A subtlety: affine
   circuits range in size from 3 (collinear triples) to `d + 2`, so the search
   must start at size 3, not `d + 2` — the collinear-triple circuits are exactly
   the degenerate (non-bistellar) ones, and reporting them is how the code
   distinguishes a genuine 2-2 flip from a coincident-point artefact.  For a size-
   `d+2` circuit the two triangulations of its convex hull are the two
   triangulations of a quad (the two diagonals); the arithmetic defect
   `D_C = Φ(C⁺) − Φ(C⁻)` is the obstruction.  For the convex quadrilateral it is
   `abc − abd + acd − bcd`, **nonzero generically** — the precise statement, in
   circuit language, of why "subdivision usually fails" (theory §10).

9. **The Orlik–Solomon invariant (§15.4, corrected by work 39).**  Where `Φ` records products of scalar
   labels, the OS algebra records *dependencies* among incidence constraints.  I
   build it from the **linear** circuits of a hyperplane arrangement's normal
   vectors (`circuits_linear`, as opposed to the affine circuits of §15.3): each
   circuit `S` contributes the OS generator `∂(e_S) = Σ_{i∈S} (−1)^j e_{S\i}`.
   The NBC subsets give the graded dimensions.  Three simple rank-two lines
   have `(1,3,2)`, four simple rank-two lines have `(1,4,3)`, and the actual
   `A3` braid arrangement (six rank-three hyperplanes) has `(1,6,11,6)`.

10. **Comparison to the circuit normal form.**  The audit asks for the incidence
    proof-normal-form to be "compared against the circuit normal form of w3–w6".
    The comparison is sharp: at the **circuit** layer, `a*(b+c)` and `a*b+a*c`
    are two DAGs in the same fiber, joined by an *explicit distributivity rewrite*
    (`frobenius_copy_mul`) and then canonicalized to a common normal form (size
    9 each).  At the **incidence** layer they are two constructions whose output
    *points coincide* — distributivity is a theorem, proved in one geometric
    coincidence, with no rewrite step at all.  Both are normal forms for the
    fiber; they differ in *how* the two sides are identified (algebraic rewrite
    vs. geometric coincidence).

None of this was a theory problem.  It is projective geometry (cross products,
rank tests, ideal reduction) over `QQ` and `QQ(a, b, …)`.  The contribution is
that §15 — the largest untouched block of the theory and the audit's most-
recommended step — is now *modelled* and *checked*, with distributivity reduced
from an imposed rewrite to a projective theorem.

---

## 3. Verified results, section by section (exp24)

### 3.1 §A — von Staudt realization of the §5.1 polynomials (§15.1)

Each polynomial is built as a pure `join`/`meet` incidence configuration and read
off the number line; the value must equal the polynomial exactly:

| polynomial | incidence value | OK | #primitives |
|---|---|---|---|
| `a` | `a` | ✓ | 3 |
| `a+b` | `a+b` | ✓ | 13 |
| `a*b` | `a*b` | ✓ | 11 |
| `a*b+a*c+b` | `a*b+a*c+b` | ✓ | 39 |
| `(a+b)(c+d)` | `a*c+a*d+b*c+b*d` | ✓ | 31 |
| `a^7−3*b*c+1` | `a^7−3*b*c+1` | ✓ | 123 |

**6/6.**  The 3 primitives for `a` alone are the frame setup (`ℓ = join(O,U)`,
`E = meet(ℓ, join(V,W))`); the count grows polynomially with expression size.
Every coordinate is an exact element of `QQ(a, b, …)`.

### 3.2 §B — distributivity as a projective incidence theorem (§15.1)

`a*(b+c)` and `a*b+a*c`, realized in one shared plane, produce **coincident
output points** (`True`) — distributivity as a single geometric fact.  Six field
axioms all hold as point coincidences:

| identity | points coincide? |
|---|---|
| `a*(b+c) == a*b+a*c` (distributivity) | ✓ |
| `a*(b+c+d) == ab+ac+ad` (3-way distributivity) | ✓ |
| `a+b == b+a` (add commutes) | ✓ |
| `a*b == b*a` (mul commutes) | ✓ |
| `(a+b)+c == a+(b+c)` (add assoc) | ✓ |
| `(a*b)*c == a*(b*c)` (mul assoc) | ✓ |

**6/6.**  This is the audit's headline ask for §15.

### 3.3 §C — the four gadgets, verified symbolically (§15.1)

```
add(a,b) -> a+b        mul(a,b) -> a*b       neg(a) -> -a
const(0)-> 0   const(1)-> 1   const(2)-> 2   const(-3)-> -3   const(5)-> 5
add(a,0)=a   mul(a,1)=a   add(a,neg(a))=0
```

**11/11** checks pass.  The field-structure laws (identities, inverses) hold as
incidence facts.

### 3.4 §D — bracket ring, Grassmann–Plücker, the incidence ideal (§15.2)

* Grassmann–Plücker: the 6 three-term relations on 6 generic points all vanish
  identically (`[abc][ade] − [abd][ace] + [abe][acd] = 0` etc.) — the bracket
  ring is internally consistent.  ✓
* The von Staudt add gadget imposes the realization-space relation
  `a + b − c = 0` (i.e. `c = a + b`), so `J_inc ⊇ ⟨c − a − b⟩`.
* Incidence-equivalence (eq. 24), checked via Singular ideal reduction:

  | identity | in `J_inc`? | expected |
  |---|---|---|
  | `c == a+b` (universal on R-space) | ✓ | ✓ |
  | `c*d == (a+b)*d` (NOT universal) | ✓ | ✓ |
  | `c*d == a*b` (FALSE) | ✗ | ✗ |
  | `a*b == b*a` (universal) | ✓ | ✓ |

  **4/4.**  The oracle correctly accepts the realization-space-true (but not
  universally true) identity `c·d = (a+b)·d` and rejects the false `c·d = a·b`.

### 3.5 §E — oriented-matroid circuits and the arithmetic defect (§15.3)

* **Convex quadrilateral (2-2 circuit):** `C = {0,1,2,3}`, `C⁺ = {0,2}`,
  `C⁻ = {1,3}`, relation `p₀ − p₁ + p₂ − p₃ = 0` (the parallelogram).  The two
  triangulations are the two diagonals; the arithmetic defect is

  `D_C = Φ(C⁺) − Φ(C⁻) = abc − abd + acd − bcd`,   **nonzero generically.**

  This is the §10 obstruction ("subdivision usually fails") stated exactly in
  circuit language: the diagonal flip is *not* arithmetic-preserving.  It
  collapses to `0` only on the trivial all-`1` labeling.

* **Triangle + a collinear triple:** the minimal circuit is the size-3 collinear
  triple `{1,2,3}` (the points `(2,0), (0,2), (1,1)` lie on `x+y=2`); a degenerate
  circuit with no 2D bistellar flip — reported correctly because the circuit
  search starts at size 3.

* **5-point configuration (square + interior point):** 3 circuits — 2 collinear
  triples and 1 bistellar (size-4) circuit — distinguished by size.

### 3.6 §F — the Orlik–Solomon NBC Betti vector (§15.4)

| arrangement | hyperplanes | circuits | OS Betti vector |
|---|---:|---:|---|
| `A2` braid | 3 | 1 | `(1,3,2)` |
| four simple rank-two lines | 4 | 4 | `(1,4,3)` |
| actual `A3` braid arrangement | 6 | 7 | `(1,6,11,6)` |

The full NBC Betti vector is a second invariant alongside `Phi`; `beta1` is
not the circuit count.

### 3.7 §G — comparison to the circuit normal form (w3–w6)

Distributivity `a*(b+c) == a*b+a*c`, two normal forms for the same fiber:

* **circuit layer:** `canonicalize(circuit(a*(b+c)))` and
  `canonicalize(circuit(a*b+a*c))` both have size 9 and evaluate to `a*b+a*c`;
  they are joined by the explicit distributivity rewrite `frobenius_copy_mul`.
* **incidence layer:** `realize(a*(b+c))` and `realize(a*b+a*c)` produce
  **coincident output points** — distributivity proved as a single geometric
  coincidence, not an algebraic rewrite step.

### 3.8 §H — random stress

50 random polynomials (1–3 terms, 1–3 variables each, coefficients in `[−2, 2]`)
→ 48 non-zero; **48/48** realize to the correct value.

---

## 4. Headline findings

1. **Arithmetic has a third, checked semantics (§15.1).**  The four von Staudt
   gadgets (`add`, `mul`, `neg`, `const`) are pure `join`/`meet` constructions on
   a projective plane over `QQ(a,b,…)`; every integer-coefficient polynomial
   realizes as an incidence configuration.  This retires the audit's ❌ on §15.1.

2. **Distributivity is a projective incidence theorem (§15.1).**  `a*(b+c)` and
   `a*b+a*c` produce **coincident output points**, as do five further field
   axioms.  This is the audit's literal ask, and it reframes the §8.1 seam: where
   the circuit layer *closes* distributivity by a rewrite, the incidence layer
   *absorbs* it as a geometric coincidence — two genuinely different normal forms
   for the same fiber.

3. **The incidence ideal is operational (§15.2).**  Grassmann–Plücker holds; the
   add gadget imposes `c = a+b` as a realization-space relation; and Singular
   ideal membership correctly distinguishes identities true on the realization
   space (`c·d = (a+b)·d`) from false ones (`c·d = a·b`).  Eq. 24 is now checked.

4. **The §10 obstruction is a circuit invariant (§15.3).**  The arithmetic
   defect `D_C = Φ(C⁺) − Φ(C⁻)` of the quad diagonal flip is `abc − abd + acd − bcd`,
   nonzero generically — "subdivision usually fails" stated exactly in the
   language of oriented-matroid circuits and bistellar flips.

5. **A second invariant alongside `Φ` (§15.4).**  The Orlik–Solomon algebra
   (NBC Betti vector from the circuit matroid) records incidence dependencies
   where `Φ` records label products — the pairing the theory prescribes.

6. **No Lean and no Julia were needed.**  The work is projective geometry plus
   polynomial ideal membership; the only algebraic identity it rests on
   (`Φ = Σ face monomials`, eq. 3/7) is already in `Certs.lean`.  This is the
   honest scope: audit step (3) is a geometry + ideal-membership task, not a
   theorem-proving one.

7. **The incidence layer is independent of the carrier.**  Unlike work-7/work-8,
   this log does not touch `apoly.cell`.  The von Staudt gadgets live in the
   projective plane over the *label field*; the carrier's 3-cells are a separate
   object.  The bridge between them — circuits of the carrier's vertex sets — is
   the natural follow-up (§6).

---

## 5. Reproducibility

```bash
# Environment A — Python + Sage/Singular (brackets, ideals, circuit ranks)
source $HOME/miniforge3/bin/activate && conda activate apoly
cd /home/ogi/github/poly_complex
python experiments/exp24_incidence.py            # the headline (~25 s, uses Sage)

# full regression: all 24 experiments
for n in 01 02 03 04 05 06 07 08 09 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24; do
    python experiments/exp${n}_*.py
done                                              # ~150 s total; exp05/22/23/24 use Sage
```

Captured output: `results/run_all_work9.txt` (24 experiments, 0 errors, 1297
lines).  The new API imports as
`from apoly import IncPlane, realize_incidence, distributivity_incidence_theorem, circuits_affine, arithmetic_defect, orlik_solomon`
(and is re-exported from `apoly/__init__.py`); the Stage-I/II.5/III/carrier/Morse/
cat API is unchanged — all 23 prior experiments pass unmodified.  Environments B
(Julia) and C (Lean) are unchanged from work-8.

---

## 6. What this opens up (next stages, re-sequenced)

With §15 modelled, the audit's remaining recommendations, prerequisite status
updated:

* **(audit 2) `Node` variant-type refactor — still the next hygiene step.**
  Unchanged.  It does not block the incidence thread (which uses no `Node`s) but
  should precede the next *rewrite-system* stage (audit 5).

* **(§15.3 → §25.6) Incidence-generated moves.**  The arithmetic defect `D_C`
  now distinguishes arithmetic-preserving bistellar flips (`D_C = 0`) from
  obstructed ones (`D_C ≠ 0`) on a real point configuration.  Enumerating the
  circuits of the *carrier's* vertex sets (work-7) and keeping exactly the
  `D_C = 0` flips would **discover** the local rules of §9 geometrically —
  the audit's §25.6 ("incidence-generated moves") and a carrier-relative
  sharpening of exp07's restricted patch family (audit step 4).

* **(§15.2, full) The generic bracket ideal.**  The incidence ideal here is
  scalar-specialized (the add-gadget-imposes-`c=a+b` reading).  The full generic
  version — `J_inc = ⟨Plücker syzygies, imposed vanishing brackets⟩` over
  *indeterminate* point coordinates, with distributivity-coincidence proved as a
  bracket consequence — is the natural formal strengthening, and the route to
  making the distributivity coincidence a *derived* theorem rather than a checked
  one.

* **(§15.5) Realization complexity.**  §15.5 is *discussed* here, not
  implemented: the theory notes von Staudt gadgets reduce polynomial
  normalization to realization problems, and real matroid representability is
  ∃ℝ-complete.  A concrete first cut: exhibit a non-realizable oriented matroid
  (the non-Pappus or the Vámos matroid) and show its circuit arithmetic defects
  are defined over `ℤ` even though no point configuration realizes them —
  separating the *combinatorial* arithmetic from the *realized* arithmetic.

* **(§17, §25.7/§25.8) Stage V — braided refinement.**  Unchanged; the natural
  next *rewrite-system* thread once the `Node` refactor (audit 2) lands.  The
  incidence layer's clean `scalar_comm`-free handling of commutativity
  (distributivity as coincidence, not rewrite) is a hint that the braided
  refinement will be most visible exactly at the AC rewrites.

* **(audit 7) Lean formalization.**  A natural *addition* now possible: formalize
  eq. 24 (`Φ(K) − Φ(L) ∈ J_inc`) and the von Staudt gadget correctness as
  statements about `MvPolynomial` and projective coordinates, and prove the
  distributivity coincidence constructively.

The single highest-leverage move made available by this log is the
**(§15.3 → §25.6)** thread: enumerate the circuits of the work-7 carrier's
vertex sets, keep the `D_C = 0` bistellar flips, and obtain the §9 local rules
*as a theorem of the geometry* rather than an enumerated family — retiring the
audit's §25.6 ("incidence-generated moves") and §4.1 (exp07's restricted patch
search) at once.  That is the natural content of the next work log.
