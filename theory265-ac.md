# Theory265 — witnessed substitutions and a geometric stable-AC producer

Baseline: `1bbe7a5a9f235593af666d335a37d8cd8a33eabe`. The literal sibling
`../Andrews-Curtis` is read-only, pinned at
`a0fd6e6f52d82c93ccc06ab91d81e8fa3678256e`. Its ordinary/stable verifier
implementations, move specifications, and contract documentation are digested
in [the final receipt](theory265-ac-v3.json). The initial `theory265-ac.json`
and v2 are retained; v2 adds the explicit area-coverage guard/output and the
failed-probe charging control. V3 validates triangle entry types before
hashing, so nested malformed JSON is a typed rejection rather than an
uncaught `TypeError`. No path or comparison result changes.
No scored challenge was opened, searched,
or submitted. Parent Theory265 integration owns atlas and grammar authority;
this packet has `automatic_promotions=0`.

The successor closes two specific producer gaps: explicit normal-closure
witnesses now compile to native stable substitutions, and a checked family
of embedded disks now compiles from geometric input to an empty-target
stable certificate. Neither is arbitrary Tietze equivalence or a solution of
ordinary/stable AC. Theory264's native receiver is reused because its exact
move/reduction/Fox semantics are necessary inputs to these new proofs; its
848 historical training paths are not replayed as an audit ritual.

## 1. Witness calculus and native expansion

Work in the ambient free group `F_n`, before quotient or abelianization.
A witness consists of a literal freely reduced word and a finite ordered
factor list

```
w = product_k c_k r_{j_k}^{epsilon_k} c_k^-1,  epsilon_k in {-1,+1}.
```

The checker performs this equality by free reduction, checks every alphabet,
sign and row address, and refuses booleans as integers. It does not search
for the factors or infer membership from a group presentation oracle.

**Unchanged-row factor lemma.** If every `j_k != i`, the replacement
`r_i -> r_i w`, leaving all other rows unchanged, has an explicit AC path.
For one factor, conjugate row `j` by `c`, right-multiply row `i` by that row
or its inverse, then restore row `j` by conjugation with `c^-1`. For
`c=a_1...a_l`, generator-letter conjugations are performed in reverse order
`a_l,...,a_1`; restoration is `a_1^-1,...,a_l^-1`. Thus one factor expands
to exactly `2|c|+1` native atoms, including atoms whose action happens to
reduce to a no-op. Restoring the source row after each factor makes the next
factor refer to the original tuple. The finite product proof follows by
induction. It is valid in ordinary rank two as well as in the stable
receiver at its current rank. A factor using the changed row is rejected:
mere self-supported normal-closure membership does not supply this proof.

**Stable null-word introduction.** Given the displayed witness using any
old rows, first append the fresh generator and singleton row `z` by one
native stabilization. Multiply that last row by the reverse factor list
with signs negated. The unchanged-row lemma gives the literal endpoint

```
(r_1,...,r_n) -> (r_1,...,r_n, z w^-1).
```

The length is `1 + sum_k (2|c_k|+1)`. The intermediate rank is `n+1`, so
`n=8` is rejected under `sac-r8-v1`. No ordinary certificate is emitted by
this operation. An arbitrary defining relation `z w^-1` without the null
word witness is not granted for free. The equality must hold in `F_n`, not
merely in an asserted quotient.

**Literal occurrence substitution.** Let the addressed last row be exactly
`h=z w^-1`, with `w` avoiding `z`; let another row contain `u w v`. Its
right correction is

```
(v^-1 w^-1) h (v^-1 w^-1)^-1,
(u w v) [(v^-1 w^-1) h (v^-1 w^-1)^-1] = u z v.
```

For a negative occurrence `u w^-1 v`, use `v^-1 h^-1 v`, yielding
`u z^-1 v`. These are addressed unchanged-row factors, so the helper row is
restored exactly and every letter conjugation is paid. Literal offsets,
signs, the full defining row, and the unchanged-row condition are checked.
After substitution the fresh generator need not be absent from old rows;
therefore deletion is not automatically legal.

The receipt's worked example starts at `(xy,y)` with explicit witness
`x=r_0 r_1^-1`. Introduction gives `(xy,y,zx^-1)`, substitution gives
`(zy,y,zx^-1)`, and checked singleton clearing finishes at the empty
presentation. The complete stable path has 16 atoms, peak length 7 and
work 66. A separate ordinary example exercises the unchanged-row lemma;
that path is an ordinary equivalence between two literal tuples, not an
asserted ordinary trivialization.

