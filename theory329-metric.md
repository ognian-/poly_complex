# Theory329 — a supported Green range meeting the actual A1 metric patch

Conditioned native geometric lane after combined blind freeze commit
`29290e6a6`. Mathematical baseline: Theory328 closure
`57bdceed7c490a302806eb0b39db406251657984`.
`automatic_promotions=0`. Written smooth/functional arguments, exact polynomial
companions, source-scoped theorems and proposed global extensions are distinct.

The operation constructed below is a support-aware inverse on a specified
Laplacian range, with an explicit metric-weighted estimate. Its executable
family **manufactures** `f=Delta_g psi` and returns its certified geometric
mean-zero inverse. It is not a solver for arbitrary entered forcing, even
arbitrary forcing supported in the same patch. Section5 gives an exact
separator for that extension.

## 1. Actual carrier, metric and support

Retain Theory328's marked irrational torus with theta=sqrt(2), its quotient
by ±1 and Kummer resolution X. Retain its16 disjoint resolved balls, radius
`0<R<=1/16`, the positive scale s and its specified smooth cutoff metric

`g=chi*s^2*g_flat+(1-chi)*g_A1`

inside a resolved ball and `s^2*g_flat` outside. In particular g is exactly
g_A1 where rho<=R/2. It is smooth, positive and Hermitian; the global cutoff
does not prove the Kähler condition or Ricci flatness.

Choose one marked exceptional point and its actual chart

`(X,Y,Z,[xi:eta])=(u,u*v^2,u*v,[1:v])`,

with `u=x+iy`, `v=p+iq`. The other chart is `u'=u*v^2,v'=1/v`.
For the quotient's radial coordinate,
`rho^4=|u|^2(1+|v|^2)^2`. Put

`a=R^4/128`, `e=|u|^2`, `r=|v|^2`,
`Omega={e<a,r<1}`.

The closed support region e<=a,r<=1 has
`rho^4<=4a=R^4/32<(R/2)^4`. Thus it lies strictly inside the region of
the **actual modified metric**, not the old flat torus region. It is compact
in this chart, including u=0; the exceptional curve is not a boundary.
Extension by zero outside the chart is legitimate only after the cutoff
is supplied, not for an arbitrary function of v on the chart.

Define one literal smooth plateau cutoff on the real line:

```text
eta(t)=exp(-1/t) for t>0, and0 for t<=0,
b(t)=eta(1-t)/(eta(1-t)+eta(t-1/4)).
```

The denominator is everywhere positive. The usual differentiated
`exp(-1/t)` polynomial-times-exponential formula gives all derivatives
zero at t=0; hence b is smooth, equals1 for t<=1/4, equals0 for t>=1,
and lies in [0,1]. In particular the product cutoff extends smoothly by
zero at both support boundaries. For a real amplitude c set

`psi_c=c*r*b(2e/a)*b(2r)`.

Its global zero extension is smooth and has support e<=a/2,r<=1/2,
compactly contained in Omega.
The executable companion accepts bounded rational c; the written argument
is not restricted to rational amplitudes. It uses one mathematical family,
not one independent example for every sampled c or patch.

## 2. Native divergence, density and nonconstant forcing

Pulling back the Euclidean plus Fubini–Study metric gives exactly

```text
g_A1=|du|^2+|v^2du+2uvdv|^2+|vdu+udv|^2
     +|dv|^2/(1+|v|^2)^2.
```

Write

```text
A=1+r+r^2, d=e(1+4r)+(1+r)^-2,
C=(xp+yq)(1+2r), T=(xq-yp)(1+2r),
D=e(1+4r+r^2)+A/(1+r)^2.
```

In ordered real coordinates (x,y,p,q), its matrix and density-weighted
inverse are

```text
G=[[A,0,C,T], [0,A,-T,C], [C,-T,d,0], [T,C,0,d]],
W=[[d,0,-C,-T], [0,d,T,-C], [-C,T,A,0], [-T,-C,0,A]].
```

Direct multiplication gives `GW=D I`, `det G=D^2`, and
`dV_g=D dx dy dp dq` on the support. Thus `W=D G^-1`.
Each column has zero coordinate divergence. For example the first is

```text
partial_x d-partial_p C-partial_q T
=2x(1+4r)-[2x(1+2r)+4xr]=0;
```

the third is `-partial_x C+partial_y T+partial_p A=0`; the other
two follow by the displayed expressions, not a diagonal-metric assumption.
The companion checks all four identities as polynomials after clearing
only positive powers of 1+r, and checks the full matrix inverse identity.

