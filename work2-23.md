# Work 2-23 — The move-graph prerequisite slice over Z: the first
path-discrepancy census (canonically-equal paths, different Φ)

Status: complete.  Twenty-second implementation chunk of the lineage-2
charter (`work2-1.md` path P6 continuation; `work2-22.md` §8 named
this the natural next cut — the move-graph *structure* the
reordering-signs cocycle needs, since none existed).  Scope selected,
executed, adversarially reviewed, and logged here.  One ledger row
inserted (`homology.phi-movegraph`, now 128 records); no prior
lineage-2 module, experiment, or log touched (exp201–221 re-run PASS
after the chunk).

Date: 2026-08-22

Artifacts:

- `apoly/phi_movegraph.py` — the canonical form (WL signature classes
  in abstract order; lex-min over class-respecting renumberings;
  brute-force mode for cross-checks; 200000-renumbering scale guard),
  guarded-move enumeration and deterministic path exploration with the
  per-path telescoping screen, `RelationRow` (the per-relation screen
  battery) and `MovegraphRow` (the census), the convention probe
  `renumbering_sign_activity`, `movegraph_table`;
- `experiments/exp222_phi_movegraph.py` — one deterministic fail-fast
  experiment (§A–§H, **30 gates**, ~9 min), byte-identical runs;
- `experiments/review222_probe.py` — the independent read-only review
  (R1–R6, §6);
- `work2-23.md` (this log);
- `theorem-ledger.json` — append-only insertion of the sanctioned row.

---

## 0. Scope selection

