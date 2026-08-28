# Work 252 — Dynamic geometry of higher descent

Status: complete.

Date: 2026-08-28.

## 1. Geometry now follows operations, not just final supports

Using the declared embedding `v0=(0,0), v1=(1,0), v2=(1,1)`, the experiment
tracks four stages:

| stage | `(V,E,F)` | `H1` | selected route | squared distortion |
|---|---:|---:|---:|---:|
| paste `Q01+Q12` | `(3,2,0)` | `0` | 2 unit edges | `2` |
| add direct `Q02` | `(3,3,0)` | `1` | 1 unit edge | `1/2` |
| attach `H` | `(3,3,1)` | `0` | unchanged | `1/2` |
| collapse `(f012,e12)` | `(3,2,0)` | `0` | changed support | `1/2` |

The pasted path turns 90 degrees. The triangular boundary has interior angles
`(45,90,45)` and exterior turning `(135,90,135)`, summing to 360 degrees.
The face has twice-area one.

This trajectory reveals three different effects: the shortcut changes metric
and creates the obstruction cycle; the face kills that cycle without changing
any one-skeleton metric; elementary collapse preserves homotopy while changing
support geometry.

## 2. Face-to-face geometry uses incidence

Two triangles sharing an edge have unit distance in the dual face graph. In a
small 3D embedding their normal vectors have squared cosine `1/3` with
negative dot product, a reproducible dihedral/orientation proxy. Disjointly
renaming the common edge preserves each individual face's geometry but makes
the dual distance infinite. Thus adjacency contributes information unavailable
from per-face metrics.

## 3. The controls are stronger than the correlations

- Filled and unfilled triangles have isometric one-skeletons but different
  `H1`.
- Reversing the face sign preserves every unsigned length, angle, and area but
  not oriented `H`.
- A formal face and a history-admitted face can be isometric while carrying
  different semantics.
- A cellular collapse preserves homology but not support geometry.

Dynamic length, angle, turning, Euler/homology jumps, dual distance, and
dihedral proxies are therefore promising extraction/search features. They are
not an intrinsic metric, curvature theorem, or semantic classifier.

> **Freeze evidence, not ontology.**
