# Work 136 — joint display is not pairwise display

Status: complete. Second work of the contextualized `x`-fiber witnessed-fold
campaign; implements OFG1.

Date: 2026-08-26

Artifacts:

- `apoly/joint_display.py` — induced typed patches, literal source lifts,
  complete codimension-one restrictions, and the registry-linked
  witness-labelled semi-simplicial lineage nerve;
- `apoly/joint_display_work136.py` — the parity-checkerboard falsifier and the
  Work-44 exact-edge/local-germ controls;
- `apoly/joint_display_review.py` — an independent reconstruction which does
  not import either Work-136 production module;
- `env-lean/EnvLean/JointDisplayNecessity.lean` — the finite theorem that the
  pair-shadow map is not injective;
- `experiments/exp151_joint_display.py` — release, clean-room, formal, and
  mutation gate;
- this log.

## 1. The new literal layer

Work 135 retained occurrence identity and exact quotient incidence, but its
display language was only the source-history image. Work 136 adds the missing
local-to-global record.

A quotient patch now stores:

- ordered occurrence slots and their quotient classes;
- ordered binary seams with exact class ports and quotient-incidence IDs;
- the exact open boundary left after those seams are occupied;
- a qualified patch kind and a versioned adapter normalization.

A patch lift stores a total map from every patch slot to one occurrence in one
source history and from every patch seam to one source incidence in that same
history. Validation checks the two quotient squares literally:

```text
source occurrence  -> quotient class
source incidence   -> quotient incidence.
```

It also checks ordered endpoints, ports, incidence roles and ordinals, and
requires the mapped incidences to be exactly the internal incidences induced
by the selected source occurrences. A vertex-only co-occurrence witness is
therefore insufficient.

Restrictions are no longer asserted metadata. For each nonempty
codimension-one face, the child slots and seams are recomputed by deleting one
parent slot and every incident seam. Every structural face occurs exactly
once, and every parent lift restricts to exactly one literal child lift in the
same history.

The lineage nerve is built from these patch lifts rather than independently
from class tuples. Each simplex retains:

```text
registry digest
patch ID and patch-lift ID
source history
occurrence lifts
incidence lifts.
```

Faces use the registered restrictions. The identities

\[
d_i d_j=d_{j-1}d_i\qquad(i<j)
\]

are checked on both occurrence and incidence data. There is no empty simplex
and no degeneracy operator. Distinct source slots may still map to the same
quotient class; equal quotient labels do not turn those distinct occurrences
into a degeneracy.

This object remains a finite restriction registry and a semi-simplicial
lineage nerve. No site, sheaf, locality theorem, or unique-gluing theorem is
claimed. Adapter normalizers and generic completeness tags remain registered
contracts; the Work-136 parity verifier separately reconstructs its exact
enumerator output rather than trusting those names alone.

## 2. The checkerboard falsifier

The cleanest OFG1 fixture is the boundary of the octahedron
\(K_{2,2,2}\). Its six quotient classes are

```text
A0 A1 | B0 B1 | C0 C1.
```

One source history contains one `A`, one `B`, one `C`, and the three exact
incidences `AB`, `AC`, and `BC`. The two ensembles are the parity
checkerboards:

```text
even = {000, 011, 101, 110}
odd  = {001, 010, 100, 111}.
```

Equal slot-bit occurrences are folded. Each fixture has:

```text
4 source histories
12 unfold occurrences
6 quotient classes, with two source members each
12 source incidences
12 quotient incidences.
```

After source provenance is forgotten, both quotient shapes are exactly the
same typed `K_{2,2,2}`. Their exhaustive declared patch bases also agree:

```text
26 patches = 6 vertices + 12 cross-slot edges + 8 triangles
48 codimension-one patch restrictions.
```

Each fixture has 28 source lifts:

```text
12 vertex lifts
12 edge lifts
4 triangle lifts.
```

The other four registered triangles have empty lift fibers. Because the
enumerator is reconstructed exhaustively through arity three, these are
certified lineage phantoms, not merely absent database entries.

## 3. What pairwise data misses

Both lineage nerves have

```text
raw f-vector      (12, 12, 4)
support f-vector  ( 6, 12, 4).
```

