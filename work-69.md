# Work 69 — exact associahedral comparison and the Koszul gap

Status: complete and independently reviewed.

This Work tests the proposed associahedral spine at the strongest scale
licensed by the existing data: one labelled, oriented hexagon with coefficient
word `[1,a,b,1,1,1]`.  It independently reconstructs the three-dimensional
associahedron, transports its cellular cycles into the raw, six-generator,
and minimal defect presentations, and computes the complete integral
comparison profiles.  The graph-cycle image is saturated where nonzero, but
its composite with the minimal Koszul coordinate is literally zero.

The result is a precise finite gap theorem, not a Grassmannian-family theorem.
Full cellular chain maps, maps between modules concentrated in one degree, and
their mapping cones are kept separate throughout.

Artifacts:

- `apoly/associahedral_gap.py` — independent polygon, cellular, Smith,
  resolution, chain-map, cone, homogenization, and dihedral certificates;
- `experiments/exp84_associahedral_gap.py` — 83 exact, adversarial,
  formalization, and regression checks;
- `env-lean/EnvLean/AssociahedralGap.lean` — primitive-kernel, unit-minor, and
  zero-Koszul-image certificates for the displayed historical matrices;
- this Work log.

## 1. Independent cellular reconstruction

The primary builder starts only from the nine diagonals of a cyclically
labelled convex hexagon.  It enumerates maximal noncrossing triples, orients
the flip edges lexicographically, and follows the fixed-diagonal cycles.  A
separate recursive triangulation oracle in the experiment checks the result.
The exact cellular inventory is

```text
vertices       edges       facets                  top cells
   14            21       6 pentagons + 3 squares      1
```

With the stored orientations the augmented cellular differentials have sizes

```text
ZZ^1 -> ZZ^9 -> ZZ^21 -> ZZ^14
```

and ranks `1,8,13`.  Both consecutive composites vanish literally.  Full
Smith witnesses `U*M*V=D` have unimodular `U,V`, and every nonzero invariant
factor is one, so the integral homology is that of a point without a hidden
torsion qualification.

The deterministic spanning-tree construction gives a saturated rank-eight
fundamental cycle basis.  The nine square/pentagon boundaries span it and
have the single primitive, fully supported relation

```text
(1,-1,1,-1,1,-1,1,1,-1)^T
```

in the canonical facet order.  Basis changes and coherent orientation changes
are tested rather than silently fixed by rank alone.

## 2. Three defect presentations remain distinct

For `R=QQ[a,b]`, each triangulation receives the sum of its four
triangle-label products.  Oriented potential differences on the 21 flips
contain two zero occurrences and factor through the declared six signed
generators

```text
(b-1, a-1, b-a, a-b, 1-a, 1-b),
```

then through the minimal ideal generators `(a-1,b-1)`.  The three displayed
complexes have differential sizes

```text
raw occurrence:       R^20 -> R^21 -> R,
six-generator:         R^5 ->  R^6 -> R,
minimal Koszul:        R   ->  R^2 -> R.
```

Their differential composites vanish, the first two syzygy matrices have
full column ranks `20` and `5`, and the raw-to-six and six-to-minimal squares
commute literally.  The defect ideal is exactly `<a-1,b-1>`.  The selected
occurrence section and the constant-versus-polynomial syzygy columns are
recorded explicitly, so deduplication is not confused with minimalization.

## 3. Complete integral comparison profiles

All four comparison matrices have complete Smith certificates.  In the table,
`kernel` and `free cokernel` are integral ranks and every displayed image is
saturated.

| map | source -> target | rank | kernel | free cokernel |
|---|---:|---:|---:|---:|
| oriented facets to graph cycles | `9 -> 8` | 8 | 1 | 0 |
| graph cycles to raw syzygies | `8 -> 20` | 8 | 0 | 12 |
| graph cycles to six-generator syzygies | `8 -> 5` | 3 | 5 | 2 |
| graph cycles to minimal Koszul coordinate | `8 -> 1` | 0 | 8 | 1 |

The raw lift replays all eight graph cycles.  After signed deduplication their
image has rank three, lies wholly in the four constant redundancy
coordinates, and has zero fifth coordinate.  Projection to the sole minimal
Koszul syzygy is therefore the zero matrix.  This is the exact sense in which
the associahedral square/pentagon cycles exhaust the flip-graph cycle lattice
but miss the essential polynomial syzygy direction.

No Betti-number comparison with a Plücker resolution is inferred from these
finite matrices.

## 4. Two genuinely different mapping-cone calculations

The cellular comparison extends in every degree to three honest affine chain
maps, one for each defect presentation.  In degree zero the map is negative
potential evaluation.  Modulo `<a-1,b-1>`, all fourteen potentials equal `4`,
so the induced map is multiplication by `-4`.  Since this is a unit over
`QQ`, the cone of each **full chain map** has

```text
H1 = I=<a-1,b-1>,       H0 = 0,       H2 and higher = 0.
```

This is not the cone of the isolated constant comparison matrix.  Treating
the source and target free modules as complexes concentrated in one degree
instead gives the Smith-kernel/cokernel results

```text
cycles -> raw:       H1=0,    H0=R^12,
cycles -> six:       H1=R^5,  H0=R^2,
cycles -> minimal:   H1=R^8,  H0=R.
```

