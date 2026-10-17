# Theory430: actual original lattice, CM3 curve maps, and the CM15 boundary

Candidate derivation awaiting independent review. Exact arithmetic is in
`cm-carrier-probe-output-v1.json`, `cm3-curve-maps-output-v1.json` and
`c49-cm3-map-probe-output-v1.json`. These are new chosen Hodge structures on
the original lattice, not an assertion that an unspecified original metric
already supplied one. No formal or native-execution authority is claimed.

## Original lattice and a geometric marking

Theory429 supplies the literal quaternion action and its integral positive
Riemann form E for the direction i+j+k. The integral matrix V now satisfies
det(V)=-1 and V^-1 C V=diag(Q,Q), where C^2=-3I and
Q=[[-1,-2],[2,1]]. Thus the complex structure J=C/sqrt(3) on the original
rank-four torus is integrally isomorphic to (C/O)^2, O=Z[omega],
omega=(1+i sqrt(3))/2. This improves the earlier isogeny statement for this
particular direction. The transported polarization has type (1,6), not the
product principal polarization. The new complex orientation is opposite to
the old real-coordinate orientation. The affine shift T=(1/6,...,1/6)
identifies the original 81 punctures T+A[3] with A[3] after x -> U(x-T),
U=V^-1. The integral/history lane checks all 84 H3 coordinates, residues and
Q8 action squares, and retains the old metric by transport rather than
equating it with the new polarization metric.

Fix the actual elliptic curve E3: y^2=x^3-1 and differential dx/(2y).
Its positively phased period is

    Omega = B(1/6,1/2)/3 = Gamma(1/6)Gamma(1/2)/(3Gamma(2/3)).

The analytic lane independently derives the unit-circle arc period using the
Euler sine integral and reflection formula: the cycle delta0 over the arc
1 -> exp(2pi i/3) has period Omega*omega, and delta1=rho(delta0) has period
-Omega, with rho(x,y)=(exp(2pi i/3)x,y). Their oriented intersection is +1.
The integral basis (Omega,Omega*omega) therefore changes to (delta0,delta1)
by N=[[0,1],[-1,0]]. Multiplication by omega on E3 is the actual automorphism
(x,y) -> (exp(4pi i/3)x,-y). This fixes branch, differential scale, orientation
and the analytic-to-integral marking, rather than inferring them from a
complex torus isomorphism alone.

Let C15: v^2=u^15-1. The map f(u,v)=(u^5,v) to E3 has degree 5,
ramified with index 5 at (0,i), (0,-i) and infinity. Riemann–Hurwitz gives
2*7-2=3*(5-1), consistent with the source genus. On C15 take gamma_i,
i=0,...,13, to be the lifted consecutive unit-circle arcs, transported by
tau(u,v)=(exp(2pi i/15)u,v). The fifteenth is minus their sum. The standard
oriented branch-arc intersection has +1 just above the diagonal and -1
below; its determinant is 1. The same arc construction for E3 gives delta0,
delta1. The actual pushforward P has columns repeating (1,0), (0,1), (-1,-1).
This follows by applying u -> u^5 to each arc, with the chosen y branch;
tau equivariance then determines all columns. The transfer is

    T_f = E15^-1 P^t E3,
    P T_f = 5I,  T_f P = sum_{j=0}^4 tau^(3j),
    T_f^t E15 T_f = 5E3.

All matrices and Smith forms are checked exactly. T_f is primitive. The
original-to-Jac(C15) H1 maps are T_f N U_1 and T_f N U_2, where U_i are the
two two-row blocks of U. They arise from the actual algebraic homomorphisms
f^* composed with the two elliptic projections of A=E3^2. The affine graph
of f is (x-u^5,y-v,v^2-u^15+1); its projective closure is the graph of the
proper curve morphism. Pullback along either projection A -> E3 gives an
actual divisor on A x C15, with the other elliptic factor free. The new
service also composes these projections with a+b*omega and c+d*omega,
reporting the integral H1 matrix, its transpose on H1 cohomology, the cup
pullback and image index. It does not identify H3 with H1, assert full Q8
equivariance, or produce any primitive CM15 component. Indeed tau^3 fixes
the image, so the primitive order-15 projector annihilates it.

## A different C49 factor and a common geometric correspondence

Use the inherited actual C49 equations

    w^2=(v^2+1)(v^2+9),
    16vt=(v^2+1)w-8v,
    h^2=(t+1)/v, s^3=1/t, p^3=(2t+1)/t.

Set d=(v^2+1)w-8v and R=v^4+6v^2-3. Direct reduction by the first
two equations gives (R/d)^2=(t+1)/t=p^3-1. Therefore

    f49: C49 -> E3,   (X,Y)=(p,R/d)

