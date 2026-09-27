# An actual Fox-H adapter to the octic projective period coordinate

## 1. A literal integral, not matching unrelated Gamma packets

For a,b>0 set

    J_ab(u)=integral_(x,y>0) x^(a-1)y^(b-1) exp(-x-y-u sqrt(xy)) dx dy.

This is holomorphic on Re(u)>-2. Indeed sqrt(xy)<=(x+y)/2 gives an
integrable exponential majorant on compact subsets of that half-plane,
also after any number of u derivatives. On |u|<2 expand the exponential
under that majorant to obtain the convergent series

    J_ab(u)=sum_(m>=0) (-u)^m Gamma(a+m/2)Gamma(b+m/2)/m!.

These Gamma integrals use [DLMF5.9.1](https://dlmf.nist.gov/5.9.E1).
For real u>0, Tonelli and the substitution v=u sqrt(xy) give

    Mellin(J_ab)(z)=Gamma(z)Gamma(a-z/2)Gamma(b-z/2),
    0<Re(z)<2 min(a,b).

Mellin inversion gives the upward vertical contour on this strip. Stirling
decay is exp(-pi |Im z|), so the analytic contour has strict sector
|arg u|<pi. In the convention Gamma(b_j+B_j z) and
Gamma(1-a_i-A_i z), this is H_(2,1)^(1,2) with upper pairs
(1-a,1/2),(1-b,1/2) and lower pair(0,1). The integral above fixes the
continuation through u=0; substituting a negative argument into a principal
log contour at its sector boundary without continuation is not permitted.
[Mellin framework](https://dlmf.nist.gov/2.5).

Put x2=eta2*X2 and x5=eta5*X5, with eta2^8=eta5^8=-1. In the
rotated X coordinates the ACTUAL octic polynomial is
sum Xj^8+s*X0^4*X1^4+t*X3^4*X4^4. The following integral uses the
normalized rotated monomial form (the original x-form contributes the
constant phase eta2^alpha2*eta5^alpha5). Renaming X to x and substituting
yj=xj^8 in this positive orthant exponential integral gives

    integral x^(alpha-1) exp(-F_s,t) dx
      =8^-6 Gamma(alpha2/8)Gamma(alpha5/8)
         J_(alpha0/8,alpha1/8)(s) J_(alpha3/8,alpha4/8)(t).

This is initially a relative exponential integral. It is NOT by itself a
marked compact Betti period, nor does it fix the full integral Pham matrix.
The stated constant rotation phase cancels from the projective ratio below;
it must be restored for an absolute comparison of original forms.
The following differential identification is the precise adapter we prove.

## 2. Exact local projective identification

Coefficient recurrence gives

    (4-u²)y''-(1+2a+2b)u y'-4ab y=0.

For a=b=p/8, p=1 or3, its normalized even/odd solutions are

    E_p(u)=2F1(p/8,p/8;1/2;u²/4),
    O_p(u)=u*2F1(p/8+1/2,p/8+1/2;3/2;u²/4).

They satisfy E(0)=1,E'(0)=0,O(0)=0,O'(0)=1, and
J_aa=Gamma(a)^2 E_p-Gamma(a+1/2)^2 O_p. The equation and normalization
also follow from [DLMF15.10.1--2](https://dlmf.nist.gov/15.10), without
assigning transcendental values rational Betti authority.

The Schwarzian of r_p=O_p/E_p is

    {r_p,u}=(u²+11)/(2(u²-4)²),   p=1,3.

It has the same three initial values(0,1,0) in both cases. The Schwarzian
equation solves analytically for r''' near r'=1, so uniqueness of the
analytic ODE implies r_1=r_3 exactly as germs, not just to checked order.

Theory294's independent Griffiths--Dwork computation obtains the same
Schwarzian and normalized initial data for the marked Hodge coordinate.
Therefore these literal Fox-H combinations compute THAT local projective
period coordinate exactly:

    r(u)=Gamma(a)^2/Gamma(a+1/2)^2
              *[J_aa(-u)-J_aa(u)]/[J_aa(-u)+J_aa(u)]
        =u+11u³/192+... .

This identifies a normalized analytic coordinate used by the actual Hodge
equations. It does not identify an arbitrary Fox-H value with a Betti class,
recover the absolute period matrix, or produce a subvariety. Gamma constants,
branches and initial data cannot be discarded because an ODE matches.

## 3. Independent positive spectral product and collision

On independent probability Gamma measures of shapes a,b>0, take the positive
affiliated multiplication operator Delta=x^nu y^mu, nu,mu>0. Its trace is1,
kernel trace0, and its heat trace has Mellin transform

    Gamma(z)Gamma(a-nu z)Gamma(b-mu z)/(Gamma(a)Gamma(b)),
    0<Re z<min(a/nu,b/mu).

The log moment is integrable and equals nu*psi(a)+mu*psi(b); the determinant
is its exponential. Independence and functional calculus justify this actual
product receiver. At nu=mu=1/2 its heat trace is J_ab/Gamma(a)Gamma(b), so
the same integral has both a positive spectral and a projective-period use,
through separately proved adapters, not equality of the underlying objects.

If a/nu=b/mu=r, the first rightward poles collide. Expanding the two Gamma
factors and retaining their multiplicity gives the leading heat term

    Gamma(r)/(nu mu Gamma(a)Gamma(b)) * t^-r
                  *(log t-psi(r)-EulerGamma*(nu+mu)).

The remaining contour may be placed between that pole and the next, with
Stirling decay; hence the error is O(t^(-r-epsilon)) for any sufficiently
small positive epsilon. This is a large-time assertion, not an all-time
error certificate. With a=b=nu=mu=1 it is (log t-EulerGamma)/t, independently
consistent with the exact integral exp(1/t) E1(1/t)/t. Forgetting duplicate
Gamma factors loses the logarithm. Unequal first poles instead give the
simple-pole coefficient in the executable packet.

No group/subfactor Laplacian or L2 torsion is identified here. Full compact
period normalization and native cycles on new nonlinear Hodge branches are
separate remaining construction problems. The exact code verifies recurrence,
Schwarzian, normalized jets and collision coefficients; the arguments above
supply the analytic authority.
