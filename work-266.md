# Work 266 — Dynamic Tetrahedral Geometry

Status: complete.

Date: 2026-08-28.

## 1. Exact regular-tetrahedron observables

The unit regular tetrahedron has:

```text
six squared edge lengths       1
four squared face areas        3/16
squared volume                 1/72
internal dihedral cosine       1/3
outward-normal cosine         -1/3
vertex curvature defects       pi,pi,pi,pi
total boundary curvature       4pi.
```

Its face-dual graph is `K4`, with six adjacencies and diameter one.  These
observables use lengths, angles, volume, curvature, and face-to-face incidence
rather than only one-skeleton support.

## 2. Geometry separates construction events

| stage | `(V,E,F,T)` | `H1` | `H2` | distortion |
|---|---:|---:|---:|---:|
| correction tree | `(4,3,0,0)` | 0 | 0 | 2 |
| complete one-skeleton | `(4,6,0,0)` | 3 | 0 | 1 |
| tetrahedral shell | `(4,6,4,0)` | 0 | 1 | 1 |
| filled tetrahedron | `(4,6,4,1)` | 0 | 0 | 1 |
| collapsed ball | `(4,6,3,0)` | 0 | 0 | 1 |

Direct edges remove graph distortion and create cycles; faces kill `H1` and
create the spherical `H2`; the volume kills `H2`; an elementary volume/face
collapse preserves contractibility while changing support.

## 3. A stronger anti-classification result

The shell and filled tetrahedron have identical complete boundary geometry:
the same edge lengths, face areas, dihedral data, curvature, and dual
adjacency.  Yet their `H2` ranks are one and zero.  Adding `K` changes neither
the one-skeleton nor the boundary-face metric.

Further controls show:

- reversing volume orientation preserves every unsigned metric but changes
  the `K` equation;
- a coplanar realization has zero Euclidean volume while retaining the same
  cellular incidence;
- four disjoint copies retain all per-face areas but lose all dual adjacency.

Geometry is therefore a powerful event and optimization observable, but not a
classifier of higher coherence or semantic admission.

```text
report identifier  Coh_poly/work266-dynamic-tetrahedral-geometry/v1
report digest      7dfea85e7c68773022e95a179bcdca8adb04f0f3c7f33f5e1b4b16bfb5a6c809
source sha256      2035b7e698570f32661e3282ff0231d2fd9c5c8fb2262ade4f0ba0a31cefd5a2
```

> **Freeze evidence, not ontology.**
