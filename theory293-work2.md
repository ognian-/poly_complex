# Theory293 — an explicit integral admissible filler for twice the native hexagon

Advisory written construction at baseline
`1b1ef28e29de58fc6d965c86274361dd31107352`; root adjudicates.
`automatic_promotions=0`. The actual smooth native surface is the six-chart
blowup X=Bl_(p_x,p_y,p_z) P2 proved in Theory292. We retain its native edge
inclusions, primitive parameters, and incidence signs. This construction
uses no new source theorem and no rationalization.

## 1. Convention and the literal target

Write Gamma_D(f) for the graph of a nonzero rational function on the actual
curve D, closed in X times square, where square=P1 minus {1}. In particular
Gamma_D(1)=0, whereas Gamma_D(-1) is NOT zero. All two-chains below are
integral cycles in the normalized cubical complex, with

    partial = face_1^0 - face_1^infinity
                         - face_2^0 + face_2^infinity.

The original literal chain, rather than its divisor-function image, is

    Z = Gamma_Ez(x/y) - Gamma_Dy(z/x) + Gamma_Dz(y/x)
                         - Gamma_Ey(x/z) + Gamma_Dx(z/y) + Gamma_Ex(y/z).

Directional ratios on exceptional curves have their native blowup meaning.
Inverting a function is NOT a literal change of sign in this formula.

## 2. Three admissible surface graphs

Set W={x+y+z=0}, L_xy={x+y=0}, L_yz={y+z=0}, L_zx={z+x=0}, always taking
strict transforms. Define A_xy to be the unique irreducible closure dominating
X of the rational graph

    (f,g)=((x+y)/(x+y+z), x/y).

Define A_yz and A_zx by cyclically permuting x,y,z. The full nonempty
codimension-one faces of A_xy are

    face_1^0        = Gamma_Ez(x/y) + Gamma_Lxy(-1),
    face_1^infinity = Gamma_W(x/y),
    face_2^0        = Gamma_Dx(y/(y+z)),
    face_2^infinity = Gamma_Dy(x/(x+z)).                 (1)

All multiplicities are one. In fact
div(f)=E_z+L_xy-W and div(g)=D_x+E_y-D_y-E_x. They have no common component.
On E_y and E_x the restriction f=1 is excluded from the cube, not counted as
a zero constant or discarded by a relation. The only new indeterminacy of f
is P_xy=[1:-1:0], where g=-1 is regular. In local coordinates w=x+y,z, blowing
up w=z=0 makes f=w/(w+z) vary along the exceptional P1 and leaves g=-1.
That graph fibre is the curve {P_xy} times square times {-1}; its intersections
with the first faces are points, already lying on the closures in (1).
It produces no additional one-dimensional boundary component. The original
indeterminacy of x/y at p_z is resolved by the NATIVE exceptional E_z.
The cyclic statements have the same properties. We never take all components
of unsaturated graph equations as the chain.

These are genuine admissible codimension-two cycles: each graph is an
irreducible surface not contained in a face; single faces in (1) have dimension
one. A double face projects into the finite intersections of the distinct
coordinate divisors or the finite indeterminacy set. Fixing both cube
coordinates leaves at most one point of the graph over each base point.
Thus double faces have dimension at most zero. This checks the closure,
including its exceptional graph fibres, rather than only its generic graph.

Put A=A_xy+A_yz+A_zx. Its exceptional terms are
Gamma_Ez(x/y)+Gamma_Ex(y/z)+Gamma_Ey(z/x). Its strict coordinate terms are

    D_x: Gamma(z/(y+z)) - Gamma(y/(y+z)),
    D_y: Gamma(x/(x+z)) - Gamma(z/(x+z)),
    D_z: Gamma(y/(x+y)) - Gamma(x/(x+y)).                (2)

The remaining terms are +sum_L Gamma_L(-1) and
-Gamma_W(x/y)-Gamma_W(y/z)-Gamma_W(z/x).

## 3. Actual multiplication chains, with every vertical face retained

For any of the smooth rational curves D used here and the indicated nonzero
rational functions f,g, neither identically 1, define C_D(f,g) as the unique
irreducible closure of

    (p,t) |-> (i_D(p),t,(t-f(p))*(t-g(p))/((t-f(p)*g(p))*(t-1))) .   (3)

The rational second coordinate is not identically 1 because
(f-1)(g-1) is nonzero. If f=F1/F0,g=G1/G0 in local primitive homogeneous
coordinates and t=[T:U], its numerator and denominator are

    N=(T F0-U F1)(T G0-U G1),
    D=(T F0 G0-U F1 G1)(T-U).                         (4)

