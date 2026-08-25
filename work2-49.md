# Work 2-49 — Relative stellar transport and selected-cell coherence obstruction

Status: complete.  Forty-eighth implementation chunk of the lineage-2
charter (`work2-1.md`; execution of the recommendation in `work2-48.md`
§10).  The relative stellar-transport graph and critical-triple audit is now
exact on the declared root/one-star/two-star chain.  Move-level transport is
substantial—52 of 59 child descriptors have a selected parent slide—but the
currently selected pair resolutions are not natural: none of the 436 laws
with two available slides has the same parent and child resolution sink.
The remaining 157 laws contain one of seven slide-missing moves.  Therefore
no overlapping-history graph edge is admitted, no critical 3-cell boundary
closes, and the 593-law residue is unchanged.  This is a precise obstruction
to the **selected-cell strategy**, not a no-go theorem for alternate pair
resolutions or additional endpoint connectors.

Date: 2026-08-25

Artifacts:

- `apoly/graded_stellar_transport_coherence.py` — selected parent-pair-cell
  inventory, child-move slides, exact parent/child frame replay, critical
  signature quotient and 900-vertex history graph;
- `experiments/exp248_graded_stellar_transport_coherence.py` — cold
  fail-fast regression gates;
- `experiments/review248_probe.py` — independent arithmetic and source-scope
  probe, without importing the Work-2-49 implementation;
- `work2-49.md` (this log);
- `theorem-ledger.json` — additive computed row
  `coherence.graded-stellar-transport-obstruction` (154 records total).

The complete certificate digest is
`a77c40421c6ed4c4dfe0374506beafabb4d429601847b2c2788842712ae25cd1`.

---

## 0. Executed scope and verdict

This work follows the order proposed in Work 2-48.

1. Rebuild and pin the complete Work-2-48 pair-resolution certificate.
2. Retain the 593 generation-two law germs that survive conservative
   disjoint history erasure and are absent from generation one.
3. For every distinct child move appearing in those laws, inspect every
   selected pair cell based at the newest parent stellar move.  A cell is a
   slide only when its stellar branch exposes exactly that child move.
4. For each law with two slides, identify the induced legal parent pair,
   transport its canonical selected resolution to that concrete pair, and
   replay both the birth-whiskered child resolution and the parent resolution.
5. Add a graph edge only when the two frames have the same complete oriented
   labelled sink, final `Phi_M` value and total four-bit defect.
6. Classify a critical cube or stellar-prism boundary only after this frame
   closes.  Open frames are never promoted to 3-cells.

The decisive counts are

```text
Work-2-48 generation-law witnesses                         900
generation-two witnesses                                  656
old disjoint-history reductions                             63
new generation-two survivors                              593

distinct child moves in survivors                          59
selected parent slides / misses                         52 / 7
laws with both slides / a slide miss                  436 / 157
closed parent/child resolution frames                        0

old disjoint graph edges                                    72
new overlapping-transport graph edges                        0
depth-two vertices reaching generation <= 1                 63
depth-two vertices still not reaching lower generation     593
```

Thus the Work-2-48 proposal succeeds as a diagnostic and fails as a reduction
using the current deterministic cell choices.  Most individual moves can be
slid through the newest stellar edge, but those slides do not make the chosen
pair resolutions natural.

## 1. Exact input and the relative direction

### 1.1 The 593-law sector

The Work-2-48 parent digest is rebuilt rather than merely copied.  The exact
generation-two survivors split as

```text
disjoint square                                           124
inverse/unit                                               30
mixed pentagon                                             18
overlap diamond/long                                      414
same-face birth                                             7
total                                                     593
```

This confirms that the history problem is not confined to the 52 formerly
hard flip overlaps.  It affects every broad constructor family after the
complete pair inventory has already supplied a literal 2-cell.

### 1.2 Parent-based transport, not inverse rebirth

Let `s : P -> C` be the newest stellar birth and let `a : C -> C_a` be a
child move.  Productive transport is searched in the direction

```text
P --s--> C --a--> C_a
|                   |
a_0                 exact selected pair cell
|                   |
v                   v
P_a ----u---------> W
```

where `a_0` is a guarded move in the parent menu and `u` is the selected
residual branch of the pair cell `(s,a_0)`.  Pairing `a` with the inverse of
`s` at the child would always admit the tautological undo/redo word and would
not decrease history.  Work 2-49 excludes the self-pair `(s,s)` and indexes
the actual 347 remaining newest-birth/parent-move cells.

## 2. Complete selected parent-pair inventory

The one-star source has 348 moves.  Removing the newest history move itself
leaves

```text
selected newest-birth/parent-move pair cells              347

disjoint square                                           136
inverse/unit                                                1
mixed pentagon                                              1
overlap diamond/long                                      194
same-face birth                                            15
```

Every cell is reconstructed from the same selected constructor or exact
shallow resolver used by Works 2-47 and 2-48.  For an overlap cell the compact
provenance key is only a search bucket; an old-fixed face- and label-preserving
endpoint map, final `Phi_M` equality and total-defect equality decide closure.

