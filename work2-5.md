# Work 2-5 — The mod-2 homology cover as certified data

Status: complete.  Fourth implementation chunk of the lineage-2 charter
(`work2-1.md` path P3; `work2-4.md` §10 step 1).  Scope selected,
executed, adversarially reviewed, and logged here.  One ledger row
inserted (`homology.homology-cover`); no lineage-1 file touched.  One
*prior-lineage-2 engine repair* was made under review (`_graph_loops` in
`apoly/homology_labels.py`, the Work-2-2 witness enumerator — §8 D6,
§9 R2): minimal, gate-preserving, and verified against every prior
experiment replay (exp202/exp203 byte-identical; exp201 differs in
exactly one witness value; all gates and kinds unchanged; prior logs
stay immutable).

Date: 2026-08-20

Artifacts:

- `apoly/homology_cover.py` — the classifying labelling
  `lambda: E -> H_1(X; F_2)` on a deterministic spanning tree; the
  mod-2 homology cover as an honest `SimplicialSurfaceFixture` with
  per-edge/face lift tables; the deck action (free, transitive, regular,
  projection-commuting); walk/lift/doubled-lift machinery; the pullback
  labelling and sheet-potential check; functorial transport under basis
  change; frozen `2^6`-sheet scope guard;
- `experiments/exp204_homology_cover.py` — one deterministic fail-fast
  experiment (§A–§H), runtime ≈ 7.4 s, byte-identical across runs;
- `work2-5.md` (this log);
- `theorem-ledger.json` — append-only insertion of the one sanctioned row.

---

## 0. Scope selection

Work 2-4 §10 fixed the next cut: "**P3**: the 4-sheet mod-2 homology
cover of the torus fixture, with the deck action verified against the
computed `pi_1 -> H_1` map — motivated by Work 2-2 §4 (the square alone
sees no flat-non-exact labelling) and now by this work's class
coordinates."  The charter's P3 entry (§"P3 — The mod-2 homology cover")
names the content: `ker(pi_1 -> H_1(M; F_2))` and its deck group
`H_1(M; F_2)`, sheets as labels, `a`-edges switching `g -> g + a`, the
square as a local picture of the cover; citations W26/W29
(monodromy-built 2-complex covers), W61 (fixture presentations), W73
(functoriality).  All of that is implemented and measured here, on the
three frozen fixtures (T² grid, minimal RP², tetrahedron-boundary S² as
the `b_1 = 0` degenerate instance) plus a construction-only 5×5 torus
generality probe.  Nothing from P4/P5/P6 leaked in (nonclaims §10); no
rewrite system is defined on the cover; the P2 certificates consumed
(flatness/exactness machinery) are read from Work 2-2, not rebuilt.

## 1. The classifying labelling (§B)

A deterministic spanning tree (BFS from the smallest vertex, frozen
neighbor order) splits the edges: tree edges carry `lambda = 0`; each
non-tree edge closes a fundamental-group generator loop, and carries
that loop's certified class.  Measured label multisets (tree-dependent
data, frozen):

```text
T^2    tree 8, generators 19   labels 16x(0,0)  5x(1,0)  3x(0,1)  3x(1,1)
RP^2   tree 5, generators 10   labels 10x(0)  5x(1)
S^2    tree 3, generators  3   all labels ()
```

Flatness is a gate, not a theorem: all 18/10/4 face sums vanish
(replayed twice — once in-place, once through the Work-2-2
`EdgeLambdaLabelling` flatness certificate for T²/RP²).  The labelling
is **non-exact on the base** with a closed witness cycle pairing
nonzero — `(1, 0)` on T², `(1,)` on RP² — and the witness pairing
equals the Work-2-4 dual-cocycle class of the same cycle (engine
agreement; this check is what surfaced the engine repair of §8 D6).
For S² the labelling is the empty one (no named basis; handled
in-place).

## 2. The cover complex (§C)

Sheets are `H_1(X; F_2)` elements (4/2/1 per fixture, canonical sorted
order); an edge `e` lifts from sheet `s` to `s + lambda(e)`; a face
lifts to a genuine triangle *because* `lambda` is flat (the three
lifted sub-edges coincide with edge lifts exactly when the face sum
vanishes — the flatness gate and the lift-construction gate are the
same check).  The cover is constructed as an honest
`SimplicialSurfaceFixture` (closed-surface and circle-link screens run
fail-closed) with `n_sheets` lifts per base simplex:

