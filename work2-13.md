# Work 2-13 — The dual-cell intersection ring: multiplication on
K^∨ as literal transverse intersection

Status: complete.  Twelfth implementation chunk of the lineage-2
charter (`work2-1.md` path **P12, first step**; the cut of the
user's question and `work2-12.md` §7 step 1's alternative).  Scope
selected, executed, adversarially reviewed, and logged here.  One
ledger row inserted (`homology.dual-intersection-ring`, now 118
records); no prior lineage-2 module, experiment, or log touched.

Date: 2026-08-21

Artifacts:

- `apoly/dual_intersection.py` — `SdSurface` (closed-surface screen,
  lexicographic barycentre indexing, cached link rotations each
  screened to be a circle), `straight_dual_cycle` (the arc union as
  sd spokes, cocycle screen), `pushed_dual_cycle` (the least/greatest
  vertex-side rerouting), `boundary_witness` (the explicit 2-chain W
  with dW = straight + pushed, screen-checked), `interleaved_crossing_count`
  (degree-2 + rotation-system alternation at shared sd vertices),
  the pair/ring records with full replay, and the stability machinery
  (routing, role swap, perturbation sweeps);
- `experiments/exp212_dual_intersection.py` — one deterministic
  fail-fast experiment (§A–§G), 16 s, byte-identical across runs;
- `work2-13.md` (this log);
- `theorem-ledger.json` — append-only insertion of the sanctioned row.

---

## 0. Scope selection

The user asked: *"Have we investigated labelled A_cup complexes with
K^∨-evaluation, where multiplication is literally transverse
intersection and defects are corrected by the universal patch?"* —
and chose to execute the P12 first step I proposed: build the K^∨
multiplication on surface fixtures via subdivision to literal normal
position, count intersections as the product, cross-check
route-by-route against the frozen AW ring, fail-closed on
non-transverse carriers.  The status answer (delivered before the
chunk): evaluation-half measured in 2-8/2-9; the multiplication-half
is Work 2-8's declared-open nonclaim "no multiplication algebra on
K^∨ (path P12)"; "universal patch" is not corpus vocabulary — the
lineage-2 stance is refuse-or-cite, not repair.  This chunk builds
the multiplication; the "patch" role is played by the **explicit
boundary witness** (homology by measured certificate, never by a
correcting fiction).

## 1. The construction (all measured)

- **Representatives.**  c ↦ c^∨ = the union of dual arcs D(e) = sd
  spokes {b(e), b(t)} over the support (Work 2-8's transport, now
  carried as explicit sd edge sets; closedness = the cocycle screen).
- **Normal position.**  Two straight dual cycles share an sd edge
  exactly when their cocycles share a support edge (the whole arc
  D(e)).  The shared arcs of one side are rerouted through the vertex
  side: spokes {b(e), b(t)} → longs {b(min e), b(t)}.  This is a
  boundary sum: the explicit sd 2-chain W (the triangles
  (b(min e), b(e), b(t))) satisfies **dW = straight + pushed**,
  constructed and screen-checked — the two representatives are
  homologous *by measured witness*.  Spokes vs longs are disjoint sd
  edge types ⇒ the pushed pair is edge-disjoint *by construction*.
- **Multiplication.**  At each shared sd vertex where both cycles
  pass with degree exactly 2 (screened), the two neighbor-pairs are
  read on the cyclic vertex link (the rotation system, link-walked
  from the sd triangles, each rotation screened to be a circle); the
  vertex is a crossing iff the pairs **interleave** — the fat-graph
  convention for mod-2 intersection of graph cycles on a surface.
  α × β := the parity of the total.

## 2. The certificate

On all four closed fixtures and **all ten class pairs** (including
self-pairs), the crossing parity equals the frozen AW cup value, and
the full crossing-ring table **equals the frozen AW ring table
entrywise**:

| fixture | parities (pairs (0,0),(0,1),(1,1)) | crossings | note |
|---|---|---|---|
| T² (3×3) | 0, 1, 0 | 4 / 1 / 4 | self-crossings even (alternating) |
| RP² (minimal) | 1 | **3** | the generator pushed off itself crosses oddly — the form is not alternating |
| Klein N₂ | 0, 1, 1 | 8 / 1 / **9** | the exceptional class c₁ (x² = 1) crosses itself 9 times |
| Σ (Heegaard) | 0, 1, 0 | 4 / 1 / 4 | alternating |

RP²'s odd self-intersection and Klein's odd class — the parities the
frozen ring records as the cup diagonal — are now **literal counted
crossing points** (the F₂ shadow of the framing data, left
uninterpreted per the nonclaims).

**Stability, measured not assumed**: greatest-vertex routing, role
swap, and cocycle perturbations c + δf over all 512 vertex
0-cochains (T²/K/Σ) and all 64 (RP²) leave every parity unchanged;
the canonical basis and the ring are independent of the certificate's
basis-cycle order (Klein rebuilt reversed: identical).  S² runs clean
with b₁ = 0.  Witness totals 36/10/56/26 sd triangles, all
boundary-verified.

