# Work 77 — represented matroids, reciprocal planes, and the rigidity screen

Status: complete and independently reviewed after repair of the serialized
resolution and abstract-type contracts.

This Work extends the one Work-53 represented `U(2,4)` fixture to five exact
rank-two rational representations.  On the two same-matroid realization
pairs, circuit supports, NBC data, Hilbert series, characteristic
polynomials, and minimal graded Betti tables agree.  Primitive circuit
coefficients, literal embedded ideals, displayed circuit-presentation
syzygies, and embedded rigidity kernels change with the representation.

All five circuit ideals are already saturated by the full coordinate product
and agree with an independent inverse-row-space elimination.  The bounded
rank-two Chow controls satisfy their one-dimensional Poincare-duality and
Lefschetz tests.  The proposed incidence-rigidity explanation of Work 69's
missing Koszul direction does not survive typing: no ground-set-to-flip-cycle
map exists in the supplied data, and the endpoint ranks do not predict the
fixed direction.

Artifacts:

- `apoly/matroid_hodge_bridge.py` — exact representations, circuit and
  reciprocal-plane certificates, NBC/resolution classification, Chow
  controls, saturation adversary, and the rejected rigidity bridge;
- `experiments/exp92_matroid_hodge.py` — 80 exact checks plus the Work-53
  regression;
- this Work log.

## 1. Imported theorem boundary

Two primary sources are pinned separately.

