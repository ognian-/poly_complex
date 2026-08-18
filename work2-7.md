# Work 2-7 — The two-algebra comparison on fixtures and the surface
characterization

Status: complete.  Sixth implementation chunk of the lineage-2 charter
(`work2-1.md` path P7; the continuation cut of `work2-6.md` §10 step 1).
Scope selected, executed, adversarially reviewed, and logged here.  Two
ledger rows inserted (`homology.group-ring-labels` and
`homology.algebra-comparison`, now 112 records); no prior lineage-2
module, experiment, or log touched.

Date: 2026-08-21

Artifacts:

- `apoly/algebra_comparison.py` — the five-fixture comparison: new
  certified builders (`sphere_boundary`, the Klein-bottle flip grid with
  its named loops, the generic `connected_sum` and `genus_two_surface`),
  the geometric group side (`table_of_group_algebra`,
  `cycle_class_certificate`), the cochain-level cup side
  (`CohomologyRingF2`, `cup_0_1`, the rotated-diagonal engine-2), the
  comparison layer (`TwoAlgebraSnapshot`, the exhaustive
  `brute_force_isomorphism_search` over GL(4, F_2), `geometric_psi`), the
  `A_alg` executable (`torus_square_group_ring_labelling`,
  `square_multiplication_diagram`, `a_alg_label_census`), and the
  characterization (`normal_form`, `dimension_comparison`,
  `surface_characterization`);
- `experiments/exp206_algebra_comparison.py` — one deterministic
  fail-fast experiment (§A–§H), runtime ≈ 10 s, byte-identical across
  runs;
- `work2-7.md` (this log);
- `theorem-ledger.json` — append-only insertion of the two sanctioned
  rows.

---

## 0. Scope selection

Work 2-6 §10 fixed this cut: "**P7 first step**: both multiplication
tables on `{0, a, b, a+b}` side by side — `F_2[(Z/2)^2]` vs `H^*(T^2;
F_2)` as ungraded algebras (the `e_a -> 1 + alpha` isomorphism, its
grading/intersection forgetting, and the `RP^2` separation) — the
charter's first theorem candidate."  Work 2-2 had already delivered the
*presentation-level* instance; the P7 continuation is the upgrade to
*fixtures* plus the charter's own closing sentence: "**Characterize the
manifolds where they agree**: machine-checkable on the fixture library."
Both halves are done here, and the third charter alphabet `A_alg` —
declared but never instantiated since Work 2-2 — became executable
along the way.  Nothing else leaked in (nonclaims §10): no covers (P3),
no rewrites (P4), no `K^vee` (P9), no embeddings (P8), no state sums
(W43), no `Phi_M` (P6), no `Z`-coefficient comparison.

## 1. The five fixtures (§A)

Two new certified surfaces join the library, both screened fail-closed
(closed surface, circle links, orientability, chi, b_1) and certified
through the Work-2-2 engine:

- **the Klein bottle** `N_2` as a flip grid: `[0,2n] x [0,n]` with the
  straight seam `(x,0) ~ (x,n)` and the flip seam `(0,y) ~ (2n, n-y)` —
  `n = 3`: 18v/54e/36t, chi = 0, non-orientable, betti (1,2,1).  The
  builder rejects even `n` outright: at `n = 2` the fixed diagonal of a
  flip square *coincides with the opposite seam edge* (measured — its
  triangle count would be 3), so odd `n >= 3` is forced by the screens,
  not by convention;
- **`Sigma_2`** as the connected sum of two grid tori along an open
  triangle chosen away from the named loops (`(4,5,7)`): 15v/51e/34t,
  chi = −2, orientable, betti (1,4,1), with the four transported
  row/column loops as the named cycle basis.  Both gluing orientations
  of the sum stay orientable (review R2: `M#N` orientable iff both
  summands — the flip cannot fake genus);
- **`S^2`** as the tetrahedron boundary (4/6/4), completing the
  `b_1 = 0` row.

Sage cross-checks (pinned backend, experiment-side only): `H_1(.;F_2)`
dimensions and `H_1(.;Z)` agree on all five — the Klein bottle's
`Z ⊕ Z/2` is the integral signature of non-orientability.  The *type
names* (`N_2`, `Sigma_2`) rest on the cited classification of closed
surfaces; every arithmetic claim replays on the fixture itself.

## 2. The two tables, geometrically (§B, §C)

- **the group side**: each `F_2[H_1(M;F_2)]` as an explicit table (ring
  axioms replayed), and *all* `2^{b_1}` classes realized by explicit
  cycles with reduction witnesses — `e_g · e_h = e_{g+h}` checked
  pairwise against geometric cycle XOR: multiplication is addition of
  classes, now with cycle-level witnesses on every fixture.  Invariants:
  square span 1 everywhere; square-zero 8/16 (`T^2`, `K`), 2/4 (`RP^2`),
  32768/65536 (`Sigma_2`), 1/2 (`S^2` trivial);
