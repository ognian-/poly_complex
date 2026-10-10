# Actual affine threefold, full95 integral periods and all projective flats

Author advisory, automatic_promotions=0. The prospective question, primary
source pins, root release and independent expected goals precede construction.
The current metadata arm is prospective retrieval evidence only.

## 1. Literal equations and root field guards

Use the actual80 monic0/1polynomials P_v and all569complex roots defined in
continuous-Q-full95-proof-v1.md. They are distinct, nonzero, separable, and none
is1. Put A={0}union{allroots}, |A|=570. The smooth irreducible affine threefold is

    V=Spec Q[x,y,z, (x*y*z*(1-x-y-z)*product_v P_v(x))^-1].

OverC it is the complement of the570parallel planes x=a and the three planes
y=0,z=0,w=1-x-y-z=0. The equations and localization are literal and effective;
this affine open is not proper. Set u1=(2pi i)^-1dlogy, u2=(2pi i)^-1dlogz,
u3=(2pi i)^-1dlogw, and e_a=(2pi i)^-1dlog(x-a). These are closed integral
singular cohomology classes, via winding numbers of the indicated nonvanishing
functions. Their algebraic differential representatives carry the written2pi i
normalization; an unnormalized complex form does not have unit integral periods.

## 2. Integral deletion/residue proof, including absence of lower relations

We use the integral localization/Gysin sequence for removing a smooth complex
divisor and its positively oriented normal-circle residue. This is an imported
standard topological foundation, distinct from Chow localization. The elementary
projection formula says i_*i^*alpha=alpha cup i_*1. A principal divisor has
trivial normal defining line and i_*1=0. Thus, whenever restriction to that
divisor is surjective in cohomology, all its Gysin maps arezero. The resulting
short exact residue sequences are sequences of free abelian groups in the
examples below; no rationalization or extension splitting by division occurs.

First, for c!=0 define

    B_c={(y,z,w)in(C*)3:y+z+w=c}.

Start with(C*)2 incoordinatesy,z and remove the smooth divisor y+z=c. That
divisor is C minus{0,c}; its H1 has the integral basis dlogy,dlog(c-y), obtained
by its two positive small meridians. Restriction of dlogy,dlogz from(C*)2 is
therefore surjective. The principal-divisor argument makes its Gysin mapszero.
The residue of dlog(c-y-z) is1, and residues of its products with dlogy,dlogz
supply the missing two degree-two basis elements. Hence B_c has free ranks
1,3,3 in degrees0,1,2, vanishes above2, and its ring is the exterior algebra on
the three displayed coordinate log classes truncated above2. In degree2 the
three independent products can also be tested by the oriented small tori about
the three pairwise intersections of the affine lines y=0,z=0,w=0. Each third
coordinate equals c plus a small perturbation and has windingzero.

Now start with W=(C*)3 incoordinatesy,z,w; x=1-y-z-w is just an affine linear
function on W. Remove, successively, the mutually disjoint smooth principal
divisors D_a={x=a}, a inA. Each D_a is precisely B_(1-a), and1-a!=0. The
three coordinate log classes restrict surjectively to its integral cohomology.
Every previously removed root class e_b restricts tozero because x-b=a-b is
constant and nonzero on D_a. Thus every Gysin map at every deletion iszero,
and residue e_a times a coordinate product supplies allnewclasses. Induction
proves the complete integral ring

    H*(V;Z) = [ (Z plus directsum_(a inA) Z e_a)
                 tensor exterior_Z(u1,u2,u3) ] in degrees atmost3,
    e_a e_b=0 foralla,b; allproducts oftotaldegree>3arezero.

For distincta,b, the first relation is also a pullback from the twice-punctured
x-line, whose H2 iszero; squares vanish because these classes pull back from
S1. The torus squares vanish for the same reason. There are no additional
relations belowdegree4 because the residue sequences supply exactly the basis

    u_I, |I|=d; e_a u_I, |I|=d-1,

with ranks1/573/1713/1711. The deletion induction also proves vanishing above3.
This gives an integral proof for this literal arrangement, without confusing
normal dependence of parallel affine planes with the central-arrangement
Orlik–Solomon convention.

## 3. Literal integral torus periods and primitivefull95 marking

For every permitted rootbasis element e_a u_I, let the coordinates indexed by
I tend tozero, set x=a, and choose the remaining coordinate values nonzero
with sum1-a. If two coordinates are prescribedzero, the remaining one is1-a;
if one iszero use two equal values(1-a)/2; if none iszero use three equal
values(1-a)/3. These are literal points of the indicated intersection flat.
Use x-a and those |I|coordinate functions as independent local normal
coordinates. Put each equal to a sufficiently small positive radius times
exp(2pi i t), ordered as(x-a)first and increasing coordinate axes thereafter.
The remaining coordinates are constant except the one determined by the
sum equation. Choose radii less than1/100of the finite relevant distances to
all other removed hyperplanes and the nonzero remaining coordinates.

These are actual oriented compact tori inV. Each named normal function has
winding+1, while every other root or remaining-coordinate function has a
nonvanishing logarithm on its filled polydisk and windingzero. Therefore the
period of every same-degree basis form on its matching torus isone and every
other basis period iszero. For the torus-only basis use coordinate flats near
x=1, with small nonzero complementary coordinates, so the x-coordinate avoids
allrootplanes. The same construction gives the matching unit periods. For
degree3 the torus-only intersection is exactly(y,z,w)=(0,0,0),x=1, which is
allowed precisely because no a is1. Winding numbers prove these periods
exactly; no floating quadrature or small-radius limit is used.

