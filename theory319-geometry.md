# Theory319 — a nonproduct six-chain with actual triple faces and overlap cube

Receiver-local written construction and exact integral-chain/cochain checks.
Baseline `1d72a693f0d4f70f5b0ef6819bb10860c16190ac`;
`automatic_promotions=0`.

## 1. Outcome, and what is nonproduct

An actual nonproduct semialgebraic six-chain Xi in the native carrier
`Y=(P1)^3` has been constructed. Its three coordinate-zero divisors meet at
one actual point; every one of the six triple-cap orders returns that point
with multiplicity one. Its ordinary boundary is nonzero, and the supported
comparison retains three primitive boundary fluxes and a seven-member
overlap/transgression cube. The terminal three-dimensional overlap torus
has period one.

The algebraic carrier Y is still product. The chain's **support is not** a
Cartesian product: a single specified six-simplex is removed away from all
divisors, while every coordinate projection remains the entire disk. No
nonproduct algebraic-threefold theorem is claimed. This is not obtained by
adding a free coordinate to Theory318's graph surface: the latter's first
two coordinate faces never meet. Here all three original coordinate-zero
divisors have an actual simultaneous transverse intersection, and a coupled
support modification makes the chain nonproduct.

Keep the genuine holomorphic graph embedding from the native Work2 receiver,
for three independently supplied endpoint pairs `a_i != b_i`:

```text
j(z0,z1,z2)=(((b_i*z_i-a_i)/(z_i-1), z_i))_(i=0,1,2).
```

The deleted locus is `D=union {z_i=1}` and the six coordinate faces are
`z_i=0,infinity`. The construction below lies in the affine chart C^3,
avoids D altogether, and has no infinity-face intersections. The graph maps
are revalidated on input; complex orientation is retained.

## 2. Literal rational-coordinate disk and six-chain

Use these five vertices in C, identified with R^2:

```text
0=A=1+i, 1=B=-1+i, 2=C=-i, 3=q=2i/3, 4=O=0.
```

Let Delta be the closed triangle ABC, subdivided into the following oriented
chain P (all vertex sequences use the global order `0<1<2<3<4`):

```text
P = [0,1,3] - [1,3,4] + [0,3,4] + [1,2,4] - [0,2,4].
boundary P = [0,1] + [1,2] - [0,2].
```

These are actual affine simplices. The determinant of each ordered triangle,
multiplied by its displayed coefficient, is positive; their total area is2.
Vertex4 is terminal in each triangle containing the divisor point O. The
deleted point1 is outside Delta: real part1 occurs only at A, whose imaginary
part is1. The off-divisor triangle `F=[0,1,3]` has `Im(z)>=2/3` throughout.

Form the oriented shuffle chain `P x P x P`, with the standard shuffle signs
and vertex tuples `(v0,v1,v2)`. It has

```text
5^3 * (6!/(2!2!2!)) = 11250
```

six-simplices. Choose any one of the90 shuffle six-simplices in `F x F x F`.
Call it sigma and retain its actual shuffle coefficient epsilon. Define

```text
Xi = P x P x P - epsilon*sigma.
boundary Xi = boundary(P x P x P) - epsilon*boundary(sigma).
```

The default packet chooses index0 in the lexicographically sorted list of
these90 oriented simplices. Xi has11249 top simplices and, for that choice,
6755 nonzero boundary five-simplices; its boundary has boundary zero. The
interface accepts any of the90 choices and checks its actual boundary.

Every coordinate of every point in sigma has imaginary part at least2/3;
sigma and all its faces are therefore disjoint from every coordinate-zero
face as well as the infinity/deleted loci. Its removal cannot change a
supported intersection. Nevertheless the support changes genuinely: its
missing relative interior is nonempty, whereas every coordinate projection
of Xi is still Delta. For the latter assertion, given any z in Delta, take
the other two coordinates equal to O; the resulting point lies outside sigma
and remains in the support. If the support were a Cartesian product, these
three projections would force it to be all of Delta^3, a contradiction.

No manifold-boundary assertion at the cut's corners is needed: the receiver
is the displayed semialgebraic chain with its literal ordinary boundary.

## 3. Thom support, admissibility, and the nonzero triple cap

On the disk complex let T be the degree-two cochain taking value1 on
`[1,2,4]` and zero on every other ordered triangle. It vanishes on the costar
of O, evaluates to1 on P, and is a cocycle. Its relative class is the
positive integral normal Thom generator. In particular, this is not an
unsupported exact decoration.