- **the cup side**: `H^*(M;F_2)` from the cochain level — canonical
  lex-first `H^1` bases (kernel of `delta_1`, greedy-independent mod
  `im delta_0`, no selection oracle), AW cup products reduced through
  the Poincare pairing with the certified cycle basis (pairing matrices
  invertible, re-verified), the graded-zero rule above degree 2 by
  carrier dimension, the cochain-level unit law (`cup_0_1` with the
  constant 1 is literally the identity — the AW `(0,1)` split is
  `f(v_0)·alpha(v_0v_1)`, *not* `f(v_0)·alpha(v_1)`; getting this wrong
  was caught during construction).  Measured cup forms: `T^2`
  alternating `(0,1,1,0)`; **`K` non-alternating `(0,1,1,1)`**
  (`alpha_2^2 = t`); `RP^2` `(1)`; `Sigma_2` symplectic with exactly
  `(1,3)`, `(2,4)` pairings nonzero; `S^2` trivial.  Two independent
  engines agree everywhere: the rotated AW diagonal at class level over
  representative shifts (engine-2), and Sage's `cohomology_ring`
  (engine-3: cup-form rank and square-one class count per fixture);
- **Work-2-2 replays**: the structural dual cocycles expressed in the
  canonical basis reproduce `(alpha^2, beta^2, alpha.beta) = (0,0,1)`
  from the canonical table; `z_a . z_b = 1 = <alpha_1 ∪ alpha_2, [T^2]>`
  (the cup mirror of the intersection table); the exhaustive `RP^2`
  generator certificate (`x^2 = 1` over all 64 representatives) matches
  the canonical ring's only cup value.

## 3. The comparison per fixture (§D)

| surface | grp dim / cup dim | square span | square-zero | verdict |
|---|---|---|---|---|
| `S^2` | 1 / 2 | 1/1 | 1/2 | separated by dimension |
| `T^2` | 4 / 4 | 1/1 | 8/8 | no table separator; search decides |
| `RP^2` | 2 / 3 | 1/2 | 2/2 | separated by dimension |
| `K` | 4 / 4 | **1/2** | **8/4** | equal dims; separated by squares |
| `Sigma_2` | 16 / 6 | 1/1 | 32768/32 | separated by dimension |

- **`psi: e_g -> prod_i (1+alpha_i)^{eps_i(g)}` at the fixture tables**:
  on `T^2` it **is** an isomorphism — bijective, unit-preserving,
  **0/256** multiplicativity failures — Work 2-2's presentation-level
  result, now measured at cochains and cycles.  On `K` it is a
  bijection preserving the unit but **not** an algebra map: **64/256**
  failures, hand-replayed as `psi(e_b)^2 = (1+alpha_2)^2 = 1 + t ≠ 1 =
  psi(e_b . e_b)` — the exact signature of the non-alternating cup
  form.  Where domain and codomain sizes differ (`RP^2`: 4 vs 8;
  `Sigma_2`: 65536 vs 64) psi is vacuous and recorded as such;
- **the exhaustive search**: over all **20160** invertible `GL(4,F_2)`
  maps — `T^2`: an isomorphism is *found*; `K`: **none exists**.  The
  absence is a replayable certificate (verification re-enumerates the
  whole group), complementing the invariant argument (review R5: the
  group augmentation ideal squares to `{0}`, the cup degree->0 ideal
  squares to `{0, t}`);
- **the two forgettings** at `T^2`, measured: every generator image
  `psi(e_g) = 1 + (degree-1 part)` mixes degrees 0 and 1; and the group
  diagonal `e_a . e_a = e_0 = 1` has no intersection counterpart —
  Work-2-2's semantic gate G4 replayed geometrically (the group table
  passed off as intersection is rejected against the certified mod-2
  table).

## 4. The characterization (§E)

The charter's closing sentence, machine-assembled:

> among closed connected surfaces (classification cited), the group
> algebra `F_2[H_1(M; F_2)]` is isomorphic to `H^*(M; F_2)` as ungraded
> `F_2`-algebras exactly for `M = T^2`.

Ingredients, each computed or measured: (1) the one-vertex normal-form
chain complexes (`Sigma_g`: `a b A B` words; `N_h`: crosscap words)
give betti `(1, k, 1)` by rank arithmetic from the word for `g <= 4`,
`h <= 4`; (2) `sum betti = k + 2` versus `2^k`: equality **forces
`k = 2`** — checked numerically through `k = 12` plus the symbolic
induction step (`2^{k+1} = 2·2^k >= 2k+4 >= k+3` for `k >= 0`, linear,
sympy); (3) the **cited** classification leaves exactly `Sigma_1 = T^2`
and `N_2` = Klein bottle at `b_1 = 2`; (4) the fixtures decide: the
measured psi isomorphism on `T^2`, the measured 20160-map absence on
`K`.  The classification is cited, never re-proved — it enters exactly
twice (naming `N_2`; restricting the `b_1 = 2` types).