Use the nonnegative real scalar Laplacian `Delta_g=d_g^*d`. In any real
coordinate chart, before any local cancellation,

```text
d_g^* alpha=-(sqrt(det G))^-1
             partial_i(sqrt(det G)*G^ij*alpha_j),
Delta_g psi=-D^-1 partial_i(W_ij partial_j psi).
```

On this A1 patch the proved divergence cancellation reduces it to
`-D^-1 sum_ij W_ij partial_i partial_j psi`. This simplification is **not**
asserted on the global transition shell, where g is generally non-Kähler.
Define `f_c=Delta_g psi_c` using this actual formula on the support and
zero elsewhere. Smoothness and the strict support margin make this the
global geometric Laplacian of psi_c.

In the plateau `e<=a/8,r<=1/8`, psi_c=cr, so the real Hessian has only
`H_pp=H_qq=2c`. Consequently

`f_c=-4c*A/D`.

On the exceptional curve u=0 this is `-4c(1+r)^2`. For c=1,
`f(0,0)=-4`, whereas `f(u=0,v=1/4)=-289/64`.
The forcing is genuinely nonconstant on the modified exceptional patch.
It is not the old torus forcing, which vanished identically there. Outside
the plateau the differentiated cutoffs, off-diagonal W entries and metric
density all remain in the actual defining formula.

## 3. Global geometric mean, domain, adjoint and uniqueness

The carrier X is closed and connected. Global integration by parts gives

```text
integral_X f_c dV_g=0,
integral_X |d psi_c|_g^2 dV_g=integral_X psi_c*f_c dV_g.
```

These use the actual volume and formal adjoint above; no circle measure,
cohomological energy identity, or Ricci-flat volume theorem is substituted.
Define the actual geometric projection

`P_g psi=psi-(Vol_g X)^-1 integral_X psi dV_g`.

For this family its numerator is an explicit finite positive integral
(times c), since angular integration in each complex coordinate gives pi:

`c*pi^2*integral_0^a integral_0^1
       r*b(2e/a)*b(2r)*D(e,r) dr de`.

The denominator is the actual volume of the retained globally specified
metric g(s,R). This defines the mean; an entered scalar, circle Haar mean
or numerical quadrature is not treated as its proof. In particular changing
s outside the support generally changes the global mean even though the
local forcing remains unchanged.

Set `u_c=P_g psi_c`. Then `Delta_g u_c=f_c`, and u_c is smooth and in
`H^2(X,g) intersect L2_0(X,dV_g)`. The weak operator on H1 uses the native
Dirichlet form; its smooth representative here lies in that operator's
domain. If two smooth mean-zero solutions have this forcing, their difference
h has `integral |dh|^2=integral h*Delta h=0`. Connectedness makes h
constant and its geometric mean makes h=0. This proves native uniqueness
without borrowing a spectral constant. Outside the forcing support u_c is
generally a constant, not falsely asserted zero.

## 4. Explicit supported Poincaré and inverse estimates

This argument holds for any smooth real phi compactly supported in Omega,
not only the executable one-dimensional family. On Omega,

```text
1/4<=D<=Dmax=1+6a,
lambda_max(G)<=M=4+5a.
```

Indeed r<=1 gives `A<=3`, `d<=5a+1`; the Hermitian trace bounds
the largest real metric eigenvalue. The positive determinant expression
gives the density lower bound, and
`A/(1+r)^2<=1`, `1+4r+r^2<=6` gives the upper bound.

Extend phi by zero to the real box in x. For each fixed (y,p,q), its
x support lies in `[-sqrt(a),sqrt(a)]`. The fundamental theorem and
Cauchy–Schwarz, integrated over that interval, give

`integral phi^2 dx <=4a*integral (partial_x phi)^2 dx`.

Fubini and the actual metric bounds now give

```text
||phi||_L2(g)^2 <=4a Dmax integral |grad_Euclidean phi|^2,
||d phi||_L2(g)^2 >=(1/(4M)) integral |grad_Euclidean phi|^2,
||phi||_L2(g)^2 <=C_P^2 ||d phi||_L2(g)^2,
C_P^2=16a(4+5a)(1+6a).                         (1)
```

This is a Dirichlet/support estimate, not the Poincaré constant of every
global mean-zero function. Define the precise supported forcing range

`F_Omega=Delta_g(C_c^infinity(Omega))`.

The map is injective on compactly supported potentials by the same energy
argument. Thus the support-aware operation

`G_Omega(Delta_g phi)=P_g phi`

is well-defined. Writing f=Delta_g phi, (1), the energy identity and
Cauchy–Schwarz give, for phi!=0,

