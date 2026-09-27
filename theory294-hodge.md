# Theory294 — exact curved marked Hodge germs of the native octic

Baseline `096b55280bbcbda2765acd6cb04b03d8f07b446e`. This is a receiver-local
derivation and exact computational companion, submitted for main-agent
adjudication; `automatic_promotions=0`. The inherited Theory293 rational
Betti/residue comparison, rank-four rational Hodge exhaustion at the Fermat
point, and four actual cycle columns are inputs. No integral period matrix,
universal Hodge conjecture, or cycle producer on a new branch is inferred.

The new outcome is an exact classification of the marked Hodge-locus germs
of **every rational combination** of the four known classes. Besides the
two inherited control lines, there are infinitely many genuinely curved
smooth germs carrying rank-two rational flat Hodge planes. Other mixed
classes have reduced isolated germs. A concrete old producer class is
proved unable to realize the curved germs. A separate period-kernel
calculation recovers the two quadratics of an actual unprojected surface,
but demonstrably does not select its quartic uniquely.

## 1. Actual receiver, projector and regular connection

Write, in coordinate order `x0,...,x5`,

    F(s,t)=x0^8+x1^8-x2^8+x3^8+x4^8-x5^8
           +s*x0^4*x1^4+t*x3^4*x4^4.

The exact smooth base is `(s²-4)(t²-4) != 0`. Indeed, the derivatives in
`x2,x5` force those coordinates to vanish at a projective singular point.
For each remaining binary pair, the two derivative equations have a
nonzero solution exactly when its parameter is ±2. Such a solution gives
a singular point of the homogeneous hypersurface. Work locally in a small
simply connected neighbourhood of `(0,0)` within this base.

The inherited group has order 512 and acts diagonally on `(x3,x4,x2,x5)`
with exponents `(B,D,Q,H)` satisfying

    2(Q+H)-B-D = 0 mod 8.

Thus `B+D` is even and the second perturbation has trivial character
`4(B+D) mod 8`; the first perturbation is fixed coordinatewise.
`rho_q²:x2 -> i*x2` fixes both perturbations. Consequently the actual
rational correspondence

    e = (1-rho_q²)/2 * (1/512)*sum_g g*

is defined on this two-parameter family. Its idempotence uses that
`rho_q^4` belongs to the averaged group. The selected character space has
constant rank 24 near the origin. This is an actual geometric projector,
not a character selection imposed on an unrelated deformation.

Use exactly the 24 Theory293 monomial residue forms

    c_alpha(s,t)=Res(x^(alpha-1) Omega/F(s,t)^k), k=sum(alpha)/8.

At the origin the Jacobian ideal is `(x0^7,...,x5^7)`; holomorphic Nakayama
gives a regular local basis. The first 6, 18 and 24 forms span F³, F² and
F¹. The companion constructs the two generic Griffiths--Dwork reductions
with the actual binary derivative certificates, changes to this frame,
and checks both chart identities before any substitution. The resulting
matrices `Ns,Nt` have denominators only in nonzero rational multiples of
`s²-4` and `t²-4`, respectively. They satisfy

    ∂s Nt - ∂t Ns + Ns Nt - Nt Ns = 0.

In fact `Ns` depends only on s, `Nt` only on t, and they commute. Each
origin matrix is reconstructed independently by signed-Fermat monomial
pole reduction. Restriction `t=-s` recovers the actual old connection.
Flat marked coordinates obey `∂s y=-Ns*y`, `∂t y=-Nt*y`.

## 2. Exact projective coordinate, not a finite-jet conjecture

The four actual initial cycle columns occupy two invariant four-dimensional
blocks, with zero-based regular-frame indices

    p=1: [0,6,14,20],       p=3: [3,9,17,23].

The middle two coordinates in each block have pole 3. Set
`D=diag(1,2,2,6)`, the factorial normalization `(k-1)!` of the forms.
Direct exact matrix identities give

    D^-1 Ns D = K_p(s) tensor I2,
    D^-1 Nt D = I2 tensor K_p(t),

    K_p(u) = [[0, p²/(16*(u²-4))],
              [-1, -(p+2)*u/(2*(u²-4))]].

