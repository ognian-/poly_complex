# Theory331 — actual tube, ambient separator and finite overlap descent

Baseline `0a9383c1ad20cd315671ee4c04470e5b1becb870`. The fresh combined blind
packet was frozen before this work; its JSON SHA256 is
`3c7540fbeab2fed9a064458704f9e096b4c28ce0b8d1ef193b983ba09935bdba`.
One fresh role then became this conditioned attacker/source reader. Native
written proofs, exact polynomial companions, independent symbolic checks and
source-scoped mechanisms remain separate. Main-agent adjudication alone may
publish atlas or grammar changes. `automatic_promotions=0`.

## 1. Build the actual local tubular receiver before extending a cut form

Keep the actual smooth Kummer resolution `S_a`, paired elliptic functions,
product square roots, negative-axis branch, increasing-s cut orientation and
Eold attachments from Theory328–330. Fix
`0<|a+1|<1/8`, `Im(a)>0`. Put

`x(s)=(a s²+1)/(s²+a)`, `x2(s)=1/x(s)`,
`z(s)=-i s(a²-1)/(s²+a)`, `y(s)=(x(s)-1)z(s)`,
`w1(s)²=F_a(x(s))`, `w2(s)=y(s)/(x(s)w1(s))`,
`F_a(x)=x(x-1)(x-a)`.

All are the preserved actual product functions, not independently assigned
square roots. Near the interior polar point s=0, choose the inherited local
holomorphic branch of w1 and analytically continue s to sigma. At zero,

`x1=1/a`, `x2=a`, `w1(0)²=(1/a)(1/a-1)(1/a-a) !=0`,
`k=w2'(0)`, `k²=a(a-1)(1-a²) !=0`,
`w1(0) k=i(a-1)²(a+1)/a`.                         (1)

The product of the two squares in(1) is the square of the displayed product,
which is also obtained by differentiating the actual y/x relation. On E1,
x1 is a valid holomorphic coordinate; on E2, w2 is a valid coordinate at its
simple branch point because `F_a'(a)=a(a-1) !=0`. The first elliptic point is
not two-torsion, so the simultaneous involution acts freely here. Shrink the
selected product chart to be disjoint from its involution image; its Kummer
quotient is then a chart of the regular locus, and hence of the resolution.

Define the actual holomorphic map in those product coordinates by

`Psi(sigma,nu)=(x1=x(sigma)+nu, w2=w2(sigma))`.      (2)

For x1 recover w1 by its inherited nonzero branch; for w2 recover x2 by its
branch near a. At nu=0 this is exactly the analytic continuation of the
preserved D cut. Its complex Jacobian is `-w2'(sigma)`, nonzero after a local
shrink by(1). The holomorphic inverse theorem therefore gives a genuine
local chart, not an unprovided abstract tubular embedding. Its real
Jacobian is `|w2'(sigma)|²>0` in complex orientation. Real coordinates are

`(s,t,u,v)=(Re sigma,Im sigma,Re nu,Im nu)`;
the increasing-s cut is `(s,0,0,0)`.

This is a **local tube around the interior polar point**. The chart radius
exists but has not been computed effectively, made uniform as a approaches
-1, or extended to the endpoints/Eold attachments. It is not a substituted
orthogonal/geodesic tube or a changed global surface receiver.

## 2. A smooth extension and ordinary current of the corrected cut form

Theory330 proves the entire actual four-term cut identity

`omega_a=i(c[-4]s^-4+c[-2]s^-2+c[0]+c[2]s²)ds`,
`P_a=i(-c[-4]/(3s³)-c[-2]/s)`.

Choose `0<delta1<delta2` inside the real-s extent of(2). There is an explicit
smooth plateau cutoff: with `b(t)=exp(-1/t)` for t>0 and0 otherwise, take

`chi(s)=b(delta2²-s²)/(b(delta2²-s²)+b(s²-delta1²))`.

It is1 near0 and0 outside `(-delta2,delta2)`. For a single matched primitive
constant C on both punctured sides, define

`lambda(s)ds=omega_a-d(chi(s)(P_a(s)+C))`.           (3)

