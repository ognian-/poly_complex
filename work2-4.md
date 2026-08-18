# Work 2-4 — The homological local move as a rewrite system on F₂ 1-cycles

Status: complete.  Third implementation chunk of the lineage-2 charter
(`work2-1.md` path P4; `work2-2.md` §13 step 2; `work2-3.md` §12 step 1).
Scope selected, executed, adversarially reviewed, and logged here.  One
ledger row inserted (`homology.local-move-rewrite`); no lineage-1 record,
log, experiment, or module modified (verified against `git`; every
pre-existing ledger record byte-identical to `HEAD`, diff purely additive).

Date: 2026-08-20

Artifacts:

- `apoly/homology_rewrite.py` — the face-push rule family `Z -> Z + ∂F`
  on `F_2` 1-cycles of a certified surface fixture; full cycle-state-space
  enumeration under a frozen `2^20` scope guard; certified dual-cocycle
  bases with class coordinates; the exhaustive rewrite certificate
  (closure, involution, peak joinability, class invariance, partition into
  components with membership digests and canonical representatives);
  derivation certificates `Z <-> Z + ∂W` and replayable push histories;
  the lex-first non-bounding cycle finder; and the Work-72 doubled-filler
  echo as exact integral Smith-normal-form fixture data;
- `experiments/exp203_homology_rewrite.py` — one deterministic fail-fast
  experiment (§A–§G), runtime ≈ 53 s, byte-identical across runs;
- `work2-4.md` (this log);
- `theorem-ledger.json` — append-only insertion of the one sanctioned row.

---

## 0. Scope selection

Work 2-3 §12 fixed the next cut verbatim: "**P4**: the rewrite system
`Z <-> Z + partial W` on `F_2` 1-cycles of the torus fixture — confluence
modulo boundaries, equivalence classes as `H_1` elements; the W18
cone-contraction scope banner carries over (a fibre-level contraction must
be rebuilt if needed); W72's doubled-filler `Z/2` fixture is the
precedent."  That cut was taken: the charter's rule (1) is realized as a
*face-push family* (one rule per 2-cell), measured exhaustively over the
full cycle state space of three certified fixtures (the Work-2-2 grid
torus `T^2`, the minimal `RP^2`, and the tetrahedron-boundary `S^2` — the
third added as the `b_1 = 0` degenerate instance, where the system's one
class is the whole space and the empty cycle is the canonical
representative).  Confluence modulo boundaries, the class partition,
canonical representatives, derivations, and the W72 echo are all inside
P4's registered content.  Nothing from P3/P6/P8/P9 leaked in (nonclaims
§9); no arithmetic move was combined in (P12 target), and no contraction
was used, built, or needed (the W18 banner is honored *by construction*:
completeness is measured by exhaustive enumeration, decision D1).

## 1. The rewrite system and the full state spaces (§A, §B)

States are `F_2` 1-chains as edge subsets (bitmasks over the frozen
fixture edge list); a state is a cycle when its boundary vanishes against
the Work-83 snapshot `d1`.  The rule family is the literal face-push
family: one elementary rule `Z -> Z + ∂F` per triangle `F` (18 rules on
`T^2`, 10 on `RP^2`, 4 on `S^2`) — a finite indexed rule set frozen per
fixture, not a metavariable schema.  The state spaces are enumerated
*completely* (never sampled), from a deterministic kernel basis:

```text
fixture   edges  faces  ker d1 dim  states    rules  transitions
T^2         27     18          19   524288      18     9437184
RP^2        15     10          10     1024      10       10240
S^2          6      4           3        8       4          32
```

Measured on every `(state, rule)` and every `(state, rule pair)` of every
fixture:

- **closure** — every push of every cycle is a cycle (all transitions);
- **involution** — pushing twice across the same face is the identity on
  every state (`e + e = 0` over `F_2`; 9,437,184 checks on `T^2` alone);
- **peak joinability** — every peak `Z -> Z+∂F`, `Z -> Z+∂G` joins in
  exactly two steps at `Z + ∂F + ∂G` (80,216,064 / 46,080 / 48 peaks);
  the two evaluation orders agree as a *translation identity*, replayed as
  mask arithmetic per pair and over the full state space — labeled a
  structural replay (implementation-drift detection), not an anti-forgery
  gate (decision D4);
- the exhaustive scope itself is guarded: a fixture whose cycle space
  exceeds `2^20` states is *refused* (`torus_grid(5)` at `2^51` raises) —
  the certificates can never silently degrade to sampling.

## 2. Soundness: class coordinates are the measured invariant (§C)