A parent cell is indexed by a child descriptor only if its branch beginning
with `s` has residual word exactly `(a)`.  Longer words beginning with `a` are
not silently truncated.  This strict rule yields 59 distinct child moves in
the 593-law sector:

```text
                                      productive   miss
child 1-3 -> parent 1-3                       25      4
child 2-2 -> parent 2-2                       27      2
child 3-1 -> parent move                       0      1
total                                         52      7
```

All 52 productive slides preserve move kind.  Their selected residual-depth
profile is

```text
(stellar branch, parent branch) = (1,1)                  50
(stellar branch, parent branch) = (1,2)                   2
miss = (1,-1)                                             7
```

Eighteen arise from direct constructor cells and 34 from exact-support
overlap cells.  None requires one-ring escalation.  Every productive slide is
freshly replayed and has an exact endpoint map and equal total defect; hashes
only seal the resulting rows.

The seven misses are four stellar moves, two flips and the inverse removal of
the newest birth.  A miss means only that no **selected** parent pair cell has
stellar branch exactly that one-move word.  Alternate meetings or a longer
stellar branch were not ruled out.

## 3. Pasting the 593 law resolutions

### 3.1 Complete resolution reconstruction

For each survivor, the child pair resolution is rebuilt from its actual
family:

- literal square, same-face birth, mixed pentagon or guarded inverse/unit
  constructor;
- exact-support or one-ring shallow overlap resolver;
- the Work-2-48 depth-two template for the formerly hard cases.

When two child moves have slides, their parent descriptors determine a legal
generation-one law germ.  The registry returns a canonical representative of
that germ.  Its selected resolution is transported through the explicit
canonical vertex map and branch-swap bit to the concrete parent pair before
replay.  This concrete transport is essential: an early implementation tried
to replay representative steps directly on a member pair, and the old-fixed
labelled endpoint guard rejected it.

### 3.2 Slide coverage is not cell naturality

The law-level split is

```text
both child moves have selected parent slides              436
at least one child move has no selected parent slide       157
repeated induced parent moves                                0
```

For each of the 436 covered laws, two exact resolution paths start at the
same parent:

```text
s ; child initial ; selected child residual branch

parent initial ; transported selected parent residual branch.
```

The two paths are compared using complete oriented labelled carriers fixing
all parent vertices, not germ hashes.  Their final `Phi_M` values and XORs of
every move defect must also agree.

The result is uniform and negative:

```text
covered four-face frames                                  436
frames with the same exact selected resolution sink         0
open selected-resolution frames                           436
```

This is stronger information than “pseudonaturality remains unproved.”  The
specific deterministic section of the pair-cell space used by Works 2-47 and
2-48 is not natural under the newest overlapping stellar step.  Move slides
exist broadly, but independently chosen parent and child sinks disagree.

It is not a nonconfluence result.  Both resolutions close internally, and
their two sinks may admit further connectors or alternate compatible choices.

## 4. Critical triples and the absence of a closed 3-boundary

The 593 rows collapse to 44 exact finite boundary signatures after retaining

```text
child and parent constructor families
child and parent move-kind pairs
selected child and parent resolution kinds and depths
both side-cell depth pairs
open-frame or slide-miss disposition.
```

These 44 signatures are obstruction-search buckets, not universal geometric
schemas.  Because all 436 covered frames have different final sinks, none is
yet the boundary of a globe, prism or cube.  Accordingly:

```text
closed critical-triple boundaries                           0
six-square cubes replayed                                   0
closed new stellar-prism schemas                            0
open/missing boundary signatures                           44
```

No formal 3-generator is attached merely to make the count look complete.
A 3-cell can compare two 2-cell pastings only after their 1-boundaries have
the same source and target.  Work 2-49 fails closed at that prerequisite.

## 5. The 900-vertex relative history graph

Vertices are the 900 generation-law witnesses.  The graph contains

1. all 72 strict conservative disjoint-history erasures from Work 2-48; and
2. an overlapping stellar-transport edge only for a closed parent/child
   resolution frame.

Since no new frame closes, the graph is unchanged:

```text
vertices                                                   900
disjoint-history edges                                      72
overlapping-transport edges                                  0
connected components                                       828

depth-two vertices                                         656
components meeting generation zero or one                   63
components not meeting a lower generation                  593
relative transport saturation                            false
```

The 72 retained edges form the same history forest measured in Work 2-48;
`900 - 72 = 828`.  The proposed newest-history-depth measure therefore still
does not decrease on the 593 survivors.

## 6. Implications for a global theory

### 6.1 Useful positive information

- The stellar-transport problem is largely not a move-existence problem:
  52/59 distinct child moves already occur as exact selected residuals of
  parent pair cells.
- All productive slides preserve constructor kind, and 50/52 are square-size
  `(1,1)` cells.  Only two require a length-two parent branch.
- The failure appears one categorical level higher.  Independently valid
  slides and pair resolutions do not select compatible sinks.