Pull T back through each actual coordinate projection, obtaining T_i. A
projection with repeated vertices contributes zero. Use the front cap:

```text
T_i cap [v0,...,vk] = T_i([v0,v1,v2]) [v2,...,vk].
```

The vertex ordering is terminal for every face `z_i=0`: once a shuffle has
reached the terminal divisor vertex4 in coordinate i, that coordinate stays
there. The coordinate-zero faces are full subcomplexes. Indeed, the
intersection of an affine factor triangle with O is either empty or its
vertex4; the product shuffle intersection is the face spanned by precisely
the vertices whose coordinate i is4.

The single removed simplex contributes zero to every supported cap.
The product shuffle formula then gives exact chains, not merely homology
classes:

```text
T_i cap Xi = {O}_i x P x P                         (150 four-simplices),
T_j cap T_i cap Xi = {O}_i x {O}_j x P             (5 two-simplices),
T_k cap T_j cap T_i cap Xi = {(O,O,O)}              (multiplicity1)
```

for distinct axes. The order of remaining factors is their inherited
coordinate order. Each formula is checked literally; all six orders in the
third line are checked separately. Degree-two normal orientation yields
positive interchange signs. Each displayed face also obeys the ordinary
boundary equality `boundary(T_I cap Xi)=T_I cap boundary(Xi)`.

For r nonempty coordinate-zero conditions, Xi's actual intersection dimension
is `6-2r`; its ordinary boundary intersection dimension is `5-2r`, with
dimension-1 denoting the empty triple-boundary intersection. The surgery
term is disjoint from all faces, so these statements agree with the exact
product-boundary dimensions; the code independently obtains them from full
subcomplex intersections. Conditions involving infinity are empty. Thus all
26 distinct-coordinate face choices satisfy delta-admissibility, including
the ordinary boundary condition. This is stronger than merely checking that
Xi is a cycle: it is not a cycle.

The individual staircase

```text
[(1,1,1),(2,1,1),(4,1,1),(4,2,1),(4,4,1),(4,4,2),(4,4,4)]
```

is a useful hostile. Its012 triple cap is the origin, whereas its210 triple
cap is zero. Its boundary contains the origin and has triple-intersection
dimension0, violating the bound `5-6=-1`. Consequently the exact commuting
statement is not promoted to arbitrary simplicial chains.

## 4. Actual overlap classes and all seven higher corrections

On the factor disk define the integral one-cochain eta by
`eta([1,2])=1`, zero on every other edge. A direct triangle check gives

```text
d eta = T,        integral_boundary(P) eta = 1.
```

Let V be the closed star of O and U its costar. The four-triangle V is a disk,
`L=U intersect V=boundary V` is its four-edge circle, and T vanishes on U.
The same eta restricts to a primitive on V, with `integral_L eta=1`.
Thus the relative Thom generator and its genuine Cech overlap generator
have matching sign and period. The finite subcomplex cover is the computed
receiver; compatible small neighborhood thickenings give the usual local
cover interpretation. No global exactness on a closed sphere is inferred.

On the product complex use the literal Alexander-Whitney cup product. For
every subset S of `{0,1,2}`, let

```text
A_S = a0 cup a1 cup a2,
a_i = eta_i if i in S, and T_i otherwise.
degree(A_S)=6-|S|.
```

All cochains are pulled back along actual coordinate projections. This gives
one top Thom product and seven actual correction cochains. The ordered cup
Leibniz rule, with eta odd and T even, yields the complete finite cube:

```text
d A_S = sum_(i in S) (-1)^(number of j in S with j<i) A_(S minus i).
```

For singletons this says that each of three degree-five primitives has
derivative `T0 cup T1 cup T2`. For pairs it supplies the difference homotopy
between two primitive choices. For S={0,1,2}, it supplies the next coherence:

```text
d(eta0 cup eta1 cup eta2)
 = T0 cup eta1 cup eta2 - eta0 cup T1 cup eta2
   + eta0 cup eta1 cup T2.
```

This is a nontrivial third-order correction, not a declaration that an empty
triple intersection is coherent. The exact implementation checks every
required coboundary equation:11250 six-simplices for each singleton,
42750 five-simplices for each pair, and63480 four-simplices for the triple.
The all-input identity follows from the cochain Leibniz argument; these
finite checks independently test its precise convention and realization.

