# Effective central contact comparison and complete local tensor producer

Advisory Theory376. The complete contact spectrum, signed multiplicities,
fixed-u4 conditional weak law, and a3/a4 coefficients from Theory375 are
inputs. The new operands are an explicit total-variation rate after a
specified conditional Markov comparison, and exact full covariant tensor
arrays for subsequent curvature contractions.

The metric is g_(ell,h)=h ell²dx²+h ell^(-2)dy²+4h^(-1)(dc-xdy)²,
volume 2sqrt(h). Central labels are n>=1, sign±, a=1,...,n, j>=0,
with eigenvalue lambda_(n,j)=pi²hn²+(2pi n/h)(2j+1). The whole clock
q4(lambda)=exp(-4Psi(lambda)) has

    q4(lambda)=c4 lambda^(-2) exp[-4J(3lambda/4)],
    c4=exp(-4gamma)(4/3)², 0<J(3lambda/4)<=4/(3lambda).

## A quantitative normal comparison on the entire conditioned label space

Let nu be the limiting central probability with per-signed-copy density

    [c4/Cinf](pi²n²+4pi nv)^(-2)dv,
    Cinf=c4 zeta(2)/(2pi³).

For h>=1, partition v>=0 into cells [j/h²,(j+1)/h²). Let nu_h be the
pushforward under this binning, retaining all n, sign and copy marks. Let
mu_h be the ACTUAL whole-clock central-conditioned discrete law.
Set

    delta_h=16/(3pi²h),
    e_h=4zeta(3)/(pi zeta(2)h²).

Then

    TV(mu_h,nu_h)<=delta_h(1+e_h)+e_h.                  (1)

Proof: With Delta=h^(-2), the uncorrected actual summand is the midpoint
rule c4 Delta f_n((j+1/2)Delta), f_n(v)=(pi²n²+4pi nv)^(-2).
For a positive decreasing f, the sum over all cells of
|Delta f(mid)-integral_cell f| is at most Delta f(0), by bounding each
cell oscillation and telescoping. Multiply by the complete multiplicity
2n and sum n; its L1 error is at most
2c4 zeta(3)/(pi^4 h²)=Cinf e_h. The whole-clock factor is between
exp(-delta_h) and one, so its extra L1 error is at most
delta_h Cinf(1+e_h). Finally, for positive finite measures mu,nu with
nu mass C, TV(mu/mu(1),nu/C)<=||mu-nu||_1/C. This proves (1), including
the actual normalizer and both infinite label sums.

There is also an explicit reverse Markov kernel: conditional on each
(n,sign,a,j), draw v according to nu conditioned on its cell. Binning that
draw returns the same discrete label exactly, while the reverse-then-forward
comparison spreads mu_h into a continuous law whose TV distance to nu
is exactly TV(mu_h,nu_h). These stochastic maps give normal UCP maps on
the corresponding ABELIAN diagonal observable algebras, with their actual
probability states. They do not intertwine the full noncommutative contact
operator algebra or its heat generator.

The limit is directly samplable: n has mass n^(-2)/zeta(2); choose an
equiprobable sign and uniform a in {1,...,n}; independently draw
W=U/(1-U) for U uniform on (0,1), then v=(pi n/4)W. Thus W has density
(1+W)^(-2) independently of the retained integer n. Its mean is infinite.
The derivative and sampling observations keep ALL copies/signs and are
not an identification of a changed scalar marginal with the whole state.

The full unconditioned central mass is O(1/h). Therefore even TV convergence
of these conditional states cannot supply a no-mass-loss full contact
state, a fixed B(H) normal limit, Kähler/RCD hypotheses, or an original81
RDIC/period/core map. This is the specific hostile for source action40.

## Full curvature arrays with a declared convention

In the orthonormal left-invariant frame, [e1,e2]=a e3 with
a=2h^(-3/2). The connection is

    Gamma_(ij)^k=(c_(ij)^k-c_(jk)^i+c_(ki)^j)/2.

The independent exact checker constructs every entry of
R_(ijkl)=<R(e_i,e_j)e_k,e_l> with
R(e_i,e_j)=nabla_i nabla_j-nabla_j nabla_i-nabla_[i,j],
Ric_(jk)=sum_i R_(ijki), and every covariant derivative through order four.
Since tensor components are constant in this frame,

    (nabla_p T)_(i1...ik)
      =-sum_(slots s,m) Gamma_(p,i_s)^m T_(...m...).

The derivative slot itself is included on the next derivative. Consequently
these arrays provide a complete polynomial-time finite local receiver
for ANY specified full contraction of the needed weights, rather than
only a scalar curvature or determinant. Each entry at derivative order m
has homogeneous degree a^(m+2), which is an exact homogeneity guard.

At the first levels this recovers Ric=diag(-a²/2,-a²/2,a²/2),
Rscalar=-a²/2, |Ric|²=3a^4/4, |Rm|²=11a^4/4,
|nabla Ric|²=a^6, |nabla²Ric|²=3a^8/2. Those old norms are used to
validate the new complete arrays needed for arbitrary contractions.
The checker additionally gives all nonzero array entries and higher
derivative norms, retaining the curvature sign and tensor index convention.

The local shortest central fibre has length 2/sqrt(h), is geodesic because
nabla_(e3)e3=0, and is closed in the declared central unit lattice.
Thus shortest closed geodesic length ell_min<=2/sqrt(h). With
|Rm|=sqrt(11)a²/2=2sqrt(11)h^(-3), one obtains the actual diagnostic
ell_min²|Rm|<=8sqrt(11)h^(-4)->0. This directly verifies the source
short-geodesic conclusion on the contact family without importing its
converse or an isospectral compactness theorem. Global periods, ell-marking,
normalized probability trace and geometric volume still differ.

The primary source2609.28380 gives leading a3/a4 derivative terms and
remainder estimates, with external Branson--Gilkey--Orsted constants.
The tensor arrays do not independently prove those imported universal
constants. Full contractions can now be evaluated once the literal
universal formula is pinned; an unspecified 'P3/P4' polynomial is still
a missing input. The spectral a3/a4 and their exact volume conventions
remain the independently proved heat coefficients.
