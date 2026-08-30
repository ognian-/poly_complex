# Theory 28 — Curved-Bar Intersection and Higher Resolution Geometry

Status: additive theorem synthesis. Date: 2026-08-30. Predecessor:
`theory-27.md`.

## 1. The finite-window curved-bar theorem

Theory 27 produced a typed rank-six intersection around

```text
H_E6=<1,y,y^2,x,xy,xy^2>
```

for the family

```text
f_lambda=x^3+y^4+lambda*x^2*y^2.
```

Theory 28 resolves a central missing direction: ordinary HKR, the proof
resolution, the analytic HPL fold, Coxeter topology, and a categorical MF
source port now meet through explicit normalized bars and higher comparison
cells.

The result is deliberately finite-window.  It proves:

```text
normalized mixed HKR through a complete first layer,
the entire second curvature--Connes layer,
one complete pure-curvature second layer,
strict localized bar-Moser transport,
a proof/bar/analytic common triresolution,
and an equivariant polarized stabilization.
```

It does not assert an all-order negative-cyclic completion or a categorical
MF-to-bar quasi-isomorphism.

> **Freeze evidence, not ontology.**

## 2. The normalized periodic differential

Let `C_bar` be the normalized Hochschild complex of `Q[x,y]`.  The three
operators are

```text
b    ordinary Hochschild boundary,
b_0  alternating insertion of f,
B    normalized Connes operator.
```

They satisfy, on the constructed chains,

```text
b^2=b_0^2=B^2=0,
b b_0+b_0 b=0,
b B+B b=0,
b_0 B+B b_0=0.
```

The periodic differential is

```text
Q=b+b_0+uB.
```

For each of the six top-form labels, the ordinary antisymmetrizer `c_0`
receives exact normalized corrections `c_f` and `c_u` with

```text
b c_f+b_0 c_0=0,
b c_u+B c_0=0.
```

Across the six classes, 442 rational terms give these first corrections.
The old curvature residuals were therefore not obstructions; they were
boundaries in the normalized bar kernel.

## 3. Factorial HKR is a structural adapter

The convenient top-form convention used before this campaign is not the
mixed-complex convention in lower degrees.  Exact compatibility is

```text
HKR_std B=d HKR_std,
```

where degree `n` carries the factor `1/n!`.  All 27 reconstructed equations
hold.  The unscaled convention fails on ten nonclosed lower-form samples.

On top degree two, the standard projection factor `1/2` and the doubled
antisymmetrizer section are reciprocal.  Consequently this normalization:

```text
repairs Connes/de Rham naturality,
preserves q s=I,
and does not rescale the pairing after descent to H_E6.
```

This is an example of a representation adapter that changes chain-level
coordinates while leaving the semantic quotient unchanged.

## 4. The perturbation grid has genuine two-cells

At the next order, the mixed correction equation is

```text
b c_(fu)+b_0 c_u+B c_f=0.
```

The Work 421 residual had 450 terms.  It splits into six multigraded
components and 535 normalized filler terms:

```text
(y^2; 1,7),
(x;   2,5),
(xy;  2,6), (xy; 5,2),
(xy^2;2,7), (xy^2;5,3).
```

Each equation compares the two paths around a curvature/Connes square.  Its
filler is therefore an intrinsic semantic 2-cell, not merely another edge
to the common quotient.

The pure-curvature second equation

```text
b c_(ff)+b_0 c_f=0
```

also splits completely for the unit class: 320 residual terms receive 726
normalized fillers across multigrades `(1,9)`, `(4,5)`, and `(7,1)`.

The series does not terminate.  The next materialized tails contain

```text
B c_(fu)                 427 terms,
b_0 c_(fu)              7337 terms,
B c_(ff) for the unit    889 terms,
b_0 c_(ff) for the unit 10148 terms.
```

The first, third, and fourth are ordinary Hochschild cycles.  Thus the
discovery is recursive cell growth, not a finite negative-cyclic formula.

## 5. Horizontal transport is strict upstairs

The exact family syzygy is

```text
U=1-lambda^2*x/3,
W=-(y^2/3) partial_x+(lambda*x*y/6) partial_y,
W(f_lambda)=-U partial_lambda(f_lambda).
```