Define the full95pullback candidate from the marked source cohomology by

    xi0 -> e0; xi1 -> u1; xi2 ->u2; xi3 ->u3;
    xi_I -> the increasing exterior product;
    beta_v -> sum_(a rootofP_v) e_a u1u2.

The last class has the explicit Q-defined algebraic logarithmic representative

    (2pi i)^-3 dlog(P_v(x)) wedge dlogy wedge dlogz.

The disjoint root sets give the exact complete marked assignment. The written
ring presentation verifies every product, including the zero higher products.
Pick the corresponding coordinate torus for each coordinate class and the
first retained root torus(x-a,y,z)for each beta_v. The95period matrix is the
identity in degrees1/4/6/84, with determinantone. Thus every95class is
integrally independent and their embedded image is primitive. This supplies
actual form evaluations for this newVreceiver. It does not evaluate the
separate84Fermat/Pochhammer character periods or their resonant extensions.

## 4. Every projective flat, including infinity

Compactify the ambient product U=(C minusA)times(C*)3 inP4 with homogeneous
coordinates[X:Y:Z:W:T]. Its arrangement consists of

    X-aT=0(a inA); Y=0; Z=0; W=0; T=0.

The section is L={X+Y+Z+W-T=0}. Its affine complement is the exactV above.
We classify every nonempty projective flat, including the ambient flat.
Writing J as a subset of{Y,Z,W}, there are only three disjoint types:

1. No root equation: any subset of{Y,Z,W,T}iszero. There are16flats.
2. Exactlyone root equation, noTconstraint: X=aT and the coordinates inJarezero.
   There are570times8=4560flats.
3. Atleasttwo distinctroot equations, orone root plusT=0: X=T=0 and the
   coordinates inJarezero. Nonemptiness requires|J|<=2, giving7flats.

Additionalroot equations in type3are redundant; J ofsize3there is the empty
projective intersection. This classification follows directly by subtracting
X-aT andX-bT, usinga-b!=0. There are4583nonemptyflats, with codimension
histogram1,574,1717,1717,574inP4.

On every type1flat the coefficient of a remainingXcoordinate in the section
is1, so its restriction is nonzero. On a type2flat it is

    (a-1)T plus the sum ofthe remainingY,Z,Wcoordinates.

If any latter coordinate remains its coefficient is1; if none remains,
a-1!=0. On a type3flat it is the sum ofthe remainingY,Z,Wcoordinates, at
leastone ofwhich remains with coefficient1. ConsequentlyLcontains no nonempty
flat. It meets every positive-dimensional flat in precisely a hyperplane and
avoids everyzero-dimensional flat. Since linear tangent spaces coincide with
the corresponding flat spans, this is exactly the required transversality on
the whole projective flat stratification, includingT=0.

The ambient arrangement is essential: T,X,Y,Z,W span its dual usinga=0.
The restriction is essential as well: T,X,Y,Z restrict independently toL.
This discharges the receiver hypotheses of the pinned primary
[Dimca–Papadima Proposition14](https://annals.math.princeton.edu/wp-content/uploads/annals-v158-n2-p03.pdf):
V is homotopy equivalent to the three-skeleton of some minimal CW model forU.
The ambientU is aspherical, with fundamental groupF570timesZ3. Its product
cohomology supplies the minimal counts throughdegree4, the last count570.
The inclusionV->U preservesfundamentalgroup, and the preceding integral ring
proof independently computes the exact restricted cohomology.

The statement is about some minimal CW model. It does not identify it with the
prescribed productQ or give a cellular comparison preserving its attaching
maps. Hattori's general-position arrangement theorem is inapplicable to570
parallelhyperplanes. A hostile root a=1 puts the type2rank4point[1:0:0:0:1]onL,
violates genericity, and destroys the torus-onlydegree3period construction.
The actualpolynomials reject this hostile exactly.

## 5. Ordinary Chow vanishing and honest receiver limits

The exactopenVinsideA3has integral CH^j(V)=0 for everyj>0. Indeed primary
[Stacks affinebundle pullback](https://stacks.math.columbia.edu/tag/02TS)
identifies CH_i(A3) with CH_(i-3)(point), which iszero fori<3. Primary
[Stacks open localization](https://stacks.math.columbia.edu/tag/0B5Z)
gives a surjectionCH_i(A3)->CH_i(V). Thus CH_i(V)=0 fori<3, and irreducibility
givesCH3(V)=Z. This argument applies to any denseopenofA3and is integral;
it does not invoke the newsource's cluster theorem or conjectural motive input.

Large ordinary singularcohomology and these vanishing Chowgroups coexist on
the nonproperreceiver. Its logarithmicclasses have different weight behavior
from ordinary algebraiccycleimages; the fresh mixed-Tate source prompted that
guard but is not needed to prove the vanishing. A compactification, relative
cycle, regulator/higherChowoperation or actually supplied correspondence would
be required for an intended higherHodgetarget. None is silently supplied here.

There is an actualVintegralperiod/ringproducer and a separate actualQ->Xcontinuous
producer. NoV->Xmap, canonicalQ/Vhomotopycomparison, same-openFermatMHSmap,
physicalGL10/74/native84marking, integraldeckinverse, metricstateadapter or
standingHodgecycleproducer has been constructed. All original broader parent
completion tests remain pending. Imported topologicalGysinfoundations and the
primaryminimalitytheorem are writtenauthority; finitecodechecks roots, flats,
marking and cups, not analyticcontinuity or arbitrary singularsimplices.