```text
T^2    4 sheets  36/108/72  chi 0 = 4*0   orientable; cover betti (1,2,1)
RP^2   2 sheets  12/30/20  chi 2 = 2*1   orientable; cover betti (1,0,1)
S^2    1 sheet    4/6/4   chi 2 = 1*2   identity cover (cells equal)
5x5    4 sheets 100/300/200 (construction-only generality; betti (1,2,1))
```

The cover homology is certified by the Work-2-2 engine on the cover
itself: on T² the named basis is the pair of **doubled lifts**
`double(a)`, `double(b)` (each base basis cycle traversed twice — 6
cover edges — closing in the cover); on RP² the cover has `b_1 = 0`, and
`double(x)` **bounds through an explicit 2-chain with |W| = 10 faces** —
the Work-72 doubled filler realized as certified cover data (over F₂
the doubled *chain* is empty, Work 2-4 §E; the doubled *loop* is this
bounding cycle — both readings recorded).  Sage cross-checks every
cover: `H_1(T^2-cover; Z) = Z x Z`, the RP²/S² covers have trivial
`H_1`, `chi` and `F_2` dimensions agree, and the RP² cover passes the
12/30/20 orientable screens (= S² by the cited classification of closed
surfaces, Work-2-2 §2 precedent).

## 3. The deck action (§D)

Sheet translations `(v, s) -> (v, s + g)`: measured on every fixture —
free (no nonidentity element fixes any vertex), transitive on every
fiber `{v} x sheets` (the *full group* orbit; a single permutation has
order ≤ 2 and is the wrong test — §8), the group law
`sigma_g . sigma_h = sigma_(g+h)` holds entrywise, and the deck
preserves cells with `p . sigma_g = p` on vertices, edges, and faces.
The charter's §4 local picture is realized globally: the transition
tables (8 entries on T², 2 on RP² — exactly the Work-2-2 §3 reading-3
table) are non-vacuous (each unit label occurs on real base edges), and
**every one of the 108/30/6 edge lifts switches sheets by exactly
`lambda(e)`**.

## 4. The `pi_1 -> H_1` map (§E)

- **generators**: all 19/10/3 generator loops are path-lifted vertex by
  vertex through the cover; each lift endpoint equals `lambda(e)` and
  the certified class of the loop (three-way replay);
- **exhaustive**: the classifying property `<lambda, z> = [z]` is
  measured on **all** cycles of every fixture — 524,288 + 1,024 + 8
  cycles (the full cycle spaces of Work 2-4, never sampled);
- **named cycles**: `a`, `b` lift to open paths ending on sheets
  `(1,0)`, `(0,1)`; each doubled lift closes (6 cover edges);
- **tree robustness**: BFS-tree and DFS-tree constructions yield covers
  with isomorphic 1-skeleta (Sage graph isomorphism) and equal `chi`;
- **structural agreement**: Sage `pi_1` abelianizations of the bases
  (`Z x Z`, `Z/2`, trivial) match the certified `b_1` /
  nonorientability data.

## 5. Pullback exactness — the Work-2-2 §4 resolution (§F)

