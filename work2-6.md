# Work 2-6 — The three subdivision remedies as explicit constructions

Status: complete.  Fifth implementation chunk of the lineage-2 charter
(`work2-1.md` path P6 continuation; `work2-3.md` §12 step 3; `work2-4.md`
§10 step 2; `work2-5.md` §11 step 1).  Scope selected, executed,
adversarially reviewed, and logged here.  One ledger row inserted
(`homology.phi-move-remedies`, now 110 records); no lineage-1 record,
log, experiment, or module touched; no prior lineage-2 module modified
(the Work-2-5 repair of `_graph_loops` is the standing precedent — this
chunk needed none).

Date: 2026-08-20

Artifacts:

- `apoly/phi_remedies.py` — the three theory remedies: the
  `MacrofaceCarrier` (`S` + inert mesh `tau(S)`) with guarded mesh moves
  and the semantic stellar move; the `MuCarrier` (independent face
  weights) with conservation-law transfers; the correction complexes
  (universal tetrahedron patch, minimal monomial patch, port rule,
  corrected processes); and the exhaustive falsifier
  `classify_remedies` cross-checked against Work 2-3's classification;
- `experiments/exp205_phi_remedies.py` — one deterministic fail-fast
  experiment (§A–§H), runtime ≈ 3 min 15 s, byte-identical across runs;
- `work2-6.md` (this log);
- `theorem-ledger.json` — append-only insertion of the one sanctioned row.

---

## 0. Scope selection

Work 2-3 §12 fixed this cut: "**P6 continuation (later chunk)**:
defect-corrected `Phi_M` candidates (the three theory §10 remedies as
explicit constructions), measured against the exhaustive single-move
classification recorded here — the natural falsifier suite for any
invariance claim."  The three remedies are theory §1/§11's list (the
charter's binding constraint 1 names them): **semantic macrofaces**
(§11.1), **transferred face cochains = µ-transfer** (§11.2, eq. 22),
and **correction complexes** (§11.3).  All three are built on the same
frozen carriers/rings/move family as Work 2-3, and all three are
measured against the recorded classification (zero-defect counts,
`u = 1` slice, defect cochain) — the falsifier suite is the experiment's
spine, not an afterthought.  Nothing else leaked in (nonclaims §10):
no state sums (W43 cited), no `K^vee` (P9), no covers (P3), no rewrite
systems (P4), no arithmetic-move combinations (P12), no `Phi` oracle,
no lineage-1 import (W88).

## 1. Remedy 1 — semantic macrofaces (§A–§B)

