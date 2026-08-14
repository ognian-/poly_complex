# Work log — cancellation complexes and exact carrier certificates

Status: complete and independently adversarially reviewed; `exp61` passes
`62/62`.

This stage executes audit-2 §§4.6, 6.10, and 6.11 at a deliberately finite
scope.  It repairs the cancellation defect of the historical `CatPhi`, adds
exact low-dimensional manifold-link certificates, exposes Sage's actual
fundamental-group presentations, replays two guarded Pachner histories, and
uses an exhaustive finite-gauge state sum to separate two integral homology
3-spheres.

The implementation is confined to:

- `apoly/certification.py`: integral chain maps/homotopies, coefficientwise
  cancellation, link certificates, `pi_1`/finite-target enumeration, and
  Pachner-history replay;
- `experiments/exp61_cat_carrier.py`: 62 deterministic fail-fast checks.

No historical carrier predicate was renamed again, and no general
categorification, Pachner-connectivity, PL-ball, or 3-sphere recognition claim
is made.

## 1. The coefficientwise cancellation complex

For one monomial degree `q`, let

```text
P_q = number of even CatPhi generators of degree q,
N_q = number of odd  CatPhi generators of degree q,
r_q = min(P_q,N_q).
```

The repaired two-term complex is

```text
                 diag(I_rq,0)
C_1(q)=Z^Nq  -------------------->  C_0(q)=Z^Pq.
```

The full object is the direct sum over monomial degrees.  Its exact invariants
are

```text
chi_q = P_q-N_q = coefficient_q(Phi),
H_0(q) = Z^max(P_q-N_q,0),
H_1(q) = Z^max(N_q-P_q,0),
rank H_*(q) = |coefficient_q(Phi)|.
```

All differentials are split identity matrices, so there is no torsion.  Exp61
checks the Euler polynomial against `Phi`, the coefficient and homology tables,
and a three-block example

```text
Phi = 2x-2y,
H_0(x)=Z^2, H_1(y)=Z^2,
```

with an additional `xy-xy` block that is explicitly contractible.  A face
killed by a zero label creates no block.

This construction intentionally collapses the old homological degree to its
parity.  Without that collapse, positive and negative generators separated by
more than one degree cannot all be paired by a degree-minus-one identity map.
The result is therefore a minimal invariant of the coefficients of `Phi`, not
a refinement retaining the original face presentation.

## 2. Explicit integral stabilization maps

The one chosen cancellation move adds a positive and negative generator of the
same monomial.  More generally, for any based integral chain complex `C` and
degree `k`, the module constructs

```text
C' = C direct-sum A,
A:  Z*v --1--> Z*u,
    deg(v)=k+1, deg(u)=k.
```

The new differential is literally the block sum `d_C direct-sum [1]`; it is
not reconstructed by re-pairing canonical bases.  This distinction is
load-bearing when `P_q != N_q`.

The maps are integral and explicit:

```text
i : C -> C'       inclusion,
p : C' -> C       projection,
h_k(u)=v,         h=0 on every other basis vector.
```

Matrix multiplication verifies in every degree

```text
p i = id_C,
d h + h d = id_C' - i p.
```

Thus the added pair is contractible and the stabilization is a chain-homotopy
equivalence.  Exp61 checks both imbalance directions `P>N` and `N>P`, not only
the balanced case.

A within-degree basis permutation `P_n` is supported by conjugating

```text
d'_n = P_(n-1) d_n P_n^-1.
```

The forward permutation and its transpose are checked inverse chain maps.  In
the concrete presentation

```text
x  <-->  x+x-x,
```

the historical zero-differential `CatPhi` ranks change from `1` to `3`, even
though `Phi=x` on both sides.  The new complex on the right is the explicit
stabilization of the left followed by one degree-zero basis swap, hence the
two are chain-homotopy equivalent.

The chosen move family in this stage is exactly:

1. insertion/deletion of one opposite-sign pair at a fixed monomial degree;
2. degree-preserving reordering of bases.

No arbitrary face rewrite, geometric move, braid move, or complete arithmetic
move system is silently included.

## 3. Hardened public matrix certificates

`IntegralChainComplex` validates integral matrix entries, matrix shapes, basis
lengths, absent-degree metadata, nonnegative degrees, and `d^2=0`.
`ChainMap` validates component degrees, shapes, and integrality before checking
the chain-map square.  Homotopy matrices receive the same checks.  Unknown
permutation degrees and malformed permutations are rejected.