## 5. `A_alg` instantiated (§F)

The charter's third alphabet — declared in Work 2-2's contract,
executable for the first time here:

- the torus square as an `A_ALG/T^2`-labelled complex: four semantic
  vertices, `ell(v) = e_{g(v)}`; face product `(1,0,0,0) = e_0` —
  **potential labels are flat as unit face products** (the relabelled
  tamper `e_a -> e_b` at vertex 1 gives `e_{a+b} ≠ e_0`, caught);
- **the square as multiplication diagram**: `ell(v)·e_a = ell(v+a)`,
  `ell(v)·e_b = ell(v+b)` on all 8 directed edges — the Cayley square
  of Work 2-2 is the group algebra's multiplication diagram;
- **the 65536-labelling census**: 512 labellings have unit face
  product — exactly the `8^3` triples of *invertible* labels
  (invertible = augmentation 1; `e_g` is its own inverse), each fixing
  its fourth label **uniquely**; every non-invertible prefix admits
  **no** completion.  Zero divisors *exclude* solutions, never multiply
  them — recorded with an explicit witness; 64/256 of the idempotent
  (`e_g`) labellings are flat (exactly the XOR-sum-zero families);
- alphabet gates: `A_grp` potential labels and `A_cup` ring elements
  are rejected by the `A_alg` alphabet — the three alphabets of the
  charter §2 are now all executable and strictly typed.

## 6. Adversarial controls (§G; all fail-closed, vacuity-checked)

| id | control | outcome |
|---|---|---|
| G1 | Klein grid at `n = 2` (diagonal/seam collision) and `n = 4` (even) | rejected by the builder |
| G2 | a straight-glued grid (a torus) offered as the Klein bottle | type screen rejects (`orientable=True` measured) |
| G3 | homology basis with a broken (open) cycle | certification raises |
| G4 | tampered cup table (`alpha_1^2` flipped) | replay rejects |
| G5 | forged psi images (`e_a -> 1`: bijectivity destroyed; `e_a -> alpha_1`: multiplicativity destroyed) | both rejected by replay |
| G6 | identity map claimed as a Klein-bottle isomorphism | rejected |
| G7 | `GL` search at dimension 6 | frozen at ≤ 4, raises |
| G8 | the standing `M = pt` regression (Work 2-2 §H) + negative control | green; control caught |
| G9 | scope grep: no sympy/topology/`M_total`/`decorated_cup`/`K.value`/`phi_fiber` oracles in the module; import roots `apoly` + stdlib | clean |
| — | vacuity discipline | every tamper asserted different from the honest object before its rejection counts |

## 7. Process log and decisions

