# Exact marked equations from the moving octic correspondence

This derivation concerns the actual Theory418 ruled image and Theory293
rational marking. Put zeta=exp(pi*i/4), omega=zeta+zeta³, and choose the
old complete-intersection parameter a with a²=omega. On the elliptic quotient
cover choose c=1+i at the origin. Other common c sheets are treated explicitly
below. The smooth retained Theory418 isogeny component has central map
alpha=phi-[2], phi²=[-2], with differential omega-2.

Write v1=A+C-D and v2=B+C+D. The exact conclusion is

    Z=e[S_D]=-8v1+8v2,   Z'=rho_q^*Z=-8v1-8v2,
    v1=-(Z+Z')/16,      v2=(Z-Z')/16.                 (1)

These identities hold for the flat marked cohomology classes on the retained
smooth branch. They give rational cycle representatives by actual polynomial
ideals and rational coefficients. They assert no equality to unspecified Chow
representatives of v1,v2, no general Hodge conjecture and no minimal denominator.

## 1. Pulling the old geometric representative through the cylinder

At the central fibre C:z⁸=x⁸+y⁸, use the actual degree-eight quotient

    h:C -> B,  v=z²/(xy), W=x⁴/y⁴-y⁴/x⁴, B:W²=v⁸-4.

The old class A is e of the complete intersection

    x2²=a x0 x3, x5²=a x1 x4,
    x0⁴+x3⁴+i(x1⁴+x4⁴)=0.                           (2)

Use the resolved cylinder of Theory435, with coordinates [lambda p:mu q]
and projection pi to C×C. On y=y'=1 set X=x⁴ and U=(x')⁴. The first two
equations of (2) determine the unique nonzero ratio lambda/mu and give
v v'=a²=omega. The remaining horizontal equation gives

    U=(1+iX)/(X+i),
    U+1/U=4/(X+1/X),
    U-1/U=2i(X-1/X)/(X+1/X).

Consequently the adjoint divisor is, on this dense open,

    (h×h)^* Gamma_tau,   tau(v,W)=(omega/v,2iW/v⁴).   (3)

The discarded component has a zero source coordinate. The horizontal solution
has multiplicity one: the ratio is unique, the remaining equation is linear
in U with nonzero generic coefficient, and the fourth-root extensions are
étale on this open. The rational map tau preserves B, has square the
hyperelliptic involution and extends to an automorphism of the smooth curve.

Boundary terms do not need guessed multiplicities. Delete finitely many points
from each C, including zero coordinates and the intersections of (2) with the
two blowup centers. Over the resulting product, the blowup is an isomorphism
along the intersection and neither endpoint lambda=0 or mu=0 occurs. Chow
localization shows that the difference between the global adjoint divisor and
the closure of (3) is supported on vertical/horizontal factor divisors.
Every such divisor has zero H¹(C) tensor H¹(C) component. Thus (3) identifies
the actual mixed adjoint class, including the needed exceptional qualification.
This is a proper-intersection and localization argument, not an assumption
that dense equations determine an arbitrary global intersection cycle.

## 2. The exact elliptic contraction

The degree-two quotient k:B->E has

    k*eta=beta0-c beta1,  beta0=v²dv/W, beta1=dv/W.

Its deck involution is (v,W)->(c/v,c²W/v⁴). The invariant and anti-invariant
lines are beta0-c beta1 and beta0+c beta1. Therefore k_* on the first line
multiplies by2, and annihilates the second. Literal differentiation of (3) gives

    tau*beta0=-i omega beta1,   tau*beta1=i omega beta0/2.

The actual source actions rho_q:z->zeta z and rho_x:x->zeta x induce

    rho_q* = diag(-i,i),  rho_x* = diag(zeta,zeta³)

on this ordered differential basis. Pullback of (2) by these actions gives
A,B,C,D in the precise old order. Multiplying these actual matrices and applying
k_* gives the four elliptic contraction multipliers

    k_* tau_A* k*=omega,  k_* tau_B* k*=-omega,
    k_* tau_C* k*=0,      k_* tau_D* k*=2.             (4)

The middle genus-three differential is orthogonal to k*H¹(E). On its two
relevant character lines, the tau matrices are off-diagonal. Thus the only
terms pairing with the mixed graph are exactly the four characters retained
by e. This verifies compatibility with the actual projector; it does not
replace e by an invented support condition.

## 3. Oriented graph degrees fix the marking

For a central CM endomorphism alpha=m+n phi, put N=m²+2n² and lambda=m+n omega.
Let gamma be the mixed part of (f×f)^*Gamma_alpha, f=k h. Restricting this
Cartier divisor to a graph tau_j computes the degree of k tau_j-alpha k.
Polarization gives

    degree(k tau_j-alpha k)=2+2N-Tr_CM(conjugate(lambda) kappa_j).

