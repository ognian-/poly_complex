# Integral gluing behind the actual NS Haar factors

This extension executes the norm/pullback duality and connected Prym argument
in source2609.17703v1, lines2166–2268, on the actual four double-cover maps.
The source was read before the new addition-map implementation. The input
compact homology and intersection matrices have independent face-cone review.
No source claim about generic Prym moduli is transferred to these curves.

Write C0,C1,C2,C3,C4 for the actual quotient curves of genera1,5,13,25,49,
and fi:Ci→C(i-1). Let Pi be the connected kernel of the norm of fi, of
dimensions4,8,12,24. In the retained integral H1 bases the norm has matrix F,
and the source and target intersection matrices are JC and JB. The actual
Jacobian pullback is adjoint to norm under their principal polarizations.
Its integral matrix is therefore

    P = JC^-1 F^t JB.

This is the Jacobian pullback, not the cohomological transpose in an
unidentified basis. Every entry is integral and the actual matrices satisfy
FP=2I and P^t JC P=2JB. If the rows of L form the primitive integral kernel
of F, its transpose K is the H1 inclusion of the connected Prym. In particular
P^t JC K=0. The matrix A=[P | K] represents the actual algebraic addition
map J(C(i-1))×Pi→J(Ci). It has full rank; the map is an isogeny. Its finite
kernel over C is represented by coker(A) on the integral lattices, or by
A^-1 Z^(2gi)/Z^(2gi) in rational coordinates of the source torus.

For a double cover, source17703 identifies the preimage of Pi under fi*
with (ker fi*)^perp inside J(C(i-1))[2]. This is exactly the kernel of the
addition map when its point is written (b,-fi*b). It has F2 rank
2g(C(i-1))-dim_F2 ker fi*. The actual integral Smith calculations agree:

| map | kernel of addition | degree |
| --- | --- | --- |
| J(C0)×P1→J(C1) | (Z/2)^2 | 2^2 |
| J(C1)×P2→J(C2) | (Z/2)^10 | 2^10 |
| J(C2)×P3→J(C3) | (Z/2)^25 | 2^25 |
| J(C3)×P4→J(C4) | (Z/2)^49 | 2^49 |

Composing these actual algebraic maps gives

    Phi: J(C0)×P1×P2×P3×P4 → J(C4).

The retained 98 by98 integral matrix has determinant of absolute value2^86.
Its Smith form, with both unimodular transformations saved and checked,
gives the precise finite kernel

    (Z/2)^25 × (Z/4)^16 × (Z/8)^7 × (Z/16)^2.

This is not the direct product of the four step kernels: their extensions
produce elements of order4,8,16. If U A V is the Smith diagonal D, the saved
columns V_i/D_ii give50 explicit rational homology coordinates for generators
of the kernel in the product torus. They lie in the kernel of the pulled-back
polarization and pair integrally with one another. Its type is

    (2^24,4^15,8^8,16^2).

Indeed, the pullback form is the orthogonal block sum
16J(C0),8 lambda(P1),4 lambda(P2),2 lambda(P3),lambda(P4).
The actual determinant square identity provides a separate degree check.
The kernel is maximal isotropic in this polarization kernel, as required
for the principally polarized quotient J(C4). These are rational homology
torsion coordinates; polynomial torsion equations and numerical periods
have not been constructed.

Finally conjugate the five cumulative coordinate projections by A. They are
exactly equal, entry by entry in the original top-cover integral H1 basis,
to the independently reviewed compact Haar averages of ranks2,10,26,50,98.
Thus the rational scale decomposition is the cohomological shadow of these
actual algebraic addition factors. The finite kernel records the integral
gluing that a rational direct sum forgets. The inverse denominator is16,
matching the largest averaging denominator. Replacing the polarized adjoint
by F^t fails the degree identity on the actual inputs; pretending that A is
unimodular fails its determinant and Smith invariants.

This gives a specific algebraic realization of the compact NS mean/detail
construction. It does not turn the five factors into a principally polarized
product, supply a positive period metric, or compare them with the original
Work2, K3 or octic markings. The next questions are equations and period maps
for the intermediate factors, algebraic coordinates for the finite gluing
subgroup, and the missing original geometric comparisons. Global complex
orientation remains as in the reviewed cellular construction.