## 3. Process log and decisions

Self-caught defects, all draft-side (the final module is clean):

- (1) The first prototype built cycles with set-**add** instead of
  F₂ symmetric difference — two pushed arcs contributing the same
  long edge must cancel; the degree screens exposed it immediately.
  (2) The cycle-neighbors helper collected the whole cycle's vertex
  set instead of the vertex's cycle-neighbors (masked in the first
  run by an accidental intersection with the rotation set).  (3) The
  `_crossing_table` unit row was a tangle of mutating list writes
  producing garbage ([1,0,0,1]); rewritten as the clean `1·e_k = e_k`.
  (4) The self-pair `shared` set special-cased the unperturbed
  support; unified to `supp(first) ∩ supp(second)` (identical in the
  unperturbed case, correct under perturbation).  (5) A `link_rotation`
  name in `__all__` pointing at a method; a glued line from a sloppy
  edit; an unused import.  (6) Experiment-side: the first G7 gate
  targeted `boundary_witness` with a mismatched shared set — but that
  screen is *internally* consistent for any input (it validates the
  construction, not the caller's semantics); the honest gate is the
  transversality refusal of a **partially pushed** pair, with the
  vacuity of the partial-vs-full push asserted first.

Decisions:

- **D1** — normal position is a *microscopic canonical push* (least
  vertex side), not a search: the boundary witness makes homology
  explicit and the disjointness structural (spokes vs longs).
- **D2** — crossings are counted only at degree-2 shared vertices on
  circular links; anything else refuses (the "universal patch"
  question's honest answer: no repair, only measured witnesses).
- **D3** — validation is entrywise table equality with the frozen AW
  ring plus three stability sweeps; a convention failure raises
  (fail-closed), it is never patched.
- **D4** — the odd self-crossings are recorded as content (the F₂
  shadow), with no framing interpretation claimed.
- **D5** — dimension 3 stays out of scope (the mesh is refused as a
  surface fixture); P12's 3-dimensional continuation is a separate
  question for the complement engines.

Runtime 16 s; two runs byte-identical; exp201–211 re-run
byte-identical (no prior module touched).

## 4. Independent review record (read-only attack)

| id | finding | disposition |
|---|---|---|
| R1 | independent alternation test (4-point sign-change counting): every T² parity reproduced | recorded |
| R2 | every hub rotation equals the triangle-boundary hexagon (v₀, e₀₁, v₁, e₁₂, v₂, e₀₂) up to shift/reversal — the rotation system is the triangle boundary | recorded |
| R3 | every self-pair witness re-verified by fresh boundary code; every W triangle a genuine sd triangle | recorded |
| R4 | every recorded crossing vertex re-measured: degree 2 both sides, link a hub hexagon or arc-midpoint square | recorded |
| R5 | AW cup swap-symmetric on all pairs | recorded |
| R6 | certificate basis-order independence: Klein reversed → identical basis, tables, crossing ring | recorded |
| R7 | S² trivial case runs clean (b₁ = 0) | recorded |
| R8 | the 3-manifold mesh refused as a surface fixture | recorded |

Disposition: no probe-side errors this time; R1–R8 all recorded as
positive backing.

## 5. Nonclaims

- Poincaré duality (cup = intersection of duals; the dual-cell
  transport realizes the dual class), the AW cup at cochain level,
  the fat-graph intersection convention, and the classification of
  closed surfaces are citations.
- F₂ only; closed surfaces only; no K^∨ multiplication in dimension
  3; no integral or framed refinements (odd self-crossing parities
  uninterpreted); the crossing convention is canonical and validated,
  not claimed unique; no state sums; no move calculus on the ring;
  the perturbation sweeps are the measured 512/64 per fixture, not an
  exhaustion claim over all representatives; constructor stance
  throughout.

## 6. Next steps (charter §9 ordering)

1. **P12 continuation** (the natural next chunk): the 3-dimensional
   story — the K^∨ multiplication is a *surface* algebra; the 3-
   manifold analogue is the complement cup algebra of Work 2-10,
   whose mid-level analogue (intersection of dual SURFACES in the
   mesh) would close the loop between 2-8's point-incidence and
   2-10's CupPairing — heavy, only if the charter's terminal
   questions need it.
2. **P12 second front**: labelled A_cup carriers with K^∨-evaluation
   as their multiplication — feed `dual_intersection` parities into
   `phi_m`'s `A_cup` label adapter so Φ_M evaluates cup-face sums
   whose vertex labels multiply by literal crossing counts — the
   user's original "labelled A_cup complexes with K^∨-evaluation"
   realized as a label contract extension.
3. P11 tail (Φ_M-presentation row) and P12(i)-style realization
   certificates remain available; no open obligation registered.