Work 2-22 §8: "the reordering-signs cocycle needs a move-graph
structure (squares of moves, the pentagon/hexagon relations) not yet
built — the natural prerequisite slice."  This work builds exactly
that structure and runs the first measurements on it.  Two honest
framing decisions up front: (i) *no a-priori relation shapes* —
relations are found exhaustively as pairs of paths with canonically
equal endpoints within the declared depths, and the shapes that
actually occur (squares, reorder-3's, roundtrips) are census data;
(ii) the "cocycle" of §8 is NOT claimed — what is measured is the
path-discrepancy cochain itself (antisymmetry and the telescope are
review-verified identities; nothing about coboundaries).  The P12
long targets stay behind their prerequisite fixtures.  Nothing else
leaked in (nonclaims §7).

## 1. The structure (§A–§B)

Nodes are labeled meshes on the frozen carriers (the four
`phi_z.frozen_carriers` plus the 3×3 grid torus with the octahedron
label pattern) over the frozen torus ring with its F₂ link.  Edges
are the guarded Work-2-20 moves — legality *is* the frozen guard's
verdict, probed by constructing the self-verifying certificate.  The
1-3 label policy is a frozen choice: `inert` (the unit — the
Work-2-21 mesh world) or `letter` (the first generator — fresh
vertices participate in Koszul reordering).

The canonical form identifies meshes up to label-preserving vertex
renumbering: WL signature classes (label, degree, refined by sorted
neighbour signatures until the *partition* is stable), ordered by
their **abstract signature value** (never by current ids — see §5),
canonical form = lexicographic minimum of (renamed faces, renamed
labels) over class-respecting renumberings.  Screens: 12 random
label-travel renumberings of the grid leave the key fixed (12/12);
25 tetra nodes checked brute-force + class-respecting, both invariant
under travel renumberings (the two forms *differ* legitimately — the
unrestricted lex-min need not respect label blocks; each is an
invariant, and the census uses the class-respecting one).

## 2. The census (§C)

Ten (carrier, policy) rows at the declared depths:

```text
carrier                policy  depth paths  nodes id/can  relations  tau!=id z/nz  sf    repa
triangle               inert   3      31    23/17       23          9/0            0     0
triangle               letter  3      31    23/17       23          9/0            0     0
founding square        inert   3      78    56/46       54          16/0           0     0
founding square        letter  3      78    56/46       54          16/0           0     0
tetrahedron            inert   3     573   323/56      836        721/0            0   726
tetrahedron            letter  3     573   323/71      989        630/202        300   559
octahedron             inert   3    7665  2925/644   10553       7344/1272      5264  2095
octahedron             letter  3    7665  2937/702   11523       5866/3367      6214  2403
grid-on-T2             inert   2    1963  1189/202    3993       2527/1147      1525   795
grid-on-T2             letter  2    1963  1189/202    3993       3036/638        822   795
                       totals       20620            32041       6626 nonzero  14125 sign-flip
```

(`sf` = relations with ≥1 value-carrying flipped face; `repa` =
automorphism re-pairing invariance checks; replay sampling recorded
per row — full digest replay while the row is small, then every 8th.)

## 3. The findings (§C–§E)

1. **Canonically-equal move paths can carry DIFFERENT Φ over Z.**
   The discrepancy Φ(end2) − Φ(end1) is nonzero on **6626 of 32041
   relations** — tetrahedron-letter 202, octahedron-inert 1272,
   octahedron-letter 3367, grid-inert 1147, grid-letter 638 — and
   zero on every triangle, square, and tetrahedron-inert relation
   (the carrier/policy dependence is itself measured data: the inert
   policy on the tetrahedron kills the effect, while the octahedron's
   *original* α/β labels realize it even under inertia).
2. **Every discrepancy is coefficient-wise even and F₂-invisible**
   (fail-closed on every relation) — the structural lift of
   Work-2-21 R3b's 44 boundary-order sign differences into the move
   graph: a naming-level artifact invisible over F₂.
3. **The per-face decode**: discrepancy = Σ_F (ε_F − 1)·fold(F) with
   ε_F the Koszul sign of the odd-letter permutation induced by the
   canonical transport τ, letters matched by **generator identity**
   (degrees alone are ambiguous), zero folds normalized +1 (the sign
   of a killed monomial is vacuous — see §5).  Value-carrying
   flipped faces occur in 14125 relations.
4. **The witness that isolates the artifact** (§D): the empty path vs
   a 1-3-then-3-1 *roundtrip* on the tetrahedron (letter policy) —
   the same abstract labeled mesh, discrepancy **−4αβ** from two
   value-carrying flipped faces.  The reordering burden is realized
   by the transport between differently numbered endpoints.
5. **The carriers' own automorphisms are sign-trivial** (§E): all
   five label-preserving automorphisms of the grid (including both
   translations) produce *zero* value-carrying flips and preserve Φ
   exactly — the burden arises from move-graph transports, not from
   internal symmetry.
6. **τ = id ⟹ zero** (telescoping, enforced), and the discrepancy is
   antisymmetric with d₁₂ + d₂₃ = d₁₃ (review R4) — a measured
   1-cochain on the canonical-bucket relation complex.

## 4. What this does and does not say

Φ was already known non-move-invariant (Works 2-3/2-20).  This adds a
sharper measured facet: even Φ read on *canonical mesh classes* is
not well defined at these witnesses — the identification τ between
two numberings of the same mesh carries the burden, it is even and
F₂-invisible, and it lives in the move graph's transports rather than
the carriers' symmetries.  Nothing is repaired; no cocycle structure
is claimed; the census is fixture- and depth-scoped.

## 5. Process log and decisions (self-caught defects)

1. **The WL refinement never terminated** — the refinement wraps each
   round's value in a new tuple, so `refined == signature` can never
   hold; the loop ran forever (the original "stuck for 5000 s").
   Fixed with partition-stability comparison (the induced partitions
   equal), the standard 1-WL stopping rule.
2. **The automorphism confusion in `_renumber`** — I first required
   every candidate renaming to preserve the face multiset (an
   automorphism check), which rejects nearly all renamings and
   crashed the canonical form.  Renamings relabel the same mesh by
   construction; the restriction belongs to the automorphism search
   only.
3. **The shared-iterator truncation** — `permutations` objects shared
   across recursion branches are consumed by the first branch: the
   canonical search silently explored 6 of 216 candidates.  The
   resulting form was *still* an equality test (the same truncation
   on both sides) but not the intended minimum.  Materialized lists;
   the census numbers all moved.
4. **Class order by min id** — made the canonical form
   renaming-*dependent* (invariance 1/12 in the gate).  Classes are
   now ordered by their abstract signature value; invariance 12/12.
5. **The verifies↔measure recursion** — `RelationRow.verifies`
   called the builder that re-verified: unbounded recursion.  Split
   into a pure implementation re-derived by `verifies`.
6. **Degree-matched letters** — matching odd letters by degree value
   cannot distinguish α from β (both degree 1); the Koszul sign of a
   real swap was computed +1 and the fold screen raised.  Matching
   by generator identity.
7. **The vacuous zero-fold signs** — the convention probe first
   reported "4/18 flips under grid translations"; the folds actually
   agree (both killed monomials) — the greedy matching of *equal*
   generators signs a zero arbitrarily.  Zero folds now normalize
   +1; the automorphism finding (§3.5) is the honest reading.  This
   is the lineage's recurring vacuous-witness trap (sixth
   occurrence), this time inside a sign convention.
8. Smaller ones: a dead `rank2`; `is_zero` is a property; the
   experiment's B2 first asserted class == brute (wrong premise —
   see §1); a vestigial `tau_identity_nonzero` key; the review's
   dead locals, its import-root gate missing the `from apoly import
   X` expansion (the work2-21 R7 lesson), and `MovegraphRow`'s
   digest constructor slot.

Decisions:

