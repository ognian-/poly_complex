# The actual octic marking from a compact native-surface restriction

This is a new receiver-local proof submitted for independent review. It uses
the original Fermat surface Z defining A, the actual418 equation cycles,
the419 selected correspondence, and the420 geometric norm computation.
No period-kernel inversion or choice from unsigned Gram data is used.

Write zeta=zeta8, i=zeta^2, omega=zeta+zeta^3. Retain explicitly

    a_native^2=sigma*omega,  d^2=1+tau*i,  sigma,tau in {1,-1}.

These exhaust the relevant branches a_native^4=-2 and d^4-2d^2+2=0.
Changing d to -d negates both elliptic quotient maps and leaves their
isogeny-graph pullback unchanged. The original A is e[Z], where

    Z: X2^2=a_native*X0*X3,
       X5^2=a_native*X1*X4,
       X0^4+X3^4+i*(X1^4+X4^4)=0.

## 1. Restriction to an actual joining line

On L_ab of the Fermat surface, the correspondence sends the dense chart to

    [zeta^a lambda*x : zeta^a lambda*y : lambda*z :
     zeta^b mu*u : zeta^b mu*v : mu*w].

Use z=w=1, x^8+y^8=u^8+v^8=1, h=a+b modulo4, and set

    K=1/(a_native^2*zeta^(2h)), X=x^4, Y=y^4, H=X+iY.

The two native quadratics give lambda/mu=a_native*zeta^h*x*u and
uv=K/(xy). The native quartic selects

    v^4=-i*H^2*u^4,
    (u^4)^2=i/(4*x^4*y^4*H^2).

Since K^4=1/4, these are compatible with both plane-octic equations.
Equivalently

    u^4=+/-zeta/(2*x^2*y^2*H),  v=K/(xyu).

For generic p=(x,y), the two fourth-power choices each give four distinct
q=(u,v), with a unique nonzero lambda/mu. The compact closure R_h in C×C
therefore has projection degree8. Exchanging the two original curve slots
in the native equations gives degree8 for the other projection as well.
Generic multiplicity is one: the first quadratic eliminates lambda/mu,
and the displayed nonzero roots are simple in characteristic zero. No
irreducibility assertion is needed; all degrees sum over normalization
components with their actual multiplicities.

The genuine degree16 quotient f:C->E, E:Y_E^2=X_E^3+8X_E^2+8X_E, has

    f_X=2*x^2*(2*x^4+d^4*y^4)/(d^2*y^2),
    f_Y=4*x*(1+d^2*x^2*y^2)*(2*x^4+d^4*y^4)/(d^3*y^3).

On R_h, f(q) is independent of all eight choices of q and is exactly
g_h(p), with

    g_X=i*(2-i*d^4*H^2)/(2*d^2*K^2*x^2*y^2*H^2),
    g_Y=i*(1+d^2*K^2/(x^2*y^2))*(2-i*d^4*H^2)
         /(d^3*K^3*x*y*H^2).

The companion verifies their elliptic equation in the original curve
function field, for both tau branches. Rational maps from a smooth
projective curve to E extend uniquely. Equality on the dense open of each
R_h normalization therefore extends globally. Since both R projections
have degree8 and f has degree16, g_h also has degree16.

## 2. Actual differential phases and coincidence degrees

Let v1=y dx-x dy and v3=x^2*y^2*v1 in this z=1 chart. These are precisely
the earlier dx/z^2 and x^2 dx/z^6 forms in the y=1 chart. The exact program
checks f*(dX_E/Y_E)=d*v1-d^3*v3 using dy/dx=-x^7/y^7.

For sigma=tau=1, the g_h differential is

    d*zeta^u*v1-d^3*zeta^v*v3,

with (u,v)=(1,3),(3,1),(5,7),(7,5) for h=0,1,2,3. All other branches are
computed literally, not inferred by a sign convention. Theory420 proves
that these two character components are orthogonal and each has squared
norm8 times the elliptic norm. The genuine alpha=phi-[2] acts by
c=omega-2, with |c|^2=6. Pullback of an invariant elliptic differential
under subtraction of maps is subtraction of their pullbacks. Thus

    deg(alpha*f-g_h)=8*(|c-zeta^u|^2+|c-zeta^v|^2).

