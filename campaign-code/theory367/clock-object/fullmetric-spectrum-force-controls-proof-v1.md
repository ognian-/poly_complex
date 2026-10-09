# Receiver-local strict invariant spectrum and exact metric/force controls

Advisory written proof and separate finite rational implementations, following
`constructor-choice-freeze-v1.json`. The necessary full original graph metric,
fixed algebra and domain bounds are retained inputs. Fresh Ricci/minmax,
fulltensor and forced-fluid sources are mechanistic stress tests. No atlas
promotion, optimal constant or actual Ricci flow is inferred.

## A strict invariant eigenvalue ceiling below the flat value

Retain0<r<1/3, C^2=3r^2/(1-3r)^2, D=1+C^2/2. The original graph metric
H=I+a a^T+b b^T and volume mu satisfy I<=H<=(1+C^2)I and1<=mu<=D.
The existing actual fullmetric inverse-deficit input is

    (H^-1)_11 <=1-delta_r,
    delta_r=r^2/[(1+3r)^2(1+C^2)]>0.

This follows pointwise from B=a a^T+b b^T, B_11=|c_1|^2>=r^2/(1+3r)^2,
||B||<=C^2 and B(I+B)^-1>=B/(1+C^2); it is a FULL inverse tensor estimate,
not an equality inferred from a determinant.

Choose the actual deck-invariant complex function f=e^(6pi i theta1),
which has |f|=1. Let Z=integral mu, m=integral mu f/Z. Subtract its ORIGINAL
weighted mean. The variance is1-|m|^2 and its form energy, with the retained
(2pi)^-2 convention, is

    E(f)=9 integral mu (H^-1)_11/Z <=9(1-delta_r).

Flat Haar mean(f)=0, so

    |m|=|integral (mu-1)f|/Z <=(Z-1)/Z <=D-1=C^2/2.

Consequently whenever C^4/4<1, minmax on this actual two-dimensional space
spanned by1,f gives

    lambda_inv <=9(1-delta_r)/(1-C^4/4).

The finite rational port checks every guard and reports whether
delta_r>C^4/4. Where it does, the ceiling is STRICTLY BELOW9, improving the
old9D upper endpoint. Examples in the exact receipt are r=1/27 and1/8.
The original lower endpoint9/[D(1+C^2)] is retained. This is a genuine
certified eigenvalue enclosure beyond the old minmax interval; f is a
trial vector, not a claimed eigenvector or a preferred repeated-eigenspace
basis. The implementation correctly declines the strict-below9 conclusion
at r=1/6. No bounded failure excludes another trial or a Galerkin method.

An alternate sharper written bound retains the normalization once more:
|m|<=(D-1)/D. Replacing C^4/4 by((D-1)/D)^2 yields an improved ceiling with
the corresponding strict guard. The published finite v1 port intentionally
uses the earlier safe algebraic bound; the sharper route remains fully
preserved for root adjudication and a successor callable if desired.

The original joint generator has gap min(3q,lambda_inv) relative to its
nonscalar fixed algebra. The new interval can therefore sharpen the joint
spectral enclosure outside the earlier branch-controlled regime. The exact
small-q branch eigenvectors and all character-sector guards remain unchanged.
Monotone original Psi maps the eigenvalue interval to a subordinated gap
interval. Linearization of relative entropy about the actual fixed reference
also gives the necessary ceiling c_opt<=2 Psi(the new trial upper), under
the original entropy normalization. It does not prove an optimum. The
retained purebranch density hostile has entropy ratio below2 Psi(3q); it
continues to exclude a universal twice-gap identification.

The fresh Ricci source requires genuine metric-flow limits and compatible
marking/complex structures. This static trial does not supply them or a
marked integral-period map, and it does not transport an arbitrary chosen
normalized spectral state through repeated eigenspaces. Geometric weighted
volume, spectral probability and fixed reference are distinct data.

## Exact cosine nonlumpability on the actual full metric

Let g(theta)=cos(2pi theta1). At theta1=0, its full gradient vanishes, so the
positive divergence-form geometric generator acts by

    L_geo g=(H^-1)_11

at that point: first derivatives of mu and H multiply the zero gradient,
and -(2pi)^-2 times its theta1 Hessian is1. Consider the two points
A=(0,0,0) and B=(0,1/6,1/6). Their scalar coordinate g is identically1.
The actual cubic phases e^(6pi i theta_j) are respectively(1,1,1) and
(1,-1,-1). Hence the original complex c vectors are REAL,

    c_A=r/(1+3r)*(1,1,1),
    c_B=r/(1-r)*(1,-1,-1).