is a nonconstant rational map, extending uniquely to a morphism of smooth
projective curves. It factors through the actual genus-seven D7 with
function field C(v,w,p). The inherited degree [C(D7):C(t)]=24, while
[C(E3):C(t)]=6 since t=1/(X^3-2). Thus D7 -> E3 has degree 4 and
C49 -> E3 has degree 24. Its pullback of dX/(2Y) is nonzero. The Jacobian
pullback is nonzero, with norm composition [24]. This does not assert its
integral image is primitive without checking the map's factorization.

The inherited involution phi(v,w,p)=(-v,-w,p) fixes R and negates d;
on E3 it is (X,Y)->(X,-Y). Hence this factor lies in the phi-minus part.
Theory429's S8-derived D7 component is phi-plus. The new factor does not
repair that component or invalidate the non-CM E0 obstruction. It does
give a genuine algebraic map A -> E3 -> Jac(C49) for our chosen CM3 carrier.
Its literal 98-by-4 homology matrix has not yet been constructed.

There is now an actual divisor correspondence C49 x C15 over E3: normalize
and projectively close the equations p49=u15^5 and R49=v15*d49, together
with the two curve equations. In cohomology its map is f49^* f_*, nonzero
on the common elliptic factor because the two trace/pullback composites
are [24] and [5]. Denominator-zero fibres must be retained by projective
closure; the displayed affine equations alone are not a saturation proof.
This connects the two previously separate geometric sources and the actual
original carrier. It is not a primitive CM15 H1 map, a full marking
comparison, or a general Hodge-cycle construction.

## The CM15 tensor question and a doubled carrier

Let Gal(Q(zeta15)/Q)=C2 x C4, with elements 11^a 7^b. For the CM type
Phi={1,2,4,7}, put h=2*1_Phi-1. With chi3=(-1)^a,
chi15=(-1)^(a+b), h5(b)=(1,1,-1,-1), h5'(b)=(-1,1,1,-1), exact arithmetic gives

    2h=chi3+chi15+h5+h5',
    2mu15=mu3+mu_minus15+mu5+mu5'-1.

The integral lattice of all Galois translates of the C3 and C5 infinity
types, with Tate character, has rank 4. Adding the imaginary quadratic
minus15 type raises it to 5, but mu15 remains absent: adjoining mu15 has
index 2, whereas 2mu15 is already present. This is an infinity-type lattice
obstruction in this particular tensor language. It is stronger than a
rational span comparison, but does not identify a geometric tensor, produce
a cycle, or prove a statement about arbitrary CM motives. The displayed
identity suggests a squared-character construction and a quadratic-lift
problem; it does not remove that problem automatically.

The single Hamilton quaternion algebra cannot contain Q(sqrt(-15)). A
primitive rational solution of x^2+y^2+z^2=15w^2 would, for odd w, give 7
as a sum of three squares modulo 8, impossible; for even w, modulo 4 forces
all x,y,z even, contradicting primitivity. This also agrees with Voight's
quadratic embedding criterion: Hamilton is ramified at 2 and infinity,
whereas the minus15 quadratic field splits at 2. This source mechanism is
classical; the exact receiver obstruction is independently elementary.

Two copies of the actual original rank-four lattice admit

    C_d=[[0,-15I],[I,0]], E_d=[[0,G],[-G,0]], G=sum_{q in Q8} q^t q.

Then C_d^2=-15I, E_d C_d=diag(G,15G)>0, and diagonal Q8 commutes with
C_d and preserves E_d. This is a polarized abelian fourfold whose underlying
complex torus is (C/(Z+i sqrt(15)Z))^4. The elliptic endomorphism order has
discriminant -60, not -15. Its class polynomial is
j^2-37018076625j+153173312762625. An actual curve over Q(j) is
y^2=x^3-3k*x-2k, k=j/(j-1728); exact arithmetic verifies its j-invariant
and nonsingularity. Choose the large real root for tau=i sqrt(15): among
the two reduced primitive quadratic forms of discriminant -60, (1,0,15)
gives q=exp(-2pi sqrt(15)), hence j about exp(2pi sqrt(15))>10^10;
(3,0,5) gives the other, small positive root. The usual convergent
j=q^-1+744+196884q+... separates them; no numerical precision is used to
equate the two distinct orders.

The new complex structure mixes the two factors. It does not preserve the
tangent planes of the deleted subtori in the old product U x U. Thus the
compact doubled carrier is available; that old punctured product is not
thereby a complex open subvariety. Any replacement deleted locus and its
topology require their own comparison. These guards and the seven consumer
tests in the accepted CM15 supplement must persist into Theory431.
