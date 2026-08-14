# Work 53 — defect resolutions and the exact Orlik–Terao closure

Status: complete and independently reviewed; deterministic Sage/Singular,
alternate-basis, planar-face, and elimination checks pass.

This stage implements `audit-3.md` Work 53 for one deliberately fixed finite
object: the 14-vertex, 21-edge flip graph of the labelled convex hexagon
`[1,a,b,1,1,1]`.  It also completes the scheme-theoretic reciprocal-closure
comparison for the represented `U_(2,4)` fixture from Work 40.  Nothing here
identifies an algebraic syzygy with a rewrite 2-cell or 3-cell.

Artifacts:

- `apoly/defect_resolution.py` — reusable Sage/Singular resolution and
  comparison-map implementation;
- `experiments/exp68_defect_resolution.py` — deterministic exact assertion
  suite and adversarial controls;
- this work record.

Run the experiment in Environment A with

```text
source /home/ogi/miniforge3/etc/profile.d/conda.sh
conda activate apoly
PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/apoly-work53-pycache \
  sage -python experiments/exp68_defect_resolution.py
```

The trusted exact backend versions for this stage are SageMath `10.7`,
Singular `4.4.1`, and SymPy `1.14.0`, as pinned by the Work-47 environment
artifact.  No floating-point backend is used.

## 1. Three presentations of the same selected ideal

Let

```text
R = QQ[a,b],      x = a-1,      y = b-1.
```

The finite flip graph has 14 vertices and 21 edges, oriented exactly as in
Work 40.  For an edge occurrence `e=(u,v)`, its defect is retained literally
as

```text
D_e = Phi(u)-Phi(v).
```

There are two zero occurrences and 19 nonzero occurrences.  The six distinct
nonzero polynomials, in the fixed comparison order, are

```text
(-a+b, 1-a, 1-b, a-1, a-b, b-1)
 = (-x+y, -x, -y, x, x-y, y).
```

Their occurrence multiplicities, with sign preserved, are

```text
a-b:5,  -a+b:4,  a-1:4,  b-1:3,
1-b:2,  1-a:1,   0:2.
```

The implementation constructs literal matrices

```text
R^21 --Q--> R^6 --P--> R^2 --[x y]--> I subset R,
```

where `Q` sends each nonzero occurrence to its exact signed polynomial and
sends the two zero occurrences to zero.  A selected first occurrence of each
defect gives a displayed section `S` with `Q S = id_(R^6)`.  The matrix

```text
P = [ -1 -1  0  1  1  0 ]
    [  1  0 -1  0 -1  1 ]
```

satisfies

```text
[x y] P = [-x+y, -x, -y, x, x-y, y].
```

Thus the occurrence, six-generator, and minimal presentations are not
conflated even though their images are the same ideal

```text
I = <a-1,b-1>.
```

## 2. Raw, compressed, and minimal free resolutions

The six-generator syzygy basis has four constant redundancy columns and one
essential Koszul lift.  In column notation the four constant relations are

```text
e0+e4,
e1+e3,
e2+e5,
e0-e1+e2,
```

and the fifth is

```text
-(b-1)e3 + (a-1)e5.
```

Under `P`, the first four vanish and the last maps to the minimal Koszul
column

```text
[-y, x]^T.
```

The kernel of `Q` has a displayed free basis of rank 15: the two zero-edge
basis vectors and 13 differences between repeated occurrences and their
selected representatives.  Adding the section-lifts of the five compressed
syzygies gives three exact free resolutions of `R/I`:

```text
raw:         0 -> R^20 -> R^21 -> R -> R/I -> 0,
compressed:  0 -> R^5  -> R^6  -> R -> R/I -> 0,
minimal:     0 -> R    -> R^2  -> R -> R/I -> 0.
```

Every displayed product `d1*d2` is zero.  Singular independently recomputes
the kernel of the 21-generator row and the kernel of the six-generator row;
mutual polynomial-module containment agrees exactly with the two constructed
bases.

### Fixed grading

Because the affine generators are inhomogeneous, no graded Betti number is
reported before fixing the standard homogenisation

```text
R^h = QQ[a,b,h],       I^h = <a-h,b-h>,
deg(a)=deg(b)=deg(h)=1.
```

