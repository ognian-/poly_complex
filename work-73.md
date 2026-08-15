# Work 73 — cellular topology and the failed FI upgrade

Status: complete and independently reviewed.

This Work gives the bounded Work-49/50 rewrite tower its strongest justified
topological classification and then tests the proposed representation-stability
interpretation at the level of actual syntax.  Every stored 2-cell has an
embedded circular boundary, every natural 3-generator has a combinatorial
2-sphere boundary, and the resulting incidence posets pass the finite regular
CW screen.  Nevertheless, the whole complexes are nonpure and
non-pseudomanifold, so neither they nor their one-cell deletions are called
balls or manifolds.

The tower is an exact cellular-chain functor on its three-object bound poset.
It is not an FI-module: there is no finite-set-labelled input, and the smallest
naive transposition of structural occurrences already breaks the degree-one
chain-map square.

Artifacts:

- `apoly/cellular_topology.py` — cell-boundary, CW-poset, local-incidence,
  contraction, and every-deletion certificates;
- `apoly/rewrite_functoriality.py` — the four-degree finite bound-poset
  functor and exact failed-transposition certificate;
- `experiments/exp88_cellular_fi.py` — 78 independent, adversarial, and
  regression checks;
- this Work log.

## 1. The three exact cellular chains

For bounds `(4,3) < (5,3) < (5,4)`, the full inventories and integral ranks
are:

| bound | `(C0,C1,C2,C3)` | `(rank d1, rank d2, rank d3)` | Euler characteristic |
|---|---:|---:|---:|
| `(4,3)` | `(50,111,83,21)` | `(49,62,21)` | 1 |
| `(5,3)` | `(179,522,580,236)` | `(178,344,236)` | 1 |
| `(5,4)` | `(265,770,845,339)` | `(264,506,339)` | 1 |

The boundary composites vanish literally and all three integral homology
profiles are

```text
H0 = ZZ,       H1 = 0,       H2 = 0,       H3 = 0.
```

An explicit augmented chain contraction is checked in degrees zero through
three: reduction paths contract vertices toward the normal form `x`, the
stored fillers contract edges, the candidate projector contracts 2-cells,
and each attached 3-cell has its own positive private 2-face.  This is an
algebraic cellular-chain contraction only.  No acyclic discrete-Morse
matching, sequence of elementary collapses, simple-homotopy equivalence, or
topological contraction has been constructed.

## 2. Every attaching boundary is regular at the cell level

The audit expands every signed boundary, independently reconstructs its
incidence graph, and checks unit coefficients.

- All `83+580+845 = 1508` two-cell boundaries are embedded circles.  Their
  lengths are retained, including digons rather than silently assuming a
  simplicial complex.
- All `21+236+339 = 596` attached 3-cell supports are connected closed
  oriented combinatorial 2-manifolds: each support edge has degree two, each
  vertex link is a cycle, all face coefficients are units, and every support
  has Euler characteristic two.
- Direct integral support homology is `(ZZ,0,ZZ)`.  Together with the closed
  connected combinatorial-manifold checks, this identifies every one of the
  596 boundaries as a combinatorial 2-sphere.

Together with the ordinary endpoint boundaries of 1-cells and point closures
of 0-cells, these checks establish the spherical lower intervals used by the
declared finite CW-poset screen.  The conclusion is regular-cell incidence
data; it does not imply that the union of the cells is a manifold.

## 3. Whole-complex classification: regular but nonpure

The decisive global obstruction is how many natural 3-cells contain a given
2-cell.  The exact coface-degree distributions are:

```text
(4,3): {0:19, 1:61, 2:3}
(5,3): {0:36, 1:347, 2:161, 3:9, 4:13, 5:3,
        6:4, 7:2, 8:3, 10:1, 13:1}
(5,4): {0:58, 1:523, 2:218, 3:4, 4:9, 5:7,
        6:8, 7:3, 8:2, 10:2, 11:2, 12:5, 13:1, 14:2, 24:1}
```

There are orphan `(vertex,edge,face)` counts

```text
(20,39,19),       (39,75,36),       (63,121,58),
```

and the top-cell adjacency graphs have `20,73,105` components.  Thus every
whole complex fails purity, strong top-stratum connectivity, the closed
pseudomanifold test, and the pseudomanifold-with-boundary test.  The 3-cell
sphere boundaries do not repair those global failures.

## 4. Local incidence is reported without a manifold slogan

For each of the `4001` cells, the implementation builds the exact chain
complex of chains of strict cofaces in the verified incidence poset.  Every
local differential composite is zero; there is no local torsion in the
computed panel.  The three stages realize respectively `14`, `42`, and `62`
distinct local homology profiles.

These are strict-coface incidence-star invariants.  They are not silently
renamed links in an ambient pure manifold, local spheres, or local Euclidean
models.  The complete profile multiplicities remain in the machine-readable
certificate rather than being compressed into one global number.

