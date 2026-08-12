# Retrospective audit of `work-1.md` … `work-6.md`

A consolidation read of the six work logs against `theory-1.md` and against the
actual source in `apoly/`, `experiments/`, `env-julia/`, `env-lean/`.  The goal
is **planning**, not grading: to locate (a) what is genuinely established,
(b) what is *asserted* but not actually modelled, (c) what has not been
touched, and (d) the recurring code hazards that the next stages will inherit.

The headline is that the six logs build a clean and internally honest
**circuit-rewrite** story (Stages I → III at the algebraic/syntactic layer) but
the **geometric** half of the theory — the actual polyhedral carrier — was
never modelled.  Almost every "geometric" claim is either an algebraic claim in
disguise or an illustration reconstructed from a flat face list.  That is the
single gap that most shapes the next steps.

---

## 0. How this audit was done

* Read `theory-1.md` end-to-end (§1–§25 + references).
* Read `work-1` … `work-6` end-to-end.
* Read every module in `apoly/` (`core`, `construct`, `moves`, `macro`,
  `circuit`, `critical`, `squier`, `topology`, `newton`, `tropical`) and the
  Lean `Certs.lean`.
* Re-ran `exp01`, `exp05`, `exp11`, `exp18`, `exp21` to confirm the logs'
  outputs are reproducible and match the claimed numbers (they do).
