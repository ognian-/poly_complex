# Work 237 — Geometry of correction support

Status: complete.

Date: 2026-08-28.

Eighth work of the Coherent Fibered Descent campaign.

## 1. A deliberately modest metric

Each nonzero entry of an actual `Q` or `H` matrix is treated as a unit edge in
a bipartite source/target support graph. Work 237 measures component count,
cycle rank, graph diameter, exact column angles, degree span, and the declared
unweighted Forman score `4-deg(u)-deg(v)`. These are reproducible features,
not an intrinsic metric or geometric curvature theorem.

The four local `Q` geometries are already different:

| carrier | active support | rank | components | cycles | column angles |
|---|---:|---:|---:|---:|---|
| factor | 3-edge star | 1 | 1 | 0 | parallel |
| EML | one edge | 1 | 1 | 0 | none |
| conormal factor | `K_{3,2}` | 1 | 1 | 2 | parallel |
| branch EML | two-edge matching | 2 | 2 | 0 | orthogonal |

## 2. A useful discriminator

Both conormal refinement and branch lifting land in coefficient rank two, but
their geometry separates them. The diagonal conormal map sends one direction
to a connected fan-out, scales squared length by two, and still has rank one.
The branch identity retains two orthogonal, disconnected sheet directions;
deck exchange is an isometry.

Thus support connectivity and column angles cheaply distinguish two kinds of
“coefficient doubling” that rank alone conflates. This is promising as an
extraction feature, not a semantic classifier.

## 3. Transition angles

The 34 HDAG forest edges have incidence-vector squared length two. Distinct
edges in one rooted realization fiber meet at 60 degrees; edges in different
fibers are orthogonal. There are 113 and 448 such pairs respectively. The
Forman proxy has census `{-6:27, 0:3, 1:4}`, reflecting the three fiber sizes.

Changing the chosen root changes the boundary matrix but preserves this
metric profile. Geometry therefore sees fiber size and local congestion but
does not select a canonical faithful core.

## 4. Controls that matter

The active `H` support in the factor and EML/branch carriers is the same
single-edge geometry with degree span two, even though one records factor
provenance and the other branch-route coherence. Their ambient matrix shapes
also differ. Likewise `Q` and `-Q` are support-isometric but have opposite
proof orientation.

The retained feature vector—components, cycle rank, matrix rank, angles,
Forman scores, degree span, and coefficient distortion—is therefore useful
for search and cost models, but incomplete for meaning. Work 238 will test it
only after typed correction-interface admission.
