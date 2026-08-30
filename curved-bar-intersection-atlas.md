# Curved-Bar Intersection and Higher-Cell Atlas

Status: Theory 28 companion atlas. Date: 2026-08-30.

This atlas records the new normalized-bar, source-resolution, stabilization,
pairing, and higher-cell relations.  Every finite window and macro carrier is
marked so that adjacency is not mistaken for a completed categorical map.

## 1. Central differential and carrier

```text
f_lambda=x^3+y^4+lambda*x^2*y^2
H_E6=<1,y,y^2,x,xy,xy^2>
Q_bar=b+b_0+uB
```

| Operator | Chain role | Exact laws in the constructed window |
|---|---|---|
| `b` | normalized Hochschild boundary | `b^2=0` |
| `b_0` | alternating curvature insertion | `b_0^2=0`, `bb_0+b_0b=0` |
| `B` | normalized Connes operator | `B^2=0`, `bB+Bb=0`, `b_0B+Bb_0=0` |
| `Q_bar` | periodic curved differential | exact through the declared correction layers |

The standard HKR adapter uses `1/n!`.  In degree two, projection by `1/2`
and the doubled antisymmetrizer section are reciprocal.

## 2. Perturbation-cell atlas

| Coefficient | Boundary equation | Status | Terms |
|---|---|---|---:|
| `c_f` | `b c_f+b_0 c_0=0` | all six classes | part of 442 first-layer fillers |
| `c_u` | `b c_u+B c_0=0` | all six classes | part of 442 first-layer fillers |
| `c_fu` | `b c_fu+b_0 c_u+B c_f=0` | all six nonzero multigrades | 450 residual -> 535 filler |
| `c_ff` | `b c_ff+b_0 c_f=0` | complete for unit class | 320 residual -> 726 filler |
| next `fu^2` | `B c_fu` | nonzero, b-closed | 427 |
| next `f^2u` | `b_0c_fu+B c_ff` | partially materialized | 7337 plus unit 889 |
| next `f^3` | `b_0 c_ff` | unit class, b-closed | 10148 |

The six mixed 2-cells occur at:

```text
(y^2;1,7), (x;2,5),
(xy;2,6), (xy;5,2),
(xy^2;2,7), (xy^2;5,3).
```

Their uneven distribution is itself data; no equivariant attachment is
silently inferred.

## 3. Horizontal and calculus adapters

| Source | Target | Adapter | Status |
|---|---|---|---|
| normalized family bars | normalized family bars | `partial_lambda+U^-1 L_W` | strict chain connection |
| bar Lie derivative | form Lie derivative | factorial HKR | literal on tested chains |
| Moser connection | Gauss--Manin connection | Cartan filler `iota_W/(uU)` | homotopy comparison |
| four prescribed minimal corrections | standard-HKR bars | doubled antisymmetrizer plus fillers | literal finite jet |
| finite horizontal jet | completed periodic Chern character | all higher words | open |

Here

```text
U=1-lambda^2*x/3,
W=-(y^2/3)partial_x+(lambda*x*y/6)partial_y,
W(f_lambda)=-U partial_lambda(f_lambda).
```

## 4. Categorical source facet

```text
delta^2=(f_left-f_right)I_4
```

for the stabilized diagonal built from

```text
x-X, x^2+xX+X^2,
y-Y, y^3+y^2Y+yY^2+Y^3.
```

| Datum | Evidence | Status |
|---|---|---|
| matrix-factorized diagonal | literal `4 by 4` square | proved |
| diagonal restriction | regular sequence `3x^2,4y^3` | proved |
| trace port | quotient basis `1,y,y^2,x,xy,xy^2` | rank six |
| unary object trace | earlier socle route | rank one |
| `HH(End(K)) -> diagonal` | Morita/bimodule chain map | open |
| `diagonal -> normalized bars` | trace/HKR chain map | open |

## 5. Resolution ladder

| Resolution | Chain ranks before `H_E6` | Higher cells | Meaning |
|---|---|---:|---|
| proof `P` | `30 -> 36` | none | chart/argument witnesses |
| bar equation `B` | `15 -> 21` | none | first perturbation fillers |
| proof/bar | `75 -> 195 -> 126` | 75 squares | proof/filler commutation |
| analytic witness `C_HPL` | `12 -> 18` | none | two HPL contraction gauges |
| proof/bar/analytic | `150 -> 615 -> 837 -> 378` | 150 cubes | triple source coherence |
| stabilized P/B/C | `180 -> 726 -> 972 -> 432` | 180 cubes | uniform equivariant source |