Near0, it is exactly `i(c[0]+c[2]s²)ds`; away from0 every term is smooth.
Thus(3) is a genuine smooth cut form. On the actual chart(2), let pi_s be the
real projection and let rho(t,u,v) be any smooth normal cutoff equal1 near
normal zero. Then

`tilde_omega=rho(t,u,v) pi_s^*(lambda(s)ds)`         (4)

is a smooth ambient one-form with the prescribed cut pullback on this local
tube. It defines the ordinary order-zero current
`[tilde_omega](phi)=integral_tube tilde_omega wedge phi` for every compactly
supported smooth three-form phi. Its current derivative is the ordinary
smooth exterior derivative with the declared orientation; no polar delta
term is being suppressed. This does **not** certify a KLM regulator cocycle.

Different normal extensions are genuinely different: add `b0*u*ds`, with a
local cutoff if support is required. Its cut pullback is zero while its
exterior derivative at the central cut is `b0*du wedge ds`. The coefficient
b0 is arbitrary complex. Even the local smooth current is consequently not
canonical from tangential data. Changing C modifies(3) smoothly away from0
but retains the full corrected cut integral. Unmatched side constants give
the inherited arbitrary jump `C_plus-C_minus`; the matched-germ service
rejects that input rather than certifying it.

The complete corrected cut integral remains Theory330's prescribed
fixed-coordinate finite part, `i*4(a-1)/(a+1)²`; at a=-1+i/16 it is64+2048i.
Equation(4) supplies no ambient period, surface primitive, moving-boundary
forcing, coordinate-independent counterterm or raw-KLM/Asakura/F2 gauge.

## 3. The actual ambient primitive cannot be smoothed by a scalar exact correction

This is a stronger, receiver-local separator than divergence along the cut.
Retain the *actual* meromorphic primitive `beta=r² B` from Theory329. On the
product write

`r=a(1-a)`, `v_a=(2a-1)/r`, `f_i=x_i(x_i-1)/(2(x_i-a))`,
`H=-v_a+(3/2)((x1-a)^-1+(x2-a)^-1)`,
`beta=r H (f1 dx2-f2 dx1)/(w1 w2)`.               (5)

In the chart(2), along nu=0, `partial_nu=partial_x1`. Substitution of the
actual `w1 w2=y/x` into(5) gives its **normal**, not tangential, coefficient

`beta_nu/i=-(a+sigma²)²[3a+(2a²-2a+2)sigma²+3a sigma⁴]`
`                 /[4 sigma⁵(a-1)²(a+1)³]`.         (6)

This is the entire Laurent polynomial with powers -5,-3,-1,1,3. In
particular its leading coefficient and normal Laurent residue are

`b[-5]=-3 i a³/[4(a-1)²(a+1)³] !=0`,
`b[-1]=-i a(7a²-4a+7)/[4(a-1)²(a+1)³] !=0`.        (7)

For the second nonvanishing write a=-1+e. Its numerator factor is
`18-18e+7e²`, whose absolute value is at least
`18-18/8-7/64>0`. The phrase **normal Laurent residue** means the coefficient
of `sigma^-1 dnu`, not the Poincare residue of a logarithmic closed form.
There is no contradictory tangential `sigma^-1 ds` claim: the actual cut
restriction still has precisely Theory330's four even Laurent powers.

Subtracting the old dP(sigma), or a pullback scalar correction depending only
on s, leaves(6) unchanged. In fact *any scalar exact local correction* fails
to make beta smooth. The sigma coefficient in(5) has pole order at most4:
`dx1/dsigma=O(sigma)`, `dx2/dsigma=O(sigma)`, `H=O(sigma^-2)`,
`f2=O(sigma^-2)`, `w2=O(sigma)`; the x1 branch is nonzero and regular.
Differentiating that coefficient in nu retains the same pole bound, because
only its regular x1 and w1 factors change. Therefore

Along nu=0 the coefficient is

`d beta=(15 i a³/[4(a-1)²(a+1)³])`
`             sigma^-6 d sigma wedge d nu+O(sigma^-4)`. (8)

The leading term is nonzero. If beta-dQ were smooth near sigma=0 for a scalar
Q smooth on the punctured chart, then its exterior derivative would be
smooth; but `d(beta-dQ)=d beta` there, contradicting(8). This also covers a
single-valued meromorphic Q and any local branch on which dQ is defined.