For each S, pair A_S with the ordered product having L in coordinates of S
and P elsewhere. Every such period is1. In particular the actual overlap
three-torus `L x L x L` is a closed384-simplex chain and

```text
integral_(L x L x L) eta0 cup eta1 cup eta2 = 1.
```

This torus lies in the support of Xi: a point lying in both sigma and L^3
is on a boundary face of F in each coordinate, and it also belongs to a
neighboring product cell containing a triangle of V, not just to the removed
simplex. The service additionally checks that all384 torus simplices are
actual faces in the remaining nonproduct chain complex. More generally, the
chain/cup calculations take place on the named
product complex containing Xi; no unspecified cover of another carrier is
being identified with it.

Every A_S vanishes on every relevant face of sigma: its projected vertices
lie in `{0,1,3}`, whereas both eta and T require vertex2. The support surgery
therefore cannot erase the transgression data. In particular the literal
Stokes checks on the *nonproduct* chain are

```text
integral_Xi T0 cup T1 cup T2 = 1,
integral_boundary(Xi) A_{i} = 1  for i=0,1,2.
```

A primitive with zero boundary restriction is impossible for this top class.
Its absolute exactness does not imply relative exactness on
`(support Xi, support boundary Xi)`: T0T1T2 restricts to zero on the
five-dimensional boundary, while any boundary-vanishing primitive would
contradict the period-one Stokes equation. The full correction cube records
the data that an unsupported exact replacement would discard.

## 5. Source challenge and independent authority

The strict blind packet `theory319-blind-geometry.md` was frozen first,
SHA-256 `3a1706fcce78fd775fa70efba93598fce88cfd7c4ba95b4bd884db7e46c0b432`.
Only afterwards the same agent switched to a conditioned exact-source and
atlas-adapter role; this is an honestly recorded role reuse, not a second
independent reader. The mirrored corpus was read-only.

Source: Kimura, *Semi-algebraic chains on projective varieties and the
Abel-Jacobi map for higher Chow cycles*, arXiv:1907.01699v2,
revised2020-05-20. Read the metadata and TeX lines350–495,608–812. The exact
guard pass retained smooth projective complex ambient geometry, named deleted
support, real-dimension versus complex-codimension admissibility, admissibility
of **both** chain and boundary, full face subcomplexes, terminal ordering,
and supported Thom classes. Its front-cap sign is
`boundary(u cap c)=(-1)^degree(u)(u cap boundary(c) - du cap c)`.

The source's general commuting-face passage ultimately uses rational
inductive-limit admissible chains and cited proofs. None of that becomes a
generic integral theorem here. The present integral finite chain, its actual
faces and its overlap cube are reconstructed directly. No global
triangulation/moving engine or arbitrary PL-to-Chow map is supplied.

Raw source pins:

```text
8e3079d58409c47307a334f121f2267b1383d002ffdf355236ec9a959e4d1ddc  ../poly-assist/sources/arxiv/1907.01699v2/source/20190509.tex
61545615cf7a2f6235c056c755dae0fc09a05adeac527a085f0eed2ca34512e1  ../poly-assist/sources/arxiv/1907.01699v2/metadata.md
```

## 6. Interface, hard guards, and residual

`apoly/theory319_geometry.py` exposes `fixture()`, `receive_packet(packet)`
and `evidence()`. Inputs are the exact schema and receiver, Z coefficients,
three distinct bounded integer endpoint pairs, one of90 off-divisor shuffle
indices, and nonzero integral multiplicity with absolute value at most10.
Unknown fields, Boolean integers, collapsed endpoint pairs, wrong
coefficients/receivers and out-of-range choices reject. The represented-chain
digest, triple period and boundary fluxes retain the supplied multiplicity;
counts and unit face digests are explicitly labeled. Outputs are copy-isolated.

The test suite checks the literal surgery, actual single/double/triple faces,
ordinary boundary and delta-admissibility, all seven corrections, period-one
triple overlap, signed multiplicity, alternate surgery, strict packet guards
and the noncommuting inadmissible-simplex hostile. Assertions of support and
orientation are receiver-local mathematics, not a formal Lean proof of the
source's general theory.

Residual: a nonproduct algebraic carrier, generic moving/refinement naturality,
a global filtered or DB comparison, arbitrary Chow return, and the broad
categorical-Kahler/Hodge benchmark gates remain unconstructed. The concrete
successor is to transport this supported correction cube through a genuinely
new geometric comparison while retaining its nonzero triple period; the
current result does not authorize erasing any boundary or overlap coordinate.
