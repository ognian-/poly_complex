# Theory330 — genuinely supplied forcing on the actual A1 Dirichlet receiver

Baseline `02211a841a79365b8f6006e0e10470072aaa1857`, Theory329. The global
Kummer metric is unchanged: smooth positive Hermitian, not proved globally
Kahler or Ricci-flat. The receiver change to a bounded zero-trace Dirichlet
problem is explicit, never a silent enlargement of the old global inverse.
`automatic_promotions=0`. Root owns adjudication and manifests.

## 1. Actual chart, domain, measure and operator

Keep the marked A1 chart (X,Y,Z,[xi:eta])=(u,u*v^2,u*v,[1:v]), with
u=x+iy, v=p+iq; e=x^2+y^2, r=p^2+q^2. For 0<R<=1/16 set a=R^4/128 and
Omega={e<a,r<1}. Its closure has rho^4<=4a=R^4/32<(R/2)^4, so the whole
domain lies in the region of the actual inherited metric equal to g_A1.
Omega is a bounded product of disks, hence a connected Lipschitz domain
(with corners). The exceptional curve u=0 is interior, not a boundary.

The previously reconstructed exact metric and density are retained:

```text
A=1+r+r^2, d=e*(1+4r)+(1+r)^-2,
C=(xp+yq)*(1+2r), T=(xq-yp)*(1+2r),
D=e*(1+4r+r^2)+A/(1+r)^2,
G=[[A,0,C,T],[0,A,-T,C],[C,-T,d,0],[T,C,0,d]],
W=[[d,0,-C,-T],[0,d,T,-C],[-C,T,A,0],[-T,-C,0,A]].
```

GW=D I, det G=D^2, dV_g=D dxdy dpdq and W=D G^-1. The operator has the
nonnegative convention Delta_g=-D^-1 div(W grad). Its column divergence
vanishes on this chart, not automatically on the global cutoff shell.

## 2. Coercivity and a genuine weak inverse

On Omega, 1/4<=D<=Dmax=1+6a. Both G and W are the realifications of
positive Hermitian two-by-two matrices whose trace is A+d<=M=4+5a.
Therefore lambda_max(G),lambda_max(W)<=M and
W>=1/(4M) I. These are actual metric bounds, not imported circle or
Ricci-flat spectral constants.

For a compactly supported smooth v, extend by zero in the x direction and
apply the fundamental theorem and Cauchy--Schwarz on [-sqrt(a),sqrt(a)].
It gives integral v^2 dx <=4a integral |partial_x v|^2 dx. Fubini, the
density upper bound, and W's lower bound give

```text
||v||_L2(g)^2 <= CP^2 E(v),
CP^2=16*a*M*Dmax,
E(v)=integral_Omega grad(v)^T W grad(v) dxdy dpdq.
```

Density extends this inequality to H0^1(Omega). On this Hilbert space the
bilinear form B(u,v)=integral grad(u)^T W grad(v) is continuous (upper
constant M) and coercive (lower constant 1/(4M)) in the Euclidean gradient
norm. For every actual f in L2(Omega,dV_g),
L_f(v)=integral f*v*dV_g is continuous. Lax--Milgram gives a unique u_f in
H0^1(Omega) with B(u_f,v)=L_f(v) for every v in that space. Equivalently,
u_f uniquely minimizes E(v)/2-L_f(v). This constructs a linear weak inverse
of the actual Dirichlet operator; it does not require mean-zero forcing.

Testing by u_f, then using the supported Poincare inequality, gives

```text
E(u_f)=<f,u_f>_g,
||u_f||_L2(g) <= CP^2 ||f||_L2(g),
E(u_f) <= CP^2 ||f||_L2(g)^2.
```

Uniqueness follows from B(u,u)=0 and zero trace. No global mean subtraction
is appropriate on this receiver. This is a complete Hilbert-space argument,
not a finite Galerkin or sampled spectral assertion. The runtime binds the
forcing and exact estimates to this uniquely defined solution. It does not
emit the solution as an explicit function, or claim a numerical PDE solver.

## 3. Supplied forcing, exact norms and the old obstruction

The default input is f=1 on Omega, supplied independently of any potential.
It has positive geometric integral and cannot lie in
Delta_g(C_c^infinity(Omega)), yet the Dirichlet inverse above solves it.
Its exact squared L2 norm and geometric integral both equal

```text
Vol_g(Omega)=pi^2*[a*(3/2-log(2))+5*a^2/3].
```

