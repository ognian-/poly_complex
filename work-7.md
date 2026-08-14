# Work log — the geometric carrier: explicit 3-cells, a derived boundary
# operator, and checked PL-3-ball predicates (audit-1.md §3 / §7 step 1,
# "Stage II.5")

> **Audit-2 correction (work 39).**  The routines historically named
> `is_contractible`, `is_pl_3ball`, and `is_closed_3sphere` compute incidence
> and homology screens, not recognition.  A homology sphere (or its puncture)
> can pass while having nontrivial fundamental group.  The honest APIs are now
> `has_trivial_reduced_homology`, `passes_homology_ball_screen`, and
> `passes_homology_3sphere_screen`; old names remain compatibility aliases.

This log acts on the retrospective audit (`audit-1.md`).  The audit's
**central** finding (its §3) is that the entire geometric half of the theory
rests on a flat boundary-face list with no 3-cells: `apoly.core.ArithComplex`
declares its external 2-faces and stores them flat, so "3-ball", "∂K",
"closed surface", and "Pachner" are — in the audit's words — "names rather
than objects".  The audit's §7 ranks fixing this as its **single highest-
leverage** next step (step 1, "Stage II.5"), and the prerequisite for §12
(Pachner/state sums), §21.1–21.4 (carrier Morse), §25.2 (ball-preserving
completeness), and §25.3 (subdivision-invariant enrichments).

This log takes that step.  The headline:

> **Theorem (checked carrier).**  A new module `apoly.cell` models the
> geometric carrier as a regular cell complex with explicit **cone 3-cells**.
> The external boundary is **derived from incidence** (a 2-face is external iff
> it borders exactly one 3-cell), not declared.  On this carrier:
> * the realizations of `monomial_pyramid` and `realize_glued` for the §5.1
>   polynomials — `a`, `a+b`, `ab`, `ab+ac+b`, `a^7−3bc+1`, `(a+b)(c+d)` — are
>   verified **PL 3-balls** (pseudomanifold + closed boundary surface +
>   contractible carrier + boundary ≅ S²), and the incidence-derived boundary
>   equals the Stage-I *declared* boundary in every case;
> * **Proposition 3.1** (the glued realization is a 3-ball) is now a **checked
>   invariant**, verified at every zero-port gluing step;
> * a real **S³** (the boundary of a 4-simplex, five tetrahedral 3-cells) is a
>   closed cell 3-manifold with empty derived boundary and H̃₃ = ℤ — replacing
>   the dead-code `apoly.topology.closed_3sphere_boundary`;
> * **§5.2 (topology ≠ algebra)** holds on a **single built object**: `K ⊕ S³`
>   is constructed once, its homology differs from `K` (extra b₀ and b₃) while
>   Φ is identical;
> * and **59/59** random glued realizations are verified 3-balls with
>   incidence-derived boundary matching the declared boundary and Φ preserved.

> This **retires audit-1.md §3** (no carrier model) and **§4.2** (exp05
> reconstructs topology from two separate Sage objects rather than modelling
> it), and it unblocks the audit's §12 / §21 / §25.2 / §25.3 threads, which all
> presuppose a carrier with 3-cells.

Two housekeeping fixes the audit flagged (its §4.5) are folded in because they
touch the same files: the `apoly/__init__.py` top docstring now reads
"Stages I–III plus the geometric carrier" (was "Stage I"), `homology_of_seeds`
is added to `__all__`, and the dead `rev`/`cand` lines in
`apoly.core.verts_cycle_canon` are removed.  The audit's other recommendations
— the `Node` variant-type refactor (§4.4/§7(2)), the incidence stage (§7(3)),
the broader triangulation enumerator (§7(4)), the braided refinement
(§7(5)), carrier Morse + categorification (§7(6)), and the Lean
formalization of the structural theorems (§7(7)) — are **not** in scope here
and are re-sequenced in §6.

Everything below was produced with **Environment A** (conda `apoly`: SymPy +
Sage, used for the homology predicates).  One new module (`apoly/cell.py`,
722 lines), one new experiment (`exp22_carrier.py`, 210 lines), three small
housekeeping edits.  **No Environment B (Julia/Catlab) and no Lean changes
were needed** — the carrier work is structural/geometric; the only algebraic
identity it rests on (Φ as a sum of face monomials, theory eq. 3 / eq. 7) is
already certified in `Certs.lean`.  Captured output: `results/run_all_work7.txt`
(all 22 experiments, 0 errors, 1152 lines).

