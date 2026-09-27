# A positive trace-spectral Gamma/Fox-H client

Let a,nu>0, dmu(x)=x^(a-1)exp(-x)dx/Gamma(a) on(0,infinity), and
M=L-infinity(mu), with faithful normal probability trace tau(f)=integral f dmu.
The positive affiliated multiplication operator Delta_nu=x^nu is densely
defined and self-adjoint on its maximal L2 domain. This constructs the
operator, trace and spectral measure, rather than requesting them as inputs.
It is a commutative finite von Neumann receiver, not a subfactor tube algebra
or a group Laplacian.

Functional calculus gives

    N(lambda)=tau(1_[0,lambda](Delta_nu))
             =lowergamma(a,lambda^(1/nu))/Gamma(a),
    tau(kernel Delta_nu)=0, tau(1)=1.

As lambda decreases to0, N(lambda)~lambda^(a/nu)/Gamma(a+1), by integrating
exp(-x)=1+O(x). We call a/nu the spectral-density exponent; any named
Novikov–Shubin convention must specify its possible factor2. Betti/kernel
rank alone cannot distinguish these receivers.

## Heat, Mellin and determinant: actual constructions

For real t>0 the heat trace is h_nu(t)=integral exp(-t x^nu)dmu(x).
Tonelli and absolute convergence give, on0<Re(s)<a/nu,

    Mellin(h_nu)(s)=Gamma(s)Gamma(a-nu*s)/Gamma(a).

Indeed integrate t first after y=t x^nu. The Gamma integral is the
standard [DLMF5.9.1](https://dlmf.nist.gov/5.9.E1); the displayed formula
here follows directly by the two substitutions. Mellin inversion applies
to this smooth integrable weighted heat function and its exponentially
decaying Gamma product on an interior vertical line; see the scoped
inversion framework in [DLMF2.5](https://dlmf.nist.gov/2.5).
This identifies the parent unequal-slope packet with an individual heat
trace, not merely a difference of two otherwise unconstructed contours.

The initial branch is real t>0. Holomorphic extension to Re(t)>0 agrees
by dominated differentiation. We make no positive heat assertion on the
entire larger sector of the analytically continued Mellin–Barnes function.
The poles (a+n)/nu have residues
(-1)^(n+1)Gamma((a+n)/nu)/(n!nu Gamma(a)). Shifting an upward contour
rightward gives h=right-contour minus crossed residues, with the parent
strict sector and tail guards. The sign is not optional.

Near0, x^(a-1)|log x| is integrable; at infinity exponential decay makes
|log x| integrable too. Thus this affiliated operator is determinant class
in the logarithmic-moment sense, with

    det_tau(Delta_nu)=exp(tau(log Delta_nu))=exp(nu psi(a)).

Differentiating the Gamma integral is justified on a compact positive
a-interval by those same majorants. No chain complex or L2 torsion has
been constructed, and no unrelated determinant port is discharged.

## An explicit all-time error bound

Taylor's theorem gives |exp(-x)-sum_(n<N)(-x)^n/n!|<=x^N/N! for x>=0.
Multiply by x^(a-1)exp(-t x^nu)/Gamma(a), integrate, and substitute
y=t x^nu. Consequently

    h_nu(t)=sum_(n<N) (-1)^n Gamma((a+n)/nu)
                    /(n!nu Gamma(a))*t^(-(a+n)/nu)+R_N(t),
    |R_N(t)|<=Gamma((a+N)/nu)/(N!nu Gamma(a))*t^(-(a+N)/nu).

This holds for EVERY real t>0, though it is useful primarily at large t.
It independently reconstructs the negative crossed residues. The nu=1
case is h_1(t)=(1+t)^(-a), an elementary/EML specialization. nu=1/2,2
are genuine unequal-slope fractional spectral examples. Twenty-seven
exact coefficient checks and the parent analytic transfer witness are
retained. The executable restricts a,nu to rational[1/2,2],N<=3.
Its inherited literal parser requires strings with reduced numerator
absolute value<=32 and denominator<=16, including time. The `Q` input tag
describes these parameters, not generally transcendental output constants.

This joins real trace rank, pole geometry, exact contour residuals and heat
asymptotics in one actual receiver. It does not assert arbitrary Fox-H
positivity, rational Betti data, a Jones invariant or a global rigidity law.
