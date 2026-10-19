# A primitive class certificate for the actual moving octic surface

This is a new receiver-local derivation awaiting independent mathematical review.
It uses the actual degree-six isogeny, degree-sixteen curve maps, and effective
degree-896 surface constructed in Theory418. It does not identify its class with
either of the two prescribed original24 columns.

## The cylinder map and its pairing

Let C={f=0} and C'={g=0} be smooth plane curves of the same degree d over C.
The separated hypersurface X={f(x)+g(y)=0} in P5 is smooth: a singular point
would have both sets of partial derivatives zero, which smoothness of the
two plane curves and Euler's identity exclude. The two coordinate planes
meet X in disjoint copies of C and C'.

Blow up those curves in X, obtaining q:Xtilde->X. Transversality of X with
each coordinate plane identifies Xtilde with the inverse image of X in

    Bl_(P2 disjoint P2)(P5) = P_lines(O(-1,0) plus O(0,-1))
                          -> P2 x P2.

In local trivializations its equation is lambda^d f + mu^d g=0.
Let B=C x C' and let D be the full P1 bundle over B in this inverse image;
write pi:D->B and i:D->Xtilde. This D is a smooth divisor. The differential
in the two base normal directions has coefficients lambda^d,mu^d, which
never vanish together. With a,b the two hyperplane classes on B and
H=c1(O_P(1)), the normal sequence is therefore

    0 -> N_(D/Xtilde) -> pi*(O_B(d,0) plus O_B(0,d))
                       -> O_D(dH) -> 0,
    c1(N_(D/Xtilde)) = d(a+b-H),     pi_*c1(N_(D/Xtilde))=-d.

The proper cylinder correspondence defines

    J(alpha)=q_* i_* pi*alpha : H2(B,Q) -> H4(X,Q).

Restrict to M=H1(C,Q) tensor H1(C',Q). For alpha in M, i_*pi*alpha
is orthogonal to every exceptional H4 summand of q. Indeed the codimension
three blowup formula gives two such summands at each curve, represented by
j_*p*H2(C) and j_*(xi p*H0(C)), and likewise for C'. The intersection
of D with either exceptional divisor is a section B of pi. Restricting
the degree-two factors to this section gives a linear combination of a,b.
Its product with alpha is zero because a mixed H1 tensor class multiplied
by a divisor from either curve vanishes. These intersections are transverse:
in the chart mu=1, the two relevant local equations are f=0 and lambda=0.

The exceptional summands are orthogonal to q*H4(X), their pairing is
nondegenerate, and q has degree one. Consequently

    q*J(alpha)=i_*pi*alpha  for alpha in M.

Self-intersection and the projective-bundle formula now give, for alpha,beta
in M,

    integral_X J(alpha) J(beta)
      = integral_D pi*(alpha beta) c1(N_(D/Xtilde))
      = -d integral_B alpha beta.                       (1)

The mixed pairing on B is nondegenerate, so J is injective on M.
Also J(alpha)h²=integral_B alpha(a+b)=0. Since H6(X,Q) is generated
by h³ by weak Lefschetz and duality, J(alpha) is primitive.

This is a rational cohomology statement proved with actual correspondences.
It is not an equality of Chow endomorphisms, nor a claim that every Hodge
class of X lies in this cylinder image. The underlying algebraic cycle
pushforward is defined for divisors, so algebraic inputs give algebraic outputs.

## Application to the actual degree-896 construction

Use the smooth native octic curves

    C_s: x0^8+x1^8-x2^8+s x0^4 x1^4=0,
    C_t: x3^8+x4^8-x5^8+t x3^4 x4^4=0.

The Theory418 base and its actual elliptic isogeny alpha:E_s->E_t have
degree six and the specified origin rigidification. The two actual maps
f_s:C_s->E_s and f_t:C_t->E_t have degree sixteen. The effective divisor

    Z={(p,q): alpha f_s(p)=f_t(q)} on C_s x C_t

is the pullback of the elliptic origin under a surjective morphism.
Thus Z²=0. Its projection degrees to C_s,C_t are respectively16,96.
Choose the actual parameter-independent points p_s=p_t=[1:0:1], and put

    A={p_s} x C_t, B=C_s x {p_t},
    gamma=[Z]-96[A]-16[B].

This is an integral divisor class with zero two factor components and

    gamma²=-2*96*16=-3072.

Let S_Z be the exact ruled image already given by saturated equations in
Theory418, and let K_s,K_t be the cones joining p_s to C_t and C_s to p_t.
Their actual ideals are respectively

    (x1,x0-x2,g_t(x3,x4,x5)),
    (x4,x3-x5,f_s(x0,x1,x2)).

Each cone has degree eight. Proper pushforward along the cylinder sends
Z to S_Z with multiplicity one on each component: away from the coordinate
planes, the target recovers the pair of source points. Therefore the explicit
signed integral cycle

    Xi = [S_Z]-96[K_s]-16[K_t]

has degree896-96*8-16*8=0, primitive class J(gamma), and by (1)

    [Xi]² = 24576 > 0.                                 (2)

This proves a nonzero algebraic primitive class for the actual moving
construction on its retained smooth base. It does not assert that S_Z itself
has this primitive part: the individual cone classes need not be multiples
of h². Nor does it identify Xi or its finite-group projections with the two
specified old rational classes. That sharper comparison remains the successor
test; known relative existence is retained.

## Source mechanism, comparison and controls

The proof implements the regular-embedding self-intersection, projection and
projective-bundle mechanisms, together with the smooth-center blowup
decomposition. Primary anchors: Stacks Project, tags 0FVA (blowup formula),
0FFC (proper projection formula), 02U4 (Chern-class intersection); Shioda–Katsura,
On Fermat varieties (1979), section1, gives the classical surrounding
blowup/quotient construction. This derivation checks our separated two-curve
receiver directly and does not import Fermat-only hypotheses to moving fibres.

Duque Franco–Villaflor Loyola, Periods of join algebraic cycles, Theorem1.2,
concerns joins of algebraic cycles in even-dimensional factors. The present
input is a correspondence divisor on a product of odd-dimensional factors;
that theorem is not directly applicable. Its factor/period distinction was
a useful hostile source check, not proof of (1). No novelty priority is claimed.

The companion checks the source normal syzygy, projective-bundle pushforward,
mixed Kunneth sign and nondegeneracy on changed degrees/genera, and the actual
projection/degree arithmetic. A finite computation does not prove smoothness
or that arbitrary supplied integers arise from these maps; those are the
explicit geometric inputs above and in Theory418.

Reject unequal degrees, singular curve inputs, arbitrary uncalibrated graph
data, replacement of degree-one direct pushforward by the ambient degree64,
and treating the individual cone classes as ambient without a proof.