A dual-cocycle basis `γ_i` is solved by exact elimination (coclosedness
rows plus dual-pairing rows over one augmented system; free unknowns zero
in edge order) and certified by replay: `δγ_i = 0` entry by entry and
pairing identity with the certified basis cycles.  Class coordinates
`(<γ_i, Z>)_i` are then the invariant of the system: **every one of the
9,437,184 transitions preserves them** (measured), the algebraic reason
being `δγ_i = 0` itself, replayed per certificate.  Named torus cycles:

```text
class(0) = (0,0)   class(z_a) = (1,0)   class(z_b) = (0,1)   class(z_a+z_b) = (1,1)
```

Two representative-independence facts, measured not assumed: perturbing
`γ_0` by the coboundary of a 0-cochain leaves all four coordinates
unchanged (and the perturbed dual still passes its pairing replay); the
Work-2-2 *structural* cocycles `α, β` form a second, independent dual
basis giving identical coordinates.  On `RP^2` the lex-first non-bounding
cycle (found by the no-lift test, Work-83 discipline) is the named basis
cycle with coordinates `(1)`; on `S^2` the coordinate tuple is empty.

## 3. Completeness: components are exactly the H₁ cosets (§D)

The transition graph is partitioned exhaustively (BFS over the full state
space, deterministic seed order):

```text
fixture   components = 2^{b_1}   size = 2^{rank d2}   canonical representatives
T^2            4                    131072            0; 67=(z_a); 131092=(z_b); 131159=(z_a+z_b)
RP^2           2                      512            0; 69
S^2            1                        8            0
```

Cross-checks: component count `= 2^{b_1}` and size `= 2^{rank d2}`
against the Work-2-2 homology certificates (the linear-algebra identity
vs. the graph measurement); torus coordinates cross-checked against the
independent lift-witness engine `certify_cycle_class` on all four named
cycles (pairing coordinates == reduction coordinates).  **Finding:** the
lexicographically least cycles of the nonzero torus classes *are* the
certified basis cycles `z_a`, `z_b`, `z_a ⊕ z_b` themselves — so the
first draft of the "rewrites to canonical" exhibit was *vacuous* (every
named cycle already canonical; the loop body never ran — caught during
the review pass, see R5).  Genuine non-canonical witnesses were then
built: each named cycle pushed across faces `[0, 5, 11]` (staying in its
class, leaving the canonical representative), and each exhibited
rewriting back to canonical through the solved 3-face bounding chain
`W` (lift witness + derivation certificate, replayed).  On `S^2` every
cycle rewrites to the empty cycle.  The dictionary line **`0` = empty
cycle** is realized as measured class data: the zero class has canonical
representative `∅`, chosen by lexicographic order alone — deliberately
*not* a normal form reached by a strategy (no terminating strategy
exists or is claimed: every rule is its own inverse).

## 4. Derivations `Z <-> Z + ∂W` and push histories (§E)

- `DerivationCertificate`: the reduced face set of `W` with stepwise
  replay (every intermediate a cycle, end recomputed from raw payloads).
  Over `F_2` the derivation is order-free (measured: pushing `[0,5,11]`
  from `z_b` in any order reaches the same cycle, class `(0,1)`
  preserved);
- `PushHistory`: raw sequences with repetitions, replayed step by step;
  `[0,1,0,2,2,3]` telescopes to the reduced derivation `[1,3]`;
- **the fundamental-boundary push**: pushing across *all 18 faces*
  returns `z_a` exactly (the fundamental 2-chain is a cycle — its
  boundary is `0`);
- **every doubled push `(F,F)` is the identity** on `z_a`, all 18 faces.

## 5. The Work-72 echo and the W18 banner (§F)

The corpus's one literal `e + e = 0` instance is echoed as exact integral
fixture data transcribed from `work-72.md` §2 (cited): on the three-vertex
proof-path complex with `d1` columns `(-1,1,0), (-1,0,1), (0,1,-1)` and
loop `z = (1,-1,-1)`, exact integer Smith normal form gives `diag(1,1,0)`
before attachment (`H_1 = Z`) and `diag(1,1,2)` after attaching the
doubled filler along `2z ≠ 0` (`H_1 = Z/2`); mod 2, `2z = 0` and the
doubled push is the identity — measured on every state of every fixture
here.  **W18 banner (charter P4 citation, Audit-2 retraction):** no cone
contraction is used, built, transferred, or claimed; completeness is
*measured* by exhaustive enumeration on finite fixtures, and a
fibre-level contraction remains unavailable.  The review verified the
transcription against the Work-72 log line by line.

