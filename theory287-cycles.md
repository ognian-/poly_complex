# Theory287 — a genuine moved relative pencil and a fixed-boundary obstruction

ADVISORY integral cubical calculation; baseline
4a719a077e991d952d7a7a534bce4a0eb481b29b, frozen design in
theory287-cycles-design.md. automatic_promotions=0. The receiver stays
P1_u x P1_y, y=t-b, with spectator b restored by product when desired.
The three surfaces are exactly the Theory286 family, not the old
inadmissible graph(ell,f), and no reverse Lambda comparison is used.

## 1. Retain both old defects

On M=P1_u x P1_y x A1_c, c=a-b, write homogeneous coordinates
u=[U0:U1], y=[Y0:Y1], s=[S0:S1], w=[W0:W1] and put
A=W0*S0-W1*S0+W1*S1. The SAME closures are

    G(d): U0*S1-d²*U1*S0=0,
          Y0*(W0-W1)+d*Y1*W1=0;
    W1(d): U1=0,
           Y0*(S0-S1)*(W0-W1)+d*Y1*W0*S1=0;
    W2(d): Y0-d*Y1=0,
           d²*U1*A-U0*W0*S1=0.                       (1)

Bbar(c)=G(c)+W1(c)+W2(c). With differential s0-sinf-w0+winf,

    partial Bbar(c)-Zbar(c)=-2D_b(c)-2D_a(c)-6V(c),   (2)

as a raw total-space one-chain. These are total-space degenerates;
V(c)={c=0,y=0} x P1_u x square. All factors of c² retain multiplicity
two on faces. In contrast the flat fibre is

    Bbar(0)=2(P0 x square²)+(Pinf x square²)+2V_s+V_w, (3)

with multiplicities 2,1 on the genuinely nonadmissible face surfaces.
Neither (2) nor (3) is altered by this work. The generic boundary is

    Z(c)=[u=0,(y-c)/y]+[u=infinity,y/(y-c)]
             +[y=c,c²/u]+[y=0,u/c²].                (4)

Its horizontal flat closure has fibre

    Zbar(0)=3(P0 x square)+(Pinf x square)
              +{y=0,z=0} x P1_u
              +{y=0,z=infinity} x P1_u.             (5)

The last two curves violate one-cube fibrewise admissibility.

## 2. Exact obstruction when the generic boundary is held fixed

Use the relative subcomplex whose integral horizontal cycles and EVERY
cube-face intersection have the expected dimension in every parameter
fibre. In particular there are no vertical components; restriction to a
fibre is defined and commutes with faces. Localizing the parameter curve
at c=0 is enough; passing to the spectator b product changes nothing.

There is NO relative admissible two-chain Brel across c=0 whose generic
boundary equals the literal Z(c) of (4), even modulo generic degenerates.
Here is the argument in the free cycle group, not just in homology.

An integral horizontal cycle is the unique closure of its generic fibre.
The relative one-chain partial Brel has no vertical irreducible component:
that would give a special-fibre dimension larger than the allowed one.
Thus a generic equality of one-chains determines equality of their
horizontal closures. Equality modulo degenerates only permits adding
closures of generic codimension-two zero-cycles on P1_u x P1_y, pulled
back along square -> point.

Every integral generic zero-cycle has closure a proper dominant integral
CURVE over the parameter curve: the surface is proper. This morphism is
quasi-finite, because a positive-dimensional fibre would be the entire
irreducible horizontal curve; it is therefore finite. Each special fibre
is a zero-cycle, possibly with multiplicity, and its product with square
is a sum of point-times-square curves. Such components cannot cancel
either P1_u-times-{z=0} or P1_u-times-{z=infinity} in (5).
Vertical corrections to the one-chain are forbidden by the relative
expected-dimension condition. Hence (5) cannot be the special fibre of
partial Brel, a contradiction.

Consequences are precisely scoped:

- A correction preserving the generic TWO-chain is impossible by uniqueness
  of horizontal closure and (3).
- A correction by three-cube boundaries that preserves the generic
  ONE-chain boundary, even modulo degenerates, is impossible by (5).
- This does NOT forbid moving the boundary, an abstract specialization on
  higher Chow homology, or the zero class (the displayed generic class
  is already zero). It is not an impossibility theorem for all moving
  lemmas. It concerns this specified literal boundary and this relative
  face-proper subcomplex on the fixed surface receiver.

## 3. Construct an actual relative family by moving the boundary explicitly

Set U=Spec C[c,1/(c+1)], which contains c=0, and define

    Bplus(c)=B(c+1),   Zplus(c)=Z(c+1).               (6)

Here B(d) means EXACTLY the three equations (1); no arbitrary zero
representative has been substituted. Over U the coordinates

    xplus=u/(c+1)²,  vplus=(y-c-1)/y

give the same product trivialization used for the original family at
d!=0. Consequently all three Bplus surfaces are flat over U and every
fibre meets every cube face properly, including c=0. The integral identity

    partial Bplus=Zplus in z²(S_U,1)                 (7)