The pullback labelling `lambda~(e~) = lambda(p(e~))` on the cover is
flat and **exact**, with the exactness witness equal to the sheet
coordinate (up to one global constant, measured both ways: the
certificate's potential and the hand-replayed `delta(sheet) =
lambda~` on every cover edge) — while `lambda` is non-exact on the base
(§1).  Work 2-2 §4's finding — the square alone sees no flat-non-exact
labelling, non-exactness is a carrier phenomenon — is thus resolved as
measured data: **the classifying cover kills the class exactly**.

## 6. Functoriality under basis change (§G; W73 duty)

Relabelling homology generators is a functoriality obligation, not
notation (Work-73's failed `FI` upgrade is the warning).  For every
element of `GL(2, F_2)` (identity, swap, shear, swap·shear) on T²:
the transported labelling `lambda' = M . lambda` is flat;
`<lambda', z> = M[z]` holds on **all** 524,288 cycles; the cover cells
are carried **bijectively** by `(v, s) -> (v, M s)` (canonical
coordinate representation); and the deck tables conjugate:
`phi . sigma_g = sigma'_(M g) . phi`.  RP²: `GL(1, F_2)` is trivial —
recorded as vacuity, not skipped silently.

## 7. Adversarial controls executed (all fail-closed; vacuity-checked)

| id | control | outcome |
|---|---|---|
| G1 | non-flat `lambda` (one label flipped) | the flatness gate raises listing offending faces; the cover constructor refuses before building any cells |
| G2 | tampered payloads: dropped face lift, swapped deck permutation entries, flipped lambda value, permuted parent table | `verifies()` → False, each asserted different from the honest object first |
| G3 | forged EXACT claim on the base (kind swapped on the non-exact certificate) | no potential replays (`sheet_potential` fails closed on the empty witness); the engine itself refuses to materialize a `PotentialLabelling` |
| G4 | scope guards: `require_sheet_scope(7)`, singular change-of-basis matrix | both raise |
| G5 | `walk_of_cycle` on a non-cycle edge subset (odd-degree vertices) | raises |
| — | vacuity discipline | S² (`b_1 = 0`) probes on named bases/witnesses/unit labels are not run as pass/fail gates; degenerate handling printed |
| — | scope grep | no `Phi` / bistellar / `M_total` / sympy / cup oracles (the contract sentence exempted); module imports only `apoly.homology_labels`, `apoly.homology_rewrite`, stdlib |

## 8. Process log and decisions

The fail-closed discipline did real work during construction: my first
deck-transitivity replay used the orbit of a *single* permutation (order
≤ 2 — wrong for 4 sheets) and was replaced by the full-group orbit
check; my first functoriality claim ("cover cells identical") was false
as stated — vertex ids depend on the sheet ordering, and the honest
statement is the transport bijection `(v, s) -> (v, M s)` with
conjugated deck tables (now measured); the §C branch condition
initially keyed on the *base* `b_1` and misrouted RP² (whose cover has
`b_1 = 0`) into the basis branch — the bounding-witness branch is the
correct home and is where the W72 filler lives; a forged-EXACT probe
crashed `sheet_potential` with a `KeyError` instead of failing closed
(hardened).  The review pass then found one substantive defect *in the
prior engine* (§9 R2) — repaired under the discipline below.

Decisions:

- **D1** — the classifying labelling is built on a frozen BFS tree; its
  tree-dependence is measured away twice (the classifying property is
  exhaustive over the full cycle space, and BFS/DFS covers are
  graph-isomorphic with equal `chi`).
- **D2** — the cover is an honest `SimplicialSurfaceFixture`: the
  closed-surface and circle-link screens run at construction; the
  flatness gate and the face-lift closure gate are the same check
  (non-flat `lambda` cannot produce closed face lifts).
- **D3** — cover homology is certified by the same lineage engine on
  the cover complex; on covers with `b_1 > 0` the named basis is the
  doubled lifts of the base basis cycles; on `b_1 = 0` covers the
  doubled lifts must *bound*, and the bounding 2-chain is exhibited
  (the Work-72 doubled filler as data — deliberately a certificate, not
  a slogan).
- **D4** — functoriality is measured as transport, not identification
  (Work-73 duty): cells bijectively via `(v, s) -> (v, M s)`, deck
  tables conjugated; the naive "identical cells" reading was caught
  wrong during execution and corrected.
- **D5** — ledger id `homology.homology-cover` from the charter §7
  indicative list; insertion strictly additive (verified against `git
  HEAD`: all 108 pre-existing records byte-identical, 24 insertions, 0
  deletions).
- **D6** — the engine repair (§9 R2): `_graph_loops` in
  `apoly/homology_labels.py` omitted the closing edge of each simple
  cycle, so non-exactness *witnesses* could be open paths, for which
  the separation argument ("a coboundary pairs zero with every cycle")
  does not type.  The fix appends the closing edge (5 lines, commented
  as the Work 2-5 repair).  The solver that decides exactness *kinds*
  was always sound; every previously certified kind and gate is
  unchanged: exp202 and exp203 replay **byte-identical**, exp201
  differs in exactly one printed witness value
  (`(1, 1)` → `(1, 0)`, both nonzero and separating — the old value
  was the pairing of the open path).  `work2-2.md` stays immutable as
  a historical log; this entry is its erratum record.
- **D7** — the 5×5 grid torus is construction-only generality (its
  2^51 cycle space is out of exhaustive scope by the Work 2-4 frozen
  guard); no rewrite system is defined on any cover (P4 territory).

Runtime ≈ 7.4 s (exhaustive passes dominate: 1 + 4 transports ×
524,288-cycle classifying checks); two independent runs byte-identical;
exp201/202/203 re-run PASS after the engine repair.

## 9. Independent review record (read-only attack)

| id | finding | disposition |
|---|---|---|
| R1 (substantive, positive) | link-level covering verification with Sage: every cover vertex's link is graph-isomorphic to the projected base vertex's link (36/12/4 vertices across fixtures) — the local-isomorphism reading of the covering, engine-2 | recorded as backing for the covering claims |
| R2 (substantive — **engine defect, repaired**) | the Work-2-2 exactness witness enumerator `_graph_loops` omitted each simple cycle's closing edge; witnesses could be open paths (demonstrated: the T² classifying labelling's first witness `((0,7),(6,8),(7,8))` has two odd-degree vertices), for which "coboundaries pair zero" does not apply; `verifies_with` replays the same summation, so the internal replay could never catch it | repaired in place (§8 D6) with the closing edge appended; witness degrees all 2 after repair; exp202/exp203 byte-identical replays, exp201 one-line witness change, all kinds/gates unchanged; prior logs immutable, erratum recorded here and in the ledger row's `forbidden_wording` |
| R3 | beyond-builtin forgeries, vacuity-checked: tampered edge lift (target vertex moved), reversed sheet order, identity permutation forged as a nonidentity deck element, malformed complex fixture | all rejected fail-closed |
| R4 | engine-3 agreement on a 2000-cycle deterministic sample: `lambda`-pairing coordinates == `certify_cycle_class` lift-witness reduction (the Work-2-2 reduction engine, independent of dual cocycles) | recorded |
| R5 | hand replay of the pullback exactness on the RP² cover: `delta(sheet) = lambda~` on every cover edge, independent of the certificate path | recorded |
| R6 | deck orbits of face lifts == full lift fibers (spot-checked 6 base faces on T²) — freeness of the cell action | recorded |
| R7 | ledger surface: all 108 pre-existing records byte-identical to `git HEAD`; exactly one record and one `artifact_index` key added | confirmed (D5) |