Four explicit negative regressions retain these guards:

- a nonempty basis in a rank-zero degree;
- a negative chain degree;
- a malformed chain-map component;
- a permutation supplied in an absent degree.

## 4. Exact low-dimensional link certificates

The carrier repair accepts a finite pure tetrahedral complex and checks every
triangle, vertex, and edge.  It does not rely on homology alone.

### 4.1 Edge links

The link of an edge in a 3-complex is a finite graph.  Its vertices and edges
are constructed directly from the tetrahedra containing that edge.

It is certified as:

- `S1` iff it is connected, every graph vertex has degree two, and
  `V-E=0`;
- an interval iff it is connected, exactly two vertices have degree one, all
  others have degree two, and `V-E=1`.

All other graph links are rejected.

### 4.2 Vertex links

The link of a vertex is triangulated by the faces opposite that vertex.  The
certificate checks:

- connectedness;
- every link edge has triangle incidence one or two;
- the graph link of every link vertex is a circle or interval as appropriate;
- boundary edges form disjoint circles;
- Euler characteristic and number of boundary components.

It is certified as:

- `S2` iff it is a closed connected combinatorial surface with `chi=2`;
- `D2` iff it is a connected combinatorial surface with one boundary circle
  and `chi=1`.

For a pure connected 3-complex, triangle incidences must lie in `{1,2}` and
all vertex/edge links must have one of these certified types.  Closed
complexes additionally require only `S2` vertex links and `S1` edge links.

The exact fixtures are:

| complex | vertex links | edge links | verdict |
|---|---|---|---|
| one tetrahedron | `4 D2` | `6 intervals` | 3-manifold with boundary |
| boundary of `Delta^4` | `5 S2` | `10 S1` | closed 3-manifold |
| three tetrahedra on one face | singular | singular | rejected |

The negative has triangle incidence three and independently records invalid
vertex and edge links.

## 5. Pachner histories as construction certificates

The replay layer calls the already guarded carrier moves and records every
tetrahedral state, its full local-link verdict, and its literal boundary
triangles.  Two exact inverse histories pass:

```text
tetrahedra: 1 -> 4 -> 1    via 1->4 and 4->1,
tetrahedra: 2 -> 3 -> 2    via 2->3 and 3->2.
```

Every intermediate is a certified 3-manifold with boundary, both steps in
each history preserve the exact boundary, and the final labeled tetrahedral
complex equals the declared starting endpoint.

These histories prove the displayed fixtures were constructed by valid local
moves.  They do not search for a history between arbitrary complexes and do
not constitute a general Pachner-connectivity algorithm.

## 6. Poincare sphere versus the standard simplicial 3-sphere

Sage's `PoincareHomologyThreeSphere` fixture has 16 vertices and 90
tetrahedra.  It is compared with the boundary of the 4-simplex.  Both have:

```text
H_0(-;Z)=Z, H_3(-;Z)=Z, H_1=H_2=0;
every vertex link S2;
every edge link S1.
```

Thus integral homology plus all the low-dimensional local manifold links
still does not recognize `S3`.

Sage supplies the actual fundamental-group presentations.  For the Poincare
fixture it returns two generators and Tietze relators

```text
(2,-1,-2,1,-2,-1),
(-1,-2,1,2,1,-2,-1),
```

with group order 120.  For `boundary Delta^4`, it returns the empty
presentation with order one.

This also retains audit-2's false-positive regression: after conversion to the
historical `CellComplex`, the Poincare fixture passes
`passes_homology_3sphere_screen` despite its fundamental group having order
120.

## 7. Mechanical `Hom(pi_1,A5)` enumeration

The finite-target enumerator receives Sage's presentation object.  It does not
contain the expected answer.  For every assignment of source generators to
target elements, it substitutes into each actual Tietze word, using genuine
group inverses for negative letters, and retains precisely the assignments
satisfying every relator.

For `A5`, the exact enumeration gives:

| source | assignments checked | image-order distribution | `|Hom|` |
|---|---:|---:|---:|
| Poincare sphere | `60^2=3600` | `1^1, 60^120` | `121` |
| `boundary Delta^4` | `1` | `1^1` | `1` |

The connected trivial-cocycle finite-gauge values are consequently

```text
Z_A5(Poincare) = 121/60,
Z_A5(S3)       =   1/60.
```