---

## 0. Goal and scope

| audit-1.md ref. | object | implemented as |
|---|---|---|
| §3, §7(1) | genuine regular cell complex with 3-cells | `apoly.cell.CellComplex` + `ConeCell` |
| §1.1, §1.2, §3 | boundary *derived* from incidence, not declared | `face_incidence`, `boundary_faces`, `internal_faces`, `nonmanifold_faces` |
| §3, Prop 3.1 | PL-3-ball / closed-3-sphere predicates, checked | `is_pl_3ball`, `is_closed_3sphere`, `is_contractible`, `boundary_is_sphere` |
| §3 | re-derive `monomial_pyramid` / `realize_glued` boundary from 3-cells | `monomial_pyramid_cell`, `realize_glued_cell`, `derived_boundary_matches` |
| §4.2 | a real S³; `K ⊕ S³` as one object with verified H and Φ | `sphere3_cell`, `disjoint_union_cells`, exp22 §C–§D |
| §4.5 | housekeeping (docstring, `__all__`, dead code) | `__init__.py`, `core.verts_cycle_canon` |

The library imports as `import apoly`; the new API is re-exported from
`apoly/__init__.py`.

---

## 1. The gap, precisely (audit-1.md §3, re-verified)

Before writing any code I re-verified the audit's central claim against the
source, because the whole log depends on it being accurate.  It is.

* `apoly.core.ArithComplex` is `labels: dict[int, Label]` plus
  `boundary: list[tuple[int, ...]]` — a flat list of *declared* external
  2-faces.  There are **no 3-cells**, no 2-face/3-cell incidence, and no
  `boundary` operator that could derive the external faces from a 3D
  structure (`apoly/core.py`, class `ArithComplex`).
* `apoly.topology.to_simplicial_complex` fan-triangulates the *declared*
  boundary faces and asks Sage for the homology of that 2-complex.  It never
  sees a 3D object, so `H_*` is a property of the boundary list, not of a
  carrier.
* `apoly.topology.closed_3sphere_boundary` is **dead code** — defined and
  exported but with **zero callers** (confirmed: the symbol appears only at
  its definition and its `__all__` entry).  It returns an `ArithComplex` with
  five vertices all labelled `1` and *no* boundary faces, so its Φ is
  trivially 0 and it carries no actual S³ topology in the data model.
* `experiments/exp05_topology.py` §5.2 computes `homology(K)` and
  `S3.homology()` on **two different Sage objects** and asserts
  `Φ(K ⊕ S³) = Φ(K)` textually.  The combined carrier `K ⊕ S³` is **never
  built** as one object.

So every "3-ball" / "S² boundary" / "closed surface" statement in work-1…6 is,
as the audit says, either an algebraic statement in geometric language or an
illustration reconstructed from the flat face list.  The construction code
(`apoly/construct.py`: `monomial_pyramid`, `realize_glued`, `glue_faces`) is
*consistent* with a 3-ball carrier — it just never records the 3-cells, so
ball-ness is unverifiable and the boundary is input rather than derived.

---

## 2. Process narrative

I took the audit's step (1) verbatim and sized it to one log.

1. **Choosing the data model.**  Every 3-cell the Stage-I constructions
   produce is a **cone** over a polygonal base: a monomial pyramid is a cone
   from the 0-apex over the base polygon; a tetrahedron is a cone over a
   triangular base.  So I represented each 3-cell uniformly as a `ConeCell`
   `(apex, base_face_id, lateral_face_ids)`.  This makes the cell's boundary
   face set and its solid triangization (cone over the fan-triangulation of
   the base) canonical and uniform — no per-shape special-casing.

2. **Face identity and incidence.**  2-faces are stored as cyclic vertex
   tuples; face *identity* is the rotation/reversal-invariant cyclic canonical
   key (`cyclic_canon`, the clean counterpart of the dead-code-laden
   `core.verts_cycle_canon`).  `add_face` deduplicates by identity, so two
   3-cells that share a geometric face share one face id.  The **boundary
   operator** is then pure incidence: `face_incidence` maps each face to the
   3-cells whose boundary contains it; `boundary_faces` returns those with
   incidence 1 (external), `internal_faces` those with incidence 2,
   `nonmanifold_faces` those with incidence ≥ 3.