holds throughout U. At c=0 these are the explicit noncolliding graphs
xplus=u and vplus=(y-1)/y. This moves the second distinguished section
from y=c to y=c+1 and changes the scale u/c² to u/(c+1)².
It changes the generic boundary, so does NOT contradict Section2.

## 4. A third-cube homotopy compares the OLD and NEW families

Let r=[R0:R1] be a third cube coordinate and put

    theta=r/(r-1)=R0/(R0-R1),  d=c+theta.             (8)

Theta is REGULAR on the entire square_r=P1\{1}, including r=infinity;
it is an isomorphism square_r -> A1_theta. At r=0 it is0; at infinity
it is1. Substitute d from (8) into all three equations (1) and sum
their scheme-theoretic closures. Call the resulting three-cube chain H.
Equivalently, it is the pullback of Bbar(d) under

    (u,y,c,r) -> (u,y,d=c+theta(r)).

The parameter change (c,theta)<->(d,theta) is an algebraic isomorphism,
with inverse c=d-theta and determinant1. Thus this is a flat pullback,
not a rational graph with an unexamined pole. Homogeneous equations can
be obtained by multiplying by powers of R0-R1, a unit on the cube.

H is ADMISSIBLE ON THE TOTAL SPACE M_U. To check ALL 26 nonempty cube
faces, split them into the following exhaustive cases.

- Faces not involving r are the eight nonempty s,w faces of (1) with
  an extra free theta coordinate, after the above parameter isomorphism.
  Their expected dimensions follow from Theory286's full total-space
  single/double-face calculation, including the multiplicity-two d² faces.
- Faces involving r=0 or infinity are exactly Bbar(c) or Bbar(c+1) and
  their eight nonempty s,w faces. These are admissible TOTAL-SPACE chains
  by the same calculation, translated in c. This accounts for18 faces.

For a FIXED c, the first group remains proper because theta->d is an
isomorphism and the old total-space calculation applies. Faces involving
r require fibrewise admissibility at d=c and d=c+1. Hence H is a genuine
relative chain on c!=0,-1. At c=0 its r=0 face is exactly (3), so H does
NOT lie in the relative subcomplex there. This failure is indispensable:
a relative comparison through0 preserving the old endpoint would
contradict Section2.

## 5. The exact chain homotopy, including its vertical residual

Let T_Z be the sum of the four graph families obtained from (4) by
replacing c with d=c+theta(r). It is a total-space TWO-cube chain, with
the inherited first surviving cube coordinate and then r.

Let Dhat_b, Dhat_a and Vhat be the corresponding pulled-back degenerate
families from (2). Explicitly, Vhat has d=0,y=0, arbitrary u, and one
free surviving cube coordinate, in addition to r. It is the pullback of
the codimension-two cycle {d=0,y=0} on M_d along the remaining projection,
so it is a genuine total-space degenerate, not an illicit special-fibre
face surface.

Apply the three-cube orientation

    partial=(s0-sinf)-(w0-winf)+(r0-rinf).

The complete old s,w face table pulls back term by term, and the last
pair of faces is Bbar(c)-Bbar(c+1). Therefore the RAW identity is

    partial H = Bbar(c)-Bplus(c)+T_Z
                  -2Dhat_b-2Dhat_a-6Vhat.            (9)

In particular the coefficient -6 is retained, not replaced by a new
multiplicity-one central-fibre count. Modulo genuine total-space
degenerates, (9) becomes

    Bplus-Bbar = T_Z-partial H,                       (10)
    partial T_Z = Zplus-Zbar.                        (11)

The second identity also follows from partial²=0 and (2),(7), so its
orientation is checked independently. Equations (8)-(11) provide an
EXPLICIT comparison to the old three surfaces. They exhibit a correction
by a boundary-movement chain T_Z and a three-cube boundary; they do NOT
claim correction by a three-cube boundary alone.

All of (9)-(11) exist in the total-space cubical complex over U. Over
U\{0}, they are also relative. At0, Bplus and Zplus specialize properly;
Bbar, Zbar and H do not. Thus only the moved endpoint has a literal
admissible specialization. No chain map specializing the old endpoint
has been manufactured.

## 6. Authority, sources and residual

The read-only pinned source
2311.07567v2/source/main.tex:105-112 supplies the cubical proper-face and
degenerate definition, and lines804-811 give only the one-way
Bloch-to-Lambda map. It is rational; the integral formulas here are
receiver-local calculations, not integral claims extracted from it.
Source intake followed main's frozen blind packet. The companion pins
its digest and checks the third-coordinate identities, all26 face
partitions, homogeneous substitutions, signed chain arithmetic and the
retained -6 and 2V_s+V_w coefficients.

Integrality/flatness, expected dimensions, finite horizontal zero-cycle
closures and geometric interpretation of degeneracies are separate
written proofs; they are not formalized by polynomial assertions.
There is no new regulator statement, modulus adapter, canonical
specialization of the old chains, or reverse comparison. The precise
answer is: a fixed-boundary relative correction is obstructed; an
explicitly moved-boundary relative family exists and has a concrete
total-space cubical homotopy to the old family. Reopen if the receiver,
relative subcomplex, permitted boundary movement, or desired homology
specialization changes.