N is primitive over the local DVR at every point p. Therefore the graph
closure has no whole square-squared fibre over p. If m=ord_p(f), n=ord_p(g),
the FULL face lists, before normalization, are

    face_1^0 = sum_p (max(m,0)+max(n,0)) [i_D(p)] times square,
    face_1^infinity = sum_p (max(-m,0)+max(-n,0)) [i_D(p)] times square,
    face_2^0 = Gamma_D(f)+Gamma_D(g),
    face_2^infinity = Gamma_D(fg)
       + sum_p min(max(m,0)+max(n,0),max(-m,0)+max(-n,0))
                                      [i_D(p)] times square.       (5)

The t=1 component is excluded. The last vertical coefficient is nonzero
precisely at opposite zero/pole orders and is their minimum. It comes from
the common local factor of F0G0 and F1G1. In the first two formulas the
factor (1-y) is excluded and the displayed orders remain. All these vertical
components are genuine degenerate cycles; they are retained in (5) before
passing to the normalized complex. Horizontal faces counted twice when
f=g retain their multiplicity two. If fg=1 its graph is excluded.

Each single face has dimension one. The double faces occur only over the
finite zero/pole sets of f,g (including cancellation points); fixing both
cube coordinates there gives finitely many points. Thus (3) is admissible,
including opposite zero/pole cases. Its normalized boundary is

    partial C_D(f,g)=Gamma_D(fg)-Gamma_D(f)-Gamma_D(g).               (6)

Define I_D(q)=C_D(q,q^-1), so partial I_D(q)=-Gamma_D(q)-Gamma_D(q^-1).
For the three ordered pairs (a_D,b_D) in (2), put

    Q_D=C_D(a_D,b_D^-1)-C_D(b_D,b_D^-1),
    Q=Q_Dx+Q_Dy+Q_Dz.

Then partial Q_D=Gamma_D(a_D/b_D)-Gamma_D(a_D)+Gamma_D(b_D).
This includes all inverse-comparison signs explicitly.

On W put r1=x/y, r2=y/z, r3=z/x and

    V=C_W(r1,r2)+C_W(r1*r2,r3).

Since r1*r2*r3=1, partial V=-sum_i Gamma_W(ri), literally, by (6).
Finally put

    J=I_Dy(z/x)+I_Ey(x/z),
    B=A+Q-V+J.                                          (7)

The signs in (2), (6) now give the EXACT normalized-chain identity

    partial B=Z+Gamma_Lxy(-1)+Gamma_Lyz(-1)+Gamma_Lzx(-1).            (8)

In particular the exceptional E_y inverse correction is present; replacing
Gamma(q^-1) by -Gamma(q) without J would be an incorrect literal identity.

## 4. Explicit integral filler and scope

For any of the three actual diagonal lines, (3) gives the particularly simple
admissible chain C_L(-1,-1), with second coordinate (t+1)^2/(t-1)^2 and

    partial C_L(-1,-1)=-2 Gamma_L(-1).                 (9)

Its first faces are excluded at value 1 and its second-infinity face t=1
is excluded; no vertical faces occur. Consequently the fully explicit chain

    F_2Z = 2(A+Q-V+J)
             +C_Lxy(-1,-1)+C_Lyz(-1,-1)+C_Lzx(-1,-1)              (10)

satisfies partial F_2Z=2Z. It uses sixteen named admissible surface-chain
occurrences (three dominating X, thirteen supported over actual curves),
with integral coefficients. No inadmissible torus-monomial graph is included.
The exact symbolic companion verifies (8)--(10) in the FREE abelian graph
group, identifying graphs only by equality of their rational functions and
deleting value 1; no divisor-function or Gersten quotient is used in that
check. The written face/dimension arguments supply admissibility authority.
The JSON additionally lists all thirteen curve-correction occurrences, their
coefficients in (10), their horizontal faces, and EVERY vertical face with
its local order and multiplicity before normalization. The table uses the
native primitive t on coordinate/exceptional edges, and t=x/y on W, where
z/y=-(t+1). Thus (10) is an exact identity in the normalized complex; an
unnormalized identity obtained by simply forgetting the vertical faces is
explicitly NOT asserted.

Thus the inherited abstract existence debt for this particular 2Z has an
explicit formula. The integral primitive Z remains nonzero by the inherited
generic-line detector. Higher-q cells, the original primitive extension, and
all 157 native Work2 seams are NOT resolved. Reopening guards are the native
blowup/edge identification, boundary orientation, coefficient characteristic
(here C, hence 2!=0), or a changed normalization convention.