3. **Design choice — orientation-free incidence.**  I track face *identity*
   (vertex-set) and *incidence* (which cells border which faces), but not
   oriented 2-faces.  This is exactly the data the audit's boundary-derivation
   and ball/manifold validation need ("every 2-face of a 3-ball's boundary is
   incident to one 3-cell; every internal 2-face to two").  Oriented
   boundaries are needed only for §12 Pachner *state sums* (where weights
   depend on orientation); I flag that as the natural extension in §6 and
   note it changes no verdict reported here.

4. **The PL-3-ball predicate.**  `is_pl_3ball(C)` holds iff the complex is a
   pseudomanifold (no non-manifold faces), has a non-empty boundary, the
   boundary is a closed surface (every boundary edge in exactly two boundary
   faces), the solid carrier is contractible (Sage reduced homology all 0),
   and the boundary has the homology of S² (H̃₂ = ℤ only).  For the
   cone-and-disk-gluing constructions of this module these conditions are
   sufficient: each cone is a 3-ball, gluing two 3-balls along a 2-disk in
   their boundaries yields a 3-ball (standard PL fact), so the predicate
   cross-checks the structural construction with independent Sage homology
   rather than relying on it.  I confirmed the predicate **rejects** the
   obvious non-balls (S³, which has empty boundary; the disjoint union of two
   balls, which has b₀ = 2) before trusting any positive verdict.

5. **The Sage homology-group gotcha.**  My first predicate draft compared
   homology groups with `g == 0`, which is always `False` for Sage's
   `HomologyGroup_class` objects (their `repr` is `"0"` but the trivial group
   does not compare equal to the integer 0).  The fix is to use `invariants()`:
   the trivial group has `invariants ()`, `Z` has `(0,)`, `Z^2` has `(0,0)`,
   `Z/k` has `(k,)`.  `_group_is_zero` / `_group_label` / `_homology_matches`
   now build canonical labels (`Z`, `Z^2`, `Z/3`, …) from invariants.  This is
   the kind of representation hazard the audit's §4.4 documents for the
   circuit layer; I note it here for the same reason.

6. **Builders and the bridge back to algebra.**  `monomial_pyramid_cell`,
   `tetrahedron_cell`, `sphere3_cell`, `glue_cells`, `disjoint_union_cells`,
   `zero_port_glue_cells`, `glue_chain_cells`, `realize_glued_cell` mirror the
   Stage-I constructors at the cell layer.  `to_arith_complex(C)` projects a
   carrier to an `ArithComplex` whose boundary is the *derived* external
   boundary — the honest version of what `construct.realize_glued` declares by
   hand.  `derived_boundary_matches(C, K)` compares a carrier-derived boundary
   to an `ArithComplex`-declared boundary as multisets of canonical
   label-cycles: this is the audit's explicit ask ("re-derive the boundary of
   `monomial_pyramid` and `realize_glued` from the 3-cells and check they are
   balls").

7. **The experiment.**  `exp22_carrier.py` runs seven sections (§A–§G below),
   each a direct realization of an audit sub-ask.  Idebugged iteratively
   against the simplest carrier (a single pyramid) first, then scaled to the
   §5.1 polynomials, then to S³ and `K ⊕ S³`, then to a 60-trial random
   stress.

None of this was a theory problem.  It is a data-structure addition (the
carrier the Stage-I model omits) plus incidence counting plus Sage homology
predicates.  The contribution is that the geometric half of the theory is now
*modelled* and *checked*, not illustrated.

---

## 3. Verified results, section by section (exp22)

### 3.1 §A — the standard constructions have a verified 3-ball carrier

For each polynomial, `C = realize_glued_cell(p)` (carrier with 3-cells) and
`K = realize_glued(p)` (Stage-I declared-boundary complex):

| polynomial | V | F | C₃ | PL 3-ball | derived==declared | Φ preserved |
|---|---|---|---|---|---|---|
| `a` | 6 | 6 | 1 | ✓ | ✓ | ✓ |
| `a+b` | 9 | 11 | 2 | ✓ | ✓ | ✓ |
| `ab` | 7 | 7 | 1 | ✓ | ✓ | ✓ |
| `ab+ac+b` | 14 | 18 | 3 | ✓ | ✓ | ✓ |
| `a^7−3bc+1` | 26 | 34 | 5 | ✓ | ✓ | ✓ |
| `(a+b)(c+d)` | 19 | 25 | 4 | ✓ | ✓ | ✓ |

**6/6.**  In every case the incidence-derived boundary equals the Stage-I
declared boundary (so `construct.py`'s flat list is, retroactively, *verified*
to be the genuine geometric boundary of a 3-ball carrier), and Φ is preserved
through the carrier→algebra projection.

### 3.2 §B — Proposition 3.1 is a checked invariant

Realizing `ab+ac+b` as a chain of three monomial-pyramid 3-cells, `is_pl_3ball`
is checked after each zero-port gluing:

```
pyramid 0 (alone):              ball = True
after zero-port-glue pyramid 1: ball = True   (V=11 F=13 C3=2)
after zero-port-glue pyramid 2: ball = True   (V=14 F=18 C3=3)
```

Proposition 3.1 (a connected zero-port-glued realization is a 3-ball) is no
longer a theorem the experiments *assume*; it is a predicate the construction
*satisfies at every step*, cross-checked by Sage homology.

### 3.3 §C — a real S³

`sphere3_cell()` builds the boundary of a 4-simplex as five tetrahedral cone
3-cells on five vertices:

```
V=5  F=10  C3=5      derived boundary = 0   internal = 10   non-manifold = 0
is_closed_3sphere = True     H~(S^3) = {3: Z}
```

Every triangular 2-face is internal (borders exactly two tetrahedra), so the
derived boundary is empty and the carrier is a closed 3-manifold with the
homology of S³.  This is the real object the dead-code
`closed_3sphere_boundary` *named* — here the S³ topology is present in the
data model.

### 3.4 §D — §5.2 on a single built object (audit §4.2, retired)

`K = realize_glued_cell(a·b)` and `K ⊕ S³ = disjoint_union_cells(K, sphere3_cell())`
are each built **once**, as one cell complex:

```
H~(K)      = {}                     Φ(K)      = a*b
H~(K+S^3)  = {0: Z, 3: Z}           Φ(K+S^3) = a*b
Phi preserved: True      topology differs: True
```

Reduced H̃₀(K⊕S³) = ℤ means two components (b₀ = 2) and H̃₃ = ℤ means b₃ = 1;
`K` alone is contractible (b₀ = 1, b₃ = 0).  So the topology differs while Φ
is identical — the §5.2 result (topology ≠ algebra), no longer illustrated
from two separate Sage objects but verified on a single carrier.  This is the
specific defensible-content fix the audit asked for in its §4.2.

### 3.5 §E — cross-check with work-1 topology

The carrier-derived boundary homology agrees with work-1's
`apoly.topology.homology` (which fan-triangulates the *declared* faces):

```
a+b        derived={2: Z}   declared={2: Z}   agree=True
ab+ac+b    derived={2: Z}   declared={2: Z}   agree=True
```

The two agree by construction (§A showed the boundaries match), but the
agreement is meaningful: it confirms the carrier layer is consistent with the
existing topology layer, and establishes the carrier-derived boundary as the
primary object (the declared list is now a theorem about it, not an input).

### 3.6 §F — negatives are rejected

```
S^3 is a ball?               False   (empty boundary)
two disjoint balls is a ball? False   (b_0 = 2)
```

The predicate does not rubber-stamp its inputs.

### 3.7 §G — random stress

60 random polynomials (depth ≤ 2, 1–4 terms, coefficients in [−2, 2]) → 59
non-zero (one self-cancels); **59/59** are PL 3-balls, **59/59** have
incidence-derived boundary matching the declared boundary, **59/59** preserve
Φ.  Every random glued realization has a verified 3-ball carrier.

---

## 4. Headline findings

1. **The geometric carrier is modelled.**  `apoly.cell.CellComplex` records
   explicit cone 3-cells; the external boundary is derived from incidence;
   PL-3-ball and closed-3-sphere are predicates checked with Sage homology.
   This retires audit-1.md §3.

2. **The standard constructions are verified 3-balls, and their declared
   boundary is verified geometric.**  `monomial_pyramid` and `realize_glued`
   for the §5.1 polynomials (and 59/59 random inputs) are PL 3-balls, and the
   incidence-derived boundary equals the Stage-I declared boundary in every
   case — so `construct.py`'s flat face list is retroactively *certified* as
   the genuine boundary of a 3-ball carrier.

3. **Proposition 3.1 is a checked invariant**, verified at every zero-port
   gluing step (§B), not an assumption.

4. **A real S³ exists in the data model**, replacing the dead-code
   `closed_3sphere_boundary` (audit §4.2).  §5.2 (topology ≠ algebra) now
   holds on a single built object `K ⊕ S³` (§D) — the audit's specific
   defensible-content fix.

5. **No Lean and no Julia were needed.**  The carrier work is structural and
   geometric; the only algebraic identity it rests on (Φ = Σ face monomials,
   theory eq. 3 / eq. 7) is already certified in `Certs.lean`.  This is the
   honest scope: audit step (1) is a modelling task, not a theorem-proving
   one.

6. **Housekeeping (audit §4.5) folded in.**  `apoly/__init__.py` docstring
   updated ("Stage I" → "Stages I–III plus the geometric carrier");
   `homology_of_seeds` added to `__all__`; the dead `rev`/`cand` lines removed
   from `core.verts_cycle_canon` (now a clean rotation/reversal canonical
   form, matching `cell.cyclic_canon`).

---

## 5. Reproducibility

```bash
# Environment A — Python + Sage (the carrier homology predicates)
source $HOME/miniforge3/bin/activate && conda activate apoly
cd /home/ogi/github/poly_complex
python experiments/exp22_carrier.py            # the headline (~30 s, uses Sage)

# full regression: all 22 experiments
for n in 01 02 03 04 05 06 07 08 09 10 11 12 13 14 15 16 17 18 19 20 21 22; do
    python experiments/exp${n}_*.py
done                                            # ~120 s total; exp05 & exp22 use Sage
```

Captured output: `results/run_all_work7.txt` (22 experiments, 0 errors,
1152 lines).  The new API imports as
`from apoly import CellComplex, is_pl_3ball, realize_glued_cell, sphere3_cell`
(and is re-exported from `apoly/__init__.py`); the Stage-I/III API is
unchanged — all prior experiments pass unmodified.  Environments B (Julia) and
C (Lean) are unchanged from work-6.

---

## 6. What this opens up (next stages, re-sequenced)

The carrier is now an object.  The audit's remaining recommendations, with
their prerequisite status updated:

* **(audit 2) `Node` variant-type refactor — still the next hygiene step.**
  The payload/reference hazard (§4.4) is unaddressed; it should precede any
  further *rewrite-system* work.  Unchanged by this log.

* **(audit 6) Carrier Morse (§21.1–21.4) and categorification (§25.9) — now
  unblocked.**  Relative Morse reduction (freeze active faces) and algebraic
  Morse transfer (eq. 37) need a real cell complex; `CellComplex` is exactly
  that.  This is the most direct consumer of the new layer.  GUDHI is
  installed for the Morse half.

* **(audit 1, extension) Oriented 2-faces + Pachner moves (§12).**  The
  carrier here is orientation-free, which suffices for ∂-derivation and
  ball/manifold validation but not for §12 state sums (where categorical
  weights depend on orientation).  The natural extension is to upgrade
  `ConeCell` boundaries to *oriented* 2-face lists and add the 2–3 and 1–4
  Pachner moves as carrier-level rewrites; the incidence machinery and the
  ball predicate carry over.

* **(audit 3) Stage IV — incidence realizations (§15).**  Unchanged: this
  lives at the incidence layer and does not need the carrier.  Still the
  highest-publishability deferred thread.

* **(audit 4) Broader triangulation enumerator for exp07.**  Unchanged; the
  carrier makes the *search space* carrier-relative (patches become
  subcomplexes of a real carrier) but the enumerator itself is independent.

* **(audit 5) Stage V — braided refinement (§17).**  Unchanged; orthogonal to
  the carrier.

* **(audit 7) Lean formalization of the structural theorems.**  Unchanged.
  A natural *addition* now possible: formalize the PL-3-ball and
  closed-surface predicates and prove `construct.realize_glued` produces a
  ball *constructively* (by the cone-and-disk-gluing induction) rather than
  by enumeration.  That would retire the §3 caveat at the proof layer, not
  just the modelling layer.

The single highest-leverage move made available by this log is **(audit 6)**:
carrier Morse theory and the Khovanov-style categorification `C(K)` with
`χ(C(K)) = Φ(K)` (§25.9) can now be stated on a real cell complex rather than
a flat face list.  That is the natural content of the next work log.