The first two displayed resolutions are deliberately nonminimal, so their
tables below are **graded free ranks**, not Betti invariants of `R^h/I^h`.
Only the third table is the genuine minimal Betti table.  Written as nonzero
`(homological degree, internal degree, multiplicity)` triples, they are

```text
raw:
  (0,0,1), (1,1,21), (2,1,19), (2,2,1);

compressed:
  (0,0,1), (1,1,6), (2,1,4), (2,2,1);

minimal:
  (0,0,1), (1,1,2), (2,2,1).
```

The degree-one pairs in the first two complexes are the explicitly retained
nonminimal occurrence/redundancy data.  Singular independently recomputes the
homogenised raw and compressed syzygy modules, including their `19+1` and
`4+1` internal-degree splits.  All three alternating graded-rank sums give

```text
1 - 2t + t^2 = (1-t)^2,
```

and hence

```text
Hilb_(R^h/I^h)(t) = (1-t)^2/(1-t)^3 = 1/(1-t).
```

Singular's graded minimal resolution independently returns

```text
S(0) <- S(-1)^2 <- S(-2) <- 0
```

and the same Hilbert series.

## 3. Graph cycles versus scalar syzygies

The fixed graph incidence matrix has rank 13.  A deterministic spanning tree
therefore gives an integral fundamental-cycle basis

```text
Z_1(graph;ZZ) = ZZ^8.
```

Base extension maps these eight cycle columns first into the raw occurrence
kernel.  The nine associahedral 2-face boundaries—six pentagons and three
squares—have rank eight and generate that complete graph-cycle lattice.  They
have one primitive, fully supported integral relation.  This is a statement
about the boundary map of the finite associahedron, not a declaration of
polygraphic rewrite cells.

Smith normal form gives the following exact comparison table.  Every nonzero
invariant factor is one, so the listed cokernels have no torsion.

| map | rank | kernel | cokernel |
|---|---:|---:|---:|
| nine face boundaries -> eight graph cycles | 8 | `ZZ` | `0` |
| graph cycles -> raw syzygies | 8 | `0` | `R^12` |
| raw syzygies -> six-generator syzygies | 5 | `R^15` | `0` |
| six-generator syzygies -> minimal Koszul syzygy | 1 | `R^4` | `0` |
| graph cycles -> six-generator syzygies | 3 | `R^5` | `R^2` |
| graph cycles -> minimal Koszul syzygy | 0 | `R^8` | `R` |

The table yields a concrete classification.

1. All eight graph cycles survive as distinct raw occurrence identities.
2. Five cycle directions cancel label-by-label after occurrence
   deduplication.
3. The remaining image has rank three inside the four-dimensional module of
   constant six-generator redundancies.
4. One constant six-generator redundancy is absent from the graph-cycle
   image.
5. No graph cycle reaches the fifth, polynomial-coefficient Koszul direction.

All three square faces cancel label-by-label.  The six pentagons supply the
rank-three nonzero compressed image.  This explains exactly which selected
geometric flip cycles account for which scalar identities; it also exhibits
what they do not account for.

The distinctions are essential:

- a **graph boundary** lies in the kernel of the vertex incidence map;
- a **scalar defect identity** lies in the kernel of a polynomial generator
  row and may use arbitrary polynomial coefficients;
- a **polygraphic coherence cell** requires an occurrence-compatible lift in
  a declared rewrite presentation.

Only the first two objects are constructed here.  The face boundaries are
geometric cells of the finite associahedron, but no API in this work promotes
them to rewrite 2-cells or 3-cells.

## 4. Scheme-theoretic reciprocal closure

For the exact represented matrix

```text
A = [1 0 1 1]
    [0 1 2 3],
```

the four coefficient-sensitive circuit polynomials from Work 40 generate a
prime ideal `J` in `QQ[x0,x1,x2,x3]`.  Singular gives dimension two and a
three-element reduced Gröbner basis.

The implementation saturates by

```text
x0*x1*x2*x3.
```

The saturation exponent is zero: `J` is already saturated.  An independent
elimination calculation introduces row-space coordinates `s,t` and the exact
inverse-graph equations