The obstruction is to preserving **this** ambient beta up to a scalar exact
correction in **this** fixed chart. It does not prohibit a nonexact
counterterm, a different Gauss–Manin connection/primitive with changed
right-hand side, a valid regularized current, or the actual regulator.
The smooth extension(4) is explicitly not beta-dQ. Closed-period L3
annihilation does not remove this local curvature pole or the remaining
moving-boundary and normalization debt.

## 4. Actual finite2/3-cover descent with Cech-total signs

Take distinct convex open sets U_i in R^n and V=union(U_i). Require that
every declared p_i lies in every cover member. For any relevant overlap U_I,
all straight radial paths to those p_i then remain inside U_I; the inherited
h_i and Theory330 K_i,J_ij,N_ijk restrict by their actual formulas. This is a
strong mathematical guard, not mere connectivity of a patch graph. In
particular V is star-shaped at each p_i. The result does not claim descent
over a general good cover or a global space with nontrivial topology.

Fix the global input complex `A=Omega(V) tensor Omega(V)`. For each overlap,
the target is actual smooth singular cochains `C_sing(U_I)`, with the ordered
front/back AW cup. This fixed-input choice makes restriction of
`Hom(A,C_sing(U_I))` literal. No unrestricted Hom presheaf or extension of an
arbitrary form from an overlap to a larger patch is assumed.

Let partial denote the inherited Hom differential

`partial F=delta_sing F-(-1)^|F| F d_A`.

The actual compatible product defect E has partial E=0 and Cech delta E=0.
Theory330 proves, for all actual smooth forms and smooth singular simplices,

`partial K_i=E`,
`partial J_ij=K_j-K_i`,
`partial N_ijk=J_jk-J_ik+J_ij`.                    (9)

Retain every term of d_A, including nonclosed inputs. In Cech bidegrees,
K,J,N have respectively `(0,-1),(1,-2),(2,-3)`. Define

`D=delta_Cech+(-1)^p partial` on Cech degree p,
`F=(K_i,J_ij,-N_ijk)` of total degree-1.            (10)

Restrictions commute with partial. Thus the two mixed terms in D² cancel,
and D²=0. Equation(9) now gives

`(D F)_0=E`,
`(D F)_1=delta_Cech K-partial J=0`,
`(D F)_2=delta_Cech J-partial N=0`.                (11)

With two cover members there is no triple component; with three there is no
quadruple component, so (11) is the complete actual finite equation `D F=E`.
It is a Hom-total homotopy for fixed global smooth form inputs. It is not an
arity-three A-infinity operation or a bilinear transfer on arbitrary
Cech-de-Rham input components. These require separate maps and signs.

Concrete3-cover: `U0=(-2,2)^3`,
`U1=(-1,3) times(-2,2)^2`,
`U2=(-2,2) times(-1,3) times(-2,2)`, with p0=0,p1=e1,p2=e2.
All are genuinely distinct, convex and overlapping, with all centers in
all overlaps. The standard tetrahedron lies in their common intersection.
The2-cover uses U0,U1 with their declared centers. On it, alpha=dx wedge dy,
beta=dx gives `J_01(edge12)=1/4` and
`(K_1-K_0)(triangle012)=1/4`; omitting J fails.

On the3-cover take alpha=dx wedge dy wedge dz and beta=z. Then
`N(alpha,z)=0`, but `N(alpha,dz)=-1/12` on edges03,13,23, and
`delta_Cech J(alpha,z)=+1/12` on those edges. The complete Hom boundary of N
uses the nonclosed term d(z)=dz. Omitting it fails; using +N instead of -N
leaves `1/6` on each of those actual edges. These are native singular
cochain values, not labels assigned to a Cech graph.

An eligible broader successor is a target smooth-singular prism contraction
on each convex overlap, filling restricted K differences without requiring
global common centers. That producer, its compatibility and its exact native
checks are not supplied here. Four or more cover members would also require
the next coherence rather than silently discarding delta_Cech N.

## 5. Exact-source challenge and historical reopening

The source review packet pins versions, exact TeX/archive digests and read
anchors in `theory331-hodge-source-review.json`. The existing mirror was read
only; nothing was downloaded or rewritten.