Five implementation defects were caught by the fail-closed discipline
during construction, each fixed by *measurement*: the sphere builder's
edge set (duplicates — the screens' exactness demands a set); a
coordinate-system mix in `table_of_group_algebra` (enumeration order vs
mask order — the twisted table was exposed by the T² search *failing to
find the known isomorphism*, the search earning its keep); psi's unit
and product rules (mask-XOR is only the idempotent product — general
elements multiply by convolution; and the unit element is `e_0`, not
the zero mask); the bijectivity target (`2^{b_1}` group elements vs
`2^{2^{b_1}}` algebra elements); and the AW `(0,1)` unit split (the
back factor starts at `v_p = v_0`, so the constant 1 is *literally* the
identity on 1-cochains — the version I first wrote, `f(v_0)·alpha(v_1)`,
is not even a cocycle).

Decisions:

- **D1** — new fixtures are *constructions with screens*, not
  recognition theorems: the type names rest on the cited classification
  plus the computed invariants (orientability, chi, `b_1`); every
  algebraic claim replays on the fixture.
- **D2** — the cup side is cochain-level with canonical bases; the
  rotated AW diagonal is engine-2 only through measured class-level
  agreement (its cochain-level Leibniz rule is vacuous on a 2-complex —
  all 3-cochains are zero — so *class-level agreement over
  representative shifts* is the honest, non-vacuous check).
- **D3** — the absence of an isomorphism at `K` is proved twice: by
  exhaustive search (a replayable enumeration) and by the invariant
  argument (augmentation-ideal squares `{0}` vs cup-ideal squares
  `{0, t}`).  The search is frozen at dimension ≤ 4 (fail-closed
  above), matching the charter's fixture-scale discipline.
- **D4** — psi is measured only where domain/codomain sizes can match;
  the `Sigma_2`/`RP^2` cases are recorded as vacuous (no bijection can
  exist between sets of different cardinality), not silently skipped.
- **D5** — two ledger rows (`homology.group-ring-labels`,
  `homology.algebra-comparison`, both from the charter §7 indicative
  list): the alphabet instantiation and the comparison are separable
  claims; insertion strictly additive (verified against `git HEAD`:
  110 prior records byte-identical, 49 insertions, 0 deletions).

Runtime ≈ 10 s; two independent runs byte-identical; exp201–205 re-run
byte-identical to their pre-Work-2-7 state (no prior module touched).

## 8. Independent review record (read-only attack)

| id | finding | disposition |
|---|---|---|
| R1 | the Klein fixture re-derived: every edge in exactly 2 triangles, chi = 0 by hand, and the seam canonicalization `(6,0)->(0,0)`, `(6,1)->(0,2)` is a genuine reflection | recorded |
| R2 | both gluing orientations of the connected sum stay closed/orientable with chi = −2 (`M#N` orientable iff both summands — the flip cannot fake genus) | recorded |
| R3 | beyond-builtin forgeries: swapped cycle-class vectors; a forged normal form (boundary parity flipped, betti adjusted); a forged characterization (Klein isomorphism claimed); a forged dimension table (equality at `k=1`) | all rejected by replay; vacuity-checked |
| R4 | 100 random cocycle combinations stay closed and the delta screen stays live on random non-cocycles — the canonical bases are honest | recorded |
| R5 (review miss) | my first probe claimed "the group radical squares to 0" using `{x : x_0 = 0}` — the *wrong radical*: `e_a . e_a = e_0` lands outside that set.  The correct statement uses the augmentation ideal (parity-0 elements): its squares are exactly `{0}`, vs the cup ideal's `{0, t}` — and the exhaustive search agrees | probe repaired; no module defect (the Work-2-3 R4 pattern repeating: the invariant data was right, my reading of it was not) |
| R6 | the 64 psi failures at `K` hand-replayed: `psi(e_b)^2 = 1 + t ≠ psi(e_b . e_b)` | recorded |
| R7 (review miss) | my census recount (832 ≠ 512) used "constant term" as the invertibility criterion — wrong: invertible = augmentation 1 (every `e_g` is its own inverse).  Corrected: 512 = `8^3` triples, each with a *unique* completion; non-invertible prefixes have none.  The module's census was right; its docstring prose ("need not be determined") was wrong and is repaired | prose repaired in module + experiment; counts unchanged |

Disposition: two review misses (R5, R7), both *probe-side* errors
exposed by the module's own data and repaired in prose only; no module
defect.  R1–R4, R6 recorded as positive backing.

## 9. Nonclaims

- The comparison is of **ungraded** `F_2`-algebras only; psi mixes
  degrees by construction and forgets the intersection form — both
  measured, never claimed away.
- The characterization does **not** re-prove the classification of
  closed surfaces; it is cited (twice), and everything else is computed
  from normal-form chain data plus the five fixtures.
- The exhaustive search covers `GL(4, F_2)` for the two equal-dimension
  fixtures; nothing is claimed about higher-dimensional searches,
  graded structures, Poincare-duality-module structures, Arf invariants,
  or fields other than `F_2`.
- `A_alg` is instantiated as label *data* (labelling, diagram, census);
  no `m(F)`-based evaluation functional on `A_alg` complexes is defined
  (that would be a P6 question), and no flatness theory beyond the
  measured census is asserted.
- No covers (P3), no rewrite systems (P4), no `Phi_M` (P6), no
  embeddings (P8), no `K^vee` (P9), no state sums (W43); the `Z`-shadow
  stays Work 2-3's; Sage and sympy appear only experiment-side as
  cross-check engines.

## 10. Next steps (charter §9 ordering)

1. **P7 tail (optional small chunk)**: the group-algebra side beyond
   surfaces — `F_2[H_1(T^3;F_2)]` vs `H^*(T^3;F_2)` (16 vs 8: separated
   by dimension per the same table, but the *graded* story and the
   `W68/W76/W77` ring citations live there) — only if a later path
   needs it.
2. **P9 first step** (the natural next full chunk): `K^vee` on a small
   certified fixture — subdivision as *constructor* of duality; the
   barycentric dual cells, point-incidence certificates, and `lk(A,B)`
   for disjoint cycles on the W57-style plumbing data.  The five-fixture
   library built here (now including the Klein bottle and `Sigma_2`)
   is the carrier pool.
3. **P8 first step (parallel option)**: `i_*` on a certified
   torus-boundary-inside-solid-torus pair; the `(H_1, omega, L_+, L_-)`
   Heegaard datum on a genus-1 fixture.
