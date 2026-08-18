# Work 2-3 — `Phi_M` on the torus and the guarded Pachner-defect measurement

Status: complete.  Second implementation chunk of the lineage-2 charter
(`work2-1.md` §9 ordering; `work2-2.md` §13 step 1).  Scope selected,
executed, adversarially reviewed, and logged here.  Two ledger rows inserted
(`homology.cup-face-evaluation`, `homology.phi-move-defect`); no lineage-1
record, log, experiment, or module modified (verified against `git`; ledger
prefix byte-identical to `HEAD`).

Date: 2026-08-19

Artifacts:

- `apoly/phi_m.py` — the label-algebra interface (presented `F_2` rings +
  the `Z[X]` descent algebra), the cup-face evaluator `Phi_M`, fully
  labelled polygonal carriers, the guarded bistellar moves (1-3/1-k, 3-1,
  2-2) with replayable move certificates and histories, the universal
  defect `Theta`, the exhaustive single-move classification, the abstract
  pattern language, the cap-product Poincare-duality table of the grid
  torus with `Z(K) = PD(Phi_M(K))` readings, the untwisted label-sum
  remark, and the `M = pt` descent regression with its negative control;
- `experiments/exp202_phi_m_moves.py` — one deterministic fail-fast
  experiment (§A–§H), runtime ≈ 55 s, byte-identical across runs;
- `work2-3.md` (this log);
- `theorem-ledger.json` — append-only insertion of the two sanctioned rows.

---

## 0. Scope selection