- Proudfoot--Speyer,
  [*A broken circuit ring*](https://arxiv.org/abs/math/0410069v2), version 2,
  Theorem 4 and Proposition 7: the stated circuit-polynomial universal
  Groebner basis/NBC degeneration and reciprocal-plane freeness/Hilbert
  behavior.
- Adiprasito--Huh--Katz,
  [*Hodge theory for combinatorial geometries*](https://arxiv.org/abs/1511.02888v2),
  version 2, Theorems 6.19 and 8.8: Poincare duality and the stated Hard
  Lefschetz/Hodge--Riemann results under the paper's hypotheses.

Those are imported general theorems.  The implementation independently
recomputes five finite examples; it is neither a new proof of the source
theorems nor an unbounded matroid-Hodge theorem.

## 2. The exact five-representation panel

The capped panel consists of:

```text
historical U(2,4)   [[1,0,1,1],[0,1,2,3]]
rational U(2,4)     [[1,0,1,1],[0,1,1,3/2]]
parallel-pair       [[1,2,0,1],[0,0,1,1]]
generic U(2,5)-A    [[1,0,1,1,1],[0,1,1,2,3]]
generic U(2,5)-B    [[1,0,1,2,3],[0,1,2,3,5]].
```

Every matrix has exact rational entries, rank two, no zero column, and at
most five labelled elements.  The abstract type is an enum rather than prose,
and construction compares its complete subset-rank signature and parallel
classes with the matrix.  These exact checks group the first two as `U(2,4)`,
the middle row as a matroid with parallel class `{0,1}`, and the last two as
`U(2,5)`; relabelling a uniform matrix as the parallel type fails.

## 3. Circuits, saturation, and reciprocal closure

Minimal dependencies are enumerated directly, normalized to primitive
integer coefficient vectors with fixed orientation, and converted to their
coefficient-sensitive Orlik--Terao circuit polynomials.  Circuit counts are

```text
U(2,4): 4,4;       parallel fixture: 3;       U(2,5): 10,10.
```

The full coordinate product is retained literally.  For each fixture,

```text
circuit ideal
  = saturation by x_0 ... x_(n-1)
  = elimination ideal of x_i*(A^T s)_i-1,
```

and the common quotient has dimension two.  The elimination is performed in
a separate lexicographic ring, so equality is not inferred from dimension or
from the Proudfoot--Speyer theorem.

A planted-component control multiplies every historical generator by `x_0`.
Saturation by the full product recovers the original circuit ideal, whereas
saturation by the product omitting `x_0` leaves the planted component.  This
checks that the named saturation generator is mathematically active even
though the five unmodified ideals happen already to be saturated.

## 4. NBC, Hilbert, and minimal-resolution classification

With the frozen element order, broken circuits, all NBC faces, reverse-lex
initial monomials, and quotient Hilbert series are computed independently.
The three abstract profiles are:

| matroid type | NBC `f`-vector | Hilbert series | characteristic polynomial |
|---|---:|---:|---:|
| `U(2,4)` | `(1,4,3)` | `(1+2t)/(1-t)^2` | `q^2-4q+3` |
| parallel pair | `(1,3,2)` | `(1+t)/(1-t)^2` | `q^2-3q+2` |
| `U(2,5)` | `(1,5,4)` | `(1+3t)/(1-t)^2` | `q^2-5q+4` |

Singular computes the complete minimal graded Betti data in the convention
`(homological degree, internal degree, multiplicity)`:

```text
U(2,4):      (0,0,1), (1,2,3), (2,3,2)
parallel:    (0,0,1), (1,1,1), (1,2,1), (2,3,1)
U(2,5):      (0,0,1), (1,2,6), (2,3,8), (3,4,3).
```

The artifact also serializes the resolution itself.  Every free module has an
ordered named basis and shift, and every differential stores its complete
polynomial matrix in target-by-source orientation.  The `U(2,5)` maps have
shapes

```text
1x6,                    6x8,                    8x3.
```

Reconstruction checks the augmentation ideal, every adjacent zero composite,
exact equality of image with the polynomial syzygy module at each stage,
generic exact ranks, homogeneous shift degrees, and entry-ideal containment
in the irrelevant ideal.  Thus the stored maps, rather than a Betti table
alone, replay an exact graded-minimal resolution.  A fresh pinned Singular
resolution is compared entry by entry in the declared bases.

The displayed circuit presentations have respectively `3,3,2,12,12`
syzygy rows.  Every row is checked for homogeneity and exact annihilation of
the literal generators.

Across each of the two same-matroid pairs, the rank signature, circuit
supports, broken circuits, NBC complex, Hilbert series, characteristic
polynomial, and Betti table agree.  The primitive coefficients, literal
Groebner bases and inverse-graph equations, syzygy entries, and kernel basis
inside `QQ^E` differ; so do the literal minimal-resolution differentials in
their pinned bases, even though their shifts and Betti rows agree.  This is a
classification of the two tested pairs, not a universal
realization-independence theorem.

## 5. Rank-two Chow and Hodge controls

For a loopless rank-two matroid, the implementation constructs the bounded
Chow presentation on its rank-one flats.  Linear relations identify all flat
variables and products of distinct rank-one flats vanish, reducing every row
to

```text
QQ[h]/(h^2),             Hilbert vector (1,1).
```

The top pairing is the unimodular matrix `[1]`.  Multiplication by
`ell=sum_F x_F` is `[4]`, `[4]`, `[3]`, `[5]`, `[5]` on the five fixtures;
the corresponding rank-two Hodge--Riemann control has the same positive
one-by-one matrix.  Full characteristic coefficient rows pass their exact
log-concavity inequality.  The reduced rows are `(1,3)`, `(1,2)`, or `(1,4)`,
whose interior log-concavity test is explicitly vacuous in rank two.

These are finite instances interpreted at the pinned AHK boundary.  They do
not prove the imported theorems or a new log-concavity statement.

## 6. The incidence-rigidity attempt

For each represented configuration, let `C_A` be the matrix whose rows are
the primitive circuit coefficient vectors:

```text
C_A: ZZ^E -> ZZ^Circuits(M).
```

Its five shapes are `4x4`, `4x4`, `3x4`, `10x5`, and `10x5`.  Each image is
saturated, `rank(C_A)=|E|-2`, and `ker(C_A)` has rank two and equals the
represented row space over `QQ`.  Cokernel free ranks are `2,2,1,7,7`.
Thus ranks are matroid-stable on the tested pairs, while the embedded kernel
bases remain coefficient-sensitive.

Work 69 has a different map:

```text
labelled-hexagon graph cycles ZZ^8
  -> minimal polynomial Koszul direction over QQ[a,b],
```

with profile `8 -> 1`, rank zero, kernel rank eight, and cokernel rank one.
Scalar extension `ZZ -> QQ[a,b]` is available, but it supplies no map from a
matroid ground set to flip cycles and no representation-independent endpoint
map.  The rigidity kernels have rank two and their cokernels range through
one, two, and seven, so these ranks do not predict the fixed missing Koszul
direction.  The proposed bridge is therefore `rejected at the declared
endpoints`; no claim is made that extra structure could never define a
different comparison.

## 7. Reproduction and adversarial controls

Run in Environment A:

```bash
PYTHONDONTWRITEBYTECODE=1 \
PYTHONPYCACHEPREFIX=/tmp/apoly-exp92-pycache \
  python -u experiments/exp92_matroid_hodge.py
```

The gate passes `80 PASS, 0 FAIL`, including the Work-53 proportional
regression.  A separate SymPy backend rebuilds circuit dependencies and NBC
data; Sage/Singular computes the ideals, saturations, eliminations, Smith
forms, Hilbert series, resolutions, and syzygies.  The gate independently
replays all stored resolution matrices, chain identities, exact kernels, and
minimality conditions.  Controls change a
same-matroid representation without recomputing its payload, alter a circuit
coefficient, omit one saturation coordinate, forge the parallel class,
rigidity rank, Lefschetz matrix, Work-69 map, or one same-shape homogeneous
resolution differential, and reject prose/wrong abstract labels, inexact,
rank-one, looped, or six-element inputs.

## 8. Exact exits

The bounded panel has three simultaneous results:

```text
abstract support/NBC/Hilbert/Betti classification   positive finite result
coefficient and embedded syzygy dependence          exact counterexamples
rigidity-to-Work-69 Koszul comparison                rejected type mismatch.
```

The historical Work-53 equality remains intact.

## 9. Exact nonclaims

Work 77 does not prove:

- representation independence beyond the two selected realization pairs;
- that literal circuit coefficients or embedded syzygies are matroid
  invariants;
- Proudfoot--Speyer's or AHK's general theorems;
- a nonvacuous new reduced log-concavity inequality in rank two;
- a natural ground-set-to-flip-cycle or rigidity-to-Koszul map; or
- any classification beyond loopless rational rank two on at most five
  labelled elements.

## 10. Independent adversarial review

The first read-only audit replayed the `69/69` implementation gate and all
ideal, NBC, Chow, and rigidity calculations, but refused sign-off for two
reasons.  The initial artifact retained the Betti table and redundant
circuit-presentation syzygies but discarded the minimal-resolution
differentials; its `expected_type` was also unchecked prose.  The repair added
the complete maps and the rank-signature-checked `RankTwoMatroidType`, raising
the gate to `80/80`.

The final reviewer independently reconstructed the `U(2,5)` maps with shapes
`1x6,6x8,8x3`, generic ranks `1,5,3`, and shifts

```text
F0=(0),       F1=(2^6),       F2=(3^8),       F3=(4^3).
```

Every adjacent composite vanished; fresh Singular kernels equalled the next
images; all entries had the required positive shift degree.  Independent
Euler numerators were

```text
U(2,4): 1-3t^2+2t^3,
parallel: 1-t-t^2+t^3,
U(2,5): 1-6t^2+8t^3-3t^4.
```

A forged homogeneous differential with refreshed shape, rank, and entry-ideal
metadata still failed chain replay.  Enum and raw-string type forgeries also
failed.  Finally, a third `U(2,4)` realization preserved every declared
abstract invariant while changing coefficients, ideals, serialized maps,
displayed syzygies, and the embedded rigidity kernel.  The reviewer reran
`80/80` plus Work 53 and signed off the repaired bounded scope.
