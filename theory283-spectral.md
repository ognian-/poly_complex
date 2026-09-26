# Theory283 — noncommuting coupling and framed spectral transport

Working proof for independent review. Retain the actual F2 regular trace
tau and L=4-x-x^-1-y-y^-1 from Theory282. Let U be ANY unitary in N(F2),
c>0, and set

    B=[[L,cU],[0,L]], Delta=B*B=[[L^2,cLU],[cU*L,L^2+c^2]].       (1)

The trace is tr2 tensor tau, with tr2=ordinary matrix trace/2. This is an
actual bounded matrix operator, not a commutative replacement of its entries.
For the concrete family U=x^m, m>=1, U does not commute with L.

## 1. Uniform native gap, determinant and heat-Mellin receiver

Write g=4-2sqrt(3)>0 and M=4+2sqrt(3). The actual inverse is

    B^-1=[[L^-1,-c L^-1 U L^-1],[0,L^-1]].

Hence ||B^-1||<=g^-1+c*g^-2 and ||B||<=M+c. Thus the spectrum of Delta
lies in the common compact positive interval
[(g^-1+c*g^-2)^-2,(M+c)^2], independently of U. This is a lower bound
on the gap, not an exact edge formula.

Factor B=diag(L,L)(1+N), N12=c L^-1 U and N^2=0. Multiplicativity of the
Fuglede-Kadison determinant and det(exp N)=exp(Re Tr N)=1 imply

    det_(tr2 tensor tau)(Delta)=det_tau(L)^2=729/64.           (2)

The determinant identities used here hold for invertibles in a finite
tracial von Neumann algebra; see de la Harpe,
[The Fuglede-Kadison determinant, Sections3 and6](https://arxiv.org/pdf/1107.1059).
All operators here are invertible, so no determinant-class limiting claim
is smuggled into (2). Equivalently the upper-unitriangular path has zero
real logarithmic trace derivative. Its zero trace uses matrix positions,
not commutativity of L and U.

Functional calculus on that common interval gives an entire
zeta_U(z)=Tr(Delta^-z), and for Re z>0 the actual heat-Mellin integral is
Gamma(z)zeta_U(z). Its residues at -n are (-1)^n Tr(Delta^n)/n!.
The heat trace is exponentially bounded. Neither an exact edge exponent
nor a finite gamma-ratio/Fox-H packet is claimed for noncommuting U.

## 2. The first scalar distinction is a mixed third moment

Put T_U=tau(L^2 U* L^2 U); cyclicity also allows the inverse order with
U and U* exchanged in this particular real symmetric correlation. Direct
block multiplication, WITHOUT commuting entries, gives

    Tr Delta =20+c^2/2,
    Tr Delta^2=668+40c^2+c^4/2,
    Tr Delta^3=26408+2004c^2+(3/2)c^2*T_U+60c^4+c^6/2.       (3)

Here tau L^2=20,tau L^4=668,tau L^6=26408, from finite free words.
For U=x^m (m>=0), exact coefficient overlap gives

    T_0=668, T_1=534, T_m=530 for m>=2.                     (4)

Proof of (4): L^2 has identity coefficient20, coefficient-8 at each of
the four length-one words, and coefficient1 at each reduced length-two
word. Conjugation by x^m retains identity, x^+-1 and x^+-2. These contribute
400+128+2=530 for every m>=1. At m=1 exactly four additional length-two
words remain within that support (Xy,XY,yx,Yx and their images); at m>=2
none do. At m=0 all words contribute 668. Capital letters mean inverses.
This is a proof for every m, not extrapolation from the bounded companion.

Thus c=1 gives third moments58949/2,58547/2,58535/2 for m=0,1,>=2.
The first two moments and determinant coincide while the third separates
the commuting and noncommuting receivers. Commuting U past L would erase
this exact difference. Equal third moments for m>=2 do NOT prove equality
of full spectral laws or higher mixed moments.

## 3. Retain the matrix frame, not just two diagonal observers

Fix the actual matrix units e_ij. The conditional expectation
E=id_M2 tensor tau sends the spectral projections of Delta to a positive
M2(C)-valued measure Sigma. E(1)=I and

    G(z)=E((z-Delta)^-1)=integral (z-lambda)^-1 dSigma(lambda).

Its matrix moments E(Delta^n) determine Sigma on the compact support:
polynomial approximation determines each finite entry measure, and
polarization recovers off-diagonal entries from positive scalar measures.
This reconstructs the framed one-operator measure, not the ambient joint
noncommutative law of L,U or an arbitrary incidence-preserving equivalence.

Already

    E(Delta)=[[20,c*tau(LU)],[c*conj(tau(LU)),20+c^2]],
    tau(L*x^m)=4 (m=0), -1 (m=1), 0 (m>=2).                (5)

The off-diagonal observer can therefore expose the coupling before the
scalar third moment. Both diagonal first moments miss it.

An exact hostile shows why the word FRAME matters. Replace U by -U.
The two operators are conjugate by diag(1,-1). This conjugation preserves
both corner projections, so their full scalar AND both diagonal corner
spectral measures agree. Their off-diagonal matrix measures change sign
and are distinct when tau(LU)!=0. Consequently even all diagonal corner
measures are insufficient to retain a fixed frame. Under a constant unitary
frame change V, the correct law is Sigma -> V*Sigma V, not equality.
No intrinsic distinction between unframed conjugate operators is claimed.

## 4. Native resolvent transport and its exact error

For nonreal z the ordinary operator Schur complement is valid:

    ((z-Delta)^-1)11 =
      [z-L^2-c^2 L U (z-L^2-c^2)^-1 U* L]^-1.             (6)

The other blocks follow by actual block elimination. Formula (6) lives
in N(F2). Conditional expectation is not multiplicative: one cannot move
E through the inverse, nor replace its conjugated resolvent by a scalar
average. Equation (3) is a cheap exact hostile to such a substitution.

For a supplied finite connected four-regular graph and a unitary/permutation
U preserving the constant line, L and U preserve its orthogonal complement.
The same triangular factorization there gives
pdet Delta=c^2(pdet L)^4 and one constant zero mode. This is an exact finite
identity, not a new approximation theorem for arbitrary group towers.

The companion checks ordered group words, the finite Schur formula and
framing controls. Infinite functional calculus, determinant multiplicativity
and matrix-measure reconstruction remain the displayed written argument.
automatic_promotions=0. Next: mixed inserted moments and genuinely supplied
incidence/frame intertwiners, rather than value-only spectral identifications.