Subtracting the two factor components leaves minus that trace. Pullback by
h×h multiplies intersection by64. Projection formula for the proper cylinder
then gives the actual geometric pairings

    (J gamma,A_j)=-64 Tr_CM(conjugate(lambda) kappa_j). (5)

Here Tr_CM is the rank-two trace, not the degree-four trace of Q(zeta8).
This degree argument fixes graph sign and variance directly. The sign of a
chosen complex symplectic graph vector in a norm-only calculation is not used.
The class eJ gamma is a rational Hodge class in the actual original rank24
sector. Theory293 proves that its entire rational Hodge part at the origin is
span_Q(A,B,C,D). Thus the four pairings determine the whole class, rather than
only an orthogonal projection. Since A,B,C,D have Gram32 I4, equations (4)-(5) yield

    coordinates(e J gamma)=(-8n,8n,0,-8m).            (6)

Independently, its square is 2048(m²+2n²), agreeing with the cylinder/projector
calculation. This norm is a check on (6), not the evidence selecting its signs.
For m=-2,n=1, the result is (-8,8,0,16), which proves (1) on the central fibre.

For c=i^j(1+i), j=0,1,2,3, the four general coordinate vectors are respectively

    (-8n, 8n,    0,-8m), (-8n,-8n, 8m,   0),
    ( 8n,-8n,    0, 8m), ( 8n, 8n,-8m,   0).

They rotate by rho_q. For the actual moving alpha all four lie in V1. This
explicitly retains the sheet choice; it neither declares the individual cycles
sheet-independent nor mistakes CM of an unrelated elliptic curve for this map.

## 4. Equations for each prescribed class and for their rational span

Theory418 already supplies the two native plane-octic equations, the explicit
homogeneous isogeny graph equations and the saturation denominators defining
S_D, with containment, dimension, generic multiplicity one and the retained
smooth base. Theory436 proves that the two cones are linear sections and
vanish under e. It also proves flat continuation of these algebraic cycles.
Equality of their flat classes at the origin therefore proves (1) on the
connected retained smooth branch, using the chosen marking there.

The construction for delta=p v1+q v2, p,q rational, is exact:

    delta = ((q-p)/16) Z - ((p+q)/16) Z'.             (7)

Let G be the 512 tuples (B,D,Q,H) mod8 with 2(Q+H)-B-D=0. Each g acts by
x_j -> zeta^(w_j) x_j, w=(0,0,Q,B,D,H). If I_D is the actual saturated ideal
of S_D, use the translated ideals g*I_D and rho_q^k g*I_D, k=1,2,3, with
respective coefficients

    (q-p)/16384, -(p+q)/16384,
    -(q-p)/16384, (p+q)/16384.

This is a finite list of actual ideal specifications. Zero coefficients may
be omitted and identical ideals combined. Saturation and coordinate pullback
commute under an automorphism, so containment and dimensions persist; coefficients
are cycle coefficients and do not assert that a nonreduced scheme has been
silently replaced by its reduction. The primitive marked class is exactly (7).
The denominator bound16384 applies to each of the two basis targets; arbitrary
rational inputs retain their own denominators. No minimality is claimed.

Thus this is a constructive inverse on the specified marked rational plane
and retained family. It improves the known relative existence result by giving
its exact equations-and-coefficients recipe. It is not an inverse on arbitrary
Hodge classes, a full ambient integral basis, or an unrestricted inverse through
singular fibres. The older degree64 resolved inverse and its exceptional
corrections remain separate from this direct cylinder pushforward.

## 5. Evidence, sources and executable boundary

The finite checker derives the rational identities, differential matrices,
rank-two traces, changed CM inputs, all four sheets, exact coordinates and norm.
Wrong receiver, root branch, bounds, zero endomorphism, Boolean integers and
extra authority fields are rejected. Its output does not prove Chow localization,
properness, relative flatness or the source theorems; those are the written
geometric arguments above and the pinned inherited constructions.

Source mechanisms: Stacks Project [correspondences and projection formula](https://stacks.math.columbia.edu/tag/0FFZ),
[proper intersections](https://stacks.math.columbia.edu/tag/0AZL), and
[localization for an open](https://stacks.math.columbia.edu/tag/0B5Z).
The trace calculation also follows directly from the polarized degree of the
difference of the two actual curve maps, as derived in §3. No source supplied
the new literal CI-to-curve identification or its marked coefficients.
The prospective atlas query, source pins and question/proposal/probe/feedback
record are retained beside the derivation. Independent review reconstructed
this route without using the proposed marked coefficients as an input.