Their full \(L_0\) support and multiplicities agree: each of the six classes
has two source lifts. Their full \(L_1\) support and multiplicities also
agree: all twelve cross-slot edges have one lift, while the three same-slot
pairs have none.

They first differ in \(L_2\):

```text
even: A0B0C0  A0B1C1  A1B0C1  A1B1C0
odd:  A0B0C1  A0B1C0  A1B0C0  A1B1C1.
```

The complete jointly witnessed display snapshots therefore have different
support fingerprints, even though the quotient shape and the complete
pairwise witness table—including multiplicity—are identical. The least
witness layer distinguishing this two-fixture family is arity three.

This earns the precise negative result:

> Pairwise source witnesses do not determine joint display, even for a finite
> typed binary-incidence complex with identical quotient shape and identical
> pair multiplicities.

The result is structural. Every triangle's semantic status remains
`NOT_EVALUATED`. Consequently the four missing joint lifts are certified
lineage phantoms, while their semantic-phantom status remains unknown. The
report counts zero *positively certified* semantic phantoms and separately
counts four unevaluated lineage phantoms; it does not turn unknown into false.

The display and source histories use the same assignment normalization:

```text
(work136/assignment, (A,a), (B,b), (C,c)).
```

Each of the four displayed triangles names its unique registered arity-three
lift and source history.

## 4. Formal finite theorem

`JointDisplayNecessity.lean` defines the two literal checkerboards and
Boolean pair/triple witness predicates. It proves:

```text
pair_shadow_equal
zero_triple_separates
pairShadow_not_injective.
```

The last theorem exhibits two distinct ensembles whose complete ordered
pair-witness predicates agree for every slot and Boolean value, while `000`
has a joint witness only on the even side. The isolated Lean 4.33 build uses
no proof escape and reports that the theorem depends on no axioms.

## 5. Work-44 occurrence adapter

Work 136 also performs the literal Work-44 occurrence fold deferred by Work
135. It invokes only `build_x_fiber`, `build_branching_cells`, and the
standard-library presentation extraction. It does not replay Experiment 59,
Sage group simplification, homology, or any prior release gate.

The source granularity is explicit:

```text
83 native two-arm bounded-cell diagrams
+ 5 singleton histories for orphan edges 39,40,41,68,96
= 88 source histories.
```

The patch language used in the path census is finer: contiguous patches
inside one named arm, plus the five singleton orphan patches. The two arms
remain parts of their native cell history; they are not reclassified as 166
independent native cells.

Folding literal occurrences by exact native edge identity gives:

```text
262 source occurrences
111 exact edge classes = 74 nontrivial + 37 singleton
433 source incidences
413 quotient incidences.
```

All 74 merge decisions use the qualified exact-native-edge key and record
that only pairwise evidence was checked. They authorize no new joint path.
The paths combinatorially generated by the quotient pair relation are stored
separately as a fold-level inventory, not causally attributed to one merge.

## 6. Two distinct phantom phenomena in Work 44

For the exact-edge fold, pair closure is finite and remains inside the native
acyclic `F_x` rewrite graph:

| length | quotient paths | source arm lifts | lineage phantoms |
|---:|---:|---:|---:|
| 1 | 111 | 111 | 0 |
| 2 | 71 | 71 | 0 |
| 3 | 35 | 6 | 29 |
| 4 | 13 | 0 | 13 |
| 5 | 6 | 0 | 6 |
| total | 236 | 188 | 48 |

Every one of the 48 missing source-arm lifts is nevertheless a genuine
composable path in the complete native `F_x`. These are lineage-only
phantoms relative to the declared arm-patch source language. Native replay
does not make them semantic phantoms.

The least contiguous-window arity recovering this particular finite arm-path
language is four. The mismatch counts for window arities one through five are

```text
(48, 48, 2, 0, 0).
```

The two arity-three residual paths are

```text
(85,87,55,24)
(85,87,55,25).
```

This is a bounded measured fact, not a global finite-witness-arity theorem.

The broader local rewrite-germ key

```text
(rule, local-before, local-after)
```

is retained only as a hypothetical finite candidate screen. No germ fold is
admitted. Through word length three it has:

```text
49 germ classes
58 witnessed germ pairs
180 pair-generated triples
6 source-lifted triples
23 lineage-only but native triples
151 native-invalid triples.
```

Its adjacency graph has a strongly connected component of size 11 although
the native `F_x` is acyclic. Thus unbounded pair closure would generate
infinitely many fabricated words. Cell 42 supplies the minimal `ABA/BAB`
native-invalid controls. In native-rewrite-replay semantics these 151 words
are undefined. Polynomial evaluation alone is constant at `x` on the fiber
and cannot certify a fabricated rewrite composite.

The 83 native two-cells remain separate identity-bearing comparison records.
The forward and reverse maximal-tree presentations each have 62 generators;
27 generators occur as a one-letter boundary and 35 do not. A boundary word
does not identify a registered native cell, and no ambient disk is inferred.

## 7. Review discoveries and hardening

The independent reviewers found several real problems before the evidence was
frozen:

1. the first corolla control agreed only in Boolean pair support, not pair
   multiplicity; it was replaced by the stronger parity checkerboards;
2. an unordered endpoint test accepted reversed seams;
3. restriction rows originally checked only retained class labels, not the
   induced child seams;
4. the first nerve was a vertex-co-occurrence shadow disconnected from patch
   incidence and accepted proper sub-nerves;
5. certified lineage absence was initially not tied to an exhaustive
   enumerator;
6. semantic unknown was briefly represented as a zero semantic-phantom
   census;
7. the correct 48-path Work-44 inventory was briefly assigned arbitrarily to
   individual merge decisions rather than kept at fold level;
8. the Work-44 verifier originally checked counts without reconstructing the
   exact source fold.

All were corrected before the release digest. The production parity verifier
now compares against deterministic reconstruction of the fold, patch base,
lifts, restrictions, nerve, pair table, statuses, and display. The Work-44
verifier likewise compares the complete adapter against a fresh deterministic
construction from the frozen `polygraph` source.

The clean-room module independently reconstructs the parity pair and triple
tables, semi-simplicial identities, all Work-44 path/germ counts, the SCC, and
both `27/35` presentation splits. It imports neither Work-136 production
module.

Fourteen sealed attacks reject reversed seams, forged lift encodings,
duplicate structural faces, incomplete absence claims, proper sub-nerves,
pair-table spoofing, contradictory lineage and semantic statuses, fake
display lifts, foreign Work-44 folds, fabricated native cells, corrupt nested
seals, fabricated germ evidence, and cross-component promotion.

Experiment 151 closes with:

```text
78 PASS, 0 FAIL, 14 attacks rejected.
```

The exact report digest is

```text
8aae3b11a47c68a7397c8a87b540bad46f8385e719b06add16def2e24c63627c.
```

## 8. Earned promotion and retained nonclaims

Work 136 promotes:

- the finite incidence-bearing patch-lift registry and its linked
  witness-labelled semi-simplicial nerve;
- the exact parity theorem that equal pair support and multiplicity do not
  determine joint display;
- family-relative parity witness arity three;
- the Work-44 exact-edge fold and its exact split between 48 lineage-only
  native paths and the hypothetical germ language's 151 native-invalid
  triples.

It retains:

- no sheaf, site, locality, or unique-gluing theorem;
- no interface-collar or arbitrary open-patch exactness theorem;
- no degeneracy operators or full simplicial set;
- no global finite witness arity;
- no semantic classification of the parity phantoms;
- no admission of the local-germ quotient;
- no automatic native cell from an equal boundary word;
- no Work-44 Sage/homology replay or topology promotion;
- no ETP-to-EML, polynomial-to-Work2, or other cross-carrier semantic arrow;
- no geometric realization, metric, curvature, or Hodge claim.

## 9. Handoff to Work 137

The next gate is OFG2: conditional self-witnessing.

On a named exact path-set scope, derive the pair witness table from terminal
reachability and prove the converse under the exact path hypotheses. Then add
a branching-tree control where sibling operations co-occur but are not
comparable. The result must say exactly which path hypotheses make
self-witnessing derivable and must fail on the branching control for the
structural reason, without promoting the Work-44 window arity or the parity
falsifier into a global theorem.