The implementation gives the two constructions different interpretation
tags, and the experiment asserts those tags before using cone language.

## 5. Homogeneous repair

Homogenizing each degree-at-most-two potential in
`R_h=QQ[a,b,h]` changes the first chain square.  Reusing the affine `f1`
therefore leaves a nonzero rank-one residual for all three targets.  The
degree-two repair multiplies both `f1` and `f2` by `h`; all chain squares then
commute exactly for the ideal

```text
I_h = <a-h,b-h>.
```

On degree-zero homology the repaired map is multiplication by `-4h^2` after
quotienting by `I_h`.  Consequently the full homogeneous cones have

```text
H1 = I_h,             H0 = QQ[h]/(h^2).
```

Thus naive homogenization is not being smuggled in as a graded comparison.

## 6. Dihedral covariance and broken label symmetry

All twelve elements of `D6` act as signed cellular chain automorphisms in
dimensions zero through three.  The top-orientation character in the declared
order `r0,...,r5,s0,...,s5` is

```text
(1,-1,1,-1,1,-1,-1,1,-1,1,-1,1).
```

The cellular associahedron has full dihedral covariance, but the coefficient
word and the chosen signed compression do not preserve every layer strictly:

```text
generic strict stabilizer [1,a,b,1,1,1]       = {r0},
generic semilinear symmetry                   = {s3 with a<->b},
specialization a=b                            = {r0,s3},
all labels equal 1                            = D6.
```

For `s3`, the parameter swap `a<->b` transports potentials and all 21 raw
occurrence defects strictly.  Let `E` be its signed edge action, `Q` the
occurrence-to-six compression, and `P6` the natural permutation swapping the
three signed generator pairs.  Then

```text
Delta = Q E - P6 Q
```

is nonzero of rank three.  Indeed the row space generated by `Q` has rank six
while adjoining the rows of `Q E` has rank nine, so no rational `6 x 6`
linear action can make this particular six-generator compression strict.
Nevertheless

```text
Delta = d2_six H,
```

for an explicit integral constant `5 x 21` homotopy matrix whose Koszul row
is zero.  Both `d1_six Delta` and the minimalization of `Delta` vanish.  After
minimalization, swapping the two generators gives strict covariance again.

In the all-unit specialization every potential is four and every defect
vanishes, so the defect rank collapses to zero.  These calculations separate
symmetry of the cell complex, raw semilinear covariance, covariance up to a
constant syzygy in a redundant presentation, and strict minimal covariance.

## 7. Historical transport and Lean boundary

The independent primary builder does not import Work 53 or Work 55.  Only a
deferred regression function transports its output to the historical
orderings.  It recovers the exact old-to-canonical vertex permutation,
transports the incidence, facet, and occurrence-defect data literally, and
finds a unimodular change between the two cycle bases.  The full Smith profile
table is unchanged.

The Lean file certifies, for the one displayed historical `8 x 9` facet
matrix:

- its fully supported vector lies in the kernel;
- a selected `8 x 8` minor has determinant one;
- every integral kernel vector is a unique multiple of the displayed
  primitive relation; and
- the fixed `1 x 5` projection composed with the fixed `5 x 8` graph-cycle
  matrix is literally zero.

These theorems are intentionally matrix-local.  They do not formalize polygon
enumeration, chain-map cones, `D6`, a Plücker resolution, or a family in `n`.

## 8. Reproduction and adversarial controls

Run in Environment A:

```bash
PYTHONDONTWRITEBYTECODE=1 \
PYTHONPYCACHEPREFIX=/tmp/apoly-exp84-pycache \
  python -u experiments/exp84_associahedral_gap.py
```

The gate passes 83 exact assertions.  In addition to the positive
certificates, it changes the cycle basis unimodularly, reverses a facet both
coherently and incoherently, forges a Smith diagonal, checks all five explicit
nonclaims, compiles the focused Lean file, and reruns the Work-53, Work-55,
and Detour-contract gates.

## 9. Exact nonclaims

Work 69 does not prove:

- an unlabelled or orientation-free defect presentation;
- that concentrated-module cones equal cones of the full cellular chain maps;
- that the full-cone ideal `H1` may be replaced by a free-rank count;
- strict six-generator covariance under the generic `s3` parameter swap (the
  exact residual is only a constant-syzygy homotopy);
- a polygon-family comparison theorem;
- any identification with the Plücker linear strand or resolution; or
- any identification of associahedral cells with polygraphic coherence cells.

## 10. Independent adversarial review

The read-only reviewer reconstructed all 14 vertices, 21 edges, six
pentagons, and three squares, then replayed all eight Smith witnesses, two
cellular squares, five compression squares, and nine full-chain squares.  A
non-diagonal forgery that preserved replay, rank, and the advertised profile
was rejected by the strengthened Smith verifier.  The four comparison
profiles, both cone conventions, the homogeneous repair, all twelve `D6`
actions, and all 144 group products were recomputed independently.

The review also targeted the exceptional `s3` layer: it recovered ranks
`6 < 9`, residual rank three, the integral constant homotopy with zero Koszul
row, and strict covariance only after minimalization.  The focused and
aggregate Lean builds and the Work-53, Work-55, and Detour regressions pass.
The reviewer made no edits and signed off the matrix-local scope stated
above.
