# Actual power maps change the sign receiver and lose twenty-six free directions

Advisory new receiver-local construction. Coefficients are integral; root alone
adjudicates atlas admission. The original X is the grid3 three-skeleton of
T4, with no attached four-cells. The based local system rho is -1 on axis0
and +1 on the other axes. Ambient four-cube boundaries are used solely as
actual three-cycles, not installed as source cells.

## 1. Correctly typed actual power chains

Let f_m multiply all four circle coordinates by m>0. Its pullback character
is rho^m. In particular it is rho for odd m and trivial for even m. Use the
same fundamental-domain cubical trivializations as the root signed complex.
For an original cell (v,I), the actual coefficient-changing chain map is

    F_m(v,I) = sum_(0<=k_a<m, a in I)
                  (-1)^floor(u0/3) (u mod3,I),
    u_a = m v_a + k_a for a in I, and u_a=m v_a otherwise.

This is a chain map from C*(X;rho^m) to C*(X;rho). It can be seen by factoring
the actual map through the grid3m preimage and its pulled-back gauge, or by
telescoping each interval. The target upper axis0 wrap face has sign -1.
Crossing one such face flips the coefficient above, and crossing the source
axis0 wrap changes u0 by3m, hence changes the sign by(-1)^m. All other
faces telescope ordinarily. Tensoring intervals with increasing-axis signs
therefore proves d_rho F_m=F_m d_(rho^m) on every original cell.

Duality reverses variance and gives the actual cohomological pullback

    f_m^*: H*(X;rho) -> H*(X;rho^m).

For even m this is a changed coefficient receiver, not an endomorphism of
rho cohomology. There is no nonzero integral rank-one local-system morphism
identifying the two characters: on axis0 an intertwiner lambda would satisfy
lambda=-lambda, hence2lambda=0 in Z. Modulo two the characters coincide,
but that is an explicitly changed coefficient operation. Cup of two rho
classes likewise lands in the trivial local system.

## 2. Exact signed interval matrix

On the ambient axis0 interval groups put

    S_m(w,v)=sum_(0<=k<m, mv+k=w mod3) (-1)^floor((mv+k)/3).

Six successive terms make one positive and one negative circuit, cancelling
in every row. Increasing m by6 also shifts the initial value mv by6v,
which changes no sign or residue. Hence S_(m+6)=S_m for every m. The six
residue matrices are determined directly. The relevant ones are

    S1=I,
    S2=[[1,-1,0],[1,0,-1],[0,1,-1]],
    S3=[[1,-1,1],[1,-1,1],[1,-1,1]],
    S4=[[0,1,-1],[1,0,-1],[1,-1,0]],
    S5=[[0,0,1],[0,1,0],[1,0,0]],
    S6=0.

Thus S1 and S5 have determinants +1 and -1 respectively. S3 has rank1.
S2 and S4 have rank2, kill the constant vector, and have the same rational
image ker(ell), where ell=(1,-1,1). Since ell(1,1,1)=1, that image excludes
the constant vector. Every even S_m has row sums zero.

For an untwisted axis j>0, let A_m(w,v) count mv+k=w mod3. Its determinant
is m for m=1 mod3 and -m for m=2 mod3; if3 divides m it is a rank-one
multiple of the constant matrix. Its row and column sums are m. The actual
ambient four-cube map is therefore

    M_m = S_m tensor A_m tensor A_m tensor A_m.

This statement records actual signed cell multiplicities. It is no tensor
identification of different cohomology groups or coefficient local systems.

## 3. Odd powers on the sign receiver

For either sign complex of the full torus, the signed top boundary is
injective: the first-circle differential has determinant -2. In the pair
(full torus,X), its eighty-one boundary cycles span H3(X;rho) rationally;
their integral sublattice has index two in the free group Z81. For odd m,
both source and target have precisely this sign system. The chain square
identifies the induced rational top map with M_m in those ambient-boundary
bases.

If3 does not divide odd m, all four factors are invertible. Tensor determinants
give

    det M_m = (det S_m)^27 (det A_m)^81 = m^81.

The signs are the same in the two determinants and their total exponent108
is even. Passing from the index-two boundary sublattice to actual integral
H3 in both source and target conjugates the matrix rationally and preserves
its determinant. Thus the actual free integral top endomorphism has
determinant m^81 and rank81. This does not specify its integral Smith factors.
If3 divides odd m, all factors have rank1, so the actual top map has rank1.

## 4. Even powers lose free directions

For even m the domain has ordinary coefficients and H3(X;Z) is Z84. Its
primitive basis consists of eighty ambient cube boundaries (root79 omitted)
and four coordinate three-tori. The target H3(X;rho) is free of rank81.
When3 does not divide m, M_m has rank2 times3 cubed, hence54. Its constant
source vector is zero because S_m kills the constant first factor. Therefore
the sole ordinary relation among the eighty-one boundaries is respected,
and the eighty independent boundary images have rank54.

Every coordinate three-torus involving axis0 maps to zero: its complete
axis0 circuit has image S_m(1,1,1)=0. The remaining transverse torus C123
at first vertex0 maps to m^3 C123,0 and is nonzero. It adds an independent
direction. To see this in the injective signed ambient boundary coordinates,
the signed first-circle differential satisfies

    D_rho(1,1,1)=(-2,0,0).

Thus the preimage of C123,0 is (-1/2)(1,1,1) tensor the three complete
coordinate loops. This rational preimage is used to prove independence,
not as an integral construction. It lies outside im M_m because ell of
its first factor is nonzero. The actual integral image contains m^3 C123,0
without any division. Consequently the full induced top homology map and
the reversed cohomology pullback have rational rank55.

If3 divides even m, S_m=0 and all boundary images vanish; the transverse
torus still has nonzero image m^3 C123,0. The full top rank is therefore1.

The integral cohomology source of this reversed even-power map is

    H^3(X;rho) = Z81 plus (Z/2)^3,

with no canonical splitting asserted; its target is H^3(X;Z)=Z84, which
is free. The three torsion classes necessarily map to zero. For even m prime
to3 the kernel has free rank26 and torsion subgroup (Z/2)^3, and hence is
abstractly Z26 plus (Z/2)^3. The cokernel has free rank29; its finite torsion
has not been computed. For even m divisible by3 the corresponding free
kernel/cokernel ranks are80 and83, with the same killed torsion subgroup.
These are actual coefficient-changing losses, beyond the warning that a
fixed-rho endomorphism was mistyped.

## 5. Bounds, independent checks and successor

The separate fresh exact checker reconstructs every original cell and every
signed power column for m=1,...,6. It verifies7,290 chain squares, all top
images, rational ranks and coordinate cancellations. It imports neither the
root constructor nor Sympy nor Source. The expected rank goals were frozen
before its code. It also checks the signed interval period for m=1,...,30.
Finite checks corroborate the written all-m tensor/quotient argument; they
do not prove a generic native coefficient-family implementation.

This supplies new actual original-poly maps and a sharp rank obstruction
under correctly retained characters. A stronger successor is a coherent
character-indexed singular/cellular family, explicit integral Smith kernels
and cokernels, composition/cup maps and native transfer/filtered adapters.
It does not supply a property-T lattice/building, a field or crystalline
Frobenius comparison, a Hodge cycle, a new original four-cell or any broader
parent closure. The constant-coefficient faithful Milnor/Frobenius obstruction
and the genuine refined-cover guard remain separate established inputs.