## 2. Singleton clearing is not raw Tietze deletion

Suppose row `j` is exactly positive singleton `g`. A different row with
literal occurrence `u g^epsilon v` can delete that occurrence by the right
factor `v^-1 g^-epsilon v`. The native realization conjugates row `j` by
`v^-1`, multiplies the target row with sign `-epsilon`, then restores row
`j`. The group identity is

```
(u g^epsilon v) (v^-1 g^-epsilon v) = u v.
```

Repeat until all other rows avoid `g`. Only then apply the native
destabilization to its actual row address, renumbering every larger
generator exactly as the frozen verifier does. A negative singleton first
costs an inversion. This gives a reusable finite producer for singleton
elimination, not a permission to remove arbitrary defining rows. The
general `singleton_collapse` routine rejects if a nonempty tuple has no
singleton; that bounded-class rejection is not an AC obstruction.

## 3. Geometric producer and quantitative theorem

Input is an integer-coordinate, strictly convex, counterclockwise polygon;
an explicitly supplied triangulation; a boundary spanning tree consisting
of every boundary edge except one; and an ordered oriented list of the
remaining edges. Triangles may be independently oriented and ordered. The
checker verifies strict supporting half-plane inequalities, distinct faces,
noncrossing straight edges, each boundary edge incident once and each
diagonal twice, face count, exact area coverage, the full edge partition,
and balanced rank. It also derives every vertex's cyclic edge order using
integer half-plane/cross-product comparisons, computes cycles of
`sigma alpha`, and verifies capped Euler characteristic two. Thus rotation
is derived from the displayed geometry, not inferred from abstract graph
planarity. Coordinates and all rotations/face cycles remain in the receipt.

These guards certify the restricted PL disk: convexity puts each triangle
inside the polygon; noncrossing edges and extreme vertices exclude
overlapping triangle interiors; the sum of exact unsigned triangle areas
equals polygon area, so no open region is missing. Faces and the full
boundary are present. This is a small recognizer for a specified class, not
an arbitrary embedding or thickenability algorithm.

Collapsing the specified tree to a point gives one generator per oriented
non-tree edge and one literal boundary relator per triangle. Tree edges
contribute no letters; no cyclic reduction or relator permutation occurs.
For `m` triangles there are `m-1` diagonals and one surviving boundary edge,
hence exactly `m` generators, `m` relators, and initial total length `2m-1`.

**Polygon dual-tree theorem.** This presentation admits a stable native path
to the empty tuple with at most `7m-5` atoms and peak total relator length
at most `2m+3`. In the frozen executable receiver assume `1 <= m <= 8`.

Proof: The triangle adjacency graph through diagonals is connected (a
generic segment joining two triangle interiors crosses shared edges), has
`m` vertices and `m-1` edges, hence is a tree. Add the exterior root joined
through the surviving boundary edge. Each relator lists exactly the edges
incident at its triangle vertex, with independent signs and fixed order.
A leaf triangle away from the exterior root therefore has a singleton
relator. Its generator occurs in at most one other row. Singleton clearing
removes that incidence, and legal deletion removes the leaf and its edge.
The remaining incidence graph is the smaller rooted tree, so induction
terminates. This argument is unaffected by row/chord order or orientations.

Each of the `m-1` internal-edge clearings has target word length at most
three, so its suffix has length at most two and the native factor takes at
most five atoms. There are `m` deletions and at most `m` inversions, giving
`5(m-1)+2m=7m-5`. Temporary conjugation enlarges the singleton helper by at
most four letters; all completed clearings and deletions decrease total
length. Therefore peak is at most `(2m-1)+4=2m+3`. In particular the work
convention including the initial state satisfies the coarse bound
`W <= (7m-4)(2m+3)`. These are written proofs about the native construction,
not kernel-checked combinatorial topology.

This extends Theory264's two-disk and theta-rotation calibration to an
actual input-driven producer. It does not compile arbitrary triangulated
2-complexes, Pachner moves, 3-manifold spines or handle cancellations.

## 4. Frozen comparison and its information boundary