Let `H_p'=-K_p H_p`, `H_p(0)=I2`, and write its lower row as
`(o_p(u),e_p(u))`. In a sufficiently small disk, `e_p` is a unit. Both
entries solve

    v'' - B_p*v' -(B_p'-A_p)*v = 0,
    A_p=p²/(16*(u²-4)), B_p=(p+2)*u/(2*(u²-4)).

The normalized odd/even initial conditions are
`o(0)=0,o'(0)=1,e(0)=1,e'(0)=0`. Put
`h(u)=(1-u²/4)^(1/4)` with `h(0)=1`. Its logarithmic derivative is
`g=u/(2*(u²-4))`. Exact identities

    B3-B1=2g,
    g'+g²-B3*g-(B3'-A3)+(B1'-A1)=0

show that multiplication by h takes the p=1 scalar equation to p=3.
Analytic ODE uniqueness, with the displayed initial conditions, proves
`o3=h*o1`, `e3=h*e1` identically. Therefore there is one exact coordinate

    r(u)=o1(u)/e1(u)=o3(u)/e3(u),
    r(0)=0, r'(0)=1, r''(0)=0,
    Schwarzian(r)=(u²+11)/(2*(u²-4)²).

Parity of the scalar equation makes r odd. In particular it is an odd
local biholomorphic coordinate. Independently checked Taylor coefficients
are

    r(u)=u+11*u³/192+15*u⁵/2048+1549*u⁷/1310720+O(u⁹).

The equal Schwarzians provide an alternative uniqueness proof. Neither
proof infers exact equality from a finite matching jet. The separate
Theory294 Mellin lane may identify this same analytic coordinate by a
literal Euler/Fox-H integral; such an analytic identity does not itself
supply an integral compact-cycle comparison.

## 3. Complete classification of the marked rational germs

Use `a0` for the inherited root `a0^4=-2` and `z=zeta8`, `z^4=-1`.
For a fixed **rational Betti** vector

    v=a*A+b*B+c*C+d*D,        a,b,c,d in Q,

define

    L=i*a+b,       M=z³*c+z*d,
    L2=-i*a+b,     M2=z*c+z³*d.

The initial normalized coordinates are

    p=1: (0,256*a0²*(L+M), 256*a0²*(L-M),0),
    p=3: (0,512*a0²*(L2+M2),512*a0²*(L2-M2),0).

Tensor transport therefore gives the two possibly nonzero F²-quotient
coordinates, in rows 20 and 23,

    1536*a0²*e1(s)*e1(t) * [L*(r(s)+r(t))+M*(r(s)-r(t))],
    3072*a0²*e3(s)*e3(t) * [L2*(r(s)+r(t))+M2*(r(s)-r(t))].

All other quotient coordinates vanish identically by invariant blocks.
All displayed prefactors are units. Since v is real Betti, membership in
F² is equivalent to type `(2,2)`. Thus the two bracketed expressions
generate the **exact local analytic Hodge ideal**, with its scheme
structure in this marked local chart.

The actual first-response minor in the `(s,t)` coordinates is

    18874368*(z³-z)*[(a-b)*c+(a+b)*d].

This yields an exhaustive case distinction:

| Fixed rational vector | Exact marked germ |
| --- | --- |
| zero | the whole local base |
| nonzero in `span(A,B)` | reduced control line `t=-s` |
| nonzero in `span(C,D)` | reduced control line `t=s` |
| mixed, `(a-b)c+(a+b)d != 0` | reduced isolated origin `(s,t)` |
| mixed, `(a-b)c+(a+b)d = 0` | a new reduced smooth curved germ |

For the last case there is a unique nonzero rational k with

    c=k*(a+b), d=-k*(a-b).

Put `omega=z+z³`, so `omega²=-2`, and

    kappa_k=-(1+omega*k)/(1-omega*k).

The exact germ is

    r(t)=kappa_k*r(s).

Neither denominator nor the coefficient of `r(t)` vanishes: `Q(i)` and
`z*Q(i)` meet only in zero, and `1+2k²` is positive for rational k.
Consequently the implicit-function theorem applies. In ordinary parameters,

    t=kappa_k*s+(11/192)*kappa_k*(1-kappa_k²)*s³+O(s⁵).

For nonzero finite rational k, `kappa_k` is neither 0 nor ±1, so the cubic
coefficient is nonzero. These are genuinely nonlinear branches, not the
old lines relabelled, and not their straight tangent lines. For example
`A+C-D` gives `k=1`, `kappa=(1-2*omega)/3`.

More strongly, precisely the rank-two rational plane

    V_k=span_Q(A+k*C-k*D, B+k*C+k*D)

within the initial four-space remains Hodge identically on this branch.
Its inherited intersection matrix in that ordered basis is
`32*(1+2k²)*I2`; for k=1 it is `96*I2`. Distinct k give distinct tangent
slopes. This does not exclude unrelated pointwise rational Hodge jumps
near the origin, and does not produce algebraic cycles on these curves.

## 4. Native producer attempt and exact scoped obstruction

Try the literal inherited producer shape

    x2²-A0*x0*x3=0,   x5²-B0*x1*x4=0,

with the remaining factorization into quartics linear in
`z0=x0^4,z1=x1^4,z3=x3^4,z4=x4^4`. Put `c0=A0^4,d0=B0^4`.
Modulo the two quadratics, the defining polynomial becomes a quadratic
form in the four z variables with symmetric matrix

    [[1, s/2, -c0/2, 0],
     [s/2, 1, 0, -d0/2],
     [-c0/2, 0, 1, t/2],
     [0, -d0/2, t/2, 1]].

A product of two linear forms has rank at most two. Its principal
three-by-three minors include `(4-c0²-s²)/4` and
`(4-c0²-t²)/4`; their difference forces `s²=t²`. Since the new mixed
curves have slopes other than ±1, they have no such producer off the
origin as germs. This is a proved obstruction for the stated diagonal
quadratic/linear-fourth-power ansatz, not for general complete
intersections, correspondences, or algebraic cycles.

The residual is now precise: construct an actual family of signed rational
cycles whose marked classes span V_k on one curved germ, or find a broader
geometric domination/correspondence realizing it. Analytic Hodge membership
alone does not discharge this residual.

## 5. A genuine supplied-input inverse in the exhausted fibre

The callable `calibrated_class_inverse` takes an independently supplied
24-row residue column together with the name of its actual Betti/residue
comparison. It does not receive or reuse the desired four coefficients.
Let its four selected entries be `y6,y9,y14,y17`, and define

    p=(y6+y14)/(1024*a0²), q=(y9+y17)/(2048*a0²),
    u=(y6-y14)/(1024*a0²), w=(y9-y17)/(2048*a0²).

The exact inverse is

    a=-i*(p-q)/2, b=(p+q)/2,
    c=-(z*u+z³*w)/2, d=-(z³*u+z*w)/2.

The implementation uses `a0^-2=-a0²/2`, reconstructs the entire 24-row
column, and requires its residual to vanish exactly. It then requires all
four coefficients to belong to Q. The output is the corresponding signed
rational combination of the four actual cycles, with no effectivity or
integrality claim. This is a rank-four inverse on a previously calibrated
and exhausted rational Hodge sector, not arbitrary period-to-cycle
algebraization.

The caller's comparison provenance remains an independent external
obligation: a nonempty reference is not automatically verified. An absent
comparison, an off-sector residual, floating-point data, or the rational
de Rham basis vector `y6=1` is rejected. In particular the map does not
equate rational polynomial coefficients with rational Betti classes.

## 6. Unprojected period-kernel reconstruction and quartic ambiguity

Here the input is the actual **unprojected** degree `(2,2,4)` complete
intersection at the Fermat point, with ideal

    q1=x2²-a0*x0*x3, q2=x5²-a0*x1*x4,
    W+=U4+i*V4,
    U4=x0^4+x3^4, V4=x1^4+x4^4.

Its literal containment certificate is
`F0=q1*g1+q2*g2+W+*W-`, where `deg(g1)=deg(g2)=6` and
`W-=U4-i*V4`. The six-factor Jacobian determinant P is computed before
projecting and reduced in `R=C[x]/(x0^7,...,x5^7)`.

For this smooth hypersurface and actual complete intersection,
[Movasati–Sertöz, arXiv:1908.03221v2, Proposition 2.5 and Corollaries
2.6–2.7](https://arxiv.org/html/1908.03221v2) identify the period-annihilator
ideal with the six factors, modulo the Jacobian ideal. The low-degree
reconstruction cutoff is strict: with degrees `(2,2,4)` and d=8, m=3
is allowed, but m=4 is not. The complementary quartic is therefore a
genuine predicted ambiguity, not a failure of the theorem.

Independently of that identification, the companion multiplies P by
every factor and obtains zero in R exactly. Perfect monomial duality in
the Fermat Gorenstein ring identifies the kernel of multiplication by P
on degree u with the kernel of the period pairing against degree `18-u`.
It computes the full multiplication ranks over the exact number field
`Q[a0]/(a0^4+2)` after removing the harmless common factor i:

| degree | input dimension | rank | kernel dimension |
| --- | --- | --- | --- |
| 2 | 21 | 19 | 2 |
| 4 | 126 | 83 | 43 |

Thus degree two recovers exactly `span(q1,q2)`. In degree four the kernel
is

    q1*S2 + q2*S2 + span(U4,V4).

The quadratic multiples have dimension `21+21-1=41`; adjoining the two
independent quartics gives 43. The actual surface ideal in degree four
has dimension 42. Period annihilation alone cannot distinguish W+ from
W-. Both surfaces are actual contained complete intersections. Their
primitive classes are opposite since their union is the intersection
of the two quadrics with X0. This explains why the same period kernel
sees them both.

The projected class is explicitly a different input: the companion
checks `q1*(eP) != 0` in R. Therefore one may not use the theorem for
the unprojected complete intersection to claim that its quadratics are
reconstructed from the signed projected class A.

Source version: v2, 2020-10-03; primary PDF SHA256
`60a5b116890748c6e001cd30e7ee71d99d1c3c24f06132ed6b62e9b7154433a5`,
251735 bytes. Read after the parent blind freeze
`741fc4ddf71ee2fc03282e0481a03747de21e7d8198fb454ba92f100fd3d1340`.
No corpus files were downloaded or modified.

## 7. Integral structure: a coarse bound, not a saturation index

Let `L0=ZA+ZB+ZC+ZD`, without asserting `L0` integral, and
`Lambda=H^4(X0,Z)_free intersect span_Q(A,B,C,D)`.
The actual group correspondence supplies information not contained in the
Gram matrix: `1024e` is a signed sum of integral Betti automorphisms.
Therefore `1024A,...,1024D` are integral. Pairing an integral
`lambda=sum c_j A_j` with `1024A_j` yields `32768*c_j` in Z. Consequently

    1024*L0 subset Lambda subset (1/32768)*L0.

The left-hand integral sublattice has Gram `2^25 I4` and determinant
`2^100`. Since Lambda is an integral lattice, the index
`[Lambda:1024L0]` is a power of two at most `2^50`. These deliberately
coarse bounds do not decide whether any A_j itself is integral or give
the actual index. The exact integral Fermat/Pham lattice embedding and
comparison to the actual projected cycles remain missing. No Smith form
or determinant-of-`32I4` shortcut supplies that adapter.

## 8. Validation and authority boundary

`tests/test_theory294_hodge.py` checks the literal projector, regular flat
connection, independent origin reconstruction, old-line overlap,
factorial tensor identities, exact scalar gauge, independent scalar
recurrence, all rational germ cases, nonzero curvature of the new germs,
coefficient/order guards, actual supplied-column inverse and full
residual, rational-de-Rham hostile, old producer obstruction, unprojected
kernel ranks, complementary-quartic ambiguity and projected hostile.
`theory294-hodge.json` freezes matrices and witnesses.

Authority classes remain separate: exact computational identities and the
local analytic proof are receiver-local; the period-ideal interpretation
uses the named source-scoped complete-intersection theorem; inherited
actual cycle/Betti comparison calibrates the rank-four inverse. None is
Lean-kernel verification. Parent campaign lanes own independent review,
benchmark/corpus synthesis, trajectory receipts and authoritative atlas
integration. The main native residual is the cycle producer on V_k, while
the integral residual is the exact Pham/cycle comparison. Old W, T284/E11,
general Chow generation and all-fibre Hodge claims are unchanged.
