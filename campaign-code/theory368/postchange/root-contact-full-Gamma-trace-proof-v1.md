# Complete Gamma trace threshold on the retained contact receiver

This is a receiver-local written reconstruction by root. The prospective goal
was frozen in root-contact-full-Gamma-trace-expected-v1.json before this proof.
It extends the positive zerocentral lower bound in the surprise-reader packet;
that earlier bounded conclusion remains valid. The source's general Campanato
equivalence is not used. No native executor, benchmark discharge or original
angular expectation intertwiner is asserted.

Retain the actual compact quotient N with lattice action
(a,b,C)(x,y,c)=(x+a,y+b,c+C+ay), a,b,C integral. Let alpha=dc-xdy and, for fixed
positive ell,h, use the full metric

    g = h ell^2 dx^2 + h ell^-2 dy^2 + (4/h) alpha^2.

Normalized Haar measure is dx dy dc on the unit fundamental region; the actual
Riemannian volume is its constant multiple 2 sqrt(h). On smooth functions the
nonnegative heat operator is

    H = -(ell^-2/h) d_x^2 -(ell^2/h)(d_y+x d_c)^2 -(h/4)d_c^2.

The invariant vector fields have zero Haar divergence. This fixes the actual
operator, units and self-adjoint nonnegative closure used below. We do not
replace the manifold by a flat torus or change its central period.

## An actual complete spectral decomposition

Fourier decomposition of the period-one central circle splits L2(N) into
orthogonal sectors indexed by n in Z. A function in sector n is
e^(2 pi i n c) u_n(x,y), with the ACTUAL lattice conditions

    u_n(x,y+1)=u_n(x,y),
    u_n(x+1,y)=e^(-2 pi i n y)u_n(x,y).

For n=0 this is the full flat base torus. Its eigenbasis is
e^(2 pi i(p x+q y)), (p,q) in Z^2, with eigenvalues

    lambda_0,p,q = (4 pi^2/h)(ell^-2 p^2+ell^2 q^2).

For n nonzero expand u_n in its genuine y Fourier series,
u_n(x,y)=sum_k phi_k(x)e^(2 pi i k y). The seam says exactly
phi_k(x+1)=phi_(k+n)(x). Every integer k has the unique representation
k=r+n j, j in Z, for r in {0,...,|n|-1}. Define f_r(x+j)=phi_(r+n j)(x)
for 0<=x<1. The seam makes this a consistent unfolding into |n| copies of
L2(R), and Parseval gives the EXACT unitary norm identity

    integral_[0,1]^2 |u_n|^2 dx dy = sum_r integral_R |f_r(s)|^2 ds.

This construction also works for negative n: residues are taken modulo |n|,
and j changes sign with n. It is surjective at the L2 level by folding each
f_r back to its coefficient sequence. Thus no eigenmodes have been omitted.
For smooth seam-compatible coefficients, the operator becomes on each copy

    -(ell^-2/h) d_s^2 +(ell^2/h)(2 pi)^2(r+n s)^2 + pi^2 h n^2.

After translating by r/n and dilating by the positive oscillator scale, this
is the standard one-dimensional harmonic oscillator. Its Hermite functions
form a complete orthonormal basis, with levels

    lambda_n,j = pi^2 h n^2 +(2 pi |n|/h)(2j+1), j=0,1,... .

There are precisely |n| copies of every level in sector n. The usual Hermite
completeness can also be read from the density of polynomials times a Gaussian
in L2(R): if a function is orthogonal to them, its Gaussian-weighted entire
Fourier transform has every derivative at zero equal to zero and hence
vanishes, so the function vanishes. Hermite functions are Schwartz. Folding
their translates gives locally uniformly convergent smooth Fourier series,
including all derivatives, with the displayed actual shear seam. They are
therefore actual smooth eigenfunctions on N, rather than formal sector modes.
The complete unitary decomposition determines the closure of H and all its
spectral multiplicities. No geometric Weyl-law approximation is required.

## The original Gamma clock fixes the summability exponent

