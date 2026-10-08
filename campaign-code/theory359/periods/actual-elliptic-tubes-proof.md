# Puncture-repaired elliptic tubes and their marked rank44 period family

This packet is advisory to root, with automatic_promotions=0. Baseline and
prospective questions were pinned before fresh probes. The inherited rank24
triple-point torus family is an input. The original receiver remains its
three-skeleton; formal cube boundaries name its retained attachment cycles.

## Actual elliptic loop and analytic tube

Start with the pair of boundary coordinates {3,4}, chart Z0=1 and
E: x^3+y0^3+1=0. The open curve removes all three coordinate sections.
The map w=x^3 identifies E-open with the nine-sheet unramified C3^2-cover of
P1 minus {0,-1,infinity}. Put eta=exp(pi i/3), zeta=eta^2, c=2^(-1/3).
The base point is w=-1/2, x=y0=eta*c. Take the positive meridians

    A(t)=-exp(2*pi*i*t)/2,
    B(t)=-1+exp(2*pi*i*t)/2,             0<=t<=1.

They avoid all punctures and meet only at the base point. Both |w| and
|1+w| are at least1/2 throughout the two circles. Define e(t)=exp(2*pi*i*t),
a(t)=exp(2*pi*i*t/3) and h(t)=(2-e(t))^(1/3). The latter is the unique root
in Re(h)>0, Re(h)^2>3Im(h)^2, since Re(2-e)>=1. The lifted commutator
Gamma=A B A-inverse B-inverse has the following four pieces, where tau=t
on the first two and tau=1-t on the last two:

    A:         (x,y0)=(eta*c*a(tau),       eta*c*h(tau)),
    B:         (x,y0)=(zeta*eta*c*h(tau),  eta*c*a(tau)),
    A-inverse: (x,y0)=(eta*c*a(tau),       zeta*eta*c*h(tau)),
    B-inverse: (x,y0)=(eta*c*h(tau),       eta*c*a(tau)).

Successive endpoints agree, and the last endpoint equals the first. Each
coordinate is nonzero. Multiplying x,y0 by zeta^sx,zeta^sy gives all nine
sheet translates without changing w. This is an actual piecewise smooth
closed singular one-cycle, not the excluded coordinate-zero Pham interval.

For q3=epsilon*exp(2*pi*i*u), q4=epsilon*exp(2*pi*i*v), with
0<4epsilon^3<1, set

    H=(1+(q3^3+q4^3)/(1+w))^(1/3),
    y=y0*H,  Z=(1,x,y,q3,q4).

The bound |(q3^3+q4^3)/(1+w)|<=4epsilon^3<1 gives one analytic root H in
the same positive sector, on the closed normal polydisc. All five
coordinates are nonzero and their cubes sum to zero. H depends only on
w and the normal coordinates, so agrees at all four seams and both
normal-circle seams. Thus Gamma times the two positive normal circles is
a literal actual-X three-cycle, oriented in the order (Gamma,u,v).
Normal-radius contraction is through actual-X cycles for every positive
radius. At radius zero only the phase homotopy is used; no actual-X point
or attached four-cell is asserted there.

For any ordered pair N=(r,s) among the five projective coordinates, let
(j,a,b) be its increasing complement. Place the five canonical coordinates
in positions (j,a,b,r,s), and divide by Z0. This remains legitimate even
when 0 is a normal coordinate, because every radius is positive. It
constructs 90 actual cycles, nine for each of all ten boundary pairs.

## Native marking, integral orientation and projective permutations

On the positive A lift, the x phase runs from1/6 to1/2. Its y0 phase stays
in a corridor around1/6 with distance strictly less than1/18, because the
argument of2-e lies in[-pi/6,pi/6]. Contract the transverse y phase in
that corridor to1/6, retaining x phase. On B, contract its transverse
x phase around1/2, retaining its y phase. Use the corresponding reverse
contractions on the inverse segments. Seams remain fixed. Every horizontal
corridor keeps y away from the grid centres k/3; every vertical corridor
keeps x away. Consequently the homotopy avoids all deleted centres after
adding both freely varying normal phases. The tube correction H tends to1
uniformly when the radius shrinks. This gives the positively oriented
native square boundary in the (x,y) grid, times both complete normal circles.