```text
x0*s       = 1,
x1*t       = 1,
x2*(s+2t) = 1,
x3*(s+3t) = 1.
```

Eliminating `s,t` produces exactly the saturated circuit ideal, with the same
reduced Gröbner basis.  Hence, for this represented example, the circuit
scheme, its coordinate-product saturation, and the scheme-theoretic closure
of the reciprocal row-space torus locus agree.

This is an exact ideal equality, not a sampled zero-set comparison.  The
negative control retains only one circuit equation: even after saturation it
is a dimension-three hypersurface and is not the reciprocal plane closure.

## 5. Adversarial controls

The deterministic suite additionally checks:

- reversal of the complete edge enumeration preserves cycle rank eight and
  compressed image rank three;
- changing the sign of one nonzero occurrence destroys exact cycle
  telescoping;
- deleting one of the nine face boundaries leaves an integral cycle basis,
  while deleting two loses a direction;
- specializing `a=b=1` erases every scalar defect but does not erase the
  rank-13 incidence matrix;
- the essential compressed syzygy really has polynomial coefficients;
- the exact reciprocal point `(1/2,1/5,1/12,1/17)` satisfies all four
  circuits; and
- one circuit equation is insufficient scheme-theoretically.

## 6. Theorem-ledger disposition

After independent review, the proposed replacement for
`defect.hexagon-syzygies` is:

```text
status: computed
object: occurrence-level, six-generator, and minimal free resolutions of the
        selected hexagon defect ideal, with graph-cycle comparison maps
hypotheses:
  - the fixed 14-vertex labelled hexagon flip graph
  - all 21 oriented edge occurrences and the six exact signed nonzero defects
  - coefficient ring QQ[a,b]
  - standard homogenisation QQ[a,b,h] with all variables of degree one
quantifiers: every vertex, edge occurrence, graph cycle, and associahedral
             two-face of the selected finite flip graph
scope: exact raw/compressed/minimal resolutions and integral comparison maps;
       graph boundaries and scalar syzygies are not promoted to polygraphic
       coherence cells
evidence:
  - apoly/defect_resolution.py
  - experiments/exp68_defect_resolution.py
  - work-53.md
permitted wording: the selected defect ideal has exact raw, compressed, and
                   minimal resolutions; its eight graph-cycle directions
                   inject into raw syzygies, have rank-three compressed image,
                   and miss the essential Koszul direction
forbidden wording: algebraic syzygies or associahedral face boundaries are
                   automatically rewrite 2-cells/3-cells, or the selected
                   comparison classifies other graphs
```

The proposed replacement for `incidence.orlik-terao-closure` is:

```text
status: computed
object: scheme-theoretic reciprocal closure of the fixed represented U_(2,4)
        circuit ideal
hypotheses:
  - A=[[1,0,1,1],[0,1,2,3]] over QQ
  - all four coefficient-sensitive circuit polynomials
  - saturation by x0*x1*x2*x3
quantifiers: the one fixed represented-matroid scheme
scope: equality of the circuit ideal, its torus saturation, and the inverse-
       graph elimination closure; not an arbitrary-matroid theorem
evidence:
  - apoly/defect_resolution.py
  - experiments/exp68_defect_resolution.py
  - work-53.md
permitted wording: the fixed represented U_(2,4) circuit ideal is prime of
                   dimension two, already coordinate-product saturated, and
                   equals the independently eliminated reciprocal closure
forbidden wording: this one example proves a scheme-closure theorem or
                   realization-space classification for arbitrary matroids
```

The independent review gate is now closed.  Central ledger integration may
promote both records from `open` to `computed` using the exact replacements
above; no broader record is affected.

## 7. Independent adversarial review

An independent reviewer re-read the Work-53 cut in `audit-3.md` and rebuilt
the defect and reciprocal-closure calculations without importing
`apoly.defect_resolution`.  The review targeted occurrence loss, basis and
generator order, coherent sign changes, face completeness, polynomial-module
exactness, homogenisation, saturation, elimination, and the boundary between
graph cells, scalar identities, and polygraphic coherence.

Two audit-quality defects were found and fixed; neither changed a headline
rank, ideal, or ledger disposition.