A `MacrofaceCarrier` is a two-level object: a coarse polygonal semantic
surface `S` (every vertex semantic and labelled, cells `n`-gonal,
canonical up to rotation/reversal) plus a mesh triangulation `tau(S)`
whose extra vertices are **inert** — mesh-only, carrying no label at
all (the inert-mesh policy enforced *structurally*, not by convention).
Constructor screens (fail-closed): each polygon's mesh triangulates it
(polygon edges covered once, every other mesh edge interior of degree
2 — this rejects floating patches); inert vertices belong to exactly
one polygon's mesh; a declared closed screen replays on `S`.
`Phi_semantic` evaluates on the cells of `S` only; the diagnostic
`Phi_mesh` (the inert-mesh reading = Work 2-3's `u = 1` slice) is
carried as *data*, never substituted.

Measured (all certificate-replayed):

- **mesh moves are totally invariant**: inert stellar 1-3, within-cell
  2-2 flip, inert 3-1 collapse — `total/total` on every ring, with the
  certificate *refusing* any drift of `Phi_semantic` (a drifting
  certificate fails replay by construction);
- **the diagnostic still drifts by exactly `Theta`**: the square's two
  triangulations differ by `Theta(1,beta,alpha,1)`; the tet's inert
  subdivision drifts by `Theta(1,1,alpha,beta)`; the octahedron flip,
  reread inside its quad cell, leaves `Phi_sem` fixed while the *same
  geometric move* drifts the diagnostic by the recorded Work-2-3
  defect — the remedy **redefines the evaluation domain; it does not
  rescue mesh arithmetic** (theory's own caveat, now measured);
- **semantic stellar changes `S` and drifts honestly**: on triangles
  the drift equals `Theta(u,a,b,c)` (identity-replayed at construction
  — never trusted from the formula); the 1-4 subdivision of the
  founding square drifts by `1 + alpha + beta`, equal to Work 2-3's
  recorded 1-4 defect; the general n-gon drift is recorded formula-free
  (review R6 re-derived it independently);
- **choosing `S` is semantic data, not a computation**: the
  quad-pairing of the octahedron is built by a deterministic greedy
  pairing (`pair_triangles_to_quads`), and its `Phi_sem` differs from
  the fine 8-triangle `Phi_M` by a *measured gap* (`1` on this
  fixture) — never silently zeroed.

## 2. Remedy 2 — µ-transfer / independent face weights (§C)

A `MuCarrier` stores an explicit weight `mu(F)` per face — data, not a
function of the vertex labels — initialized at the vertex-label product
(measured equal to `Phi_M` on every fixture carrier).  Moves transfer
weights by the conservation law `sum(children) = sum(parents)`, with
the distribution a *guarded parameter* of the move (non-conserving
distributions are refused before any certificate is built).  Measured:

- every frozen distribution conserves on **all** quadruples of all
  rings (`mu_conservations == mu_pairs_total`), and `Phi_mu` is
  invariant end-to-end on the 3-move octahedron history while the naive
  recomputation telescopes by exactly the recorded history defect sum;
- the transfer **disagrees with the naive recomputation exactly on the
  nonzero-defect set** (`total - zero`, cross-checked against the
  classification on every ring) — the disagreement is the content: the
  remedy stops recomputing from labels precisely where recomputation
  is not move-invariant;
- **the no-carry phenomenon (finding)**: over `F_2` an odd-arity
  stellar transfer admits *no* carry-style distribution —
  `(mu+t, t, t)` sums to `mu + t`, equal to `mu` only for `t = 0`
  (measured on all parents of all rings: 0/16, 0/8, 0/4).  The
  conserving stellar family is the concentrating placements; the
  even-arity flip still carries (`(total+1, 1)` conserves).  The frozen
  distribution set records this honestly (concentrating family for
  1-3; concentrate and carry for 2-2).

## 3. Remedy 3 — correction complexes (§D)

Every bistellar defect is cancelled by attaching a correction patch
whose `Phi`-value equals the defect, recomputed from raw patch payloads
(never trusted from the defect payload):

- **the universal tetrahedron patch**: the labelled boundary of
  `Delta^3` on the four involved labels — value `Theta` by
  recomputation, *one and the same* patch cancels every 1-3 and every
  2-2 defect (the Work 2-3 universality, now a correction complex);
  measured on every quadruple of every ring (`corrections_tetra ==
  total`).  It belongs to the *triangular* bistellar family — the 1-4
  quad defect is not `Theta` and is recorded out of its scope;
- **the minimal monomial patch**: one labelled triangle per nonzero
  monomial of the defect, labels factored into per-generator powers and
  padded with units (a 2D reading of the monomial-pyramid realization);
  **empty exactly when the defect vanishes** — matching the
  classification's zero-defect counts on every ring; measured on every
  quadruple (`corrections_monomial == total`);
- **ports**: attachment merges the patch's lowest-id vertex into the
  after-carrier's lowest-id vertex carrying the *same* label; mismatched
  labels are refused fail-closed (by replay, digest or not); when no
  consistent port exists (measured: `13744/65536` on `T^2` — generator
  factors need not be among the carrier labels; the tetrahedron patch
  always has one) the patch attaches disjointly.  **Port neutrality is
  measured**: through every label-consistent port the union restores
  `Phi(before)` — for the additive `Phi_M` sum the port is
  value-neutral, i.e. the lineage-1 zero-port discipline degenerates to
  "any consistent port" here; the multiplicative pushout semantics
  stays a citation, not an implementation (nonclaim);
- **growth (the theory's caveat, measured)**: patch faces per move and
  cumulative union faces grow linearly along histories (the corrected
  3-move process: `(2, 0, 0)` patch faces for the monomial kind — the
  3-1 round-trip steps carry zero net defect — and `(4, 4, 4)` for the
  tetrahedron kind; final unions of 10 resp. 20 faces restore
  `Phi(initial)` at every step, replayed).

## 4. The exhaustive falsifier (§E)

`classify_remedies(ring, move)` runs one deterministic pass over the
full 4-fold label space (payload-level arithmetic through the same
order-free `m(F)` rule the carrier classes implement; the certificate
surface is replayed separately — see below), counting: zero-defect
quadruples (must reproduce Work 2-3's `zero_count`), macroface mesh
invariance (must be total), macroface semantic-drift zeros (must equal
zero-defect), mesh-diagnostic zeros (must equal the classification's
`u = 1` slice per `(a,b,c)` triple for 1-3, resp. the zero count for
2-2), µ conservations (total), µ disagreements (must equal
`total - zero`), and both correction kinds (total).  Table:

```text
ring  move     zero/total   diag0    sem0      mu cons        disagree  mono  tetra
T^2   1-3   17920/65536      9216   17920 196608/196608         47616  65536  65536
T^2   2-2   17920/65536     17920      -1 131072/131072         47616  65536  65536
RP^2  1-3    1216/ 4096       768    1216  12288/12288          2880   4096   4096
RP^2  2-2    1216/ 4096      1216      -1   8192/ 8192           2880   4096   4096
S^2   1-3     136/  256        96     136    768/ 768             120    256    256
S^2   2-2     136/  256       136      -1     512/ 512             120    256    256
```

(`sem0 = -1` for 2-2: a flip is mesh-level by construction; no
semantic variant exists.)  **Correction-size histograms are
manifold-dependent** — `T^2` `(17920, 18944, 16896, 9728, 2048)` over
sizes 0–4; `RP^2` `(1216, 1664, 960, 256, 0)` caps at 3; `S^2`
`(136, 88, 32, 0, 0)` caps at 2 — the relation ideal kills monomials,
so even the *size* of the minimal correction is topology-dependent
data.  The 1-3 and 2-2 histograms coincide on every ring (the `Theta`
identity, re-derived independently by the review).  The falsifier
re-enumerates itself on replay (`verifies`), and the **full certificate
surface** (mesh, semantic, µ, and both correction kinds, with digests)
is replayed on the lex-first zero/nonzero witnesses plus deterministic
strided samples: 66 `T^2`, 18 `RP^2`, 258 `S^2` quadruples per move —
exact agreement with the counting pass everywhere.

## 5. Engine-2 (§F)

A sympy `GF(2)` quotient engine (`Poly ... modulus=2` with truncation
killing — a different reduction engine from
`QuotientMonomialAlgebraF2`, Work 2-3 R2 precedent) recomputes, on all
of `RP^2` and `S^2` and a 512-sample of `T^2`: both defect payloads
(1-3 and 2-2) against the module's certified defect functions, the
`Theta` identities, and the monomial patch terms — exact agreement;
the `RP^2`/`S^2` zero counts and correction-size histograms match the
falsifier's exactly (`(1216, 1664, 960, 256, 0)`, `(136, 88, 32, 0,
0)`).

## 6. Adversarial controls (§G; all fail-closed, vacuity-checked)

| id | control | outcome |
|---|---|---|
| G1 | constructor screens: foreign mesh vertex; floating extra triangle (mesh screen fires); label on a non-semantic vertex; flip of a cell-boundary edge (not interior to one mesh) | all raise |
| G2 | tampered mesh certificate: label swapped / untouched cell's mesh replaced, digests honestly recomputed | `verifies()` → False, each asserted different first |
| G3 | tampered µ certificate: child weight flipped, digest recomputed; weights for absent faces; non-conserving distributions | rejected/raise; `parent = alpha*beta` case recorded; note `(mu,1,1)` *does* conserve over `F_2` (`1+1 = 0`) — the gate's violated law is the recomputed conservation |
| G4 | tampered correction (patch label substituted, digest recomputed); forged empty patch for a nonzero defect; label-mismatched port; correction certificate of move A verified against move B | all rejected by replay |
| G5 | tampered semantic-stellar drift payload (digest recomputed) | rejected |
| G6 | scope grep: no sympy/topology/`M_total`/`decorated_cup`/`K.value` oracles in the module; imports `apoly.phi_m` + stdlib only | clean |
| G5' | the standing `M = pt` descent regression re-run at the top of the experiment (negative control caught) | green |
| — | vacuity discipline | every tamper asserted different from the honest object before its rejection counts |

## 7. Process log and decisions

The fail-closed discipline caught four implementation defects during
construction, each fixed by making the check *meaningful*: the
falsifier's base triangle was labelled `(u,a,b)` instead of `(a,b,c)`
(surfaced by the internal `Theta`-identity assert — the spine asserts
earned their keep); `mesh_flip`'s mesh rebuild shadowed the loop
variable so *every* cell received the flipped mesh (invisible on
single-cell carriers, caught by the multi-cell octahedron); the
semantic-stellar certificate carried a stale positional check
incompatible with sorted cell lists; the correction certificate
recorded `patch_port_vid` even for disjoint attachments, which its own
replay correctly rejected.  A fifth, subtler catch: my first
"non-conserving" gate probe `(mu, 1, 1)` actually *conserves* over
`F_2` — the probe was replaced with a genuinely violating
distribution and the observation recorded as data.

Decisions:

- **D1** — the remedies are *constructions with measured content*, not
  invariance theorems: macroface invariance is invariance of the
  redefined evaluator, always reported alongside its diagnostic's
  `Theta`-drift; µ invariance is conservation by guarded law, always
  reported alongside the naive drift; correction invariance is exact
  restoration, always recomputed from raw payloads.
- **D2** — the exhaustive pass is payload-level (element products
  through the same order-free `m(F)` rule); the certificate surface is
  replayed on fixtures + lex-first witnesses + deterministic strided
  samples of every ring/move.  This split keeps the `T^2` pass
  affordable (~105 s) without weakening any count.
- **D3** — the frozen distribution sets record the `F_2` conservation
  landscape honestly: concentrating placements for 1-3 (no carry
  exists at odd arity — measured), concentrate + carry for 2-2.
- **D4** — the port rule is deterministic (lowest-id patch vertex →
  lowest-id same-label carrier vertex), refused on mismatch, disjoint
  when unavailable; port neutrality is *measured* across every
  consistent port, and the degeneration of the lineage-1 zero-port
  discipline is recorded as an observation, not an implementation.
- **D5** — the universal tetrahedron patch is scoped to the triangular
  bistellar family (where `Theta` universality lives); the 1-4 quad
  defect takes the monomial patch only — recorded, not papered over.
- **D6** — ledger id `homology.phi-move-remedies` (the
  `homology.phi-move-defect` precedent; the charter §7 list was never
  exhaustive); insertion strictly additive (verified against `git
  HEAD`: all 109 pre-existing records byte-identical, 25 insertions, 0
  deletions).

Runtime ≈ 3 min 15 s (the two `T^2` falsifier passes dominate); two
independent runs byte-identical; exp201–204 re-run PASS unchanged
(no prior module touched).

## 8. Independent review record (read-only attack)

| id | finding | disposition |
|---|---|---|
| R1 (positive) | the quad-paired octahedron `S` re-derived by hand: 4 quads, 8 edges each shared by exactly two cells, `chi = 2` — a closed-surface coarsening independent of the constructor's screen | recorded |
| R2 | beyond-builtin forgeries: µ weight for an absent face; `correct_move` offered a forged `MoveCertificate` (defect flipped, digest recomputed); correction certificate cross-verified against a different move; tampered mesh certificate with an *untouched* cell's mesh replaced (digest recomputed) | all rejected fail-closed; vacuity-checked |
| R3 | 200 random conserving distributions all verify; 191 random non-conserving all refused — the conservation guard is genuine, not tailored to the frozen set | recorded |
| R4 | port neutrality beyond the fixtures: the `u = 0` tetrahedron correction attached through all 4 label-consistent ports, every union restoring `Phi(before)` | recorded |
| R5 | falsifier bookkeeping re-derived: histograms sum to totals; µ-pair counts are `3x`/`2x` totals; the 1-3 and 2-2 histograms coincide on every ring (the `Theta` identity re-derived from the two independent passes) | recorded |
| R6 (review miss) | my first independent check of the n-gon semantic drift disagreed with the module; re-derivation showed the *review* used the labels in index order while the polygon's cyclic order is `(0,1,3,2)` — with the correct cycle, 300 random quads agree exactly with `u*(cyc-sum) + product` | no repair; recorded as a review miss (the Work-2-3 R4 pattern repeating) |

Disposition: no substantive module defect found; R1–R5 recorded as
positive backing; R6 recorded as a review miss.  No change to the
scope, the ledger status, or any nonclaim.

## 9. Nonclaims

- `Phi_M` itself is **not** move-invariant, and nothing here repairs
  it: the naive evaluator still drifts by `Theta` everywhere measured;
  each remedy changes *what is evaluated* (macrofaces), *what is
  stored* (µ-weights), or *what is attached* (corrections) — the
  invariance measured is the remedy's, always reported with its
  counterweight (diagnostic drift / naive disagreement / patch size).
- The macroface remedy does not rescue mesh arithmetic; `Phi_mesh`
  remains a diagnostic (theory §11.1's caveat, now measured data).
- The correction complex is a carrier-level attachment (labelled faces
  + one port vertex); it is not the lineage-1 multiplicative zero-port
  pushout, not a bounded-local-patch statement, not a closed-surface
  interface; growth is measured linear, and "in principle correctable"
  claims beyond the frozen move family are not made.
- Single-move exhaustive falsification on the three named rings plus
  specific multi-move histories; no exhaustive multi-move
  classification; `F_2` coefficients only (the `Z`-shadow stays
  Work-2-3's symbolic witness); no `Z`-coefficient remedies.
- No state sums (W43 cited, not re-implemented), no `K^vee` or
  subdivision-as-duality constructor (P9), no covers (P3), no rewrite
  systems on any of this (P4), no arithmetic-move combinations (P12),
  no `Phi`-recovery claims (W58 guardrail), no succinctness claims
  (W91 guardrail — patch growth is the measured opposite).
- The 5×5 grid and all other fixtures of the library are untouched;
  the falsifier's scope is the three rings of Work 2-3.

## 10. Next steps (charter §9 ordering)

1. **P7 first step**: both multiplication tables on `{0, a, b, a+b}`
   side by side — `F_2[(Z/2)^2]` vs `H^*(T^2; F_2)` as ungraded
   algebras (the `e_a -> 1 + alpha` isomorphism, its grading/intersection
   forgetting, and the `RP^2` separation) — the charter's first
   theorem candidate, and the natural continuation of the label-algebra
   line this chunk and Work 2-3 built.
2. **P9 first step (optional parallel)**: `K^vee` on a small certified
   fixture — subdivision as *constructor* of duality; the macroface
   machinery (two-level `S`/`tau(S)`) is the natural carrier for the
   dual cells.
3. The P2/P5 certificate paths remain available as needed; no open
   obligation is registered against them by this work.