With native origins v, cell walls have phases v/3+1/6 and deleted centres
have phases (v+1)/3. The base native chain is exactly

    sum_(u,v in{0,1,2}) B_(sx,sy,u,v),

where B_k denotes the oriented boundary of a naming cube, as a retained
three-cycle. At sx=sy=0 it has36 addressed three-cells. An independent
four-edge times two-circle reconstruction checks the signs. There are no
retained four-cells in this argument.

For a projective permutation forward, with Znew_forward[i]=Zold_i, let p
be its inverse. The affine phase map is the integral unimodular matrix
L_ra=delta_(p(r),a)-delta_(p(0),a), r,a=1,...,4. Its determinant is the
permutation sign. It is a homeomorphism of the phase four-torus with its
81 centres deleted. Around each deleted centre, the positively oriented
small linking three-sphere maps with degree det(L). Cube boundaries are
homologous to these linking spheres in the deleted-centre complement.
Therefore the attachment class transforms by

    B_v -> det(L)*B_(L(v+1)-1),           origins reduced modulo3.

This is an orientation/linking argument, not an assertion that L carries
grid cells to grid cells. It applies to these attachment-only cycles;
no full torus basis action, including its attachment couplings, is inferred.
All120 permutations and all81 centres are checked for bijection, inverse
and determinant. The original omitted root B79 is represented using the
retained relation sum_v B_v=0 when native coordinates are extracted.

## Global algebraic forms and exact own periods

For N=(r,s), complement(j,a,b), write x=Za/Zj, y=Zb/Zj and
nr=Zr/Zj, ns=Zs/Zj. These are global invertible regular functions on the
exact actual open X: every projective coordinate is nonzero. The forms

    Phi_N=dx/y^2 wedge dlog(nr) wedge dlog(ns),
    Psi_N=x dx/y wedge dlog(nr) wedge dlog(ns)

are global regular algebraic three-forms on smooth dimension-three X.
Their exterior derivatives are zero because algebraic four-forms vanish
on X. Every alternate-chart expression is a Laurent function times
differentials of invertible ratios. Hence they have no extra divisor pole
inside X. Psi_N's compact elliptic residue x dx/y has a pole at Zj=0;
that coordinate section is excluded from actual X. This second-kind residue
is separately declared and is not called a holomorphic differential or
smooth complex conjugate. Its compact poles have zero residues: at infinity
use u=1/x, v=y/x; then v^3=-1-u^3 and x dx/y=-du/(u^2*v(u)), whose Laurent
series has no u^(-1) coefficient.

On the normal tube, Phi pulls back with factor H^(-2), and Psi with
H^(-1). Successive ordinary Cauchy constant-term integrals in q_r,q_s
extract1 in both cases. Their tube periods are (2*pi*i)^2 times the actual
elliptic loop periods. In the open interval t in(0,1), put
x=eta*t^(1/3), y0=eta*(1-t)^(1/3). Then

    dx/y0^2 = eta^(-1)/3 * t^(-2/3)(1-t)^(-2/3) dt,
    x dx/y0 = eta/3 * t^(-1/3)(1-t)^(-1/3) dt.

Both interval integrals converge. Collapse the meridian radii on the
compact curve while retaining the lift; the holomorphic and second-kind
forms are regular at the finite coordinate-zero endpoints, so the small
arc contributions tend to zero. For the chosen commutator, the total
interval coefficient is (gx-1)(1-gy), or minus the two positive differences.
For Phi both characters are zeta; for Psi both are zeta^2. Thus

    integral_Gamma Phi_residue = eta * B(1/3,1/3),
    integral_Gamma Psi_residue = eta^(-1) * B(2/3,2/3).

Here B(a,b)=Gamma(a)Gamma(b)/Gamma(a+b), with positive arguments. The
exact identities (1-zeta)^2=-3zeta and (1-zeta^2)^2=-3zeta^2 fix both signs.
Sheets(sx,sy) multiply the values by zeta^(sx+sy) and zeta^(2sx+2sy).
The two different algebraic characters establish the two period directions.
Their nonzero2x2 matrix on Gamma00,Gamma10 has determinant proportional to
zeta^2-zeta. Bounded40-digit direct contour integration independently
reconstructs the stated branch and orientation factors; that calculation
is corroboration, not the proof.