## 5. Deleting each natural 3-cell

All 596 single-3-cell deletions are computed, not sampled.  For a removed
column of `d3`, its designated private face has coefficient `+1` in that
column and coefficient zero in every retained column.  Evaluation on that
coordinate is therefore a primitive integral separator for the omitted
cycle.  Every deletion has

```text
Euler characteristic = 2,
H0 = ZZ,       H1 = 0,       H2 = ZZ,       H3 = 0.
```

The retained `d3` columns remain independent, while the omitted sphere gives
the primitive `H2` generator.  Each deletion still passes the individual-cell
regularity screen, but every deletion remains nonpure and fails both
pseudomanifold tests.  Consequently the equality of homology with a punctured
3-ball is recorded only as a comparison of groups.  Neither a punctured-ball
homeomorphism nor a fundamental boundary class is claimed.

The local audit is also exhaustive after deletion, rather than inferred from
the undeleted complex.  For every omitted top cell it recomputes each affected
strict-coface complex and reuses only literally unchanged certificates away
from the closure.  Across the three stages this records respectively
`264`, `1516`, and `2218` local cells for each deletion, hence `1,115,222`
post-deletion local certificates in total.  Every local boundary product and
Euler identity replays, and every local integral homology group is
torsion-free.  Cached integral kernels and exact coordinates make this census
tractable; they do not replace the per-deletion homology calculation.

## 6. The exact surviving functor

Let

```text
B0=(4,3),       B1=(5,3),       B2=(5,4).
```

Coordinatewise inclusion makes these a three-object thin category.  The
implementation constructs all six arrows—three identities, the two adjacent
inclusions, and their composite—and their coordinate-inclusion matrices
`F0,F1,F2,F3`.  Every boundary naturality square commutes.  All identity laws
and all ten composable-pair laws, including equality of the direct `B0 -> B2`
map with the composite, hold literally.

This is the functor actually supplied by Works 49/50.  The rank sequence
`21,236,339` is therefore natural along three bounds, but three ranks in a
finite bound category do not establish stabilization.

## 7. Why there is no FI-module yet

The syntax audit finds one indistinguishable variable symbol `x`; terms at a
fixed stage contain differing numbers of occurrences.  Edge keys store
constructor paths and operand slots.  There is no finite set of variable
labels, fixed-cardinality label object, symmetric-group action, or map for
injections of finite sets.

The smallest naive substitute occurs at

```text
0+(1*x).
```

It fixes the unlabelled AC vertices but transposes the two chosen structural
occurrence-edge coordinates.  The degree-one naturality residual is

```text
v10 - v48,
```

so `d1 F1 != F0 d1` already.  This refutes that particular structural-path
transposition as a symmetry; it is not a proof that no future, differently
labelled family can carry an FI action.

## 8. Reproduction and adversarial controls

Run in Environment A:

```bash
PYTHONDONTWRITEBYTECODE=1 \
PYTHONPYCACHEPREFIX=/tmp/apoly-exp88-pycache \
  python -u experiments/exp88_cellular_fi.py
```

The gate passes 78 exact assertions and embeds the 50-check Work-49 and
63-check Work-50 regressions.  Independent routines reconstruct circle and
sphere supports, coface distributions, every undeleted and post-deletion local
incidence complex, deletion ranks and separators, all functor maps, and the
failed `d1` square.  Malformed matrices, forged topology labels, a forged FI
claim, and a fake punctured-ball promotion fail closed.

## 9. Exact nonclaims

Work 73 does not prove:

- that either a whole complex or a deletion is a manifold or punctured ball;
- that the omitted primitive `H2` class is a fundamental boundary class;
- a discrete-Morse, simple-homotopy, or topological contraction;
- that structural occurrence paths are finite-set labels;
- an FI-module, symmetric-group action, stable range, character polynomial,
  or representation-stability theorem; or
- any extrapolation beyond the three frozen bounds.

## 10. Independent adversarial review

The independent reviewer replayed all `78/78` checks together with the
`50/50` Work-49 and `63/63` Work-50 predecessors.  The reviewer separately
audited the integer-kernel cache: each fixed local `ker_Z(d2)` is saturated,
the coordinates satisfy `K^T A=d3` exactly, deleting a top cell removes the
corresponding column of `A`, and Smith form/rank-nullity recover the displayed
`H2/H3`.  Since `d1,d2` do not change, reuse of the undeleted `H0/H1` is
literal.  Closure traversal covers every changed strict-coface complex, while
the stored cell and profile totals detect omissions.

The reviewer also reconstructed the attaching supports and global incidence,
replayed the finite functor laws, and confirmed that the selected structural
transposition fails the `d1` square.  A wording finding was repaired: the
module now says that the verified incidence posets pass the declared
CW-poset/regular-cell screen and support an abstract regular CW realization;
it no longer suggests a canonical geometric realization.
