# The actual Nielsen square retains its section, spin and integral choices

Advisory written mathematics for root review; automatic_promotions=0. The
questions and literal-token literature proposals were frozen before these
constructions, and the exact accepted source passages are pinned in
selected-source-before-construction-v1.json. The actual Theory368 fibre-square,
full Pic(E) Chow calculation and compact positive Kähler profile are inputs.
This document does not redo their proofs. It addresses the expressly pending
theta-square normalization, spin, filtered comparison and full-fibre tests.

## 1. Actual modular map and a rational square-line isomorphism

Let tau be in the upper half-plane, E=C/(Z+tau Z), p=(1+tau)/2, b=1/2,
and L_p=O_E([p]). Retain the inherited PLUS Nielsen arrow with its actual
source complex structure:

    tau' = tau/(1+tau),
    f:E_tau' -> E_tau,       f(zeta)=(1+tau)zeta,
    phi=f^-1:E_tau -> E_tau', phi(z)=z/(1+tau).

Indeed (1+tau)(Z+tau' Z)=Z+tau Z, with changed source basis
A'=A+B, B'=B, determinant one. Explicitly f sends source real
coordinates (x,y) to target (x,x+y); phi is the MINUS shear in those
coordinates. The distinguished point p'=(1+tau')/2 on E_tau' maps
under f to (1+2tau)/2=b modulo the E_tau lattice.
Thus phi*L_p'=L_b, and P=L_b tensor L_p^{-1} is nonzero two-torsion:
b-p=-tau/2 is a nonzero point of E[2]. The unsquared lines are not
isomorphic over the fixed base. This is an actual degree-one Picard
obstruction, rather than a determinant or period-dimension obstruction.

Write wp for the source-lattice Weierstrass function and e=wp(tau/2).
The nonconstant algebraic rational function on E

    r(z)=wp(z-b)-e

has divisor 2[p]-2[b]. One can check the zero multiplicity directly in
the nonsingular Weierstrass model: with X=wp(z-b), Y=wp'(z-b),
Y^2=4(X-e1)(X-e2)(X-e3), e=e3; at (e3,0), Y is a local parameter and
X-e3 has order two because the other two roots differ from e3. At the
origin of the translated curve, X has its pole of order two. These are
all zeros/poles. The primary half-period identities are recorded at
https://dlmf.nist.gov/23.3; this local-order argument, not a numerical
evaluation, proves the asserted divisor.

For a retained point z0 outside {p,b}, put r0=r/r(z0). Multiplication
by r0 gives the actual invertible sheaf map

    O_E(2[p]) -> O_E(2[b]).

Its direction is fixed by the sheaf convention: if div(f)+2[p]>=0,
then div(r0 f)+2[b]=div(f)+2[p]>=0. Although the function has zeros
and poles, this is everywhere an invertible map of the two line bundles,
as one sees using their local divisor generators. It is not a singular
bundle map at p or b. The evaluation at z0 is part of the construction.

More generally for p_i in the three nonzero two-torsion points, let
g_ij be the rational function with divisor 2[p_i]-2[p_j], normalized
by g_ij(z0)=1; use the corresponding translated Weierstrass expression
when i!=j and 1 when i=j. On a common underlying elliptic curve,

    g_ij g_jk = g_ik.

Both sides have the same divisor, and their ratio is a globally invertible
regular function on the proper connected curve, hence a scalar; evaluation
at z0 makes that scalar one. This gives coherence for transported modular
markings, including all powers of Nielsen. For its k-th power, the pulled
distinguished point is (1+(k+1)tau)/2, so only the original p and b alternate.
The normalization point must be transported to the same actual underlying
point. No extension through a degenerate elliptic curve or a collision of
z0 with a marked divisor is asserted.

There is an essential section hostile. The canonical section of O(2[p])
is carried to r0 times the canonical section of O(2[b]); its effective
zero divisor remains 2[p]. It cannot become the target canonical theta
square, whose divisor is 2[b], while the base map and markings above are
fixed. These divisors are rationally equivalent but unequal. Replacing
them by their numerical or Betti class loses precisely this data.