The projective character of Phi is1 on(j,a,b),0 on N; that of Psi is2
on(j,a,b),0 on N. A source tube is invariant under either normal-coordinate
deck action by circle reparameterization. If its pair differs from the
receiving pair, one of those normal actions acts nontrivially on the
receiving form. Its period is therefore exactly zero. The same argument
makes these20 forms vanish on every inherited triple-point torus.

## All inherited forms on the new tubes, including resonance

The old forms are (Zell/Zk)^h wedge_(i in I increasing) dlog(Zi/Zk),
with receiving triple I and complement(k,ell), h=0,1,2. Their h=0 tube
periods vanish: the commutator has zero total log winding. For h=1,2,
a complement not contained in the source curve triple(j,a,b) gives zero
by normal deck invariance. Otherwise integrate the two normal circles
first and retain the exact ordered log-wedge determinant D.

There are three remaining cases, after dividing by (2*pi*i)^3:

    complement(j,a): D*eta^h*zeta^(h*sx)*(zeta^h-1)/3,
    complement(j,b): D*eta^h*zeta^(h*sy)*(1-zeta^h)/3,
    complement(a,b): D*zeta^(h*(sy-sx))*(zeta^2-zeta)/3.

In the first case the curve differential is x^h dlog y and only the small
y-meridian has a logarithmic residue. Its incoming x sheet differs by
zeta after A, which gives the first difference. In the second case the
curve differential is y^h dlog x, giving the second difference. These
actual finite residues survive a trivial meridian character. Erasing them
as a zero-monodromy factor is false and violates native family relations.

For the third case the differential is (y/x)^h dlog x. For h=1 use
y dx/x^2=-d(y/x)-x dx/y^2; for h=2 use
y^2 dx/x^3=-(1/2)d(y^2/x^2)-dx/y. The latter compact interval forms
have convergent Beta arguments(2/3,1/3) and(1/3,2/3). Their commutator
values give +B(1/3,2/3)=2*pi/sqrt(3), and division by2*pi*i gives
(zeta^2-zeta)/3. D is computed from increasing I against the actual
source parameter order(curve,nr,ns), including the chart subtraction.

Together with the inherited own/cross torus values, these are actual
integrals of44 global algebraic forms on all120 actual cycles. For exact
rank computation, old rows are normalized by(2*pi*i)^3; new rows by their
nonzero own Gamma scalar times(2*pi*i)^2. This row scaling preserves rank.
The resulting44x120 matrix is over Q(zeta), has rank44, and annihilates
every integral relation of the native84x120 class matrix. This identity
is an exact consistency check following the analytic proof, not a substitute
for global closedness or the period integrals.

## Independent compact primitive lattice and index-three controls

The two tangent meridians retract the three-punctured base to a figure-eight.
Lift it to the unramified nine-sheet cover. Vertices are(a,b) in C3^2;
A edges increment a, B edges increment b. There are9 vertices,18 edges and
H1 rank10. Filling the coordinate punctures adds the three lifts of A^3,
the three lifts of B^3, and the three orbit lifts of(AB)^3 at infinity.
These are the actual9 puncture loops, with an overall infinity sign
irrelevant to their span. Their integral lattice has rank8 and eight
unit Smith factors. Its quotient is compact H1(E,Z)=Z^2.

The commutator edge cycle is A_(a,b)+B_(a+1,b)-A_(a,b+1)-B_(a,b).
Adding Gamma00 and Gamma10 to the puncture lattice gives rank10 and ten
unit Smith factors. They are therefore an actual primitive compact basis.
Replacing them by Gamma00-Gamma10 and Gamma10-Gamma20 gives one Smith
factor3, all others1: this augmentation choice has compact index3.
This distinguishes primitive Pochhammer representatives from their
index-three differences. No projector division by3 is silently erased.