All displayed resolutions retract to `H_E6`.  The analytic factor is the
finite Work 400 witness tree, not the full relative twisted complex.

## 6. Pairwise squares and triple cubes

The proof/bar common refinement contains 75 oriented squares.  The
proof/bar/analytic refinement contains

```text
225 proof/bar squares over analytic nodes,
390 proof/analytic or bar/analytic squares,
150 triple cubes.
```

Removing the 150 cubes leaves `H_2` of rank 150.  Their role is therefore
certified by homology, not assigned by visualization.

The two exact SDR projections are

```text
P tensor_H B tensor_H C_HPL  <=>  P tensor_H B,
P tensor_H B tensor_H C_HPL  <=>  C_HPL.
```

## 7. Equivariant stabilization atlas

| Stage | Ranks | Coxeter lift | Witness |
|---|---|---|---|
| nonuniform P/B/C | `(378,837,615,150)` | undefined coordinatewise | 330 missing nonzero images |
| contractible increment | `(54,135,111,30)` | supplies absent Connes coordinates | explicit SDR |
| uniform P/B/C | `(432,972,726,180)` | exact through all degrees | `H_E6 tensor R` |

The uniform boundary ranks are `(426,546,180)`.  The added sector changes no
homology.  Stabilization is the source-level condition for lifting a dense
semantic symmetry.

## 8. Pairing and transport atlas

| Form/operator | Quotient datum | Lifted datum |
|---|---|---|
| residue/edge form `G_res` | determinant `432` | rank 6, radical 426 on `C_0` |
| E6 intersection `C_E6` | determinant `3` | rank 6, radical 426 on `C_0` |
| polarization `D` | `C_E6=G_res D` | commutes with every `d` and `h` |
| Coxeter `M` | `M^12=I` | chain automorphism in degrees 0--3 |
| transport prism | cube crossed with Coxeter interval | 180 checked 4-prisms |

The polarization remains

```text
D=((M+M^(-1))^2-2(M+M^(-1))+3I)/12.
```

Every boundary is in the radical because `q d_1=0`.  The nondegenerate form
lives on homology; the contractible source directions retain evidence rather
than extra semantic metric modes.

## 9. Object-per-dimension registry

| Dimension | Earned role in this campaign | Failure if omitted |
|---:|---|---|
| 0 | representatives in proof, bar, and analytic charts | no source state |
| 1 | adapters and ordinary boundary fillers | unresolved residual/path |
| 2 | proof/bar squares and curvature/Connes homotopies | mixed cycles or path ambiguity |
| 3 | proof/bar/analytic cubes | 150-dimensional `H_2` defect |
| 4 | Coxeter naturality prisms | transport of top coherence unchecked |

This table is a local theorem about the E6 resolution.  It is evidence for,
not a decree of, a universal object-per-dimension theory.

## 10. Unified-lineage map

| Lineage | New contribution to the intersection | Retained boundary |
|---|---|---|
| main poly complex | cellular boundaries and higher incidence | state sum alone is insufficient |
| ETP / occurrence | proof axis and addressed witness history | no universal ETP ontology |
| normalized bar/HPL | curvature, Connes, differential, recursive fillers | all-order completion |
| factorization | rank-six identity-kernel source port | Morita and bar arrows |
| fold / HDAG | augmentation with contractible kernel | source contractions remain typed |
| Work2 topology | integral `C_E6`, Coxeter `M`, transport | global thimble comparison |
| EML / constraint | adjacent presentation and branch semantics | no EML-to-bar compiler or complex cover here |

## 11. Open-facet registry

| Frontier | Present witness | Decisive missing datum |
|---|---|---|
| all-order negative cyclic | two exact layers and explicit third tails | convergence, closed recursion, or symbolic completion schema |
| MF-to-bar | matrix-factorized diagonal | two chain maps and categorical Chern-source identification |
| full analytic source | finite `C_HPL` witness tree | full twisted-complex comparison |
| second-layer equivariance | six exact mixed cells | uniform attachment and higher products |
| categorical pairing | homological residue/intersection descent | MF negative-cyclic pairing map |
| global rapid decay | retained local periods/topology | continuation and thimble/Laplace chains |

The atlas is additive.  Theory 27 and the E6 Typed-Intersection Adapter Atlas
remain unchanged.