Let `L_W` act on every slot of a normalized bar chain.  Then

```text
[L_W,b]=0,
[L_W,B]=0,
[L_W,b_f]=b_(W(f)),
[partial_lambda,b_f]=b_(partial_lambda f).
```

Therefore

```text
nabla_bar=partial_lambda+U^(-1)L_W
```

commutes strictly with the localized curved-Connes differential.  After
factorial HKR, Cartan homotopy gives

```text
L_W/U
 = (partial_lambda f)/u
   +[df wedge+u*d,iota_W]/(uU).
```

Strict Moser transport on bars therefore folds to Gauss--Manin transport
modulo an explicit Cartan filler.  The four previously prescribed horizontal
coefficients now have literal standard-HKR bar representatives.

Transport preserves a completed cycle if one is supplied; it does not by
itself construct the remaining higher perturbation words.

## 6. The matrix-factorized diagonal enlarges the source

For left variables `(x,y)` and right variables `(X,Y)`, the differences and
divided differences are

```text
x-X,                         x^2+xX+X^2,
y-Y,                         y^3+y^2Y+yY^2+Y^3.
```

Their exterior/contraction Koszul operator is a `4 by 4` odd matrix `delta`
with

```text
delta^2=(x^3+y^4-X^3-Y^4) I.
```

On the diagonal, the regular sequence becomes

```text
3x^2, 4y^3,
```

and its quotient has the six basis modes of `H_E6`.  This is the correct
rank-six identity-kernel source port, strictly richer than the earlier
rank-one unary object trace.

Two arrows remain missing:

```text
HH(End(K)) -> diagonal kernel,
diagonal kernel -> normalized curved bars.
```

The diagonal is therefore a strengthened categorical source boundary, not a
completed Morita comparison.

## 7. Proof and bar evidence meet by squares

The proof-occurrence resolution is

```text
P: 30 -> 36 -> H_E6.
```

The first bar-equation resolution is

```text
B: 15 -> 21 -> H_E6.
```

A direct composite through `H_E6` destroys both named kernels.  Their first
honest comparison is the componentwise tensor product

```text
75 -> 195 -> 126 -> H_E6.
```

Its boundary ranks are `(120,75)` and its homology is `(6,0,0)`.  Explicit
SDR projections recover both `P` and `B`.  The 75 degree-two cells are the
commuting squares between proof adapters and first-layer bar fillers.

The comparison principle is:

```text
unlike witnesses belong on perpendicular resolution axes;
their interaction is a higher cell, not an identification.
```

## 8. The analytic witness axis creates cubes

Work 400 supplied two nonzero HPL representative homotopies for every basis
class: the `x`-first and `y`-first coordinate pullbacks both retract to the
same minimal inclusion.  Their finite analytic witness resolution is

```text
C_HPL: 12 -> 18 -> H_E6.
```

Tensoring it with the proof/bar biresolution gives

```text
150 -> 615 -> 837 -> 378 -> H_E6.
```

The boundary ranks are `(372,465,150)` and the homology is `(6,0,0,0)`.
The geometry consists of

```text
225 proof/bar squares over analytic nodes,
390 proof/analytic or bar/analytic squares,
150 proof/bar/analytic cubes.
```

Deleting the cubes leaves exactly 150 classes in `H_2`.  Triple coherence
is therefore an algebraically necessary dimension of the comparison.

Here `C_HPL` is the finite representative window, not the entire relative
twisted complex.  The full analytic-source comparison remains open.

## 9. Equivariance detects nonuniform fibers

Only the basis classes `y^2`, `xy`, and `xy^2` have a first-layer Connes
leaf.  The Work 426 resolution is consequently a direct sum of unequal
fibers, not yet `H_E6 tensor R`.

This has an observable consequence: a naive coordinatewise Coxeter lift has
330 nonzero images for which no target cell exists.  Minimal equivariance
does not automatically lift to a nonuniform source resolution.

Adding one contractible Connes leaf to each of the other three fibers gives
the acyclic increment

```text
(54,135,111,30)
```

and the uniform resolution

```text
180 -> 726 -> 972 -> 432 -> H_E6.
```

It retracts explicitly to the unstabilized complex and factors as

```text
A_bar=H_E6 tensor R_(proof,bar,analytic).
```

