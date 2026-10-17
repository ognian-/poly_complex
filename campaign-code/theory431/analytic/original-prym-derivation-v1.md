# Explicit original compact CM3 to actual Prym comparison

Use the chosen Theory430 compact CM3 complex structure, not the old real
metric or original punctured arrangement. The exact matrix V in the root's
CM-carrier output identifies its integral lattice with O^2, O=Z[zeta6].
The positively phased arc marking is N=[[0,1],[-1,0]]. In these arc bases,
the principal sixth-root coordinate twist E1->E_kappa preserves integral
homology and rescales its holomorphic differential by q^-1.

Let F:E_kappa^2->P be the sum of the two degree-three elliptic pullbacks.
The preceding branched-cover and restricted-polarization proof shows that F
is an isomorphism, conditional on root adjudication of that written proof.
Thus its four integral transfers C_0,0,C_0,1,C_1,0,C_1,1 are a basis of H1(P,Z),
not only four rationally independent cycles. Composing actual maps gives

    original chosen compact CM3 -> E1^2 -> E_kappa^2 -> P.

Its integral matrix in this geometric transfer basis is

    U=diag(N,N)V^-1
     =[[ 0, 1, 1, 3],
       [-1,-1, 1, 1],
       [ 0, 1, 1, 4],
       [ 0, 1, 2, 6]],       det(U)=-1.

On both (h,g)=(1,1) and (1,-2), exact integer checks give
U^t B U=E_original and S_transfer U=U S_original. Therefore this is an actual
integral comparison preserving the chosen Riemann form and complex action.
The former residual 'original rank4 to actual Prym integral map' is discharged
in this transfer basis. Coordinates in a previously fixed full Jac(C) basis
are a different residual.

For j=0,1, the original-cycle period row is the transfer row
(T_0j Omega*zeta6/q, -T_0j Omega/q,
 T_1j Omega*zeta6/q, -T_1j Omega/q) multiplied on the right by U.
The execution independently composes the same row through V^-1 in the O^2
basis and verifies interval overlap. The negative-kappa fiber uses arg(q)=pi/6,
so the complex twist is tested rather than discarded.

This proves comparison with the restricted Jacobian polarization. It does
not identify that line bundle/polarization with the source surface O(D),
although their types agree. Nor does it provide original DGR projective
coordinates, divisor-complement identification, dynamics, physical clock,
or the primitive CM15 tensor/cycle map. Those exact obligations persist.
