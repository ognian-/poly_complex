# Work log — carrier Morse theory and the categorification of Φ
# (audit-1.md §7 step 6 / theory-1.md §21.1–§21.4, §25.9)

> **Audit-2 correction (work 39).**  The carrier Morse transfer remains a
> separate checked result.  The object historically called `CatPhi` has zero
> differential and records the chosen signed face presentation.  Although
> `chi(CatPhi)=Phi`, opposite-sign generator insertion/cancellation preserves
> `Phi` and can change its homology.  It is therefore presentation-level
> graded data, not a move-invariant categorification.  The work-46 stage is
> assigned to construct the missing chain maps and homotopies for a specified
> move family.  All later
> claims in this historical log that it already answers §25.9 are superseded.

This log takes the next step the retrospective audit ranks as **highest
leverage now that the carrier exists**.  Work-7.md built the geometric carrier
(`apoly.cell`) — explicit cone 3-cells, an incidence-derived boundary, checked
PL-3-ball predicates — and ended by naming, verbatim, the natural content of the
next log:

> The single highest-leverage move made available by this log is **(audit 6)**:
> carrier Morse theory and the Khovanov-style categorification `C(K)` with
> `χ(C(K)) = Φ(K)` (§25.9) can now be stated on a real cell complex rather than
> a flat face list.  That is the natural content of the next work log.

Audit-1.md §7(6) is exactly "Carrier Morse (§21.1–21.4) and categorification
(§25.9) [needs (1)]", and (1) is now done.  This log takes that step.  The
headline:

> **Theorem (carrier Morse + categorification, checked).**  Two new modules
> lift the homological half of the theory onto the work-7 carrier.
>
> * `apoly.morse` — a **discrete Morse matching** (acyclic, greedy on the
>   carrier Hasse diagram) reduces the cellular chain complex `C_*(∂K)` to a
>   much smaller critical complex `M_*(∂K)` with the same homotopy type
>   (`H(M)=H(C)=H(S²)`, χ preserved).  The **algebraic Morse transfer** of the
>   arithmetic cocycle (theory eq. 37) is then **verified exactly**:
>
>       ⟨μ_M, z_M⟩ = ⟨μ, z⟩ = Φ(K),
>
>   where `μ ∈ C²(∂K; ℤ[X])` is the face-value decoration, `z = [S]` the
>   fundamental cycle, and `μ_M, z_M` their images on the critical complex.
>   **Relative** reduction (§21.2) freezes the active semantic faces so Φ is
>   *visibly* unchanged; **unrestricted** reduction drives a surviving critical
>   2-cell to carry an arbitrary **polynomial** weight (§21.4) — e.g. for
>   `a+b` the entire boundary `∂K` (10 faces) reduces to **one** critical face
>   carrying `μ_M = a+b`.
>
> * `apoly.cat` — a **categorification** `CatPhi(K)` of Φ (§25.9): a multigraded
>   face-resolution complex (chain complex, `d=0`) whose multigraded Euler
>   characteristic is *exactly* Φ.  Its multigraded Betti table refines Φ, and
>   **distinguishes carriers with equal Φ but different face decompositions**
>   (e.g. `2·ab` realized as 2 faces vs as 3+1 faces) — §25.9's distinguishing
>   question, answered positively.
>
> All of this is **checked**: eq. 37 holds symbolically on every §5.1
> polynomial; `H(M)=H(C)` and `χ(CatPhi)=Φ` hold on every §5.1 polynomial and
> on **50/50** random carriers.