Keep the unchanged exponent

    Psi(s) = (1/2) integral_0^infinity e^-z log(1+3s/(4z^2)) dz.

For s>0 let b=sqrt(3s)/2. Splitting the logarithm gives the exact identity

    Psi(s) = log(b)+gamma+R(s),
    R(s) = (1/2) integral_0^infinity e^-z log(1+z^2/b^2) dz,
    0<R(s)<=1/b^2=4/(3s).

Here gamma=-integral e^-z log(z) dz. Positivity and the bound follow from
0<log(1+v)<=v and integral e^-z z^2 dz=2. For every fixed u>0 and every
s>=s0>0 this supplies finite positive constants c,C such that

    c s^(-u/2) <= exp(-u Psi(s)) <= C s^(-u/2).

The constants depend on u,s0, and the original units. They are not uniform
as the frozen metric degenerates. The positive gap of the actual fixed metric
allows this comparison for every nonconstant eigenmode.

The trace of T_u=exp(-u Psi(H)), as a nonnegative operator on L2(N,Haar), is
the following exact nonnegative series, interpreted in [0,infinity]:

    1 + sum_(p,q)!=(0,0) exp(-u Psi(lambda_0,p,q))
      + 2 sum_(n>=1) n sum_(j>=0) exp(-u Psi(lambda_n,j)).

Since all summands are nonnegative, reordering and lower bounds do not hide
cancellation. A positive diagonal operator is trace class precisely when this
series is finite. Its trace is the same under the constant renormalization of
Riemannian volume; it is not the normalized algebra state tau_N.

## Exact criterion, including both endpoints

Write p=u/2. The zerocentral lattice series is comparable, for fixed ell,h,
to sum_(p0,q0)!=(0,0)(p0^2+q0^2)^(-p). Dyadic shells prove that it converges
if and only if p>1, equivalently u>2. At u=2 each dyadic shell has a positive
lower bound. This preserves the surprise-reader's earlier subspace divergence.

Now use the ACTUAL central spectrum. For n>=1, constants depending only on h
bound lambda_n,j above and below by positive multiples of n^2+n(j+1).
If p<=1, the sum in j already diverges for any fixed n. If p>1, elementary
integral comparison for the decreasing positive function gives

    sum_(j>=0) (n^2+n(j+1))^-p
       = n^-p sum_(j>=0)(n+j+1)^-p
       comparable to n^-p n^(1-p) = n^(1-2p).

For example the integral from n+1 to infinity gives a positive lower bound
constant times n^(1-p), and its value plus the first term gives the upper
bound. Multiplicity n turns this into n^(2-2p)=n^(2-u). Consequently the
central trace sum converges EXACTLY when 2-u<-1, or u>3. At u=3 it is
comparable to the divergent harmonic series; 2<u<3 diverges as well.

Therefore, for EVERY fixed ell,h>0 and u>0,

    T_u on L2(N,Haar) is trace class if and only if u>3.

This is a complete result for the retained actual nilmanifold and unchanged
Gamma law. The channel remains positive, conservative and contractive at
every u>0, with tau_N(1)=1 and a positive spectral gap; these facts never
imply finite Hilbert trace. The dimension-three threshold follows the full
oscillator multiplicities, which the base-torus lower bound alone could not
decide. No claim of finite first moment of the Gamma law is introduced.

## Continuity and authority boundaries

At each fixed intrinsic Ricci time h=(1+12t)^(1/3), the criterion is unchanged.
The constants and eigenvalues change with t and ell. This is an autonomous
channel statement at a frozen geometry, not a nonautonomous Gamma evolution,
time-uniform trace bound, entropy optimum or heat comparison with the compact
Kahler extension. Original angular/deck algebras and the retained nonscalar
81-coefficient expectation still require actual maps and domain comparisons.

The broader trace/state/metric and original RDIC commitments remain pending.
This closes only the new receiver-local full-spectrum trace question. It is
one contact/Gamma family together with its ground-state, Ricci and regularity
companions; generated receipts do not become independent training examples.
Exact local formulas and full written analysis have proved scope, while any
native port, general source theorem and benchmark claims keep separate guards.
