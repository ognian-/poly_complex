# A literal integral local system on the original poly complex

On the original grid3 three-skeleton X choose the rank-one Z local system
rho with monodromy -1 on axis0 and +1 on axes1,2,3. All orientations remain
increasing-axis cubical orientations. In a based fundamental-domain
trivialization, an upper face crossing the axis0 wrap seam receives the
coefficient -1; every other upper face receives +1. The lower-face coefficient
is unchanged. This specifies an actual local coefficient complex on X.

Use the actual grid6 cover Y->X constructed separately. Pullback of rho toY
is trivial because each coordinate generator projects to twice the original
generator. Retain the explicit trivialization s(u)=(-1)^floor(u_0/3) at grid6
vertexu. The signed chain projection P_rho sends a refined cell(u,I) to
s(u)(u modulo3,I). The signed transfer T_rho sends (v,I) to the sum of its
sixteen refined lifts with coefficient s(lift). At axis0 seams, s changes
sign exactly where rho contributes -1. At every other face it is unchanged.
Consequently both maps commute with the literal signed boundaries.

Since s(lift)^2=1, P_rho T_rho=16 id. Translation by3 in axis0 reversess,
and translation in another axis preservesit. Thus
T_rho P_rho=sum_(a in {0,1}^4) (-1)^a_0 deck_a.
These are chain identities overZ, with no degree inversion. The new exact
check verifies them on all 1,215 original and19,440 refined cells, verifies
d_rho^2=0, and independently eliminates the actual boundary matrices over
F2 andF3. This receiver is the original X, rather than only an auxiliary
central torus or Heisenberg module.

The full four-torus with this local system has a smaller product cellular
model: the first circle complex is[Z --(-2)--> Z], tensored with the
zero-differential exterior complex of the other three circles. Its integral
homology is H_q=(Z/2)^(binomial(3,q)) for0<=q<=3 and H_4=0. Subdivision does
not change these actual local coefficient groups. The pair consisting of the
full grid3 torus and its three-skeleton has relative chains Z^81 in degree4
only. The exact pair sequence therefore gives unchanged H_0,H_1,H_2 and
an exact sequence0->Z^81->H_3(X;rho)->Z/2->0. Since H_3(X;rho) is the kernel
of a map of free cellular groups with no incoming four-boundary, it is free.
Its rank is81; the displayed inclusion has index2. Hence the complete
integral result is

    H_0=Z/2, H_1=(Z/2)^3, H_2=(Z/2)^3, H_3=Z^81.

Actual derived coefficient reduction overF2 makes the seam sign +1, giving
Betti ranks1,4,6,84. The top84 contains81 tensor classes plus three Tor
classes from H_2; tensoring only the integral top cohomology/homology is
insufficient. OverF3 the multiplier2 is invertible, so lower homology iszero
and the truncated top rank is81. The exact actual-matrix check agrees with
both independently derived predictions. No statement equates derived tensor
of complexes with naive tensor of their cohomology groups.

The coefficient receiver is retained in every operation. In particular,
cohomology with coefficients rho is not a unital ordinary cohomology ring:
the product of two rho classes takes values in rho tensor rho, which is the
trivial local system. A ring/Milnor or Frobenius adapter must type this product
variance explicitly. No scalar normalization1/16, arbitrary twisted-family
construction, property-T lattice, building/boundary arrow, or standing-client
discharge is inferred. The original broader twisted/filtered questions remain
pending beyond this specific complete literal local-system construction.