## 2. Full Chow and filtered comparison of the squared ruled carriers

Let S_p=P(O_E plus L_p^2), S_b=P(O_E plus L_b^2), in the line convention.
The bundle map identity plus r0 gives an actual algebraic isomorphism
Psi:S_p->S_b over the same E. Since S_b=phi* S_p' on the new source
elliptic curve, composing with phi gives an actual map
J:S_p->S_p' covering phi, the inverse of the inherited PLUS Nielsen
direction. The forward normalized carrier map is J^-1:S_p'->S_p,
covering f, and uses the inverse sheaf map r0^-1 in common-base charts.
This direction is retained in every comparison below. Tautological
lines are carried to tautological lines, so Psi*xi_b=xi_p. On every base
line D in Pic(E), Psi*pi_b*D=pi_p*D. In particular the full Picard group,
not just its degree, is retained. The full Chow relation is

    CH*(S_p)=CH*(E)[xi]/(xi^2+2 xi pi*[p]),

and 2[p]=2[b] in Pic(E); the displayed map respects it exactly. Its
inverse and compositions are supplied by g_b p and the normalized
cocycle. Thus this is a literal cycle comparison, not a cohomological
projector interpreted as a cycle. Integral Pic0 torsion survives in
CH1 and CH2. The original unsquared carrier, the ramified degree-two map
from Theory368, and this unramified carrier isomorphism are three distinct
maps.

On rational singular cohomology the projective-bundle decomposition is
H^k(S_p,Q)=H^k(E,Q) plus xi H^(k-2)(E,Q). The two terms have the actual
Hodge types of the elliptic curve, with the second shifted by (1,1).
The algebraic map above preserves the Hodge filtration, the integral
base marking and xi. The holomorphic period coordinates obey
f*dz=(1+tau)dz' and phi*dz'=dz/(1+tau); f_*A'=A+B, f_*B'=B.
The inverse arrow must not be assigned the PLUS shear a second time.
This supplies the filtered cycle comparison for these named ruled
carriers. It supplies no map to the affine Fermat84, cubic329, octic or
Kuga-Satake receivers and no rational arithmetic descent of the complex
uniformization or normalized function.

For the inherited Kähler profile, a line isomorphism normalized at one
point is not generally an isometry of the previously fixed Hermitian
metrics. A compatible metric can be transported along Psi, but doing so
changes the retained metric/profile choice. The former heat generator,
normal state or original81 expectation is not transported by fiat.

## 3. The squared carrier is spin, but its preferred spin choice changes

On S_p, K=O(-2) tensor pi*L_p^{-2}. Its chosen square root is
kappa_p=O(-1) tensor pi*L_p^{-1}; similarly for S_b. Under the above
isomorphism,

    Psi*kappa_b = kappa_p tensor pi*P^{-1}.

Since P is nontrivial two-torsion, these roots differ. Pullback from E
is injective on Picard groups because the zero section is a left inverse.
Consequently the discrepancy is not erased on the ruled surface. The
four square roots kappa_p tensor pi*Q, Q in Pic(E)[2], are the four
topological spin structures; equivalently H1(S_p,Z/2)=(Z/2)^2.
The geometry square has become executable with a retained normalized
map, while a preferred spin root still undergoes the torsor translation.
This is a concrete reason not to normalize away parallel choices before
constructing branes. For S1 times S_p there are eight product spin choices.

## 4. The whole boundary fibre sees an integral obstruction invisible over Q

Remove the two ruled sections. The actual open U=(L_p^2)^times is a
principal C* bundle over E and deformation retracts, using a chosen
Hermitian norm, to its unit circle bundle N2. The first Chern class has
degree two. The integral Gysin sequence gives

    H0(U,Z)=Z; H1=Z^2; H2=Z^2 plus Z/2; H3=Z; Hk=0 for k>3.