* Cross-checked structural claims (e.g. "exhaustive patch search", "3-ball
  carrier", "Lean certificates") against the actual code paths.

The work logs are unusually honest about their own limitations — much of this
audit consolidates caveats the logs themselves flag, then adds the things they
do not.

---

## 1. Coverage at a glance

Theory section → which work file(s) touched it → status.

| Theory | Work file(s) | Status |
|---|---|---|
| §1–§2 signature `c_K`, `Φ`, normal form | w1 | ✅ solid (algebraic) |
| §3 realization theorem (Prop 3.1) | w1 (exp02) | ⚠ algebraic only — "3-ball" not modelled (§3 below) |
| §4.1 active-face minimality (Prop 4.1) | w1 (exp02, exp10) | ✅ algebraic half; geometric half is an `axiom … : True` in Lean |
| §4.2 simplicial degree obstruction | w1 (exp10) | ✅ |
| §5 topology ≠ algebra | w1 (exp05) | ⚠ reconstructed, not modelled (§4.2) |
| §6 decorated cohomology (eq. 7) | w1 (exp05) | ✅ as a sum; full `H²(S;R)` class not built |
| §7 ring ops, eqs. 9–14 | w1 (exp03) | ✅ |
| §8 distributivity / loss of syntax | w1 (exp04, exp12), w2 (exp13) | ✅ |
| §9 local replacement (Thm 9.1) | w1 (exp07) | ⚠ restricted patch family (§4.1) |
| §10 subdivision obstruction | w1 (exp06, exp07) | ✅ |
| §11 three remedies | w2 (exp15, exp16) | ✅ at the *weighted-macroface* object |
| §12 Pachner / state sums | — | ❌ untouched |
| §13 normal form `N(K)` (eq. 23) | w1 (exp09) | ✅ |
| §14 higher rewrite theory | w3–w6 (exp18–21) | ✅ at the **circuit** layer |
| §15 point-incidence geometry | — | ❌ untouched (Stage IV not started) |
| §16 config. spaces / braid groups | — | ❌ untouched |
| §17 knots / Reidemeister | — | ❌ untouched |
| §18 ribbon / categorical arithmetic | w2–w3 (circuit model + Catlab) | ◐ partial: commutative circuit model only; braiding trivial |
| §19 tensor-network interpretation | — | ❌ untouched (despite `quimb` installed) |
| §20 Newton polytopes, signed measure | w1 (exp08), w2 (exp17) | ✅ |
| §21 discrete Morse theory | w4–w5 (§21.5 "Morse on the rewrite complex") | ◐ only the rewrite-complex reading; carrier Morse (§21.1–21.4) untouched |
| §22 unified hierarchy | — | (synthesis section; no code) |
| §23 development sequence | — | (roadmap; see §7 below) |
| §25.1 finite generation | w1/w2 | ◐ answered *layer-by-layer* (face-sum: no; macroface/circuit: yes) |
| §25.2 ball-preserving completeness | — | ❌ untouched (needs a real carrier) |
| §25.3 subdivision-invariant enrichments | — | ❌ untouched |
| §25.4 minimal geometry | w1 (correction cost) | ◐ only active-face + correction-cost; vertex/3-cell min unknown |
| §25.5 circuit-complexity ↔ geometry | w1/w2 (exp12, exp13) | ◐ separation measured; Morse↔circuit bounds untouched |
| §25.6 incidence-generated moves | — | ❌ untouched |
| §25.7 realization-space monodromy | — | ❌ untouched |
| §25.8 noncommutative / braided | — | ❌ untouched |
| §25.9 categorification | — | ❌ untouched (no Khovanov-style `C(K)`) |
| §25.10 fiber coherence | w1–w6 | ✅ refined into π₀/π₁/π₂ at the **circuit** layer |
| §25.11 Newton/tropical bounds | w2 (exp17) | ◐ one-way obstruction only |
| §25.12 universal categorical char. | w5–w6 | ◐ free-resolution statement at the circuit layer |
| §25.13 formalization | w2–w6 | ◐ algebraic identities only; geometry as axioms |

Legend: ✅ done · ◐ partial · ⚠ done but with an unstated modelling caveat · ❌ untouched.

---

## 2. What is genuinely established

These results are real, reproducible, and (where it matters) cross-checked
across Python + Julia/Oscar + Lean.  They are the load-bearing output of the
six logs and should be treated as the trusted base for further work.

1. **The scalar-face algebraic core** (w1).  `c_K`, `Φ`, the normal form
   `N(K)`, Prop 2.1 (signature completeness), Prop 4.1 (active-face minimality
   = coefficient ℓ¹-norm), eqs. 9–14 (add/negate/multiply/gluing-correction),
   and the §1.3/§1.4 examples all reproduce exactly, with 400/400 random
   invariant checks and 120/120 random ring-law checks passing.  This is solid
   and is the foundation everything else stands on.

2. **The face-sum fiber is disconnected under face-sum moves** (w1, exp11).
   `F_{ab}` has three structurally distinct realizations that no Stage-I local
   move connects.  This is a genuine negative result and it is the *reason*
   the §11 remedies and the §18 circuit layer exist.

3. **Active variable-carrying faces are rigid** (w1, exp07).  *Within the
   enumerated patch family* (see §4.1 for the scope caveat), there are zero
   nontrivial value-preserving moves on variable-only regions.  The theory's
   §10.2 degree obstruction explains why; exp07 confirms it computationally.

4. **The exp12 separation is exponential and concrete** (w1, w2).  `(a+b+c)^6`
   is 729 active faces expanded but a factored circuit of size 11.  This is
   the quantitative content of §8.1 ("the face-sum layer is intrinsically
   expanded").

5. **The circuit fiber is connected, confluent, simply connected, and
   contractible** (w3–w6, exp18–exp21).  At the **circuit** layer:
   * π₀ confluence by Newman's lemma (41/41 critical pairs + random stress);
   * π₁ finite derivation type (`b₁ = 0` over GF(2) and GF(3), 14/14 seeds +
     119/119 random);
   * π₂ contractibility of the (canonical, minimal) n-cell tower on every seed
     and every random positive circuit.
   The antipode seam (CP-8, CP-13) is located precisely: completion requires
   `neg-factor` + coefficient `collect`, which is exactly the §8.1 bridge.

6. **A sound, automated Newton-polytope irreducibility certificate** (w2,
   exp17).  Minkowski-indecomposable ⇒ irreducible, implemented as a 2D
   lattice-polygon summand search; correctly declines on
   irreducible-but-decomposable inputs (`a²+b²+1`).

7. **Three environments agree** on the confluence floor: Python/SymPy
   (structural), Julia/Oscar (polynomial joinability), Lean/Mathlib
   (identities `by ring`).

These seven can be leaned on.

---

## 3. The central methodological gap: there is no carrier model

This is the most important finding of the audit and it recurs in disguised
form in almost every "geometric" claim.

**The data model.** `apoly.core.ArithComplex` is

```
labels:   dict[int, Label]          # vertex id -> label
boundary: list[tuple[int, ...]]     # *declared* external 2-faces (polygons)
```

(`apoly/core.py`, class `ArithComplex`.)  There are **no 3-cells**, no
2-face/3-cell incidence, no edge records, and no way to derive "which 2-faces
are boundary" from a 3D structure — boundary faces are simply *declared* and
stored flat.  Work-1 §1 defends this as "exactly the data `c_K` needs", and
for the *algebraic* invariant that is correct.  But it means the following
theory-level notions are currently **uncomputable** in the codebase:

* §1.1 "2-cells incident to exactly one 3-cell" — there are no 3-cells.
* §1.2 "external boundary of a 3-complex" — boundary is input, not derived.
* §3 / Prop 3.1 "the carrier is a PL 3-ball" — never checked; `realize_glued`
  concatenates faces and deletes port faces from the list, that is all.
* §5 "homology of the carrier" — `apoly.topology.homology` fan-triangulates
  the *declared* boundary faces and asks Sage for the homology of *that
  2-complex*.  It never sees a 3D object.
* §6 "the closed oriented surface `S = ∂K`" — there is no `∂` operator; the
  boundary faces are a flat list with no guarantee they close up.
* §7.2 "gluing two 3-balls along a disk gives a 3-ball" — `glue_faces` deletes
  the two glued faces from the list; whether the result is a manifold (let
  alone a ball) is not verified.
* §9 "boundary patches filling the same labeled outer interface" — patches are
  abstract face-multisets, not subcomplexes of a carrier.
* §10 "stellar/barycentric subdivision of a face" — `stellar_subdivide` swaps
  one entry of the boundary list for `n` triangles; no actual cone geometry.
* §12 Pachner moves, §21 discrete Morse on the carrier — both presuppose a
  cell complex with 3-cells; neither is representable today.

**Consequence for the headline claims.**  Every "3-ball" / "S² boundary" /
"closed surface" / "manifold" statement in the work logs is either

(a) an **algebraic** statement dressed in geometric language (e.g. exp11's
"disconnected fiber" is purely a statement about signature multisets), or

(b) an **illustration** where a 2-complex is fan-triangulated from the declared
boundary and its homology is computed — which validates that the *boundary
list* is sphere-like, not that it came from a 3-ball.

The logs are mostly careful with wording ("a connected realization is obtained
by gluing … gives a 3-ball" appears in the *theory*, and the experiments
report `H_*={0:0,1:0,2:ℤ}` without explicitly claiming they verified
ball-ness).  But the gap is real and it is the reason several open questions
(§25.2 ball-preserving completeness, §25.3 subdivision-invariant enrichments,
the geometric half of §25.10) are untouchable in the current code.

**Why this matters for planning.**  Stage IV (incidence, §15) and Stage V
(braids/knots, §16–17) do *not* strictly require a 3D carrier — they live at
the circuit/incidence layer.  But §12 (Pachner/state sums), §21.1–21.4
(carrier Morse theory), §25.2 (ball-preserving completeness), and the
*geometric* reading of §25.10 all do.  A genuine cell-complex data structure
(3-cells, incidence, a `boundary` operator, manifold/ball validation) is the
prerequisite for those.  This is the natural "Stage II.5" to insert.

---

## 4. Secondary gaps and unverified assumptions

### 4.1 The "exhaustive" patch search (exp07) is over a restricted family

`enumerate_disk_patches` (`apoly/moves.py`) enumerates only:

* `n_internal_verts == 0` — ear-clipped triangulations of the polygon with
  **no** interior vertex (`_triangulate_polygon`);
* `n_internal_verts == 1` — a single interior vertex coned to every boundary
  edge (a fan).

General disk triangulations with **two or more** interior vertices in
arbitrary positions, and non-fan triangulations, are **not** in the search
space.  So the exp07 headline — "0 nontrivial value-preserving moves on
variable-only regions" — is really "0 moves within fan/ear-clip patches on
small interfaces".  The §10.2 degree obstruction makes the broader statement
very likely true, but it is not the exhaustive search the log occasionally
implies.  The fix is mechanical (a proper triangulation enumerator, or
importing one from `gfan`/`TOPCOM`/`polymake`), and it would turn exp07's
finding from "strong empirical evidence" into "exhaustive confirmation over a
defined family".

### 4.2 The topology experiments reconstruct, they do not model

`apoly.topology.to_simplicial_complex` builds a Sage `SimplicialComplex` whose
facets are the fan-triangulation of the *declared* boundary faces.  So `H_*`
is a property of the declared boundary list, not of a 3D carrier (see §3).
Two concrete artefacts of this:

* `apoly.topology.closed_3sphere_boundary()` is **dead code** — defined and
  exported but never called by any experiment.  It returns an `ArithComplex`
  with five vertices labelled `1` and *no* boundary faces; its `Φ` is
  trivially 0 and it carries no actual `S³` topology in the data model.
* exp05's §5.2 ("same polynomial, different topology") computes `H(K)` and
  `H(S³)` **separately** on two different Sage objects and asserts the
  `Φ(K ⊕ S³) = Φ(K)` claim textually.  The combined carrier `K ⊕ S³` is
  **never built** as one object, so the experiment illustrates the claim
  rather than verifying it on a single complex.  (The disjoint-union case is
  anyway the *easy* one — the theory notes the connected example needs
  vertex-attachment, which is even further out of reach.)

### 4.3 The Lean layer certifies only the algebraic floor

`Certs.lean` is 435 lines, all of it `by ring` over `MvPolynomial ι ℤ`.  It is
honest about this (every section header says "algebraic floor / trusted core;
structural computation is the untrusted Python layer").  But the practical
consequence is worth stating plainly:

* The **headline theorems** — confluence (w3), finite derivation type (w4),
  contractibility (w5/w6) — are **not** machine-checked.  They rest on
  exhaustive Python enumeration over hand-picked seeds + pseudo-random stress
  (14 seeds + 119–1500 random circuits, depending on the claim).
* `prop4p1_lower_bound` is literally `axiom … : True` — a vacuous placeholder
  marking the algebra/geometry boundary, not a theorem.
* The four "hard critical pair" lemmas (`cp1`, `cp4`, `cp8`, `cp13`) certify
  that the two branches of each pair agree *as polynomials* — which is
  trivially true (every rewrite preserves `eval`) and is *not* the structural
  joinability that is the actual content of confluence.

This is a reasonable split for the algebraic core, but the structural
theorems are currently "trust the enumeration".  A real formalization would
define the rewrite relation inductively and prove termination + local
confluence + `b_d = 0` mechanically — this is repeatedly named as the open
Lean task (w3 option D, w4 option C, w5 option E, w6 option E) and never
started.

### 4.4 The recurring payload/reference hazard (four instances)

The same class of bug has been found and fixed four times, each time under
scaling pressure:

| Work | Location | Manifestation |
|---|---|---|
| w1 §2 | `circuit._merge` | reused id `0` of every fresh leaf, corrupting the graph |
| w2 §1.1 | `circuit._replace_node` | rewrote `const`/`var` *payload* args as if they were id-references (`const(1) → const(3)`) |
| w3 §2 | `circuit.prune` / `_replace_node` | failed to advance `_ctr` past directly-assigned nodes; next `add_node` reused id `0` |
| w5 §2.3 → w6 §2 | `critical.find_redexes` | redexes tagged by non-canonical node id / ADD-MUL arg-slot; broke `∂₁ ∘ ∂₂` on CP-3b |

The common root is that `Node` is an untyped `dataclass` whose `args` tuple
holds **either** a payload (a var name string / a const int) **or** a list of
node-id references, and nothing in the type system enforces which.  Every
direct-assignment code path is a chance to conflate them.  The work logs even
say this verbatim ("a distinction the type system does not enforce and which
bit exactly once").  A single refactor — making `Node` a proper variant type
(`Var(name) | Const(int) | Op(op, list[id])`) with the id-rewiring centralized
in one function — would retire the whole hazard class.  This is low-research,
high-leverage hygiene that should precede any further rewrite-system work.

### 4.5 Minor inconsistencies (housekeeping)

* `apoly/__init__.py` top docstring still says "Stage I scalar-face theory"
  while the package covers Stages I–III.
* `homology_of_seeds` is imported into `__init__.py` (line 127) but is **not**
  in `__all__` (so `from apoly import *` does not expose it; `from apoly
  import homology_of_seeds` works).
* `apoly.core.verts_cycle_canon` has dead code: it computes `rev` and `cand`
  and then ignores both, returning `min(a, b)`.  The function is correct; the
  dead lines are noise.
* There is **no test suite** — the 21 experiment scripts double as tests.
  This is fine for a research log but means the recurring-hazard fixes above
  are only caught when an experiment happens to stress the relevant path.

---

## 5. Theory sections still entirely untouched

For planning, these are the "white space" in the coverage map:

* **§12 Pachner moves and topological state sums.**  No code, no experiment.
  The theory's own suggested "major extension" (replace strategic constants by
  categorical weights solving the Pachner equations, Turaev–Viro style) is
  unstarted.  Prereq: a real cell-complex model (§3).
* **§15 Point-incidence geometry (Stage IV).**  Von Staudt gadgets, bracket
  coordinates, incidence ideals `J_inc`, oriented-matroid circuits, the
  ∃ℝ-complete realization question.  Repeatedly named as "the next step" by
  w2/w3/w4/w5/w6 (their option C) and never taken.  This is the single
  most-recommended and most-deferred thread.
* **§16 Configuration spaces and braid groups.**  Untouched.  Sage + GAP are
  installed and could start it.
* **§17 Knot theory and Reidemeister moves (Stage V).**  Untouched.  The
  circuit model's `scalar_comm_sound` lemma is identified as the exact seam
  ("the AC-quotient the π₁ theorem works modulo"), so the experiment is
  well-posed: replace it with a nontrivial `R`-matrix and watch the
  (currently universal-contractible) fiber fragment by braid class.  This is
  the cleanest shot at §25.7 and §25.8.
* **§19 Tensor-network interpretation.**  Untouched despite `quimb` being
  installed.  The bipartite point-face incidence graph of §19.1 is already
  implicit in the Stage-I data; the tensor-network moves (gauge, exact
  factorization, copy tensors) would give a third normal form alongside the
  expanded circuit and the macroface complex.
* **§21.1–21.4 Discrete Morse theory on the carrier.**  Only the
  rewrite-complex reading (§21.5) is gestured at via the Betti profile of the
  Squier tower.  Relative Morse reduction (§21.2) and algebraic Morse
  transfer (§21.3, eq. 37) — which the theory identifies as the bridge from
  vertex-product complexes to polynomially-weighted cell complexes — are
  unimplemented.  GUDHI is installed for the Morse half.
* **§25.2 ball-preserving completeness, §25.3 subdivision-invariant
  enrichments, §25.6 incidence-generated moves, §25.7 monodromy, §25.8
  noncommutative, §25.9 categorification.**  All open.  §25.9 in particular
  (Khovanov-style `C(K)` with `χ(C(K)) = Φ(K)`) is repeatedly hinted at in
  the theory and never attempted.

---

## 6. Open-question status, re-assessed

The work logs claim to "answer" several open questions.  Re-reading them
against the coverage map, the honest status is:

* **§25.1 (finite generation of algebraic equivalence)** — *refined, not
  answered*.  The logs give a layer-dependent answer: **no** at the face-sum
  layer (exp11), **yes** at the macroface layer (exp16), **yes** at the
  circuit layer (exp14).  The original question is about *connected 3-ball
  complexes*; that geometric instance remains open (no carrier model).
* **§25.10 (coherence of the rewrite system)** — *answered at the circuit
  layer only*, in the strongest possible sense (π₀ + π₁ + π₂ universal).  The
  face-sum-layer fiber is disconnected (exp11).  The **polyhedral** fiber —
  the actual object §25.10 names — is untouched.
* **§25.11 (Newton/tropical bounds)** — *one-way obstruction implemented*;
  the converse-direction work (lower bounds on circuit complexity from lattice
  width, secondary-polytope ↔ Newton-polytope connection) is open.
* **§25.12 (universal categorical characterization)** — *a free-resolution
  statement at the circuit layer* (w5/w6).  The full universal property
  (`UAPoly` with symmetric/braided/state-sum functors) is not constructed.
* **§25.13 (formalization)** — *algebraic identities only*; geometric
  statements are axioms; structural theorems are enumeration, not proofs.

So: the circuit-layer work is genuinely complete and strong; the
geometric-layer open questions are essentially *unmoved*.  The logs do not
overclaim this — they repeatedly say "at the circuit layer" — but it is easy
to read "Open Question 25.10 answered" in a headline and miss the layer
qualification.

---

## 7. Recommended next steps (prioritized)

Ordered by leverage × prerequisite-readiness.  Each is sized to one work log.

### (1) Carrier data structure — "Stage II.5" [highest leverage, unblocks §3/§5/§12/§21/§25.2/§25.3]
Add a genuine regular cell complex to `apoly`: 3-cells as lists of oriented
2-faces, 2-faces as cyclic edge lists, a `boundary(K)` operator that derives
external 2-faces from incidence, and validators for "closed surface" and
"PL 3-ball" (every 2-face of a 3-ball's boundary is incident to one 3-cell;
every internal 2-face to two).  Then *re-derive* the boundary of
`monomial_pyramid` and `realize_glued` from the 3-cells and check they are
balls; turn exp05's §5.2 into a single built `K ⊕ S³` with verified `H` and
`Φ`; make Prop 3.1 (ball-ness of the glued realization) a checked invariant.
This retires the §3 caveat, makes exp07's patch search genuinely
carrier-relative, and is the prerequisite for §12 and §21.

### (2) Fix the payload/reference hazard at the type level [hygiene, do before (5)/(6)]
Make `Node` a variant: `Var(str) | Const(int) | Op(str, tuple[int,...])`, with
one central `rewire(c, mapping)` that only touches `Op` nodes.  Retires the
four-instance bug class (§4.4) before the next rewrite-system stage inherits
it.

### (3) Stage IV — incidence realizations (§15) [the repeatedly-deferred step]
Von Staudt add/mul gadgets as labeled point-line configurations; evaluation =
"output point coincides"; the incidence ideal `J_inc` via Singular/Oscar;
`a(b+c)=ab+ac` as a projective incidence theorem whose proof-normal-form is
compared against the circuit normal form of w3–w6.  This does *not* need (1);
it lives at the incidence layer.  Highest publishability per the w2/w3/w4/w5/w6
recommendations.

### (4) Broaden exp07's patch search to a real triangulation enumerator [sharpens a core result]
Replace `_triangulate_polygon` + single-fan with an exhaustive triangulation
enumerator (regular triangulations via `polymake`/`TOPCOM`, or all
triangulations of a small point configuration).  Turns the rigidity result
from "0 moves within fans" into "0 moves within all triangulations of these
interfaces" — a meaningfully stronger statement, and the natural input to
§15.3 (oriented-matroid circuit flips).

### (5) Stage V — braided refinement (§17, §25.7, §25.8) [well-posed because of w4–w6]
The circuit fiber is now a *universal* contractible baseline (w6).  Replacing
`scalar_comm_sound` with a nontrivial `R`-matrix is predicted (w4 §6, w5 §6,
w6 §6) to fragment the fiber *exactly at the AC rewrites, nowhere else*.  This
is a clean, falsifiable experiment on §25.7 (monodromy) and §25.8
(noncommutative arithmetic), and the confluence machinery is already in place.

### (6) Carrier Morse (§21.1–21.4) and categorification (§25.9) [needs (1)]
Relative Morse reduction (freeze active faces) and algebraic Morse transfer
(eq. 37) on a real cell complex; then a Khovanov-style `C(K)` with
`χ = Φ`.  Both need the carrier model from (1).  Highest "theory weight",
longest lead time.

### (7) Lean formalization of the structural theorems [needs the inductive rewrite relation]
Define the circuit rewrite system as an inductive relation; prove termination
+ local confluence + `b_d = 0` mechanically.  Retires the "trust the
enumeration" caveat (§4.3) and the vacuous `prop4p1_lower_bound : True` axiom.
Independent of (1)–(6) and can run in parallel from w3's option (D) onward.

---

## 8. One-line summary

Stages I–III are algebraically complete and the circuit-rewrite coherence
story (π₀/π₁/π₂) is as strong as it can be without a Lean proof — but the
entire **geometric** half of the theory rests on a flat boundary-face list
with no 3-cells, so "3-ball", "∂K", "Pachner", and "carrier Morse" are
currently names rather than objects.  The next highest-leverage move is to
add a real cell-complex data structure (Step 1), after which the
long-deferred incidence (Step 3) and braided (Step 5) stages become the
natural research frontier.