- The 593 laws compress to 44 finite obstruction signatures at the retained
  resolution-shape quotient, providing a much smaller next search space.

### 6.2 The corrected theorem target

The next global lemma should not assert that the existing deterministic pair
resolution is strictly natural.  Work 2-49 refutes that finite selected-cell
version on every covered survivor.  A plausible statement is instead a
**compatible-selection or contractible-choice lemma**:

> For a stellar history edge and a child peak, there exist pair-resolution
> choices and side cells with a common sink; different compatible choices are
> related by finitely generated higher cells.

This replaces strict naturality of one section by homotopy-coherent
naturality of a space of choices.  That is a more realistic shape for a
global coherent-completion theorem.

## 7. Certificate boundary

The certificate records

```text
relative transport saturation                         false
newest unresolved history depth decreases             false
all selected transport frames exact                   false
critical-triple coherence                             false
stellar pseudonaturality                              false
finite descendant critical taxonomy exhausted        false
finite descendant reduction                           false
global theorem                                        false
```

The negative flags are substantive.  In particular, the existence of 436
two-sided move slides is not promoted to a graph reduction when the selected
resolution sinks differ.

## 8. Verification

Verification layers:

- `experiments/exp248_graded_stellar_transport_coherence.py`: **PASS 65** in
  `30m58.171s` (`155m11.051s` aggregate user CPU); rebuilds Work 2-48, all
  347 parent pair cells, 59 child slides, 593 resolution frames, 44
  obstruction signatures and the complete 900-vertex graph;
- `experiments/review248_probe.py`: **PASS 37**, without importing the
  Work-2-49 module; independent seal
  `2d9bbda7e4e36847ce9de0109e0d5256e0993c44cbe7cfb4fa8da284f9da5852`;
- exact Work-2-48 parent digest is pinned and rebuilt;
- canonical representative resolutions are explicitly transported to
  concrete parent pairs before replay;
- endpoint equality uses old-fixed oriented faces and labels, with final
  `Phi_M` and complete defect equality checked separately;
- graph edges require a closed frame; open frames and slide misses cannot
  impersonate reductions;
- complete streams are sealed:

```text
slides      ac005131c03f2f9cbe2f59dd1b040a1bb3378c38b460c1e4756c20fb05e665eb
transports  e1cb4d65b871358c83d928b802bdb0b33aa972339d8cf7114600f8c5320f1ecb
graph       d944dbcc5023971e1c1f9996b6fadd7fbcf9e93ab86f982f344c089fa6049b74
```

- Python compilation, JSON parsing, unique-ledger-id checks and
  `git diff --check` are included in the final verification pass.

## 9. Scope limits

This work does **not** prove:

- that the 593-law input or the 347 relative parent pairs exhaust any other
  descendant or any other stellar history edge;
- that the seven slide misses have no alternative parent pair cell, longer
  stellar branch or composite transport;
- that the 436 endpoint gaps are unjoinable, represent nonconfluence, or
  cannot be removed by alternate choices of already available pair cells;
- that the 44 boundary signatures are 44 complete universal local schemas;
- that a closed 3-cell can be attached to an open four-face frame;
- critical-triple coherence, stellar pseudonaturality, exterior-context
  factorization, a decreasing measure or finite descendant reduction;
- global coherent completion, confluence, termination, a normal form or
  Church--Rosser;
- contractibility or integral higher-homology acyclicity;
- invariance or repair of `Phi_M`, merger with the integral lineage, or a
  theorem for other carriers, manifolds, covers, embeddings or dimension
  three;
- recovery or succinctness.

All finite arithmetic remains on the named labelled torus and one canonical
stellar chain.  Constructor claims are generic only where their exact guards
and displayed residual words replay.

## 10. Recommended next scope

The next scope should be an **endpoint-gap completion and compatible-cell
selection audit**, not third stellar depth.

1. For the seven slide-missing child descriptors, search all alternate
   meetings of `(newest birth, parent move)` with residual depth at most two,
   allowing the stellar branch to begin with the child move and retain a
   short tail.  Determine whether the misses are artifacts of the current
   selected pair-cell section.
2. For each of the 436 open frames, retain both exact sinks and search for a
   shortest guarded connector between them on exact support and then the
   closed one-ring.  Quotient this search by the 44 obstruction signatures,
   but replay every concrete member.
3. In parallel, enumerate alternate already-certified resolution meetings for
   the induced parent and child pairs.  Ask whether a compatible choice of
   sinks exists without adding a new 2-cell.
4. Only after a common sink is obtained, assemble the full critical boundary
   and classify it as a six-square cube, an inverse/unit prism, a mixed or
   long stellar prism, or a genuinely new 3-cell schema.
5. Rebuild the relative graph using only closed compatible frames.  A useful
   success criterion is that all 593 survivors acquire a strict edge to
   generation one; coherence of the resulting 3-boundaries remains a separate
   gate.

This scope directly tests the new theoretical lesson: global reduction may
require a coherent **choice** of pair resolutions, not naturality of the
first deterministic choice.