Separately, in the old affine module R2=Z[gx,gy]/(Nx,Ny), with basis
(1,gx,gy,gxgy), the raw diagonal norm ideal has columns(2,1,1,2) and
(-1,1,-2,-1), hence Smith factors1,3. The unsaturated quotient contains
Z/3 torsion. This directly falsifies use of that raw norm ideal as the
torsion-free compact primitive lattice. Sertoz Cor4.8 takes primitive
closure. The current Looijenga2602.16599 explicitly corrects2010 Cor2.2
using the full invariant intersection. Old affine Pham evidence is
preserved; the incorrect unsaturated compact quotient is reopened.

## Exact native family lattice and rational weight scope

The90 tube columns have rank40 and40 unit Smith factors in the native
integral84-lattice. The30 inherited tori retain their primitive rank24.
Their combined120 columns have rank44 and44 unit factors. The20 selected
Gamma00,Gamma10 cycles, one compact basis for each pair, together with the
30 inherited tori already generate this same primitive rank44 lattice.
All Smith transformation identities are checked. The20 new algebraic
period rows have rank20 and detect exactly the increase beyond the old
rank24 period family. The family intersection has rational rank20; the
actual tubes retain top-weight components and are not an integral direct
sum of an isolated weight5 lattice and the old top-weight lattice.

The rational SNC comparison identifies the new complementary characters
with the ten compact elliptic H1(-2) terms, hence20 weight5 directions.
The native rank, its primitive saturation, and the actual residue periods
support this bounded producer advance. They do not identify the entire
integral weight filtration or its extensions. The rank24 top family,
six generic infinity-resonant overlaps and the task split16 generic plus
24 additional surface plus20 elliptic are preserved. The20 distinct
elliptic producers are now supplied, leaving40 distinct actual-period
directions:16 generic regularizations plus24 additional surface producers.
Full84 periods and integral extensions remain pending.

## Actual CM input and guarded rational map

Choose the rational compact origin O=[-1:0:1]. The automorphism
alpha:[x:y:Z0]->[x:zeta*y:Z0] fixes O, has order3 and acts by zeta on
dx/y^2. Thus it is an actual elliptic group endomorphism over Q(zeta),
with alpha^2+alpha+1=0. In the primitive compact basis(Gamma00,Gamma10),
both finite deck actions have matrix [[0,-1],[1,-1]] after puncture filling.
It supplies characteristic-zero Eisenstein CM, not a primitive higher
CM type, non-Lefschetz cycle or marked Kuga-Satake tensor.

On the affine boundary curve, the rational map

    U=-12/(x+y), V=36*(x-y)/(x+y)

lands in V^2=U^3-432. The denominator cannot vanish when x^3+y^3=-1.
Its inverse on U!=0 is x=-(36+V)/(6U), y=-(36-V)/(6U). This gives a
concrete rational curve comparison over Q; its standard Weierstrass origin
differs from the chosen O and requires translation for a marked group map.
On an actual tube x^3+y^3=-1-q_r^3-q_s^3, so the same formula has a
nonzero normal-coordinate residual. It does not define a global rational
map X to this fixed elliptic receiver. Local analytic tube projection uses
the stated cube root, not a global rational correction. KS polarization,
Clifford marking, normalized correspondence, cup-product variance and
other primitive CM fields remain separate missing inputs.

## Evidence and reopening conditions

The strict standalone ingress supplies a literal pair, sheets, radius,
branch, oriented commutator and algebraic sample. It rejects source cards,
cycle-output casts, changed branches, nonintegral sheets and original C4
attachment. The two own Gamma periods and the exact native chain/marking
are returned with distinct authority wording. Source proofs, finite exact
checks, analytic marking, compact lattice and period arguments remain typed
separately. No full84 or integral MHS claim is made.

Reopen full periods when a literal16-family regularization or native
surface tube appears; reopen integral MHS with an actual filtered integral
comparison; reopen CM/KS only with its intended marked algebraic receiver
and normalized correspondence. Changing the source quotient or primitive
basis guard requires auditing clients that used the erroneous old compact
quotient, but does not justify replaying independent accepted rank24 tori.

Selected primary references: [Sertoz1803.08068](https://arxiv.org/abs/1803.08068),
[Looijenga1005.1733](https://arxiv.org/abs/1005.1733), and the fresh correction
[Looijenga2602.16599v1](https://arxiv.org/html/2602.16599v1). Exact selected
reading spans and pinned inherited digests are recorded in
selected-source-reading.json. All corpus mirror access is read-only.