[The frozen inputs](theory265-ac-freeze.json) contain seven complete
geometric inputs, not authored AC paths. A Catalan recursion enumerates
polygon triangulations, after which frozen parameters choose face/chord
orders and orientations. Prior kernel calibration covered all combinatorial
triangulations through seven vertices at disclosed other twists, and the
first triangulation through rank eight. These exact comparison parameters
were frozen before their runs, but there is no whole-lineage or temporal
holdout. The family is easy and structurally supplied, not a discovered hard
instance.

Both arms receive 2,048 native atomic probes and `(path,word,work)` limits
`(80,80,3000)`. The geometric producer uses its supplied polygon witness;
the generic baseline searches the literal tuple with Theory264's fixed
257-move enumeration and total-word-length priority/FIFO ties. Every
attempted atomic application is charged, including invalid baseline moves
and macro interiors. Geometry checks and free-word witness preprocessing
are not native probes; this is not equal CPU or equal-information evidence.
Final replay, sibling replay and Fox audits are separately disclosed. Every
accepted baseline arc, including duplicates, is retained losslessly as
compressed JSON in the receipt.

| Rank | Geometric atoms | Peak | Work | Atomic baseline |
| ---: | ---: | ---: | ---: | :--- |
| 2 | 4 | 3 | 9 | found, 1,028 probes, 4 atoms |
| 3 | 7 | 5 | 19 | found, 1,799 probes, 7 atoms |
| 4 | 15 | 9 | 79 | bounded stop, 2,048 probes |
| 5 | 17 | 11 | 108 | bounded stop, 2,048 probes |
| 6 | 23 | 13 | 163 | bounded stop, 2,048 probes |
| 7 | 23 | 15 | 192 | bounded stop, 2,048 probes |
| 8 | 35 | 17 | 323 | bounded stop, 2,048 probes |

This is evidence that the proved geometric construction executes with its
expanded native costs. It is not evidence of a general AC search speedup,
a learned-policy advantage, or a stronger result than the explicit
structural input supports. The unoptimized baseline's invalid-move overhead
is visible. Its five stops are bounded only by the frozen receiver,
ordering, inputs and caps, with explicit reopening conditions; all five
instances already have the displayed geometric certificates.

## 5. Validation, authority and remaining debt

Ten test suites cover all 64 triangulations for polygons with three through
seven vertices, additional rank-eight calibration, both occurrence signs,
multiple witness factors, ordinary/stable separation, self-use and false
witnesses, malformed signs/alphabets, rank caps, wrong addresses,
shared-generator and negative-singleton deletion, budget exhaustion and
forged costs. Exact sibling replay independently agrees on native endpoints,
peak length, cumulative work and entire trace digest. The seven geometric
receipts alone give 124 exact Fox transport comparisons in the ambient
integral free-group ring. The full experimental packet has 154 comparisons,
including the witness example, ordinary factor example and two successful
atomic baselines. These are transport identities, not AC invariants.

`EnvLean/Theory265AC.lean` proves five reusable group equations: expanded
letter conjugation, helper restoration, positive and negative occurrence
corrections, and singleton correction. All five report only `propext` and
no `sorryAx`. This kernel does not verify Python, stable generator deletion,
geometric recognition, the quantitative theorem or a Python-to-Lean bridge.

Reproduce with:

```
PYTHONDONTWRITEBYTECODE=1 python apoly/test_theory265_ac.py -v
PYTHONDONTWRITEBYTECODE=1 python apoly/theory265_ac_experiment.py
./lean-env.sh lake env lean EnvLean/Theory265AC.lean
```

The receipt exports native typed trajectories, guards, frozen source/code
digests and adversarial abstentions. All geometric paths and their
companion receipts remain **one mathematical family**, not independent
training examples. No model is trained; readiness for RL or return-
conditioned training is not met. Main-campaign agents own the fresh blind
halo, corpus readers, policy integration and authoritative publication.
This lane uses only explicitly derived elementary mathematics and literal
primary verifier contracts; no external theorem is imported by proximity.

Strong successor frontier: compile verified elementary collapses of a wider
class of embedded 2-complexes into addressed singleton/factor operations,
retaining the dual-incidence and rank guards. Missing producers remain
general normal-closure witness discovery, arbitrary stable substitutions
from quotient assertions, arbitrary presentation thickenability, and
Pachner/handle-to-native-AC realization. No ordinary result is inferred from
the empty-target stable paths. No atlas or grammar mutation is made here.