- **D1** — relations are found exhaustively, never assumed by shape;
  the occurring shapes are census data (squares, reorder-3's,
  roundtrips at these depths — no pentagon/hexagon claim).
- **D2** — the canonical form is the class-respecting lex-min (an
  invariant); brute-force is the review's cross-check, and the two
  may differ (each is honest; the census declares which one it uses).
- **D3** — the letter policies are frozen choices (`inert`/`letter`),
  not a classification; both are censused.
- **D4** — sign accounting counts only value-carrying flips (zero
  folds normalized +1); the convention is declared in the module and
  the ledger row.
- **D5** — digest replay per relation while a row is small, then
  every 8th, recorded in the row (`rows_digest_replayed/
  full_replay_cap`); capped buckets are declared.
- **D6** — ledger id `homology.phi-movegraph`; insertion strictly
  additive (verified against `git HEAD`: all 127 pre-existing records
  byte-identical).

Runtime ≈ 9 min (the two octahedron rows dominate: 10553 + 11523
relations with full screen batteries); two runs byte-identical;
pyflakes clean; exp201–221 re-run PASS (§8).

## 6. Independent review record (read-only attack)

`experiments/review222_probe.py`, seven findings, all recorded:

| id | finding | disposition |
|---|---|---|
| R1 | canonical invariance rechecked on 40 random travel renumberings (40/40); τ extraction verified as a labeled-mesh isomorphism (40/40) | recorded |
| R2 | 608 tetra-letter relations recounted by independent replay: every discrepancy reproduced from freshly replayed carriers; per-face folds agree up to sign; tallies {τ-id 86, zero 421, nonzero 101} | recorded |
| R2b | the full triangle row recounted (all 23 relations): tallies match the census exactly | recorded |
| R3 | the convention probe re-derived with probe-local signed letter products: translations and all five automorphisms carry ZERO value-carrying flips, Φ = 3α+3β preserved — and the probe *caught* the vacuous-sign artifact (§5.7) | recorded |
| R4 | antisymmetry d(p2,p1) = −d(p1,p2) and the telescope d₁₂+d₂₃ = d₁₃ verified on 8 bucket triples — the discrepancy is a genuine 1-cochain on the bucket relation complex | recorded |
| R5 | forgeries: a field-tampered row with an honest digest is SEALED (recomputed digest differs) and fails replay once re-sealed; `verifies` is a replay oracle, not a field-integrity check (design recorded); capped buckets declared in every truncated row | recorded |
| R6 | module roots top-level `phi_m`/`phi_z` only, lazy `homology_labels`; 37 raise sites; no sympy; pyflakes clean; `classify_movegraph` replays digest-identically | recorded |

Disposition: no module-side defect stands (the seven §5 construction
defects were self-caught — three of them by the review's own probes
during construction: R3 caught the vacuous signs, R2's predecessor
caught the degree-matching bug); no change to scope or ledger.

## 7. Nonclaims

No move-invariance claim of any kind — Φ_M/Φ_Z remain non-move-
invariant, and this slice *measures* a new facet (Φ on canonical
mesh classes is not well defined at the witnesses) without repairing
anything.  **No cocycle theorem** — antisymmetry and the telescope
are measured identities; no 2-cochain, coboundary, or closedness
analysis.  The canonical form is a computed invariant with no
completeness theorem beyond the measured screens (invariance draws,
brute-force agreement where computed, τ-isomorphism extraction).  The
sign accounting excludes zero folds by declared convention.  Censuses
are fixture- and depth-scoped (no exhaustive-depth or asymptotic
claim; buckets above the pair cap are truncated and declared).  The
label policies are frozen choices, not a classification.  No Z labels
on non-orientable carriers (charter repair D2); no state sums (W43),
no K^∨ (P9), no covers (P3), no rewrite systems (P4), no
arithmetic-move combinations (P12); no Φ-recovery claims (W58); no
succinctness claims (W91); no proof of the cited frozen φ_m/φ_z
machinery or the Koszul sign law (frozen helpers, re-measured
probe-side); constructor stance throughout.

## 8. Next steps (charter §9 ordering)

The prerequisite slice exists; the §8-next of work2-22 is now
unblocked and sharpened by §3:

1. **P6 continuation**: the discrepancy cochain of §3 is measured on
   the move-graph faces (relations) — the natural next cut asks
   whether it *extends* coherently: compute it on length-3 bucket
   triangles (already enumerable with this module) and test the
   1-cocycle identity δd = 0 on traversals of the relation complex —
   a measured question, no theorem promised.  The carrier/policy
   dependence table (§2) names the fixtures where the effect lives.
2. **P12 terminal questions** (long targets, behind prerequisite
   fixtures) — unchanged from Works 2-20/2-21/2-22 §8.

No open obligation registered.