## 6. Adversarial controls executed (all fail-closed; vacuity-checked)

| id | control | outcome |
|---|---|---|
| G1 | non-cycle start chains (derive / history); unknown face index | raise with the guard reason |
| G2 | tampered derivation (end mask XOR'd / face dropped); tampered history (final flipped / sequence edited) | `verifies()` → False, each asserted to differ first |
| G3 | tampered exhaustive certificates: T² counts/digests (fast-fail); component size, canonical, coordinates, membership digest, peak counts on RP²/S² (full-pass replay) | `verifies()` → False |
| G4 | forged dual basis: cocycles swapped (pairing identity breaks), bit-flipped (coclosedness breaks) | `verifies()` → False |
| G5 | cross-class equivalence claims (`z_a` vs `z_b`, `z_a` vs `z_a+z_b`) | `equivalent()` → False (coordinates differ) |
| — | scope grep of the certificate surface | no `.value(`, no `decorated_cup`, no `M_total`, no `sympy`/polynomial-equality oracle, no `Phi`, no bistellar imports; module reads `apoly.homology_labels` only |
| — | vacuity discipline | every tamper asserted to differ from the honest object before its rejection counts; one vacuous probe (coordinate flip on `S²`, whose coordinate tuple is empty) was caught *by this discipline during execution* and restricted to nonempty coordinates |

## 7. Process log and decisions

Executed in one pass; the fail-closed discipline did real work three
times during construction: the Sage cross-check initially read *reduced*
homology (fixed to `reduced=False`); a bundle-unwrapping bug in the
experiment driver crashed fail-fast; and the vacuity discipline caught the
empty-coordinate tamper on `S²` (§6).  A fourth catch — a *silent skip*,
not a gate failure — came from the review pass itself (R5: the vacuous
"rewrites to canonical" exhibit).  The review's substantive findings are
in §8.

Decisions:

- **D1** — completeness by exhaustive enumeration under a frozen `2^20`
  scope guard; *no contraction is used or claimed* (the W18 banner is
  honored by not needing one — a fibre-level contraction would be required
  only for an unbounded/proof-level completeness statement, which this
  work does not make).
- **D2** — class coordinates are pairing-based against a certified
  dual-cocycle basis, with representative-independence *measured*
  (coboundary perturbation; the Work-2-2 structural basis) and
  cross-checked against the independent lift-witness engine; the solved
  dual basis differs from the structural one, and the coordinates agree —
  that agreement is data, not an assumption.
- **D3** — canonical representatives by lexicographic order alone
  (Work 79); the "0 = empty cycle" dictionary line is realized as class
  data, *not* as a rewrite normal form; no terminating strategy is claimed
  (none exists: every rule is an involution).
- **D4** — peak joinability is framed honestly: the two evaluation orders
  agree by a translation identity (`Z ⊕ ∂F ⊕ ∂G`), so the pass is
  recorded as a *replay* (drift detection over 80,216,064 peaks on `T²`),
  while the substantive local-confluence content is closure (measured on
  every transition) plus the partition (measured on every state); the
  anti-forgery gates are the tamper probes, not this identity.
- **D5** — ledger insertion strictly additive: one record
  (`homology.local-move-rewrite`, from the charter §7 indicative list),
  one `artifact_index` key; verified against `git` — all 107 pre-existing
  records byte-identical, diff purely additive (24 insertions, 0
  deletions).
- **D6** — the Work-72 echo is *transcribed integral fixture data* with
  the citation frozen in the module; it is not a `Z`-coefficient rewrite
  system (charter coefficient typing: `F_2` is the lineage default).

Runtime ≈ 53 s (dominated by the two `T²` full-space passes —
construction and replay — at ≈ 18 s each); two independent runs
byte-identical; no lineage-1 experiment touched (exp201, exp202 re-run,
unchanged).

## 8. Independent review record (read-only attack)

The review re-derived the measurements with a different engine, attacked
the gates with forgeries beyond the built-ins, audited the probes for
vacuity, and checked every transcription and the ledger surface.

| id | finding | disposition |
|---|---|---|
| R1 (substantive, positive) | independent recomputation with Sage linear algebra over `GF(2)` (kernel/column-space dimensions, not enumeration): state counts `2^19/2^10/2^3`, class counts `4/2/1`, class sizes `131072/512/8` — exact agreement on every fixture; plus a 4000-push random-walk probe from `z_a` (3698 distinct states) staying in class `(1,0)` | recorded here as the engine-2 backing for the `homology.local-move-rewrite` counts |
| R2 (substantive) | the built-in coordinate-flip tamper was **vacuous on `S²`** (empty coordinate tuple: flipping it is a no-op) — caught by the `assert tampered != honest` vacuity guard during the experiment run | probe restricted to fixtures with nonempty coordinates (repair in place); recorded as the discipline doing its job a second time in this lineage |
| R3 | beyond-builtin forgeries, all vacuity-checked: a cross-class derivation (end replaced by `z_b`'s mask); a cross-component membership-digest swap on `RP²`; duplicate faces in the reduced derivation form; an out-of-range face index inside a history *payload*; `first_nonbounding_cycle` on `S²` (trivial `H_1`); `enumerate_cycles` on `torus_grid(5)` (`2^51` states); an out-of-range mask | all rejected fail-closed (raise or `verifies()` → False); no repair needed |
| R4 | the Work-72 transcription checked line by line against `work-72.md` §2 (`d1`, `z`, the doubled-filler claim); the SNF computation re-derived independently (`diag(1,1,0) → diag(1,1,2)`) | confirmed; the echo stays fixture data (D6) |
| R5 (substantive) | the §D exhibit "every named cycle rewrites to its canonical" was initially **vacuous**: the canonical representatives of the nonzero classes turned out to be exactly the basis cycles `z_a`, `z_b`, `z_a ⊕ z_b` (masks 67, 131092, 131159), so the loop body never executed; the review also confirmed each canonical is a cycle with the right coordinates and class witnesses | repaired in place: genuine non-canonical witnesses generated by pushing each named cycle across `[0, 5, 11]`, then deriving back to canonical through the solved bounding chain (replayed); the canonicals-are-the-basis-cycles fact recorded in §3 as a finding |
| R6 | scope grep second pass over the module *code* (docstrings excluded, then included for the oracle patterns): no evaluator oracles, no `M_total`, no `Phi`, no bistellar imports; `apoly.homology_rewrite` imports `apoly.homology_labels` only (read-only) | confirmed; the only lineage comparison surface is the sanctioned Work-2-2 engine reuse |
| R7 | ledger surface: all 107 pre-existing records byte-identical to `git HEAD`; exactly one record and one `artifact_index` key added; all other top-level markers untouched | confirmed (D5) |

Disposition: all three substantive findings addressed (R2, R5 by repair;
R1 by recording); no change to the Work-2-4 scope, the ledger status, or
any nonclaim.

## 9. Nonclaims

- "Components = cosets" is a *measured* fact on the three named fixtures
  (exhaustive over their full state spaces); it is not a theorem about
  other complexes, infinite state spaces, or other coefficients.
- **No terminating or normalizing strategy** is claimed; canonical
  representatives are chosen by lexicographic order (a convention), not
  reached by a strategy; "0 = empty cycle" is class data, not a normal
  form.
- No rewrite system combining homological and arithmetic moves is defined
  or measured (charter P12 terminal target); the rule family is the
  literal face-push family of one frozen fixture.
- No contraction, contracting homotopy, or transfer is used, built, or
  claimed (W18 Audit-2 banner); the same holds for any Squier-fibre
  statement.
- `F_2` coefficients only; the Work-72 echo is transcribed integral
  fixture data (cited), not a `Z`-coefficient rewrite system.
- No covers (P3), no embeddings (P8), no dual complexes `K^vee` (P9), no
  `Phi_M` evaluation (P6 — this work's rule family acts on *chains*, never
  on labels); nothing here recovers, refines, or classifies scalar `Phi`
  (Work-58 guardrail).
- The dual-cocycle bases solved here are representatives (not canonical);
  only the coordinates are invariant, and that invariance is measured,
  not assumed.

## 10. Next steps (charter §9 ordering)

1. **P3**: the 4-sheet mod-2 homology cover of the torus fixture, with
   the deck action verified against the computed `pi_1 -> H_1` map — the
   charter's stated interleave, motivated by Work-2-2 §4 (the square
   alone sees no flat-non-exact labelling) and now by this work's class
   coordinates (the sheet labels of §1.4 are exactly these `H_1`
   elements).
2. **P6 continuation (later chunk)**: defect-corrected `Phi_M`
   candidates (the three theory §10 remedies as explicit constructions),
   measured against Work 2-3's exhaustive single-move classification —
   the natural falsifier suite for any invariance claim.
3. Optionally P2/P5 certificates as needed by the cover construction
   (the Work-2-2 flatness/exactness and intersection tables are already
   in place and are read, not rebuilt, here).