```text
||phi||_L2^2 <=C_P^2 <phi,f>
             <=C_P^2 ||phi||_L2 ||f||_L2,
||G_Omega f||_L2 <=||phi||_L2 <=C_P^2 ||f||_L2,
||d G_Omega f||_L2^2 <=C_P^2 ||f||_L2^2.          (2)
```

Projection onto geometric mean-zero functions contracts L2. Therefore
the support-aware inverse has the explicit intrinsic estimate (2), with
no imported circle gap and no global Ricci assumption. The support bounds
also give for the emitted family

`||u_c||_infinity<=|c|`,
`||u_c||_L2(g)^2<=10a(1+6a)c^2`,

using `0<=r*b(2e/a)*b(2r)<=1`, its geometric volume at most
`pi^2*a Dmax<10a Dmax`, and L2 contraction. The constants in (1),(2)
are local to the fixed A1 region and do not acquire an s^-2 flat factor;
the global mean does depend on the whole metric.

## 5. Exact separator: supported mean-zero forcing is not this range

Let

`h=x*b(2e/a)*b(2r)`.

It is smooth, supported in the same patch, and has geometric integral0
because D and the cutoff are even in x. But
`integral h*x dV_g=integral x^2*b(2e/a)*b(2r)*D >0`.
The coordinate x is harmonic on the whole A1 chart: its Hessian is zero
and the proved W-divergence cancellation gives `Delta_g x=0`.
For any phi compactly supported in Omega, local integration by parts twice
(with no boundary term) gives

`integral x*Delta_g phi dV_g=integral phi*Delta_g x dV_g=0`.

Therefore `h notin F_Omega`. This is an actual obstruction to replacing
the supported-potential range by all supported geometric mean-zero forcing.
It does not claim h has no global Green solution; it shows this certified
operation does not construct that solution. Arbitrary global forcing and
unrestricted global inverse norms remain different obligations.

## 6. Read-only source challenge and guard survival

After the combined blind freeze, the mirrored
Fu–Ouyang `2609.33632v1`, *Rigid and Nonrigid Isotropic Nef Classes on K3
Surfaces*, was read in place. Source TeX SHA256
`98cce251be87af03b3107f7a1fb0db6948d2f1d0f6b09e141abdd3fabc98e334`;
source archive SHA256
`17f0bbc39038393ffc2d85c3a12fc7f459a3712e132f73949805efe8010f905b`.
The exact intake packet records sections/line anchors and mismatch conditions.

Its Kummer construction (lines1775–1841) makes the inherited torus-form
representatives vanish near the fixed points. Its subsequent forcing is
likewise locally constant there. This does not supply the present nonconstant
patch operation; sections1–5 reconstruct it directly from the inherited metric.
Its fixed normalized measure and complete general Green proposition (lines614–803)
require an actual Ricci-flat Kähler metric, and its quantitative kernel
estimate uses Ricci=0. Its Rayleigh/diameter argument (lines1850–1939) also
uses the Ricci-flat Haar-normalized measure and a Ricci-flat estimate.
None of those hypotheses has been proved for our cutoff-glued global
Hermitian g. They are source-scoped, not transported to this receiver.

The A1 metric alone is locally induced Kähler. That local fact, or global
Hermitian positivity, does not certify the global Kähler/Ricci-flat claim.
The local divergence identity was checked directly and does not erase this
mismatch. No current-rigidity, GH-collapse, building or perfectoid statement
is inferred from the supported scalar Green operation.

## 7. Companion execution and authority

`apoly/theory329_metric.py` exposes `fixture`, `receive_packet`, `certificate`.
Inputs and returned nested data are copied. It rejects changed receiver,
metric, mean, sign, forcing family or inverse scope; boolean patch IDs;
floats/noncanonical rationals; excessive rational/amplitude resource inputs;
out-of-range radius/scale/patch; and probes outside the two plateaus. Guard
failures raise ValueError rather than manufacturing an accepted result.
The public family is a bounded rational-amplitude manufactured forcing;
the wider smooth support-range proof is explicitly not its general solver.

Eleven new tests passed. They independently differentiate the holomorphic
embedding to reconstruct the real Gram matrix and cross signs, check all
symbolic inverse/divergence identities, verify nonconstant exceptional
forcing values, strict support margin, metric-weighted constants, linearity,
immutable packet behavior, and semantic/resource hostiles. They do not
replace smooth cutoff, Fubini, integration-by-parts or Hilbert projection
arguments by finite sampling. No inherited test suite was rerun as a trust
ritual. Root alone adjudicates atlas/grammar and benchmark consequences.