In H2 the exact sequence is
0->Z/2->H2->H1(E,Z)->0; its existence is canonical, a splitting is not.
On the rational mixed-Hodge realization H1 has weight one, H2 has weight
three, and H3 has weight four. Indeed the Gysin sequence has the terms
H^(k-2)(E,Q)(-1) --c1--> H^k(E,Q) -> H^k(U,Q)
-> H^(k-1)(E,Q)(-1); multiplication by 2 is invertible only after
rationalization. H1(E) has weight one and H2(E) has weight two. These
weights do not retain the Z/2 summand or its integral extension marking.
The named S_p with its disjoint smooth sections is an actual proper SNC
compactification, so these are statements about its own open U. They do
not identify it with the original affine Fermat open.

There are two explicit and inequivalent retained lifts of the same
Nielsen shear on N2. Use coordinates (x,y,c), the lattice group law
(a,b,k)(a',b',k')=(a+a',b+b',k+k'+2ab'), and alpha2=dc-2xdy.
The automorphisms are

    F(x,y,c)=(x,x+y,c+x(x+1)),
    G(x,y,c)=(x,x+y,c+x^2).

For a lattice element (a,b,k), they induce respectively
(a,a+b,k+a(a+1)) and (a,a+b,k+a^2). These are integral for all integer
a,b,k and preserve the group law; their inverse polynomial maps also
descend. F*alpha2=alpha2+dx; G*alpha2=alpha2. Their difference is the
global circle gauge c->c-x. They should not be identified with the
holomorphic normalized Psi above without also specifying its transported
Hermitian connection and retained gauge.

Let A=(1,0,0), B=(0,1,0), Z=(0,0,1), so [A,B]=Z^2 and
H1(N2,Z)=Z[A] plus Z[B] plus (Z/2)[Z]. Since AB=(1,1,2),

    F_*A=AB,       G_*A=AB Z^-1;
    F_*B=G_*B=B,   F_*Z=G_*Z=Z.

Both maps have orientation degree one. Using Poincare duality to mark
H2(N2,Z) by the three named H1 generators, pullback corresponds to the
inverse homology action. Thus F* sends PD^-1(A) to PD^-1(A-B), whereas
G* sends it to PD^-1(A-B+Z). Both fix the B and Z generators. Their
H1 cohomology, rational H2 and all rational graded-weight actions agree,
but their integral H2 maps differ by nonzero two-torsion. This is an
actual full-fibre/retained-choice hostile, not a cokernel-dimension analogy.

The deck-sign line of the earlier degree-two cover has a nonzero torsion
c1 on N2. The theta discrepancy P is pulled from E and has zero
topological c1. Its being two-torsion still does not identify those lines.

## 5. A source-enabled obstruction to a tempting multi-Rees transfer

The source 2609.22737, definitions at 297-299 and 474-482 and transfer proof
at 1290-1392, requires an actual lc-klt log CY-Fano compactification, ample
boundary support, valuations and an oriented crepant/common-open comparison.
Here D=D0+Dinf=-K on S_p, so (S_p,D) is an actual smooth log CY pair.
However it is not one of that source's log CY-Fano compactifications.

The negative section C=Dinf has C^2=-2 and (-K).C=-2. For any effective
klt boundary Delta, let a<1 be its coefficient on C. Every other component
has nonnegative intersection with C. Therefore

    (-K-Delta).C <= -2+2a < 0.

It cannot be ample. Even an arbitrary positive linear combination of the
two boundary sections has intersection -2b with C, where b is its positive
Dinf coefficient, so their support cannot fully support an ample divisor.
This exact new-carrier guard failure prevents transfer of that literature
theorem, despite the log CY equality, actual theta square, and spin. A
different valid compactification/receiver plus actual valuations may reopen
the route; CM7 positive-DVR and original native comparisons stay separate.

## 6. Moment-Lagrangian source premises and a new Maslov calculation

Take Y=S_p with the actual compact positive Kähler profile from Theory368
(h>=1), the period-one fibre-circle action and its retained moment map.
Y is closed, connected and spin. Match the source's exact cotangent
convention at 323-326: its Omega corresponds to MINUS omega_can, so
its written (-Omega) factor is PLUS omega_can in the retained Theory368
coordinates. The actual form on X is omega_can minus omega_Y plus
omega_Y, with omega_can=dtheta wedge dxi. At 370-378 it defines the maps

    s(g,xi,y,z)=(g,g^-1.z),   t(g,xi,y,z)=(g,y),
    e(g,y)=(g,mu(y),y,g.y),
    i(g,xi,y,z)=(g,mu(g^-1.z)+mu(y)-xi,g^-1.z,g.y).

Its inversion keeps g fixed. It is not inversion of the acting circle.
For our invariant mu, applying i twice returns every coordinate, its
fixed locus is exactly e(S1 times Y), and e composed with t is a
left inverse of that inclusion. The Hamiltonian signed-form calculation
in the source applies to this actual carrier. The exact local check uses
omega_Y=dt wedge dvarphi and mu=t on the free action chart. In coordinates
(theta,xi,t_y,varphi_y,t_z,varphi_z), inversion is
(theta,t_z+t_y-xi,t_z,varphi_z-theta,t_y,varphi_y+theta), and its matrix
pulls omega_can-omega_y+omega_z to its negative. This includes the
cotangent sign which would fail if one silently used -omega_can.
A spin choice on Y and
the circle must be retained to fix relative spin on the graph. No
asymmetric background workaround on the nonspin source S is substituted.

The source theorem at 216-218, with proof at 450-454, now has its actual
closed/connected/spin/Hamiltonian carrier inputs. Subject to its cited
Floer foundations, it asserts tautological unobstructedness b=0 for this
particular moment Lagrangian. This is a source-scoped theorem application,
not independent disk/quilt counts or a named response/native adapter.

There is an independently computed topological guard. The P1 bundle gives
pi2(Y)=Z, and the S1 action loop in a fibre is null-homotopic in Y. Thus
pi1 of the moment graph injects into pi1(X), as also follows from the
retraction. Its pi2 maps diagonally into pi2(X)=Z plus Z, so

    pi2(X,L_mu) = (Z plus Z)/diagonal Z = Z.

For a relative class represented by (n1,n2) ambient fibre spheres,
the signed Chern number is 2(n2-n1), hence its Maslov index is
4(n2-n1). The fibre area of the actual target profile is
A_f=1/(pi h), so its symplectic area is A_f(n2-n1). Consequently
area=(A_f/4)Maslov and the minimal positive Maslov index is four.
Every positive-area disk has positive index divisible by four; there
is no Maslov-two class. This does not calculate the A-infinity products,
quilt counts, continuation maps, bounding cochains on other branes or
the response receiver. In particular the Nielsen spin translation
from section 3 remains a brane-coherence obligation.

## 7. An actual character-centering test preserves an integral residual

The source 2609.17506 at 455-480 centers a nontrivial complex character
cocycle by sigma0(g)=sigma(g)+(chi(g)-1) E(sigma)/(1-E(chi)). Its
denominator argument only needs a generating probability support, so it
can be checked directly on the actual base group pi1(E)=Z A plus Z B.
Take the unitary two-torsion character chi(A)=-1, chi(B)=1. In the
principal polarization convention E(q,l)=Im(conjugate(q)l)/Im(tau),
the theta difference q=-tau/2 gives precisely these holonomies. Its
base-pulled line has zero topological c1, as already distinguished from
the deck-sign line on N2.

The commuting relator gives sigma(B)=0, while sigma(A) is arbitrary.
For the uniform measure on A,A^-1,B,B^-1, E(chi)=0 and
E(sigma)=sigma(A)/2. Centering makes the whole cocycle zero over C.
For the integral sign coefficient system, however, coboundaries change
sigma(A) only by even integers; the integral H1 is Z/2. The actual
cocycle sigma(A)=1 cannot be centered by an integral coboundary: the
required scalar is 1/2. The source's denominator nonvanishing is true,
but its complex gauge does not give an integral retained-fibre adapter.
This is an executed source-conditioned hostile on the named elliptic
carrier, not a character-coordinate construction of a higher target
cycle or an assertion about the original Gale receiver.
