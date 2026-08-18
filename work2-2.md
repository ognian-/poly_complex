# Work 2-2 — The label contract and the founding torus square

Status: complete.  First implementation chunk of the lineage-2 charter
(`work2-1.md` §9).  Scope selected, executed, adversarially reviewed, and
logged here.  Two ledger rows inserted (`homology.label-contract`,
`homology.torus-square`); no lineage-1 record, log, or experiment modified
(verified against `git` and by structural comparison of the ledger prefix).

Date: 2026-08-18

Artifacts:

- `apoly/homology_labels.py` — the frozen label contract, the named-basis
  `F_2` label types, the exact `F_2` elimination engine with Work-83 matrix
  snapshots, the two fixtures, the square in its four readings, intersection
  and cup certificates, both label algebras, the first algebra-comparison
  certificates, and the `M = pt` regression surface;
- `experiments/exp201_homology_labels.py` — one deterministic fail-fast
  experiment (§A–§H), runtime ≈ 2 s, byte-identical across runs;
- `work2-2.md` (this log);
- `theorem-ledger.json` — append-only insertion of the two sanctioned rows.

---

## 0. Scope selection

The charter fixes the first chunk in §9 ("Suggested Work 2-2 — the label
contract and the torus square").  That cut was taken verbatim: freeze the
typed alphabets `A_grp`/`A_cup`/`A_alg` with equality conventions and the
inert-mesh policy under the W79 gates; build a certified `T^2` fixture and
compute `H_1(T^2; F_2) = (Z/2)^2` with explicit cycle representatives
`z_a`, `z_b`; realize the square in all four readings with a replayable
flatness certificate; compute both multiplication tables, the full mod-2
intersection table, and the integral determinant form on primitive lattice
vectors; record the first algebra-comparison instance (`e_a -> 1 + alpha`
on `T^2`, failure at `RP^2`); and pass the `M = pt` regression against
exp05.  Nothing from P3/P4/P6/P8/P9 leaked in (nonclaims in §11).

One fixture-level decision (D1, §10): the torus carrier is the direct
3×3 grid torus (9 vertices / 27 edges / 18 triangles) rather than the
boundary of the W61 solid-torus fixture — the charter's explicitly
sanctioned alternative ("a direct minimal regular-CW torus with a
replayable homology certificate").  This keeps exp201 free of the opaque
Regina trust boundary; W61 remains the cited fixture source for later
paths, and Sage (the pinned works-60/61 backend discipline) supplies the
independent homology cross-checks.

## 1. The label contract (§A; ledger `homology.label-contract`, status `definition`)

Frozen as data in `LabelContract` (digest
`f2cdf766b16c242e2ee94cb50c2c51b1b0305cbb155d57a7fc0db396b36c749b`):

- the three typed alphabets of charter §2, realized as distinct Python
  element types (`F2Element` over a *named* `F2Basis` for `A_grp`;
  `QuotientMonomialAlgebraF2.Element` for `A_cup`; `GroupAlgebraF2.Element`
  for `A_alg`), each accepted only by its own alphabet;
- **equality conventions**: label equality is structural and
  alphabet-relative — identical coefficient tuples under different named
  bases are unequal, and cross-basis arithmetic raises (the executable
  Work-73 trap).  Basis change is an explicit `F2BasisChange` transport
  with rank-verified bijectivity and round-trip replay;
- **inert-mesh policy** (Work 80): labels attach to semantic vertices
  only; a label on a mesh vertex — including a zero label — is a
  constructor error (gate G2);
- **coefficients** (charter repair D2): `F_2` default; `Z`-coefficient
  `A_cup` requires a closed oriented carrier plus a declared ordered-face
  convention and is deferred to the P6 works;
- **W79 gates adopted verbatim**: no check consults `Phi` or any
  polynomial-equality oracle; canonical representatives are chosen by
  lexicographic order alone; no move schema and no metavariables exist in
  this module; every forgery fails closed with `HomologyLabelError`.

## 2. Fixtures and exact F_2 certificates (§B, §G)

**Grid torus** `torus_grid(3)` (requires n ≥ 3 to stay simplicial):
constructor asserts closed-surface screens (every edge in exactly two
triangles, every vertex link a circle), orientability, and chi = 0.
Boundary matrices are frozen as Work-83 `IntegerMatrixSnapshot`s
(`d1` digest `1c9e1f26cb7cfeb6…`, `d2` digest `0cf0b45a4a38feba…`),
the chain condition `d1·d2 = 0` is checked entry by entry, and
`certify_homology_f2` proves with exact elimination:

```text
betti = (1, 2, 1);  rank d1 = 8, rank d2 = 17
z_a = row loop at j=0, z_b = column loop at i=0  (explicit edge subsets)
independence: no nonempty sub-combination of {z_a, z_b} bounds (no-lift)
spanning:     rank d2 + 2 = dim ker d1 = 19
fundamental 2-cycle = all 18 triangles (a cycle, checked)
```

`certify_cycle_class` reduces `z_a + z_b` to coordinates `(1, 1)` with a
lift witness (Work-83 discipline: the other three sub-combinations fail to
lift).  Sage cross-check agrees: `H_1(·;F_2) = F_2^2`, `H_1(·;Z) = Z x Z`,
`H_2(·;F_2) = F_2`.

**RP^2** `rp2_minimal()`: the W60/W61 fixture panel has no `RP` data, so
the charter's "abstract certified computation" branch was taken — the
6-vertex antipodal quotient of the icosahedron boundary, built from exact
`sympy` coordinates (antipodal vertices are never adjacent, so the
quotient is an honest simplicial complex: 6/15/10 cells).  Screens:
closed, non-orientable (verified by the corrected orientation
2-colouring), chi = 1; exact `F_2` betti `(1, 1, 1)`; Sage cross-check
`H_1(·;Z) = C2`, `H_1(·;F_2) = H_2(·;F_2) = F_2`.  The homeomorphism
claim "fixture = RP^2" rests on the classical classification of closed
surfaces and is cited, not re-proved; every ring computation replays on
the fixture itself.

## 3. The square in its four readings (§C; exit condition 1)

`TorusSquare` realizes, and `verify()` replays:

1. **vector space** — the 4×4 addition table on `{0, a, b, a+b}` (XOR);
2. **Cayley square** — all 4 commutativity squares; every horizontal edge
   has difference `a`, every vertical edge difference `b`; both paths
   `0 -> a -> a+b` and `0 -> b -> a+b` arrive at `a+b` (the `r = 2`
   instance of the cube check, which also runs at `r = 3`: 24 squares);
3. **sheet transitions** — the full 8-entry transition table as a regular
   `(Z/2)^2`-set with no fixed sheets (the *local* cover reading; the
   actual 4-sheet cover of the fixture is path P3 and is not claimed);
4. **geometric cycles** — `0 ↦ ∅`, `a ↦ z_a`, `b ↦ z_b`,
   `a+b ↦ z_a ⊕ z_b` with the class certificate of §2.

The identity potential on the square has a replayable flatness certificate
(digest `4f0edb00372314e1…`) and an exactness witness.

## 4. Potentials and flatness (§D; path P2 first step, exit condition 3)

A design fact surfaced immediately: with potentials `g` as primitives,
`lambda = delta g` is flat *by telescoping* — the flatness check is vacuous
for derived labellings.  The gate's real attack surface is a **raw edge
labelling offered as flat**, so the contract gained `EdgeLambdaLabelling`
(`lambda: E -> H_1(M;F_2)` with flatness checked face by face) beyond the
charter's §1.3 sketch; `PotentialLabelling` remains the derived object
(decision D2).  Certified results on the torus carrier:

```text
lambda(row)=a, lambda(col)=0, lambda(diag)=a   flat, NON-exact
                                               (witness cycle z_row pairs to a)
lambda(row)=a, lambda(col)=b, lambda(diag)=a+b flat, NON-exact (pairs to (1,1))
zero lambda                                    flat, exact
```

Non-exactness is witnessed by an explicit 1-cycle pairing nonzero — a
coboundary pairs zero with every cycle, so the witness is a fail-closed
separation.  A perturbed labelling (`lambda(diag) = 0`) raises at the
flatness gate (G1), listing the six offending faces.

**Finding (exhaustive).**  All 64 flat `F_2^2`-valued edge labellings of
the square carrier (among 4^4 = 256 total) are exact: the square, a disk,
sees no flat-non-exact labelling — non-exactness is a carrier (`H^1`)
phenomenon.  The square alone cannot see the second cohomology; this is
the first concrete motivation for the P3 cover reading.

## 5. Intersection (§E; path P5)

- Lattice: 32 primitive vectors in `[-3,3]^2`; the determinant form
  `(p,q)·(r,s) = ps − qr` is alternating (all self-intersections zero) and
  antisymmetric (`a·b = −b·a` over `Z`, equal mod 2) — orientation
  sensitivity recorded honestly, not hidden (control G6: reversing all
  face orientations leaves every `F_2` certificate byte-intact).
- The full 4×4 mod-2 table matches the charter's §1.6 table.
- **Geometric parity**: with shifted transverse representatives
  (`z_a` at j=0 vs j=1, `z_b` at i=0 vs i=1), the parity of shared
  vertices reproduces the table entrywise; the transversality guard
  rejects edge-sharing pairs fail-closed.  A second, independent shift
  (j=2, i=2) reproduces it again (review R1).
- **Cup agreement**: the structural cocycles `alpha` (row+diagonal) and
  `beta` (column+diagonal) are certified coclosed, dual to `z_a, z_b`,
  and evaluate `(alpha^2, beta^2, alpha·beta) = (0, 0, 1)` on the
  fundamental class (Alexander–Whitney over `F_2`).

**Finding (computed, fixture-level).**  Triple agreement — lattice
determinant mod 2 = geometric parity = cup evaluation, entrywise on the
4×4 table — the fixture instance of charter eq. (2) (`PD(x·y) = PDx ⌣
PDy`).  Recorded as a computed fixture fact; the general dictionary line
remains a target (nonclaim).

## 6. Both multiplication tables (§F; exit condition 2)

Side by side as certified data: the group algebra
`F_2[(Z/2)^2]` (`e_g · e_h = e_{g+h}`, `e_a² = e_0 = 1`) and the cup ring
`F_2[alpha,beta]/(alpha², beta²)` (`alpha·beta` generates `H^2`,
`PD -> [pt]`).

**Finding (negative, and load-bearing).**  The naive discriminator
"square-zero element count separates the two tables" is *refuted*: both
algebras have exactly 8 square-zero elements of 16 — as they must, since
they are ungraded-isomorphic (§7).  Gate G4 was redesigned accordingly
(decision D3): a table *declared* to realize multiplication-as-intersection
must agree entrywise with the independently certified geometric mod-2
table.  The cohomology declaration passes; the group-algebra reading
claims `a·a = e_0 ≠ 0` against the certified geometric `0` and fails
closed.  The gate is semantic, not enumerative.

## 7. The first algebra-comparison instance (§G; exit condition 4)

- `psi: e_a -> 1 + alpha, e_b -> 1 + beta` — **computed isomorphism of
  ungraded `F_2`-algebras** at the two presented finite algebras:
  linear bijection verified, unit preserved, multiplicativity verified on
  all 256 element pairs.  Status: `computed`, presentation level; the
  isomorphism deliberately forgets the grading and the intersection form
  (charter P7).
- **RP^2 separation**: on the fixture, the lex-first canonical generator
  `x` of `H^1` satisfies `x² = 1` on `[RP^2]`, and the value is certified
  **exhaustively over the entire class** — constant across all 64 vertex
  cochains `f` (every representative `x + delta f`).  The presentation
  `F_2[x]/(x³)` matches (dims per degree 1/1/1, `x² ≠ 0`, `x³ = 0`).
  The isomorphism invariant `dim span{x²}` separates: `2` for
  `H^*(RP^2; F_2)` versus `1` for `F_2[Z/2]` (every square in the group
  algebra is a scalar).  Square-zero counts agree (2/8 vs 2/4) and are
  recorded as non-separating secondary data.  **Conclusion: no ungraded
  isomorphism exists at RP^2; the `T^2` agreement is not a general
  phenomenon.**

## 8. The M = pt regression surface (§H; charter §3)

`phi_point` re-implements the degree-0 cup evaluation over `Z[X]`
independently (0-vertices kill faces, (−1)-vertices flip signs,
1-vertices invisible) and the gate requires
`phi_point == K.value() == decorated_cup_value` on the exp05 case set plus
a sign case (`-a-b`): all five pass.  The negative control (a sign-dropping
evaluator) is caught — the gate is non-vacuous (G5).  This is the descent
regression every future `Phi_M` implementation must keep passing.

## 9. Adversarial controls executed (charter §9 list, all fail-closed)

| id | control | outcome |
|---|---|---|
| G1 | non-flat labelling offered as flat (full and partial: 6 of 18 faces) | raises, offending faces listed |
| G2 | mesh vertex carrying a label (including a zero label) | constructor raises |
| G3 | basis change `(a,b) -> (a,a+b)` silently identified | equality False, arithmetic raises; explicit transport certified with round trip |
| G4 | group-algebra table passed off as the intersection/cohomology table | semantic gate rejects (`a·a = e_0` vs certified 0); naive count-based gate refuted and removed |
| G5 | `M = pt` regression failing silently | gate raises on drift; negative control proves non-vacuity |
| G6 | orientation reversal of the carrier | `F_2` certificates byte-intact under face reversal; integral antisymmetry recorded honestly |
| — | tampered certificates (cycle vector, betti, `psi` images, `RP^2` generator) | `verifies()` returns False in all four attacks |
| — | transversality attack (edge-sharing cycles offered to the parity counter) | raises |

## 10. Process log and decisions

Executed in one pass with the fail-closed discipline doing real work: five
implementation defects were caught and fixed *by the checks themselves*
(icosahedron vertex construction mangled the golden ratio through
`sp.Integer`; the first orientability test compared sorted positions and
was vacuously true; a dict-iteration bug in the flatness replay; the
isomorphism replay compared set size with vector-space dimension; the
exactness search initially searched bits instead of `H_1`-vectors).  The
substantive review findings are in §11.

Decisions:

- **D1** — direct grid-torus fixture (charter-sanctioned alternative),
  keeping the Regina trust boundary out of exp201; Sage cross-checks stand
  in for the pinned-backend role.
- **D2** — `EdgeLambdaLabelling` added as the primitive object; the
  charter's potentials-only sketch makes the flatness gate vacuous.
- **D3** — gate G4 redesigned after the square-zero refutation (§6).
- **D4** — ledger insertion strictly additive: two records, two
  `artifact_index` keys; top-level lineage-1 markers (`updated_after_work`
  etc.) deliberately untouched — they belong to the in-flight Audit-4
  shared-surface protocol, and the charter only sanctions row insertion.
  Verified: ledger prefix byte-identical to `git HEAD`.
- **D5** — `homology.torus-square` typed `computed` with fixture-scoped
  quantifiers (16 table pairs, 256 isomorphism pairs, 64 class
  representatives, all 27 edges / 18 triangles).

Runtime ≈ 2 s; two independent runs byte-identical; no lineage-1
experiment touched (exp05 re-run, unchanged).

## 11. Independent review record (read-only attack)

The review re-derived the mathematics independently (second shift
representatives for the parity table; the n=5 fixture; the square
exhaustive scan), tampered with every certificate class, attacked the
gates with forgeries beyond the built-ins (zero-label-on-mesh,
self-pairing cycles, partial non-flatness), verified the module imports
only `apoly.kernel_gap` and `apoly.topology`/`apoly.core` (read-only), and
confirmed by `git` that no lineage-1 file changed and that the ledger
prefix is byte-identical.

| id | finding | repair applied |
|---|---|---|
| R7 (substantive) | at n = 4 the cup certificate failed closed, and the failure is real mathematics: the structural cocycles `alpha, beta` are dual to the grid loops iff n is odd (for even n the seam edges are mispriced by the coboundary of the 0-cochain `(i,j) -> i mod 2`, and `alpha` pairs with the row loop as n ≡ 0) | `torus_cup_table` now rejects even n with the reason documented, and the dual-basis pairing axioms moved *inside* the certificate (`verifies` re-checks `⟨alpha, z_a⟩ = 1` etc. and that `z_a, z_b` are cycles); n = 3 and n = 5 replay, n = 4 raises; the even-n gate check was added to exp201 §E |
| R4' (substantive, pre-review) | the original gate G4 ("square-zero counts separate the tables", 8 vs 4) was mathematically wrong: both counts are 8, forced by the ungraded isomorphism | gate redesigned as semantic intersection-consistency against the certified geometric table (§6); refuted discriminator recorded as a finding |
| R2 | four certificate tamper attacks (cycle vector, betti, `psi` images, `RP^2` generator) | all rejected by `verifies()` — no repair needed, gates confirmed |
| R3 | three additional forgeries (zero-label-on-mesh, edge-sharing parity pair, partial non-flatness) | all caught fail-closed — no repair needed |
| R8 | the §D claim "the square sees no flat-non-exact labelling" was asserted but not certified | exhaustive scan added: all 64 flat labellings of the square are exact; claim now evidence-backed |
| R1/R5/R6 | second-shift parity, n = 5 fixture generality, scope grep (no `Phi_M`, no move schemata, no covers, no `K^vee`) | all pass; exit conditions of charter §9 confirmed met |

Disposition: both substantive findings accepted and repaired in place;
no change to the Work-2-2 scope, the ledger statuses, or any nonclaim.

## 12. Nonclaims

- No `Phi_M` is defined on any complex; no move invariance is asserted or
  tested (P6).
- No move schemata, no rewrite system, no covers, no dual complexes, no
  embeddings (P3/P4/P8/P9).
- The four readings of the square are certified to coincide *on this
  fixture and this basis*; nothing is claimed for other manifolds.
- The triple agreement of §5 is a computed fixture fact, not the dictionary
  theorem; every dictionary line remains a target.
- Homology labels do not recover, refine, or classify scalar `Phi`
  (Work-58 guardrail); separation results here go the other way.
- The `M = pt` descent is a regression requirement on implementations, not
  a theorem about future enriched syntaxes (charter §8).
- "fixture = RP^2" leans on the classical classification of closed
  surfaces; the ring computations stand on the fixture itself.

## 13. Next steps (charter §9 ordering)

1. **P6 first open probe**: define `Phi_M` on the torus over
   `F_2[alpha,beta]/(alpha²,beta²)`, regress at `M = pt` against this
   work's gate, and measure its behaviour under guarded Pachner moves
   (expected: not invariant without correction — the measurement is the
   result; W30 harness, W35/W41 obstruction cited).
2. **P4**: the rewrite system `Z <-> Z + partial W` on `F_2` 1-cycles of
   the torus fixture, with confluence modulo boundaries and equivalence
   classes recorded as `H_1` elements (W18 cone-contraction scope banner
   carried over; a fibre-level contraction is not available and must be
   rebuilt if needed).
3. Interleave P2/P3 certificates (the 4-sheet cover) as needed; the §4
   finding (the square alone cannot see flat-non-exactness) is the stated
   motivation for P3.