Li–Newell `2609.37665v1`, normal-thickening proof519–553, first builds
`Theta(x,t)=cos(t)theta(x)+sin(t)nu_theta(x)` and checks the differential
through `cos(t)id-sin(t)S`. Uniformly bounded reference shape on a compact
subset permits a small nonsingular thickness before localization. This is
the underused mechanism retained here: **build and check the actual normal
receiver before invoking extension/patching**. Our Kummer chart(2) has its
own independently derived Jacobian. The spherical reference isometric
immersion, smooth oriented carrier, strongly Lipschitz domain and
`1<p<infinity` rigidity hypotheses are not imported onto S_a. Its overlap
rotation argument444–514 also needs observation coercivity on an actual open
spherical patch; graph connectivity alone never supplies a homotopy filler.

Historical exact reader: KLM `math/0409116v1`,853–890, defines its current
only when the cutoff limit exists on **every** compactly supported test
form, retaining oriented support and the arg in(-pi,pi) branch. Its
994–1058 regulator construction requires proper intersections with the real
cuts and cubical faces; that hypothesis is explicitly used in convergence.
Our smooth local current(4) passes ordinary local test-form integration, but
is not thereby a KLM cocycle or a normalized regulator representative.

An orthogonal historical reopening is KLM's moving-by-translation mechanism
1007–1038: algebraically independent coordinate multipliers put a higher-Chow
cycle into proper real-cut position, with a source-scoped comparison
homotopy. A client permitting moved representatives could reopen current
production with that native homotopy supplied. The moved representative
need not stay over the original field and does not retain our fixed paired
Kummer functions, sheet/cut or Eold attachments. It is not an implemented
moving lemma for this marked receiver; its source-wide proof is not newly
reconstructed here. The old polar-functional existence result from
Theory330 still supplies no canonical analytic counterterm.

## 6. Execution, checks and authority

`apoly/theory331_hodge.py` has strict `fixture('tube'|'overlap')`,
`receive_packet(packet)`, and `certificate()` interfaces. Rejected receivers,
sheet/orientation/coordinate choices, mismatched side constants, invalid
overlap centers, changed total/AW signs, malformed/duplicate form terms and
global-output claims **raise**; input and nested output are copied. Native
box service bounds: dimension2 or3,2 or3 distinct boxes, rational coordinates
with numerator/denominator at most64 and absolute value at most8, nondegenerate
entered ordered probe simplex, homogeneous sparse forms with at most32 terms
and polynomial degree at most2. Tube parameters retain the inherited actual
sector and bounded canonical rational-complex entries. These are exact
companion bounds, not limits on the written local smooth proof.

Executed `PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=apoly python
tests/test_theory331_hodge.py -v`:11 tests passed in2.161 seconds. They
independently reconstruct the actual product normal coefficient, Laurent
identity and exterior leading pole; check chart squares, smooth core jets,
normal nonuniqueness and matched constants; independently reconstruct Hom
and Cech-total signs; test nonzero2/3-cover witnesses, nonclosed inputs,
all degree pairs, affine simplex Stokes/volume/first moments, and strict
receiver/resource/non-aliasing guards. Finite tests do not prove the ambient
analytic chart, distribution theory, or every smooth simplex identity.

A separate generic symbolic reconstruction imported no campaign module:
starting from(5) and `w1 w2=y/x`, it found zero residual for(6), and zero
residual for the leading coefficient in(8), while calculating
`partial_nu beta_sigma` by
`r[(H_x1-H F'_a(x1)/(2F_a(x1)))(f1 x2'-f2 x1')+H f1' x2']/(w1 w2)`.
It used the actual Sage10.9 launcher and SymPy1.14.0. Exact generated
companions are in `theory331-hodge.json`; source provenance is separate.

Results: actual local Kummer tube and smooth extension/current of a corrected
cut; exact obstruction to smoothing the *actual ambient beta* by any scalar
exact correction; actual finite common-center2/3-cover Hom-total descent.
Remaining: global ambient/moving-boundary regulator normalization, arbitrary
cover/support/filtration/Tate naturality and all-arity/native categorical
realization. Hodge exhaustion, all fifteen standing broad hard obligations,
Lie rigidity and solid/perfectoid receivers are unchanged by this lane.