The distribution explains `121=1+120`: there is one trivial map and 120
surjections.  The source group has order 120 and center order two, so each
surjection to `A5` has the central kernel of order two.  The 120 surjections
match `|Aut(A5)|=120`, independently obtained as
`|Hol(A5)|/|A5|`.

This is a detector, not a full recognition algorithm.  It separates this
pair because their fundamental groups have different finite quotients.

## 8. Exact check inventory

Exp61 is deterministic and fail-fast:

```text
§A  coefficient blocks, Euler/homology, i/p/h, permutations, guards   28
§B  vertex/edge links and a nonmanifold negative                      11
§C  exact 1<->4 and 2<->3 replay histories                             8
§D  homology spheres, pi1, exhaustive Hom(-,A5), false positive       15
                                                                      --
                                                                      62
```

Observed load-bearing values are:

| regression | result |
|---|---:|
| exp61 | `62 PASS, 0 FAIL` |
| Poincare local links | `16 S2`, `106 S1` |
| Poincare `pi_1` order | `120` |
| `boundary Delta^4` `pi_1` order | `1` |
| Poincare generator assignments to `A5` | `3600` |
| `Hom(pi_1(Poincare),A5)` | `121` |
| `Hom(1,A5)` | `1` |

## 9. Reproduction

Use Environment A:

```bash
source /home/ogi/miniforge3/etc/profile.d/conda.sh
conda activate apoly
PYTHONDONTWRITEBYTECODE=1 python -m py_compile \
  apoly/certification.py experiments/exp61_cat_carrier.py
PYTHONDONTWRITEBYTECODE=1 python experiments/exp61_cat_carrier.py
```

Observed result:

```text
exp61 summary: 62 PASS, 0 FAIL (62 checks, fail-fast)
All exact checks passed; arbitrary 3-sphere/3-ball recognition remains open.
```

## 10. Adversarial review

The implementation was reviewed against the block-ordering pitfall in which
appending a sign pair and then rebuilding the canonical differential can
silently change which old generators are paired.  The final stabilization
uses an explicit block sum and the canonical after-move complex is related by
an explicit basis permutation.

An independent read-only reviewer additionally checked:

- 64 positive/negative imbalance blocks;
- nontrivial three-term complexes and stabilizations in several degrees;
- all `2!*3!*2!=24` degreewise basis permutations of a rank-`(2,3,2)`
  three-term complex;
- tetrahedron and `boundary Delta^4` positives;
- disconnected, vertex-wedge, edge-wedge, triple-face, and cone-on-torus
  negatives.

The reviewer found no mathematical blocker.  The public-input validation gaps
found during review were fixed and retained as negative exp61 regressions.

A second independent pass rebuilt both homology spheres and their Sage
presentations, then used a separately written relator evaluator and manual
subgroup closure on all `3600` assignments.  It reproduced `121` maps with
image distribution `{1:1,60:120}`; deliberately ignoring inverse letters
gave `21`, confirming that the negative-Tietze-letter convention is
load-bearing.  It also replayed both Pachner histories with nonconstant
boundary labels and checked invalid-site, unknown-move, and wrong-endpoint
controls.  No global-carrier or theorem-boundary blocker remained.

## 11. Theorem boundary and honest non-results

Established here:

- the minimal coefficientwise sign-cancellation complex and its exact
  multigraded Euler/homology formulas;
- explicit integral `i`, `p`, and `h` for canceling-pair stabilization;
- exact degree-preserving basis isomorphisms;
- exact `S2/D2` vertex-link and `S1/interval` edge-link certificates;
- two finite replayed Pachner construction histories;
- exposed Sage `pi_1` presentations and exhaustive finite-target maps;
- an `A5` state-sum separation invisible to integral homology and local links.

Not established:

- a geometric or filtered categorification refining `Phi`;
- chain maps for a complete arithmetic, rewrite, braid, or Pachner move family;
- higher coherent homotopies or a spectral sequence;
- recognition of an arbitrary 3-sphere or 3-ball;
- search for a Pachner history on arbitrary inputs;
- completeness of any fixed finite family of quotient-group detectors.

The first non-result is structural: a minimal complex whose homology has rank
equal to the absolute coefficient factors through `Phi`, so it cannot also
distinguish equal-`Phi` presentations.  A genuine refinement must retain
additional filtered or geometric data and use a smaller explicitly certified
move relation.
