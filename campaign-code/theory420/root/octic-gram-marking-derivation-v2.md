# The curved octic marking reduces to two signs

This v2 corrects the inverse off-diagonal signs caught by the analytic reviewer; the v1 candidate is retained as history. This new receiver-local argument is submitted for independent review. It
uses the actual degree16 elliptic quotient, the degree6 isogeny alpha,
the two equation cycles of418–419, and the selected-sector degree64
transfer. Denote the constructed target cycles by C0,C1 to distinguish
them from the older marked classes A,B,C,D. They are still signed rational
combinations of the retained degree896 non-complete-intersection supports.

## Exact geometric weights

The analytic lane independently computes the Hermitian norms of the two
actual holomorphic Fermat differentials v1=dx/z² and v3=x²dx/z⁶. Its
complex beta integral and Gamma duplication give H(v1)/H(v3)=2 exactly.
For the actual d branch, d⁴−2d²+2=0 implies |d|²=sqrt(2), so
|d³|²=2sqrt(2). Consequently the two terms in

    f*omega = d v1 − d³ v3

have equal geometric norm. Distinct automorphism characters make them
orthogonal. Since f has degree16, each term has norm8 times the elliptic
norm. This is an actual cup-product normalization, rather than an arbitrary
positive form on the abstract character space.

## Cup products of the equation cycles

The mixed H1 tensor H1 component of the elliptic isogeny graph has square
−2deg(alpha)=−12. The square of its pullback to C×C is therefore
−12·16²=−3072. In the two holomorphic and two antiholomorphic character
components there are eight tensor terms. Each term pairs only with its
conjugate; the equal weights and alpha* conjugate eigenvalues with product6
give value−384 for each ordered conjugate pair.

Put Dplus=D0+iD1 and Dminus=D0−iD1. Their mutual surface pairing is−1/2,
while their self-pairings vanish. Each D0 or D1 character component has
mutual pairing−1/8 with its conjugate. Exactly four curve/surface terms
survive the actual selected projector, as enumerated in419. Thus

    (a_i,a_j)=192 delta_ij,  a_j=E[graph-pullback × D_j].

The off-diagonal terms cancel between the two conjugate surface characters.
The companion performs the complete graded tensor calculation, including
the minus sign from exchanging the middle degree-one factors. The already
proved selected transfer gives

    (C_i,C_j)=64(a_i,a_j)=12288 delta_ij.

No positivity argument alone determines the coefficient signs below.

## A finite arithmetic ambiguity instead of an arbitrary rational matrix

Let v0=A+C−D and v1=B+C+D, whose Gram matrix is96I2. Write
[C0 C1]=[v0 v1]M; existence of an invertible rational M is the419 result.
The new cup calculation yields M^t M=128I2.

Every denominator in the actual cycles Cj,A,B is a power of2: the graph
and its pushforward are integral cycles, D_j has denominator32, and the
finite diagonal projectors have power-of-two orders. Intersections of
integral cycles on the smooth projective fourfold are integers. Since

    M_0j=(Cj,A)/32,  M_1j=(Cj,B)/32,

all entries of M lie in Z[1/2]. This stronger coefficient statement is
essential: a rational norm equation alone has infinitely many solutions.

If u,v are dyadic and u²+v²=128, then x=u/8,y=v/8 are dyadic with
x²+y²=2. Write x=n/2^k,y=m/2^k with a common denominator of minimal
nonnegative exponent. If k>0, n²+m²=2^(2k+1) is divisible by4, forcing
both n,m even, a contradiction. Hence x,y are integers and both are±1.
Every column of M therefore has entries±8, and orthogonality leaves eight
signed Hadamard matrices.

The actual automorphism rho_q:x2→zeta8*x2 reduces this to four. It sends
(A,B,C,D) to (B,−A,D,−C), hence v0→v1 and v1→−v0. Its lift on the
surface is C→zeta8*C. Literal substitution in the64 line coefficients
gives D0→D1 and D1→−D0. Equivariance of the correspondence gives the same
action on C0,C1. Thus M commutes with [[0,−1],[1,0]], and necessarily

    M=8[[epsilon,−eta],[eta,epsilon]], epsilon,eta in{±1}.
    v0=(epsilon*C0-eta*C1)/16,
    v1=(eta*C0+epsilon*C1)/16.

This is a proved finite reconstruction alternative with an exact denominator
bound for these two named classes, conditional only on selecting the two
remaining signs. They are the signs of (C0,A)=256epsilon and
(C0,B)=256eta. The next calculation can therefore target two oriented
intersections or two certified normalized periods, without searching for an
arbitrary rational matrix. The four alternatives are retained distinctly;
none is selected by convention or numerical plausibility.

This does not finish the prescribed marking, the original24 integral/Pham
comparison, special-fiber extension, or a general degree/precision theorem.
It does not assert that every candidate is the requested marked cycle.
