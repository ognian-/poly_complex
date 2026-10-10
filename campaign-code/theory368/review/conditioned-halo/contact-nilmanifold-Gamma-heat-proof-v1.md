# Actual contact heat and the original Gamma clock on the retained nilmanifold

This is receiver-local written mathematics following the frozen contact-heat
question and independent goals. The source supplied contact normalization;
the spectral calculation below is independently reconstructed and is not its
CMC theorem. The existing Theory364 nilmanifold is an antecedent. All broader
commitments remain pending and automatic promotions remain zero.

Let N be the compact quotient of real Heis coordinates (x,y,c) by the actual
integral left action

    (a,b,C).(x,y,c)=(x+a,y+b,c+C+a y).

The retained seam is (x,y,c)->(x+1,y,c+y). Keep the connection
alpha=dc-xdy, its central period one, and curvature -dx wedge dy. For any
fixed ell>0 put

    g_ell=ell^2 dx^2+ell^-2 dy^2+4 alpha^2,
    E1=ell^-1 partial_x,
    E2=ell(partial_y+x partial_c),
    E3=(1/2)partial_c.

The three forms dx,dy,alpha and the dual frame descend under every lattice
generator. Each E_i is orthonormal for the stated metric. In coordinates
det(g_ell)=4, its Riemannian volume is 2 dxdy dc, and its total volume is 2
on the fundamental unit strip. Normalize probability as dm=dxdy dc. All
three frame divergences for this volume are zero and [E1,E2]=2E3. Direct
substitution verifies the full tensor, inverse, shear and bracket in the
independent symbolic receipt. A scalar determinant cannot retain alpha or
its curvature/bracket.

On C-infinity(N), the actual positive Laplace--Beltrami operator is

    H_ell=-(E1^2+E2^2+E3^2).

The integration-by-parts identity on the compact boundaryless manifold is
<f,Hf>=sum_i ||E_i f||_2^2. Its closed form has the metric H1 domain and
its nonnegative self-adjoint closure has H2 domain. These are the standard
compact smooth elliptic and Friedrichs foundations, explicitly imported.
Its heat is conservative, positive, self-adjoint and probability preserving.
Its kernel consists of constants because N is connected and the full frame
spans its tangent bundle. There is no artificial interval boundary condition:
the shear seam is part of the compact manifold and of its Sobolev domains.

Central circle translations preserve this tensor. Fourier decomposition in
c therefore gives an orthogonal sum of sectors n in Z. A sector function is

    f(x,y,c)=exp(2pi i n c) u(x,y),
    u(x+1,y)=exp(-2pi i n y) u(x,y),
    u(x,y+1)=u(x,y).

For n!=0, u is a section with the stated magnetic seam, not a periodic scalar
function on an ordinary torus. The Hilbert norm and derivative domain use
those unitary seam conditions. Substituting the full differential operator
gives

    H_ell,n=-ell^-2 partial_x^2
             -ell^2(partial_y+2pi i n x)^2+pi^2 n^2.

For n=0 this is the actual anisotropic flat two-torus operator. Its first
nonzero eigenvalue, from the complete integer Fourier basis, is
4pi^2 min(ell^2,ell^-2), and the remaining zero mode is the global constant.

For n>0 set D1=partial_x, D2=partial_y+2pi i n x and
A_n=ell^-1 D1-i ell D2. The operators D1,D2 are skew-adjoint on smooth
sections under their matching unitary seams. Their commutator is 2pi i n.
Consequently

    A_n* A_n= -ell^-2 D1^2-ell^2 D2^2-2pi n.

Thus every vector in this sector has Rayleigh quotient at least
pi^2 n^2+2pi n. Conjugation gives the same lower bound with |n| for negative
n. No full classification of Landau levels is needed for the first gap.

The lower bound is attained in sector n=1 by the actual theta function

    u_ell(x,y)=sum_(m in Z) exp(2pi i m y)
                             exp(-pi ell^2(x+m)^2).

For fixed ell>0 the Gaussian dominates every polynomial derivative factor
uniformly on compact x,y charts; the series and every derivative converge
absolutely and uniformly there. It defines a smooth section. Reindexing
m+1 proves the required x seam, and its y seam is periodic. Every summand
is annihilated by A_1, as direct differentiation shows, so A_1 u_ell=0.
It is nonzero because its value at x=y=0 is a strictly positive Gaussian
sum. Hence exp(2pi i c)u_ell is an actual global smooth eigenfunction of
H_ell with eigenvalue pi^2+2pi and mean zero. Complex conjugation supplies
the negative central sector. These all-series statements are written
analytic arguments, not consequences of a finite term truncation.

For |n|>=1 the lower pi^2 n^2+2pi|n| is at least pi^2+2pi. Orthogonal
central decomposition and the complete n=0 Fourier spectrum therefore prove
the exact full gap

    gap(H_ell)=min(4pi^2 min(ell^2,ell^-2), pi^2+2pi).

In particular gap(H_1)=pi^2+2pi and gap(H_2)=pi^2. The latter is attained
by the actual globally defined base function exp(2pi i x). These are two
metrics on the SAME compact marked receiver N. Their volume density, total
volume, integral cohomology and retained connection periods agree, but their
full tensors and exact gaps differ. This is a receiver-local falsifier of
determinant/period-only spectral identification. It is stronger than comparing
two unrelated spaces. It does not identify either metric with the original
weighted angular/deck tensor or its original coordinate marking.

Finally retain the actual original Gamma-clock exponent and its law:

    Psi(s)=(1/2) integral_0^infinity exp(-z)
                         log(1+3s/(4z^2)) dz,
    integral exp(-st) lambda_u(dt)=exp(-u Psi(s)), u>0.

Define the NEW operator L_ell=Psi(H_ell) by the spectral functional calculus.
Equivalently its channel at time u is

    T_u=integral exp(-t H_ell) lambda_u(dt)=exp(-u L_ell).

The probability integral is well-defined and conservative without a finite
mean of lambda_u. It gives an actual scalar normal Markov receiver on
L-infinity(N,dm), with fixed expectation f->integral_N f dm. Matrix
amplification preserves positivity because this is a classical Markov kernel.
The original clock law is unchanged, and strict increase of Psi on s>0
proves

    gap(L_ell)=Psi(gap(H_ell)),
    ||T_u-E_N||_(L2->L2)=exp(-u Psi(gap(H_ell))).

The two same-volume metrics consequently have different original-clock gaps.
This supplies a genuine changed geometric heat/clock producer and its exact
first spectrum. Its absolute metric units are essential: H_ell above has no
original angular (2pi)^-2 form normalization. Any rescaling is an explicitly
changed receiver and must enter Psi accordingly.

The original crossed algebra has a different carrier, full tensor, normalized
trace and nonscalar fixed expectation retaining 81 group coefficients.
No isometry, trace-preserving intertwiner, cellular address map or equality
with that original generator has been supplied. An independent clock copy
would still be needed for a stochastic product implementation; this spectral
construction supplies no sampler. Finite primitive QMS entropy theorems do
not apply merely because this diffuse scalar heat has constant fixed algebra.
No optimal entropy constant, original Ricci flow, CMC boundary theorem,
Kähler/Hodge cycle, building action or native CLI port is inferred.

The successor should retain the actual full tensor/connection and compare
this heat with the existing native graph nilmanifold and its chain/cochain
marking, then test any proposed original-poly/RDIC intertwiner with its metric,
domain, trace and fixed-algebra guards. Retained full history still needs its
finer clock path and actual initialized flow observer. A local heat solution
does not close any broader parent.