This **retires audit-1.md §21.1–§21.4** (carrier Morse theory — "only the
rewrite-complex reading was gestured at") and makes a first, checked cut at
**§25.9** (categorification — "untouched").  It is the most direct consumer of
the work-7 carrier: both modules read the carrier's derived boundary and vertex
labels and produce objects that were *unrepresentable* in the Stage-I flat
face-list model.

Everything below was produced with **Environment A** (conda `apoly`: SymPy +
Sage, used for the cellular chain complexes and homology).  Two new modules
(`apoly/morse.py`, 594 lines; `apoly/cat.py`, 279 lines), one new experiment
(`exp23_morse.py`, 284 lines), and the `apoly/__init__.py` re-export extended.
**No Environment B (Julia/Catlab) and no Lean changes were needed** — the work
is structural geometry plus integer linear algebra (acyclic matchings, Schur
complements, Smith normal form); the only algebraic identity it rests on (Φ =
Σ face-value, theory eq. 3 / eq. 7) is already certified in `Certs.lean`.
Captured output: `results/run_all_work8.txt` (all 23 experiments, 0 errors,
1165 lines).

---

## 0. Goal and scope

| audit-1.md / theory ref. | object | implemented as |
|---|---|---|
| §21.1 | discrete Morse matching on the carrier; critical complex `M_*(∂K)` ≃ `C_*(∂K)` | `hasse_acyclic_matching`, `morse_reduce`, `morse_homology`, `is_acyclic_matching` |
| §6 / §21.3 | cellular chain complex `C_*(∂K)` + arithmetic cocycle `μ` + fundamental cycle `z = [S]` | `cellular_boundary` (consistent orientation), `arithmetic_cocycle`, `orient_boundary` |
| §21.3, eq. 37 | **algebraic Morse transfer** `⟨μ_M, z_M⟩ = ⟨μ, z⟩ = Φ`, checked | `algebraic_morse_transfer` |
| §21.2 | **relative** reduction freezing active faces (Φ visibly unchanged) | `relative_acyclic_matching`, `active_faces` |
| §21.4 | critical 2-cell carries polynomial weight (vertex-product → weighted) | demonstrated in `algebraic_morse_transfer["mu_M"]` |
| §25.9 | **categorification** `CatPhi(K)`, `χ = Φ`, distinguishes equal-Φ carriers | `apoly.cat`: `cat_phi`, `euler_characteristic`, `betti_table`, `distinguishes_equal_phi` |

The library imports as `import apoly`; the new API is re-exported from
`apoly/__init__.py`.

---

## 1. The opportunity (audit-1.md §5, §7(6), re-verified)

Work-7 turned the carrier into an object, which made two long-deferred theory
threads *representable* for the first time.  Before this log neither was, for
the same root reason the audit gives in its §3/§5:

* **§21 discrete Morse theory.**  The audit's coverage map marks §21.1–§21.4
  (carrier Morse: relative reduction §21.2, algebraic Morse transfer eq. 37,
  the vertex-product → polynomially-weighted consequence §21.4) as ◐ "only the
  rewrite-complex reading (§21.5) was gestured at, via the Betti profile of the
  Squier tower".  All four carrier-side subsections presuppose a cell complex
  with 3-cells and an honest `∂` operator; the Stage-I flat face list has
  neither.  In particular **eq. 37** —
  `⟨μ_M, z_M⟩ = ⟨μ, z⟩` for the Morse-transferred cocycle and cycle — is a
  statement about chain maps `p, i : C_*(∂K) ⇄ M_*(∂K)`, which could not even be
  *stated* without `C_*(∂K)`.

* **§25.9 categorification.**  Marked ❌ "untouched (no Khovanov-style `C(K)`)".
  `χ(C(K)) = Φ(K)` needs Φ to live on a geometric object whose chain-level
  refinement is meaningful; on a flat declared face list, "categorify Φ" reduces
  to "categorify a polynomial", which is trivial and carries no carrier
  information.

I re-verified both gaps against the source before writing code.  `apoly.cell`
(work-7) has the 3-cells and the incidence-derived boundary, but **no boundary
operator as a chain map** and **no Morse/categorification layer** — confirmed:
`grep -n 'morse\|Morse\|categorif\|ChainComplex' apoly/*.py` before this log
returns nothing in the carrier.  So eq. 37 and `χ = Φ` were, as the audit says,
genuinely unrepresentable.  This log adds exactly the missing layer.

---

## 2. Process narrative

I took audit step (6) verbatim and split it into the Morse half (§21) and the
categorification half (§25.9), sized to one log.

1. **Cellular chain complex of `∂K`.**  The carrier is orientation-free (it
   tracks face *identity* and incidence, not oriented 2-faces — a deliberate
   work-7 choice that sufficed for ∂-derivation and ball validation).  The
   Morse theory, however, needs the fundamental cycle `z = [S]` as an actual
   chain, which needs a *consistent orientation* of `∂K`.  So
   `orient_boundary` derives one on the fly: a BFS over the dual graph of `∂K`
   orients neighbouring faces oppositely along each shared edge.  For the
   boundary of a 3-ball (an orientable `S²`) this always succeeds; it would
   raise on a non-orientable input (a non-3-ball).  With it, the cellular
   boundary matrices `d₁ : C₁→C₀`, `d₂ : C₂→C₁` satisfy `d₁d₂ = 0` and
   `d₂·z = 0` exactly — `z` is a genuine cycle.  (Polygonal faces are handled
   directly, not fan-triangulated, so `μ(F)` is literally the face monomial.)

2. **The arithmetic cocycle and the pairing.**  `μ(F) = ∏_v ℓ(v) = face_value(F)`
   (theory eq. before (1)); it is automatically a 2-cocycle because `∂K` has no
   3-cells (`δμ ∈ C³ = 0`).  The pairing is then `⟨μ, z⟩ = Σ_F μ(F) = Φ(K)`
   (theory eq. 3 / eq. 7) — *exactly*, with no geometric orientation sign
   because each face appears with coefficient `+1` in the consistently oriented
   `[S]`.  This is the bridge from the work-7 carrier to the algebraic
   invariant the Morse theory must conserve.

3. **Acyclic matching.**  A discrete Morse matching is a matching on the Hasse
   diagram (vertices < edges < faces of `∂K`, edges = nonzero incidence) whose
   directed version (matched edges point up, unmatched down) is **acyclic** —
   the defining condition.  `hasse_acyclic_matching` builds one greedily,
   adding a unit-incidence pair only if it keeps the directed graph acyclic
   (DFS cycle check).  `freeze_faces` (relative reduction, §21.2) prevents a
   face from being matched as the high element, so frozen faces survive
   critical.  I confirmed the matching is acyclic (`is_acyclic_matching`) on
   every carrier before trusting any reduction.

4. **Morse reduction as Schur complement.**  Eliminating a matched pair
   `(a ∈ C_k, b ∈ C_{k+1})` with `d[a,b] = ±1` is a Gaussian-elimination step
   on the boundary matrices — the Schur complement
   `d'[x,y] = d[x,y] − d[x,b]·d[a,y]/λ` on the surviving submatrix — which over
   `ℤ` stays integral because every cellular incidence is `±1`.  Accumulated
   over all matched pairs this gives the critical complex `M_*(∂K)` with
   `∂² = 0` and (matching acyclic) `M_* ≃ C_*`.  I verified `H(M) = H(C)` via
   Sage `ChainComplex.homology()` on every example.

5. **The algebraic transfer — the gradient-path gotcha.**  My first draft of
   the cocycle transfer used the *original* `d₂` to push `μ[b]` into `μ[y]`
   (`μ[y] ← μ[y] − (d₂[a,y]/λ)·μ[b]`) when eliminating `(a,b)`.  It **failed**
   eq. 37: on a labelled tetrahedron boundary it returned `⟨μ_M,z_M⟩ = 2ab+a`
   instead of `Φ = 2ab+a+b`.  The bug: the transfer must use the *live*
   (Schur-updated) `d₂`, because a weight on an eliminated face can flow to a
   critical face *through* another already-eliminated face (a gradient path).
   With the full Schur update applied to `d₂` at each step, the transfer
   accumulates full gradient paths and eq. 37 holds exactly.  This is the
   chain-complex analogue of the "payload/reference" hazard the audit's §4.4
   documents for the circuit layer: a subtle ordering/state bug that only bites
   under non-trivial incidence, caught because the symbolic check
   `⟨μ_M,z_M⟩ == Φ` is a strict oracle.

6. **Why eq. 37 holds for *any* matching (and why we still check it).**  The
   pairing is `μ · E · E⁻¹ · z` at each elimination step (the cocycle
   transforms by `E`, the cycle by `E⁻¹`), so it is *automatically* conserved;
   for a **cycle** `z` the matched-face coordinates vanish under the column
   operations, giving `z_M = Σ_{critical F} F` (coefficients unchanged) — the
   chain-side dual, which I check separately.  The symbolic verification is
   therefore an *implementation* oracle (it would catch any error in the Schur
   update, the matching, or the cycle orientation), not a tautology: the
   theorem is `⟨μ_M,z_M⟩ = Φ`, the code computes both sides independently.

7. **Relative reduction and the §21.4 consequence.**  Freezing the active
   (μ≠0) faces makes the matching touch only zero-scaffolding; since those
   faces have `μ = 0`, transferring them adds nothing, so the active faces
   survive critical with `μ` *literally unchanged* and Φ is "visibly" kept
   (theory §21.2's "simplest safe approach").  With an *unrestricted* matching,
   by contrast, the transfer piles weight onto the surviving critical faces,
   and a critical 2-cell ends up carrying a **polynomial** `μ_M(F) ∈ ℤ[X]`
   rather than a single vertex-product — theory §21.4's bridge from
   vertex-product complexes to polynomially weighted cell complexes.  The most
   striking case: `∂K` of `a+b` (10 faces) reduces to **one** critical face
   carrying `μ_M = a+b`.

8. **The categorification.**  Φ is a sum of face values, each a product of
   vertex labels.  Categorify each *label* as a one-generator bigraded free
   abelian group (`+1 → ℤ` in `(h=0,q=0)`, `−1 → ℤ` in `(h=1,q=0)`, a variable
   `x_i → ℤ` in `(h=0, q=e_i)`, `0 → 0`); tensor over a face's vertices and
   sum over faces.  The result `CatPhi(K)` is a multigraded free module (a
   chain complex with `d = 0`), and its multigraded Euler characteristic is
   exactly `Σ_F (−1)^{h(F)} X^{q(F)} = Σ_F face_value(F) = Φ(K)`.  The
   multigraded Betti table `β_{h,α}` refines Φ (Φ is its alternating sum), so
   two carriers with equal Φ but different face decompositions have different
   Betti tables.

9. **Distinguishing power (§25.9).**  Φ = 2ab can be realized as two `+ab`
   faces (Betti `β_{0,ab}=2`) **or** as three `+ab` plus one `−ab` face (Betti
   `β_{0,ab}=3, β_{1,ab}=1`).  Same Φ, different `CatPhi` — the categorified
   invariant distinguishes them.  This is a positive, concrete answer to §25.9's
   question.

None of this was a theory problem.  It is integer linear algebra (acyclic
matchings, Schur complements, Smith normal form for homology) plus a
bigraded-module construction, all on the carrier work-7 added.  The contribution
is that §21 (carrier Morse) and a first cut at §25.9 (categorification) are now
*modelled* and *checked* on a real cell complex, not gestured at via a flat
face list.

---

## 3. Verified results, section by section (exp23)

### 3.1 §A — discrete Morse reduction preserves homotopy type (§21.1)

For each §5.1 polynomial, an acyclic matching on `∂K` reduces `C_*(∂K)` to
`M_*(∂K)`; homology and Euler characteristic are preserved and the cell count
collapses:

| polynomial | `∂K` V/E/F | critical V/E/F | acyclic | `H(C)` | `H(M)` |
|---|---|---|---|---|---|
| `a` | 6/10/6 | 1/1/2 | ✓ | `{0:Z,2:Z}` | `{0:Z,2:Z}` |
| `a+b` | 9/17/10 | 1/0/1 | ✓ | `{0:Z,2:Z}` | `{0:Z,2:Z}` |
| `ab` | 7/12/7 | 1/0/1 | ✓ | `{0:Z,2:Z}` | `{0:Z,2:Z}` |
| `ab+ac+b` | 14/28/16 | 2/2/2 | ✓ | `{0:Z,2:Z}` | `{0:Z,2:Z}` |
| `a^7−3bc+1` | 26/54/30 | 3/5/4 | ✓ | `{0:Z,2:Z}` | `{0:Z,2:Z}` |
| `(a+b)(c+d)` | 19/39/22 | 3/5/4 | ✓ | `{0:Z,2:Z}` | `{0:Z,2:Z}` |

**6/6.**  Every boundary reduces to a small critical complex with the homology
of `S²` (the boundary of a 3-ball) and the same Euler characteristic.  The
matching is acyclic in every case.

### 3.2 §B — the algebraic Morse transfer (§21.3, eq. 37), checked

`⟨μ_M, z_M⟩ = ⟨μ, z⟩ = Φ(K)`, verified **exactly** (as a symbolic SymPy
identity) on every §5.1 polynomial, with the critical-face count shown:

| polynomial | Φ | `⟨μ_M,z_M⟩` | eq. 37 | faces → critical |
|---|---|---|---|---|
| `a` | `a` | `a` | ✓ | 6 → 1 |
| `a+b` | `a+b` | `a+b` | ✓ | 10 → 1 |
| `ab` | `ab` | `ab` | ✓ | 7 → 1 |
| `ab+ac+b` | `ab+ac+b` | `ab+ac+b` | ✓ | 16 → 3 |
| `a^7−3bc+1` | `a^7−3bc+1` | `a^7−3bc+1` | ✓ | 30 → 4 |
| `(a+b)(c+d)` | `ac+ad+bc+bd` | `ac+ad+bc+bd` | ✓ | 22 → 2 |

**6/6.**  The arithmetic cocycle transfers through every acyclic matching with
the pairing conserved exactly.  The `a+b` row is the headline §21.4 case: the
entire boundary reduces to a single critical face carrying the *full*
polynomial `a+b`.

### 3.3 §C — relative reduction freezes the active faces (§21.2)

Freezing every face with `μ ≠ 0` and matching only zero-scaffolding:

| polynomial | active faces | critical faces | active survive critical | `μ` unchanged | eq. 37 |
|---|---|---|---|---|---|
| `ab+ac+b` | 3 | 5 | ✓ | ✓ | ✓ |
| `(a+b)(c+d)` | 4 | 5 | ✓ | ✓ | ✓ |

The active faces survive critical with their `μ` values *literally unchanged*,
so Φ is "visibly" kept (the matched zero-faces contribute nothing to the
transfer).  This is theory §21.2's safe approach, now a checked behaviour.

### 3.4 §D — a critical 2-cell carries a polynomial weight (§21.4)

Unrestricted reduction of `ab+ac+b`:

```
Phi = a*b + a*c + b
  mu_M(critical face 2)  = a*b        (monomial; 1 term)
  mu_M(critical face 12) = a*c + b    (POLYNOMIAL; 2 terms)
```

A surviving critical 2-cell carries `μ_M = a*c + b`, a sum of two monomials —
not the product of its remaining vertex labels.  This is the §21.4 bridge:
semantic Morse reduction turns a vertex-product complex into a polynomially
weighted cell complex.  (Re-realizing each polynomial critical weight with
monomial pyramids is the return path the theory describes.)

### 3.5 §E — categorification `χ(CatPhi) = Φ`, and §25.9 distinguishing power

`χ(CatPhi(K)) = Φ(K)` on every §5.1 polynomial (verified exactly):

| polynomial | `χ(CatPhi)` | `Φ` | equal |
|---|---|---|---|
| `a` | `a` | `a` | ✓ |
| `a+b` | `a+b` | `a+b` | ✓ |
| `ab` | `ab` | `ab` | ✓ |
| `ab+ac+b` | `ab+ac+b` | `ab+ac+b` | ✓ |
| `a^7−3bc+1` | `a^7−3bc+1` | `a^7−3bc+1` | ✓ |
| `(a+b)(c+d)` | `ac+ad+bc+bd` | `ac+ad+bc+bd` | ✓ |

**§25.9 distinguishing.**  Two 3-ball carriers with identical Φ = 2ab:

| carrier | realization | `CatPhi` Betti table |
|---|---|---|
| `K1` | glue(2 × +ab-pyramid) | `{0: {ab: 2}}` |
| `K2` | glue(3 × +ab-pyramid, 1 × −ab-pyramid) | `{0: {ab: 3}, 1: {ab: 1}}` |

Both evaluate to `Φ = 2ab`, but their categorifications differ: `K1` has two
generators in degree `(0, ab)`; `K2` has three in `(0, ab)` and one in
`(1, ab)` (the `−ab` face, with a `−1`-vertex, sits in homological degree 1).
The multigraded Betti table refines Φ and **distinguishes** them — a positive
answer to §25.9's question ("can the homology distinguish equal-polynomial
complexes?").

### 3.6 §F — random stress

50 random polynomials (depth ≤ 2, 1–4 terms, coefficients in [−2, 2]) → 50
non-zero; on every carrier:

```
eq. 37  <mu_M, z_M> == Phi :  50/50
chi(CatPhi) == Phi         :  50/50
H(M) == H(C) (homotopy)    :  50/50
```

The Morse transfer, the categorification, and homotopy-type preservation all
hold on every random carrier.

---

## 4. Headline findings

1. **Carrier Morse theory is modelled and checked (§21.1–§21.4).**  An acyclic
   matching on `∂K` reduces `C_*(∂K)` to a smaller critical complex `M_*(∂K)`
   with `H(M)=H(C)` and χ preserved; the **algebraic Morse transfer**
   `⟨μ_M,z_M⟩ = ⟨μ,z⟩ = Φ(K)` (eq. 37) is verified **exactly** on every §5.1
   polynomial and 50/50 random carriers.  This retires audit-1.md's ◐ on
   §21.1–§21.4.

2. **Relative reduction and the §21.4 consequence are checked behaviours.**
   Freezing the active faces leaves Φ *visibly* unchanged (active faces survive
   critical with `μ` untouched); an unrestricted reduction drives a critical
   2-cell to a *polynomial* weight (e.g. `a*c+b`, or the full `a+b` on a single
   critical face).  Both are now demonstrated, not asserted.

3. **Φ is categorified (§25.9).**  `CatPhi(K)` is a multigraded face-resolution
   complex with `χ(CatPhi) = Φ`, verified exactly.  Its multigraded Betti table
   refines Φ and **distinguishes equal-Φ carriers** (the 2-faces vs 3+1-faces
   realizations of `2ab`) — §25.9 answered positively.  This retires the
   audit's ❌ on §25.9 (to a first, honest cut — see §6).

4. **No Lean and no Julia were needed.**  The work is structural geometry plus
   integer linear algebra; the only algebraic identity it rests on (Φ = Σ
   face-value, eq. 3/7) is already in `Certs.lean`.  This is the honest scope:
   audit step (6) is a modelling + linear-algebra task, not a theorem-proving
   one.

5. **The gradient-path hazard, caught by the symbolic oracle.**  The
   cocycle-transfer bug (stale `d₂` instead of the Schur-updated live matrix)
   is the carrier-layer analogue of the audit's §4.4 payload/reference hazard.
   It was caught because `⟨μ_M,z_M⟩ == Φ` is a strict symbolic check, not a
   tautology — the same discipline the work logs apply to the circuit layer.

6. **The two lifts are complementary.**  Morse theory lifts the *homotopy type*
   of `∂K` (its χ is `χ(S²)`, the topological Euler characteristic) and
   conserves Φ as a *pairing* `⟨μ,z⟩`; categorification lifts Φ itself to a
   *chain complex* whose χ is Φ.  They are different decategorifications of
   different objects, both now living on the carrier — the natural input to a
   future combined object (§6).

---

## 5. Reproducibility

```bash
# Environment A — Python + Sage (cellular chain complexes, homology)
source $HOME/miniforge3/bin/activate && conda activate apoly
cd /home/ogi/github/poly_complex
python experiments/exp23_morse.py            # the headline (~25 s, uses Sage)

# full regression: all 23 experiments
for n in 01 02 03 04 05 06 07 08 09 10 11 12 13 14 15 16 17 18 19 20 21 22 23; do
    python experiments/exp${n}_*.py
done                                          # ~140 s total; exp05/22/23 use Sage
```

Captured output: `results/run_all_work8.txt` (23 experiments, 0 errors, 1165
lines).  The new API imports as
`from apoly import cellular_boundary, algebraic_morse_transfer, cat_phi, euler_characteristic`
(and is re-exported from `apoly/__init__.py`); the Stage-I/II.5/III API is
unchanged — all 22 prior experiments pass unmodified.  Environments B (Julia)
and C (Lean) are unchanged from work-7.

---

## 6. What this opens up (next stages, re-sequenced)

With carrier Morse and a first categorification in place, the audit's remaining
recommendations, prerequisite status updated:

* **(audit 2) `Node` variant-type refactor — still the next hygiene step.**
  Unchanged.  This log added a *new* carrier-layer hazard of the same class
  (the gradient-path / stale-matrix bug, §4.5 above), reinforcing that the
  payload/reference confusion should be retired at the type level before the
  next *rewrite-system* stage (audit 5).  It does **not** block the
  carrier/categorical threads.

* **(audit 6, extension) Oriented 2-faces + Pachner state sums (§12).**  The
  Morse machinery here is orientation-free at the carrier but derives a
  consistent orientation on `∂K` on demand — exactly the seam §12 needs.
  Upgrading `ConeCell` boundaries to *oriented* 2-face lists and adding the
  2–3 / 1–4 Pachner moves as carrier rewrites, with state-sum weights, is the
  natural consumer of both work-7 and this log.

* **(§25.9, refinement) A nonzero differential on `CatPhi`.**  The
  categorification here has `d = 0` — the *minimal* lift (Φ as the χ of a
  bigraded module; the Betti table already distinguishes equal-Φ carriers).  A
  genuine Khovanov-style differential (from a chosen resolution structure on
  variable-vertices, or from carrier edge-incidence) would make the *homology*
  a finer still invariant, invariant under the §11 weighted-macroface moves.
  `χ` is unchanged by any such differential (Euler characteristic is a
  chain-homotopy invariant), so `χ = Φ` is robust to the refinement.  This is
  the cleanest shot at a categorified invariant that sees *incidence/knot*
  structure (§25.9's fuller question), not just face decomposition.

* **(audit 6, combined) Morse + categorification as one object.**  The two
  lifts are complementary (§4.6): Morse gives the critical complex `M_*(∂K)`
  with the Morse differential, and the decoration `μ_M` lives on it.  Building
  `CatPhi` *on the Morse-reduced carrier* — so the categorified chain complex
  is the critical complex with polynomial weights — unifies the two and is the
  natural route to a Khovanov-style `C(K)` whose cube-of-resolutions is the
  Morse matching.

* **(audit 3) Stage IV — incidence realizations (§15).**  Unchanged; lives at
  the incidence layer, independent of the carrier.  Still the
  highest-publishability deferred thread.

* **(audit 4) Broader triangulation enumerator for exp07.**  Unchanged.

* **(audit 5) Stage V — braided refinement (§17).**  Unchanged; should follow
  the `Node` refactor (audit 2).

* **(audit 7) Lean formalization of the structural theorems.**  A natural
  *addition* now possible: formalize eq. 37 (`⟨μ_M,z_M⟩ = ⟨μ,z⟩` for any
  acyclic matching, μ a cocycle, z a cycle) as a theorem about chain complexes
  over `ℤ[X]`, and the `χ(CatPhi) = Φ` identity.  Both are now precise
  statements with checked computational models.

The single highest-leverage move made available by this log is the
**(§25.9 refinement)**: a nonzero Khovanov-style differential on `CatPhi`,
built on the Morse-reduced carrier, yielding a categorified invariant
`C(K) = H(CatPhi_d)` with `χ = Φ` that is sensitive to incidence and (after
Stage V) knot structure.  That is the natural content of the next work log.