Stabilization is not bureaucratic padding here.  It is the minimal geometric
repair that makes a dense semantic symmetry act on witness coordinates.

## 10. Pairing descends; transport lifts

On the 432 zero-cells, pull back the residue/edge form and the E6
intersection form along the augmentation `q`.  Each pulled-back form has
rank six and radical rank 426.  The radical is precisely `ker(q)`, and every
boundary lies in it because

```text
q d_1=0.
```

Thus the pairing lives nondegenerately on homology while the resolution
retains comparison history.

On the quotient,

```text
det(G_res)=432,
det(C_E6)=3,
C_E6=G_res D,
D=((M+M^(-1))^2-2(M+M^(-1))+3I)/12.
```

The order-twelve Coxeter operator `M` and the non-scalar polarization `D`
lift through every differential and contracting homotopy of the uniform
resolution.  They commute.  Each of the 180 top cubes crossed with the
Coxeter interval gives a checked dimension-four transport prism.

Theory 27's one comparison prism has therefore grown into a family of 180
four-dimensional coherence cells on a source resolution that now includes
bar and analytic witness axes.

## 11. Object-per-dimension gains a local theorem

The accumulated E6 evidence now supports the following scoped reading:

```text
0-cells  representation states or chosen representatives,
1-cells  adapters, boundary fillers, and changes of representative,
2-cells  comparison squares and curvature/Connes path homotopies,
3-cells  proof/bar/analytic triple coherence,
4-cells  naturality of triple coherence under Coxeter transport.
```

This assignment was not imposed.  Each dimension appeared because omitting
its cells produced a measured homology defect or a failed naturality
equation.  It is therefore the strongest object-per-dimension evidence so
far, while remaining a theorem about this resolution rather than a global
ontology for all complexes.

## 12. Consequences for the unified lineages

The lineages now meet more deeply than in Theory 27.

```text
poly / ETP occurrence geometry
       supplies the proof axis and cellular incidence
                    |
                    v
proof P ---- normalized bar B ---- analytic HPL witness C
                    |
        curvature/Connes bicomplex cells
                    |
matrix-factorized diagonal source port
                    |
             H_E6 semantic quotient
                    |
      residue -- D -- E6 intersection lattice
                    |
          Coxeter-equivariant higher prisms
```

The fold is the augmentation that forgets a contractible witness factor.
The poly complex supplies incidence and higher boundaries.  ETP supplies
addressed witnesses and comparison axes.  Factorization supplies a
categorical identity-kernel port.  The bar/HPL line supplies derived
corrections and calculus.  Work2 topology supplies integral polarization and
transport.  EML remains adjacent through presentation and branch semantics,
but this campaign does not invent an EML-to-bar compiler.

The emerging common essence is:

```text
a semantic carrier H,
a structured resolution R of representations and proofs,
a differential encoding local laws,
higher cells encoding coherence among laws,
and symmetries that may require contractible stabilization to act on R.
```

## 13. Retained frontiers and the next diagonal attack

Six frontiers remain active.

1. **All-order negative-cyclic completion:** find a convergent filtration,
   closed recursion, or symbolic perturbation-cell schema for the nonzero
   third and higher words.
2. **MF-to-bar source:** construct the two chain arrows through the
   matrix-factorized diagonal and identify the selected periodic class as a
   categorical Chern character.
3. **Full analytic source:** replace the finite `C_HPL` witness tree by a
   comparison with the complete relative twisted complex.
4. **Second-layer equivariance:** attach and stabilize the uneven six mixed
   2-cells before transporting them by Coxeter action.
5. **Categorical pairing:** compare the MF negative-cyclic pairing with the
   homological residue/intersection descent.
6. **Global rapid-decay topology:** retain the prior open continuation and
   thimble comparison.

The strongest successor is diagonal across the first three: construct a
symbolic completed perturbation bicomplex whose source is the
matrix-factorized diagonal and whose analytic projection is the full twisted
HPL resolution.  The current 2-, 3-, and 4-cells specify what its low-degree
boundary must be.  Even a failure would be valuable if it isolates the first
nonfillable higher word or the precise bimodule datum missing from the MF
source.

Theory 27, Ledger 27, and the E6 Typed-Intersection Adapter Atlas remain
unchanged.
