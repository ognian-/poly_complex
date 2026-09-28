# Integral elementary cancellation with a lossless spectral remainder

Let a finite free Z-chain complex have a boundary block

    D_k = [[a,b],[c,E]],              a=+1 or -1.

Define T=[[1,-a^-1 b],[0,1]], R=[[1,0],[-ca^-1,1]]. Both
are integral unimodular, and R D_k T=diag(a,E-ca^-1 b).
The adjacent chain identities force the isolated row of T^-1 D_(k+1)
and isolated column of D_(k-1) R^-1 to vanish. Delete this two-term unit
pair. This is an INTEGRAL strong deformation retract, not rational row
reduction. In the two affected degrees its maps in original coordinates are

    i_k=[-a^-1 b;1], p_k=[0,1],
    i_(k-1)=[0;1], p_(k-1)=[-ca^-1,1],
    h_(k-1)=[[a^-1,0],[0,0]].

Direct multiplication gives pi=1, 1-ip=dh+hd, hi=ph=h²=0,
and the chain-map identities. With an actual cycle z and a reduced filler
w satisfying dbar w=pz, the integral lifted filler is iw+hz:
d(iw+hz)=ipz+(1-ip)z=z. The construction retains every integer coefficient
and can concatenate finite cancellation histories. It does not create a
directed Work2 pasting or a legal AC move sequence; those need their own
native expansion.

## Why the spectral residual must survive

With positive metrics G_k,G_(k-1), the new full metrics are
T^t G_k T and (R^-1)^t G_(k-1) R^-1. Along with the cancelled pair and
the cross blocks they reconstruct the full adjoints, Laplacians and spectra
exactly. Discarding the pair is a homological equivalence, not an isospectral
equivalence. Even D=[[1,2],[3,7]], G=1, has D^tD trace63 and determinant1,
whereas treating its two diagonal unit factors as orthonormal gives trace2.
The metric cross blocks are indispensable. A pivot2 is deliberately rejected:
the complex Z --2--> Z has surviving Z/2, despite a rational contraction.

This gives an actual useful elimination with retained spectral memory,
stronger than merely renaming bases. No integer lattice is inferred from
a real Gram matrix. No geometric Ricci-flow or directed nonreachability
theorem follows.

## A matched finite/Gamma Mellin receiver

There is now one literal analytic receiver combining both previous sectors:
the orthogonal direct sum of a finite positive spectral space and the
independent-Gamma multiplication operator of Theory295. Choose positive
finite weights w_j, eigenvalues lambda_j>=gamma>0, and the exact Gamma
probability measure and multiplier from that theorem. Its positive trace is

    h(t)=sum_j w_j exp(-lambda_j t)+h_Gamma(t).

Arbitrary positive weights define a positive trace on the finite commutative
spectral algebra and its direct sum with the Gamma multiplication algebra.
They are not asserted to be the ordinary Hilbert-space trace multiplicities.

For 0<Re z<min(r,r+epsilon), Tonelli/Fubini gives its Mellin transform
Gamma(z) sum_j w_j lambda_j^-z + M_Gamma(z). Zero modes, if present,
must be subtracted first. Under Theory295's compact contour-box guards,

    |h(t)-P_epsilon(t)| <= C t^(-r-d) + W exp(-gamma t), t>=1,
    W=sum_j w_j.

The exact collision expression P_0 retains the logarithmic term. This is
an actual matched direct-sum positive-trace model, not a resemblance of
formulas. It has no automatic group, tube-algebra or subfactor realization.
If gamma tends to zero or the compact contour guards fail, the uniform
estimate is not licensed. The infinite Gamma component remains separate
from the finite integral chain lattice; direct sum does not identify them.