Sherman–Morrison on H=I+c c^T gives EXACTLY

    L_geo g(A)=1-r^2/[(1+3r)^2+3r^2],
    L_geo g(B)=1-r^2/[(1-r)^2+3r^2].

The first is strictly larger for every r>0 in the original noncritical
domain. Both points have the same scalar cosine coordinate and different
actual generator value. Therefore L_geo does not descend to an autonomous
operator on that coordinate: the coordinate-generated subalgebra is not
invariant under this generator. For the deck-invariant cosine of6pi theta1
both values receive the common factor9, so the same obstruction applies
within the invariant angular sector. The rational port tests both points
without a symbolic singular root or preferred eigenspace basis.

This is an obstruction to this PARTICULAR scalar heat-lumping route, not
a denial of a pushed cosine probability measure, an enlarged state including
lost angles, a Markovian dilation, or a new originalpoly/RDIC adapter. A
quantile rank1 map or arcsine metric density likewise cannot replace the
full tensor. All forgotten coordinates and branch choices remain compiler
and attachment-response debt.

## A source-derived forced-energy identity and honest smooth hostile

Fresh prospective source2609.23760v1 reads774–820/878–914 derive, on its
unforced inhomogeneous director receiver,

    (1/2)d/dt integral(rho|u|^2+|grad d|^2)
       +2 integral mu(rho)|D u|^2
       +integral |Delta d+|grad d|^2 d|^2=0.

Conservative transport cancels by incompressibility and boundary conditions;
stress work cancels between the two displayed equations. The common coercive
floor for BOTH dissipations is min(underline_mu,1), not underline_mu when
underline_mu>1. The exact code checks0.1,1,10 and keeps this coefficient.
Full director polar/global-lift and boundary assumptions remain source
requirements; a square phase with winding does not automatically supply a
global real angle field satisfying its Neumann hypotheses.

The actual376 recorder supplies a generally FORCED smooth compactly supported
field with pressure0, not that unforced system. On its smooth Euclidean
carrier the appropriate identity is

    (1/2)d/dt ||u||_2^2+nu||grad u||_2^2=integral f dot u,
    f=partial_t u+(u dot grad)u-nu Delta u.

Compact support and divergencefree u justify each integration by parts.
The convection integral vanishes and pressure work is zero; viscosity and
prescribed force remain separate. This is a concrete conservative/viscous/
force-work adapter, not an unforced decay assertion or Gamma/RDIC cast.

For a hostile choose any nonzero compactly supported smooth divergencefree
v=curl(0,0,chi), and a smooth scalar a(t) flat at0, increasing on a nonempty
subinterval of(0,1), and identically1 after1. Then u=a(t)v has compact support,
bounded mixed derivatives, zero initial velocity, uniformly bounded kinetic
energy and a pressure0 force of the above form. The force is constant in
time after1, hence period1 there, matching the source's allowed temporal
class. Yet E'(t)=a(t)a'(t)||v||_2^2>0 during loading. The forcing work is
E'(t)+nu a(t)^2||grad v||_2^2. Thus bounded energy/viscosity/compact support
cannot promote the source's unforced entropy or kinetic decay conclusion
into this actual smooth forced class. No reachable-machine construction,
whole prescribed-force/global-fluid completion or native-poly map follows.
A supplied prescribed-force restriction or exact dissipative work bound
would reopen that comparison.

## The fresh finite torus compression is an operator system

Prospective source2610.01132 gives normal UCP compression and reconstruction
for spectral truncations. Its finite object is explicitly an operator system.
On untwisted one-circle frequencies{-1,0,1}, the compressed unitary shift
is a nilpotent3x3 partial shift. Its product with its adjoint isdiag(0,1,1),
whereas the uncompressed product is1. The finite exact receipt reconstructs
these matrices independently. Therefore UCP/state-space approximation does
not supply multiplication, a Nambu tensor, a finite EML quotient or original
weighted-heat intertwining. A larger operator-system/native positive map
could be useful, but each multiplication/trace/generator guard requires its
own actual receiver proof. This fresh local boundary product supplies a
concrete substantive pass for the attached tensor/ordered-operation facets.