The values in the sigma=tau=1 branch are80,80,144,144. Each is positive,
so none of these coincidence maps is identically zero. For the effective
graph pullback D=(f,f)^*Graph(alpha), its intersection with R_h is
8*deg(alpha*f-g_h), by pulling the origin divisor back to every normalized
R component. Ramification and multiplicities are included in this degree;
transverse set-theoretic point counting is not being substituted.

Remove the factor part using the actual bidegrees of D:

    D_mix=D-96[{p0}×C]-16[C×{q0}].

Since both projections of R have degree8,

    (D_mix,R_h)=8*deg(alpha*f-g_h)-896.

This is (-256,-256,256,256) in the stated branch.

## 3. Why compact boundary and projector terms do not change this pairing

This step is needed to interpret the preceding curve calculation as the
original fourfold intersection. Let Gamma^*=q_*p^* for the actual smooth
resolution used in419. In Chow groups, p^* is the pullback of the class
of Z on the smooth target. Restrict Gamma^*[Z] by the regular embedding
C×C×L_ab -> C×C×T, and push to C×C. This gives a divisor class R'_ab.
On the open set z*w!=0 with lambda*mu!=0, the preceding generic calculation
identifies this divisor with R_h, with multiplicity one.

Every missing contribution projects into z=0 or w=0 in C×C. Indeed the
base locus of the rational map is the union z=w=0, z=A=0, w=B=0 and
A=B=0. The line L_ab misses A=B=0 entirely. Its intersections with the
other base loci have one curve coordinate z or w zero. At the line
endpoint lambda=0, the native second quadratic forces w=0; at mu=0,
the first forces z=0. There is consequently no omitted boundary component
with both curve projections nonconstant. Refined excess terms obey the
same support statement. Localization for divisor classes on C×C therefore
shows that R'_ab-R_h is supported on the vertical/horizontal boundary
curves. Its pairing with D_mix is zero. This conclusion does not require
knowing the individual boundary multiplicities, and would fail for the
raw effective D with its nonzero fiber degrees.

The factor part of D times D_j has zero direct cohomological pushforward:
the cone contribution from one fiber depends only on a, the other only
on b, and every row and column of the64-line cosine coefficient array
sums to zero (the actual418 construction). Thus D may be replaced by
D_mix in these signed pairings.

Finally the target projector cannot silently be omitted. Here its omission
at the Fermat fiber is justified by the actual characters. The two surface
characters are (2,2,6,6) and(6,6,2,2). The curve terms have characters
(1,1,6),(3,3,2) and their conjugates. Applying the two deck conditions
s2+f0=t2+f1=0 to D_mix×D_j leaves exactly the four triples listed in419:

    (3,3,2;7,7,2;6,6,2,2), (1,1,6;5,5,6;2,2,6,6),
    (7,7,2;3,3,2;6,6,2,2), (5,5,6;1,1,6;2,2,6,6).

All four already satisfy the target e-character equations. Hence deck
averaging alone equals E on this particular class. Gamma_* is deck
invariant, so its image is already e-selected in cohomology at this fiber.
The419 exceptional-vanishing theorem identifies total correspondence and
the actual selected strict-transform equation cycles. These observations
justify pairing with the unprojected native Z to obtain the pairing with
A=e[Z]. They assert neither an unprojected Chow identity nor a general
permission to drop e away from this calculation.

## 4. The two original marked cycles

There are16 pairs (a,b) for each h modulo4. With the literal coefficients
cos(pi*(a+b-j)/2)/32, the compact pairing is therefore

    (C0,A)=(r0-r2)/2,  (C1,A)=(r1-r3)/2,

where r_h=(D_mix,R_h). For sigma=tau=1 this gives both pairings -256.
Use the actual phase equivariance from420, so

    [C0 C1]=[v0 v1] * 8[[-1,-1],[1,-1]],
    v0=A+C-D=(-C0-C1)/16,
    v1=B+C+D=(C0-C1)/16.

The companion retains all four branch matrices and their exact inverses.
Thus branch choice is an input to a proved finite equation-cycle procedure.
For delta=r*v0+s*v1 in the declared rank-two target, substitute these two
linear combinations into the already supplied signed degree896 ideal
recipes and combine repeated supports. Coefficients are rational and the
marked cohomological class is delta. This is not a proof of a Chow equality
between different representations, a claim of effectiveness, or rationality
of the ambient fourfold. The original24 integral/Pham lattice, saturation,
bad-fiber extension and arbitrary-input degree/precision bounds remain open.
