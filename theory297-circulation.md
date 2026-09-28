# Integral native-cell elimination and spectral response

The inputs are the actual addressed square and Tamari pentagon carriers
from Theory293, with their two forward histories and one declared comparison
disk. They are not arbitrary test matrices. The earlier native directed
path declarations remain the authority for histories; the following operation
acts on their integral cellular chains, not directly on directed paths.

Apply the Theory296 unit cancellation to the first entry of d1. Its value
is-1. The transformed d2 has first entry0 by d1 d2=0, so the reduced
complex is integral in degrees0,1,2. The reduced comparison-boundary cycle
has an actual face filler and lifting it reconstructs the original signed
boundary. Thus this application exercises the adjacent-degree compatibility,
not merely a standalone invertible matrix.

With T,R the exact integral changes of bases, retain

    G1=T^t T, G0=R^(-t)R^(-1), u=R d1 T, v=T^(-1)d2.

Then the complete1-Laplacian is

    L'=G1^(-1)u^t G0 u+v v^t G1=T^(-1)L T.

The equality is checked over Q. Retained/cancelled cross metrics cannot be
discarded. Write L'=[[a,B],[C,D]]. Its compressed response is

    R(z)=zI-D-CB/(z-a),
    det(zI-L)=(z-a)det R(z).

This is an identity of rational functions and, after cancellation, a
polynomial identity. The displayed inverse formula is only pointwise valid
at z!=a; a response pole is not automatically an eigenvalue. It is a
lossless finite spectral residual, not a constant reduced Laplacian.

For the filled square, the edge spectrum is{2,2,4,4}; for the filled
pentagon it is{(5-sqrt5)/2 twice,(5+sqrt5)/2 twice,5}. These give actual
positive spectral traces of named cellular Laplacians, with no inferred
group-von-Neumann or tube-algebra receiver. In particular the square has

    h1(t)=2 exp(-2t)+2 exp(-4t),
    Mellin(h1)(s)=Gamma(s)[2*2^(-s)+2*4^(-s)], Re(s)>0.

The integral converges by the positive gap2 and finite heat mass4; this is
an elementary instance of the existing Gamma/Fox-H Mellin receiver. Its
determinant is64, its kernel dimension0. The unfilled boundary square has
one zero edge mode; adding the native comparison disk moves it to eigenvalue4.
The difference of heat traces is exp(-4t)-1. Thus the same native filler
that kills H1 leaves a measurable nonzero-frequency spectral signature.
After zero-mode subtraction, the added positive contribution is exp(-4t).

These formulas do not say a chain contraction preserves native paths or
that a scalar trace identifies the entire incidence system. The RDIC chart
retains full operator and chain-leakage data. No new AC mechanism or
group/tube identification follows; those remain precise receiver debts.