The charter fixes the post-2-2 ordering ("P6's `Phi_M` on the torus with
the Pachner-behaviour measurement — the lineage's first open-probe"), and
work2-2 §13 restates it as step 1.  That cut was taken verbatim: define
`Phi_M` for `M = T^2` over `F_2[alpha,beta]/(alpha^2,beta^2)`; regress at
`M = pt` against exp05 behaviour; measure behaviour under guarded Pachner
moves, expecting non-invariance — "the measurement is the result".  Two
sanctioned extensions came with the same cut, both inside P6's content
line: the `S^2`/`RP^2` ring instantiations (charter §1.7's "different
manifolds give different arithmetic" — used only as relation-ideal
comparison data), and the fixture realization of `Z(K) = PD(Phi_M(K))`
(charter eq. (9), P6 content).  Nothing from P3/P4/P8/P9 leaked in
(nonclaims in §11); no correction complex, `mu`-transfer, or macroface
remedy was constructed (theory §10 remedies stay cited targets).

## 1. The label algebras and `Phi_M` (§A; ledger `homology.cup-face-evaluation`)

`Phi_M` is polymorphic in a minimal commutative-algebra interface
(`LabelAlgebra`): **presented finite `F_2` rings** (Work 2-2's
`QuotientMonomialAlgebraF2` — `H^*(T^2)`, `H^*(S^2) = F_2[u]/(u^2)`,
`H^*(RP^2) = F_2[x]/(x^3)`, all three cross-checked against Sage's
`cohomology_ring` on the fixtures: `a^2=b^2=0, ab = top`; `x^2 = top`,
`x^3 = 0`; `u^2 = 0`) and the **`Z[X]` degree-0 algebra** for `M = pt`.
Carriers are *fully labelled* polygonal complexes (every vertex semantic,
every vertex labelled — the `A_cup` discipline; the Work-80 inert-mesh
policy is honored by excluding mesh vertices from `Phi_M`-carriers
entirely), and

```text
m(F) = smile_{v in F} ell(v)   (order-free over F_2: no ordering
Phi_M(K) = sum_F m(F)            convention, charter repair D2)
```

Face-level relation-ideal facts computed on carriers: `alpha^2*beta = 0`
on `T^2` while the carrier survives; the founding square of Work 2-2
re-read as an `A_cup` quadrilateral carrier with `Phi = alpha*beta`; the
tetrahedron-boundary carrier (closed, screen replayed) with
`Phi_{T^2} = alpha + beta`.

## 2. The `M = pt` descent regression (§B; charter §3, gate G5')

The generic evaluator over `Z[X]` (`phi_pt_generic`: plain product of all
vertex labels per face — the cup product at a point) must equal, on the
exp05 case set plus the sign case, Work 2-2's independent `phi_point`,
lineage-1 `K.value()`, and exp05's `decorated_cup_value`: all five cases
pass on all four implementations.  The negative control (a sign-dropping
evaluator) is caught — the gate is non-vacuous.  Payload round trips for
`Z[X]` are exact (`srepr`/`sympify`).  This is the standing descent
regression for every future `Phi_M` implementation.

## 3. The manifold as relation ideal, executable (§C)

An `AbstractPattern` is a triangle of monomials over abstract generators
`g1, g2` plus a 1-3 new-vertex monomial (with a zero-label sentinel);
instantiation maps are frozen data (`T^2: g1 -> alpha, g2 -> beta`;
`S^2, RP^2`: both to the single generator).  Values in different rings are
never identified — only zero-flags are compared.  Computed table
(cell = face value | 1-3 defect):

```text
pattern                     T^2              S^2        RP^2
all ones                    1 | 0            1 | 0      1 | 0
(g1,g2,1 | g1)          a*b | 0            0 | 0      x^2|x^2
(g1,g2,1 | g1g2)        a*b | a*b          0 | 0      x^2|x^2
dead face (0,g1,g2|1)     0 | a*b          0 | 0        0|x^2
```

**Finding.**  Whether a *fixed* abstract pattern defects is decided by the
ambient manifold's relation ideal: `(g1,g2,1|g1)` defects only on `RP^2`;
`(g1,g2,1|g1g2)` defects on `T^2` and `RP^2` but not `S^2`; a dead
(0-labelled) face *resurrects* under a unit-labelled stellar subdivision
with defect exactly `g1*g2`.  The charter §1.7 slogan — the topology of
the ambient manifold becomes the relation ideal of the arithmetic — is
executable at the level of face values and move defects.

## 4. `Z(K) = PD(Phi_M(K))` on the grid torus (§D; charter eq. (9))

Cap products implemented on chains with the Alexander-Whitney
front/back convention matching Work 2-2's `cup_aw`: `alpha cap (v0v1v2) =
alpha(v0v1)*(v1v2)` (a 1-chain), `gamma cap (v0v1v2) = gamma(t)*(v2)` (a
0-chain).  The certified duality table (`TorusPoincareDuality`,
replayable):

```text
PD(1)         = [T^2]   the fundamental 2-cycle (all 18 triangles)
PD(alpha)     = z_b     14-edge 1-cycle, class witness (0,1), |W| = 11
PD(beta)      = z_a      3-edge 1-cycle, class witness (1,0), |W| = 6
PD(alpha*beta)= [pt]    0-chain of 3 vertices (odd = point class)
```

The duality is *crossed* (`alpha` counts row-windings and realizes the
column cycle).  Certificates: coclosedness and dual-basis pairings of
`alpha, beta`; cycle property of the caps; explicit 2-chain class
reductions (Work-83 lift discipline); and the cap-associativity identities
`<y, x cap [M]> = <y smile x, [M]>` on all informative pairs, zeros
included — no ill-typed pairing is ever formed.  Readings computed:
`Z(triangle with labels (1,alpha,beta)) = [pt]`; `Z(tetrahedron boundary)
= z_a + z_b` — the founding square's `a+b` class of Work 2-2 re-emerging
as `PD(Phi_M)`.  **Geometric drift**: subdividing the triangle carrier
with a dead (`u = 0`) vertex sends `Phi` from `alpha*beta` to `0`, i.e.
`Z` from `[pt]` to `0`; the drift `Z_after + Z_before` equals `PD(defect)
= [pt]` exactly.  The charter §1.7 pipeline — polyhedral incidence ->
cohomological arithmetic -> homology class -> geometric cycle — is realized
end to end as replayable fixture data.

## 5. Guarded bistellar moves (§E; ledger `homology.phi-move-defect`)

A new move family on fully labelled carriers, frozen with its locality
contract (W88: nothing imported from lineage-1 `M_total`; W30 discipline:
guards + replayable histories): **1-3** (and 1-k) stellar subdivision with
the new vertex's label a *parameter*; **3-1** star collapse (degree-3
vertex, replacement face absent, screen preserved); **2-2** edge flip
(exactly two triangular incident faces, distinct opposite vertices, new
diagonal not already an edge, new faces absent, screen preserved).  Every
move emits a `MoveCertificate` that rebuilds both carriers from raw
payloads, re-checks the local replacement rule *structurally*, recomputes
both `Phi_M` values, and checks `Phi_after = Phi_before + defect` — no
defect formula is ever trusted.  Histories chain and telescope
(`Phi_last = Phi_first + sum of defects`, recomputed).

Computed witnesses (torus ring): 1-3 on the tetrahedron face `(1,alpha,beta)`
with `u = 0` defects by `alpha*beta` (the killed face resurrects); with
`u = 1` (the inert-mesh reading) it defects by `alpha + beta`; the 3-1
round trip has net defect `0` and restores the carrier; the 2-2 flip on
the octahedron boundary defects by `alpha + beta`; a 3-move history
(flip, subdivide, collapse) replays with telescoping; the 1-4 subdivision
of the founding square defects by `1 + alpha + beta`.  Illegal moves fail
closed: flip on a non-edge, 1-3 on an unknown face, 3-1 on a degree-4
vertex all raise (gate G8); on the tetrahedron boundary *no* 2-2 flip is
legal at all (every diagonal already exists — recorded as guard data).

## 6. The universal defect `Theta` and the exhaustive classification (§F)

**Finding (the headline measurement).**  Over `F_2` the defect of every
bistellar move in the family is the *same universal cochain* — the
tetrahedral boundary sum

```text
Theta(w,x,y,z) = wxy + wxz + wyz + xyz = Phi(partial Delta^3),
defect_1-3(u,a,b,c) = Theta(u,a,b,c),   defect_2-2(a,b,c,d) = Theta(a,b,c,d),
```

verified by term expansion (the four terms are the faces of the tetrahedron
on the four involved labels) and by certificate recomputation on all
sampled quadruples.  The move algebra of `Phi_M` is governed by lineage-1's
tetrahedron arithmetic — the Work-35/41 obstruction and the lineage-2
defects are one object.

**Exhaustive single-move classification** (all label quadruples of each
ring; both moves; replayed; independently recomputed by the review with
sympy quotient arithmetic — exact agreement):

```text
ring    move   zero-defect/total   density     u=0 slice     u=1 slice
T^2    1-3     17920/65536         27.3%      1664/4096      576/4096
T^2    2-2     17920/65536         27.3%           —             —
RP^2   1-3      1216/ 4096         29.7%       256/512         96/512
RP^2   2-2      1216/ 4096         29.7%           —             —
S^2    1-3       136/  256         53.1%        44/64          24/64
S^2    2-2       136/  256         53.1%           —             —
```

(`T^2`: exactly `35/128`; `RP^2`: `19/64`; `S^2`: `17/32`; the 1-3 and
2-2 columns coincide on every ring — forced by the `Theta` identity.)
**Conclusion (measured):** `Phi_M` is *not* move-invariant in general;
the zero-defect configurations are a measured minority on `T^2` and
`RP^2`; the density itself is manifold-dependent; and the `u = 1`
(inert-mesh) slice is *worse* than `u = 0` on every ring — the naive
"mesh vertices are invisible" subdivision is the more defect-prone one.

**The `Z`-coefficient shadow.**  At `M = pt` over `Z` the stellar defect
is `u(ab+bc+ca) - abc` (minus, not plus): `u = 0` gives `-abc` — the
classical Work-35/41 non-invariance as the symbolic shadow of `Theta`;
the all-ones configuration defects `2` over `Z` but `0` over `F_2` — a
coefficient-ring effect, computed not assumed.  No exhaustive
classification exists at `Z[X]` (the algebra is infinite; the module
refuses to enumerate it).

## 7. The untwisted label-sum remark (§G; contrast with W43)

`sum_{(a,b,c)} a*b*c = (sum a)(sum b)(sum c) = 0` on all three presented
rings (each monomial appears an even number of times; direct enumeration
cross-checked against the multilinearity identity).  **Remark:** an
*untwisted* state sum over the label algebra carries no information — the
corpus's one working `H^1(M;F_2)`-summing construction, W43's `Z_epsilon`,
separates `RP^3` from `S^3` through its `(-1)^{epsilon<alpha^3,[M]>}`
twist, not through the raw sum (cited; not re-implemented here).

## 8. Adversarial controls executed (all fail-closed)

| id | control | outcome |
|---|---|---|
| G5' | descent regression drift (generic vs phi_point vs K.value() vs exp05) | raises on drift; sign-dropping evaluator caught (non-vacuous) |
| G7 | tampered move certificates: defect bits flipped, after-face list edited, label substituted — each with the digest *honestly recomputed* | all rejected: `verifies()` -> False (the structural locality rules reject even a forgery whose `Phi` was made consistent) |
| G8 | illegal moves: flip on non-edge / on an everywhere-diagonal carrier, 1-3 on unknown face, 3-1 on degree-4 vertex | all raise with the guard reason |
| G9 | forged duality table: caps swapped, point class emptied | `verifies()` -> False |
| — | tampered classification (count off by one; replayed against the wrong ring) | `verifies()` -> False |
| — | tampered geometric readings (coefficients reversed on a non-palindromic carrier; `Phi` payload swapped) | `verifies()` -> False |
| — | gapped history (middle move dropped), zeroed mid-history defect | `verifies()` -> False |
| — | scope grep of the certificate surface | no `.value()` oracle, no `decorated_cup`, no `M_total`, no polynomial-equality oracle; the only comparisons against lineage-1 live in the sanctioned regression gate |
| — | vacuity discipline | every tamper probe is asserted to differ from the honest object before its rejection is counted (review repair; two vacuous probes were caught and redone during review) |

## 9. Process log and decisions

Executed in one pass; the fail-closed discipline caught two implementation
defects (a history-chaining test that was a valid prefix rather than a
broken chain; a scope-grep cut point that landed inside `__all__`), both
fixed by making the checks *meaningful* rather than by weakening them.
The review's substantive findings are in §10.

Decisions:

- **D1** — `Phi_M` is defined on a minimal label-algebra interface with
  two instantiations (presented `F_2` rings; `Z[X]` at `M = pt`), so the
  descent regression runs through the *same generic evaluator* the
  geometric case uses, not a parallel implementation.
- **D2** — the bistellar moves are implemented fresh for 2D labelled
  carriers under the W30 *discipline* (guards, replayable certificates
  and histories); W30's `apoly/pachner.py` is 3D `TetBall`-specific and
  is cited, not imported.
- **D3** — new-vertex labels are move *parameters*; the inert-mesh
  reading is recovered and recorded as the `u = 1` slice (`Theta(1,a,b,c)
  = ab+bc+ca+abc`), never silently substituted.
- **D4** — the pattern language carries a zero-label sentinel
  `(-1,-1)` so dead faces are expressible; instantiations of both
  generators into one-generator rings are frozen data.
- **D5** — ledger insertion strictly additive: two records, two
  `artifact_index` keys; `homology.phi-move-defect` is a new identifier
  beyond the charter §7 indicative list (sanctioned by "inserted when
  implementation begins"; the list was never exhaustive).  Verified:
  ledger prefix byte-identical to `git HEAD`.
- **D6** — `homology.phi-move-defect` typed `computed` with the measured
  negative stated in the object line ("not move-invariant in general");
  quantifiers frozen (all `16^4/8^4/4^4` label quadruples per ring per
  move; all history steps).

Runtime ≈ 55 s (dominated by the exhaustive classifications, each
constructed then replayed); two independent runs byte-identical; no
lineage-1 experiment touched (exp05 cases re-run inside the regression
gate; exp201 re-run, unchanged).

## 10. Independent review record (read-only attack)

The review re-derived the mathematics with different arithmetic, attacked
the gates with valid-digest forgeries, and audited the attack suite
itself for vacuity.

| id | finding | disposition |
|---|---|---|
| R1 (substantive) | two review probes initially "passed" the gates vacuously: a 2-2 tamper that replaced a flipped face by a face *already in the carrier* (no-op), and a coefficient reversal on the *palindromic* `(0,1,1,0)` reading of the tetrahedron (self-inverse) | probes redone genuinely (non-face replacement `(0,1,3)`; non-palindromic triangle carrier) — both gates reject; **vacuity discipline added to §H**: every tamper is asserted to differ from the honest object before its rejection counts |
| R2 (substantive, positive) | independent recomputation of all six classification counts with sympy quotient-polynomial arithmetic (a different engine from `QuotientMonomialAlgebraF2`): `17920/65536`, `1216/4096`, `136/256` — exact agreement on every ring and move | recorded here as the cross-check backing the `homology.phi-move-defect` counts |
| R3 | strongest forgery attempted: a 2-2 certificate whose after-carrier labels were subverted *and* whose defect was honestly recomputed to match the subverted `Phi`, digest recomputed | rejected by the structural rule "a 2-2 move cannot change labels" — the locality contract does work beyond `Phi`-recomputation; added to §H |
| R4 | manual re-derivation of the 1-4 square defect initially disagreed; re-derivation showed the review's own manual formula had transposed two vertex labels — the certificate's `1 + alpha + beta` is correct (`u(a+ab+b+1)+ab` at `u=1`) | no repair; recorded as a review miss |
| R5 | `Z[X]` payload round trip, tetrahedron no-flip guard, 3-1 round-trip net defect, cross-ring classification replay | all exact/caught; no repair needed |
| R6 | scope grep (second pass, after the `__all__` cut-point fix): certificate surface clean of evaluator oracles, `M_total`, move metavariables | confirmed; the only lineage-1 comparisons live in the sanctioned descent gate |

Disposition: both substantive findings addressed (R1 by repair — the
vacuity discipline; R2 by recording the independent counts); no change to
the Work-2-3 scope, the ledger statuses, or any nonclaim.

## 11. Nonclaims

- `Phi_M` is **not** claimed move-invariant anywhere; the measurement
  shows the opposite in general.  The classification is single-move, at
  presentation level, on the three named finite rings; multi-move
  behaviour is witnessed, not classified.
- No correction complex, `mu`-transfer, transferred face cochain, or
  macroface semantics is constructed; theory §10's remedies and the
  Work-35/41 classification remain cited context, not implemented claims.
- `Z(K) = PD(Phi_M(K))` is fixture data on the grid torus (cap-associativity
  and class reductions replayed); it is not a theorem about other
  manifolds, and Poincare duality is not re-proved.
- `Z`-coefficient `A_cup` remains deferred (charter repair D2); the
  `Z`-shadow of §6 is symbolic witness data at `M = pt`, where the degree-0
  product needs no ordering convention.
- No covers (P3), no dual complexes (P9), no embeddings (P8), no
  `K^vee`; the untwisted label-sum remark does not re-implement or
  re-interpret W43's state sum.
- `Phi_M` does not recover, refine, or classify scalar `Phi` (Work-58
  guardrail); at `M = pt` it *is* `Phi` by the regression, which is a
  descent requirement on implementations, not a theorem about future
  enriched syntaxes (charter §8).
- The dictionary lines of charter §2 remain targets; this work measured
  their failure modes, it did not promote them.

## 12. Next steps (charter §9 ordering)

1. **P4**: the rewrite system `Z <-> Z + partial W` on `F_2` 1-cycles of
   the torus fixture — confluence modulo boundaries, equivalence classes
   as `H_1` elements; the W18 cone-contraction scope banner carries over
   (a fibre-level contraction must be rebuilt if needed); W72's
   doubled-filler `Z/2` fixture is the precedent.
2. **P3**: the 4-sheet mod-2 homology cover of the torus fixture, with
   the deck action verified against the computed `pi_1 -> H_1` map —
   motivated by Work 2-2 §4 (the square alone sees no flat-non-exact
   labelling) and by this work's crossed duality table.
3. **P6 continuation (later chunk)**: defect-corrected `Phi_M`
   candidates (the three theory §10 remedies as explicit constructions),
   measured against the exhaustive single-move classification recorded
   here — the natural falsifier suite for any invariance claim.