The bounded executable encoding accepts canonical rational polynomials of
total degree<=8 with at most32 distinct monomials, or the unchanged hostile
h=c*x*b(2e/a)*b(2r), c!=0. The theorem is for all actual L2 forcing, not
only these encodings. A supplied polynomial's mean and squared norm are
integrated exactly: odd monomials vanish; disk angular moments are factorial
rationals; the remaining density integral is a rational plus rational log2,
times pi^2. No quadrature value is a theorem. If B is the sum of absolute
polynomial coefficients, all coordinates are bounded by1 and
||f||_g^2<=10*a*Dmax*B^2 (using pi^2<10). This supplies entirely rational
upper bounds for the weak solution's norm and energy.

The inherited h has geometric mean zero but integral x*h*dV_g!=0. Since x
is harmonic on the A1 chart, no compactly supported smooth potential has
Laplacian h. This old separator remains true. It does not obstruct a zero-
trace Dirichlet weak solution; the missing moment is carried by its boundary
conormal flux. In the weak normal-trace sense,

```text
integral_Omega x*f*dV_g=-<conormal_flux,trace(x)>.
```

Indeed integrate -div(W grad u) against x, use div(W grad x)=0 and zero
trace of u. Flux W grad u lies in H(div), so its generalized normal trace
is defined; this identity needs no smooth-boundary classical solution.
The zero extension of u is in global H1 but has a boundary distribution in
its Laplacian. It is not a global Green solution with forcing f alone.
The default constant forcing already exposes that distinction by nonzero
total mass. No H2 regularity at corners or evaluated boundary flux is claimed.

## 4. Two exact portable kernels, with their real premises

The immersion source `2609.37665v1` uses overlap coercivity before its graph
path argument (TeX444--457 and483--511). For finite real observation vectors
v_i with positive weights, our Gram C=sum w_i*v_i*v_i^T must be positive
definite. Sylvester's criterion checks this exactly. The rational lower bound
lambda_min(C)>=det(C)/trace(C)^(n-1) gives
sum w_i*|A v_i|^2 >= lower*|A|_F^2 for every rectangular A. Rank-deficient
observations are rejected; shrinking one direction worsens the bound.
This is a finite observation kernel, not proof that some native overlap is
open/spanning. Connectivity alone cannot glue gauges or higher comparisons.

The Ball source `2609.36163v1` (TeX79--123) has a separate variational basis
producer followed by a signed quadratic checker. Our bounded checker takes
a symmetric real matrix A with positive diagonal, shifts d, and either a
supplied flip-local-maximum epsilon or enumerates at most2^8 signs. For
Q(epsilon)=epsilon^T A epsilon-2*d^T epsilon,

```text
Q(epsilon)-Q(flip_j epsilon)
 =4*[epsilon_j*((A epsilon)_j-d_j)-A_jj].
```

Every nonnegative flip difference certifies simultaneous OPEN slab avoidance for
ell_j(z)=sum A_ji*z_i/A_jj, c_j=d_j/A_jj at z=epsilon, with ||z||^2=n.
The thresholds are weak |ell_j(z)-c_j|>=1; equality is allowed. For A=I,d=0
all margins are zero and every sign point lies exactly on the thresholds,
so no avoidance of closed slabs or strict >1 claim follows.
Nonsymmetric input is rejected. The checker does not construct the source's
compactness/rotation basis minimizer for arbitrary functionals, and does not
cast this finite vector witness into native metric forcing automatically.

Source TeX pins: immersion
`03cd3c6dcc04a35cd95ff8dc50752851fcc010bb039bb3e099e5b51e06a7a438`;
Ball `e590be4a5b22a0de5828b5d34afbe77353f3ece205fd00dad21b8e8a9bec08db`.
The preceding read-only literature reviewer is reused, not counted as a new
blind or independent reader. No mirror mutation occurred.

## 5. Executable authority and remaining debt

`apoly/theory330_metric.py` exposes fixture/receive_packet/certificate and
the three named local operations. The PDE certificate is exact forcing,
metric identity, exact norm and bound data plus the written analytic proof;
it is not kernel-checked functional analysis. The overlap and flip outputs
are exact finite algebraic certificates. All native receiver, density,
coefficient, resource, boundary and mean guards remain explicit.

Global Green existence and its effective global norms, gluing local harmonic
ambiguities, evaluated conormal flux, global Kahler/Ricci-flat realization,
and an emitted numerical or closed-form Dirichlet solution remain distinct
debts. The old compact-support inverse and its obstruction are preserved,
not rewritten retrospectively as this new Dirichlet receiver.