1. The raw and compressed homogenised complexes are intentionally
   nonminimal, so their displayed graded ranks are not the graded Betti
   invariants of `R^h/I^h`.  The former API and prose called all three tables
   Betti tables.  The fields are now `raw_graded_ranks` and
   `distinct_graded_ranks`; only `minimal_betti` is called a Betti table.
2. The affine raw/six syzygies and minimal homogenised resolution were
   independently recomputed through Singular, but the homogenised raw and
   six-generator syzygy modules had only been checked by multiplying the
   displayed differentials.  The reusable
   `homogeneous_singular_syzygy_checks` now recomputes both modules through
   Singular, proves mutual module containment, and independently recovers the
   `19` linear plus `1` quadratic and `4` linear plus `1` quadratic degree
   splits.  Exp68 makes these two checks fail-fast.

The independent alternate construction used reverse string-sorted defect
order, the last occurrence of each signed defect as its section, and an
integral kernel basis obtained from the six-to-two coefficient matrix rather
than the displayed basis.  It reproduced

```text
R^20 -> R^21 -> R,    R^5 -> R^6 -> R,    R -> R^2 -> R
```

as exact free resolutions.  Singular returned the same affine and
homogenised syzygy modules and degree splits.  Its minimal graded resolution
again had triples `(0,0,1),(1,1,2),(2,2,1)` and Hilbert series `1/(1-t)`.

Independently asking Sage for a planar embedding of the 14-vertex graph found
exactly six pentagonal and three square faces.  Their boundary matrix spans
the full integral rank-eight cycle lattice with Smith invariants all one;
deleting any one face leaves a basis and deleting any two gives rank seven.
An alternate integral cycle basis reproduced all five comparison profiles:

```text
cycles -> raw       : (source 8, target 20, rank 8, kernel 0, cokernel 12)
raw -> six          : (20, 5, 5, 15, 0)
six -> minimal      : (5, 1, 1, 4, 0)
cycles -> six       : (8, 5, 3, 5, 2)
cycles -> minimal   : (8, 1, 0, 8, 1)
```

Alternating reversals of edge orientations, reverse generator order, and
alternating generator signs preserved every factorisation and rank.  Deleting
one edge reduced the graph-cycle rank from eight to seven and the raw syzygy
rank from twenty to nineteen, so missing occurrences are detected.

For represented `U_(2,4)`, the reviewer enumerated the four three-element
supports directly from the integer matrix kernels.  A Rabinowitsch
elimination of

```text
J + <1-z*x0*x1*x2*x3>
```

and a second elimination retaining separate row-space coordinates
`u,v,y0,...,y3` both returned the same three-element reduced Gröbner basis as
the circuit ideal.  It is prime of affine dimension two.  Generator order and
unit signs do not affect it.  Each one of the four circuit generators is
individually redundant given the other three, so circuit completeness is
certified by support enumeration rather than inferred from a reduced basis;
retaining only one circuit still gives the required dimension-three negative
control after saturation.

The successful review commands were:

```bash
source /home/ogi/miniforge3/etc/profile.d/conda.sh
conda activate apoly
PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/apoly-review53-pycache \
  sage -python -u experiments/exp68_defect_resolution.py
PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/apoly-review53-pycache \
  sage -python -u experiments/exp55_defect_toric.py
PYTHONPATH=/home/ogi/github/poly_complex PYTHONDONTWRITEBYTECODE=1 \
  PYTHONPYCACHEPREFIX=/tmp/apoly-review53-pycache \
  sage -python -u /tmp/review53_independent.py
```

The third command was a reviewer-only scratch reconstruction, not a trusted
project artifact; its durable homogeneous-Singular checks were folded into
Exp68 before final disposition.

Exp68 passes `63/63`, predecessor Exp55 passes `39/39`, and the independent
alternate-basis/planar/elimination panel passes `33/33`.  No float backend was
used.  No computed matrix is reinterpreted as a polygraphic 2-cell or 3-cell.

Review disposition: both `defect.hexagon-syzygies` and
`incidence.orlik-terao-closure` satisfy their exact finite exit conditions and
should move from `open` to `computed` with the scopes in §6.  The result says
nothing about other flip graphs, arbitrary represented matroids, or
occurrence-compatible rewrite coherence.