Disposition: the substantive defect R2 repaired (D6); R1/R4/R5/R6
recorded as positive backing; no change to the Work-2-5 scope, the
ledger status, or any nonclaim.

## 10. Nonclaims

- "Cover" always means *the* mod-2 homology cover
  (`ker(pi_1 -> H_1(X; F_2))`) of the three named fixtures (plus the
  construction-only 5×5 torus); no other finite cover, no universal
  cover, no subgroup-lattice statement, no infinite construction.
- The RP² cover "= S²" rests on the cited classification of closed
  surfaces (Work-2-2 §2 precedent); all combinatorial screens replay.
- No rewrite system, normal form, or confluence claim is made on any
  cover (P4 content lives on the base); no arithmetic move is combined
  with anything here (P12); no `Phi_M` evaluation or cup product is
  consulted (P6).
- The classifying property, deck laws, and lift checks are *measured*
  on finite fixtures (exhaustively on cycle spaces); no statement about
  other complexes is made.
- The doubled-lift basis on T²'s cover and the bounding filler on RP²'s
  cover are certificates of these complexes, not a transfer map,
  homotopy equivalence, or spectral-sequence claim.
- The `pi_1 -> H_1` verification is the path-lift/classifying-property
  replay plus Sage structural agreement; no group isomorphism theorem
  is claimed beyond the measured regular action.
- F₂ coefficients only; relabelling transport is verified for the
  measured `GL(2, F_2)` cases on T², not asserted for arbitrary
  coefficient systems.

## 11. Next steps (charter §9 ordering)

1. **P6 continuation**: defect-corrected `Phi_M` candidates (the three
   theory §10 remedies as explicit constructions), measured against
   Work 2-3's exhaustive single-move classification — the natural
   falsifier suite; the cover's sheet labels are now available as a
   labelling source if the remedy constructions need them.
2. **P5** (as needed by P6): intersection tables are already certified
   three ways on the frozen fixtures (Work 2-2 §5); extend only if a
   `Phi_M` remedy demands new carriers.
3. **P2 cleanup (optional)**: the exactness-witness repair (§8 D6)
   closes the only known gap in the Work-2-2 engine; a future P2
   certificate row can cite this log rather than reopen the module.
