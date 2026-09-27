# Theory286 — collision jets turn divisors into local residues

Work over C near a supplied point p. For a finite ordered packet
F(s)=product Gamma(d_i s+a_i)^(e_i), assume d_i are nonzero integers,
e_i=±1, and k_i=d_i p+a_i are integers. This is a deliberately bounded
receiver within Fox-H factor packets, not a general Gamma algorithm.
Write h=s-p, m=sum_(k_i<=0)e_i and ell=Log(z) on a supplied branch, z!=0.

For k>=1, Gamma(k+dh)=Gamma(1+dh) product_(j=1)^(k-1)(j+dh).
For k=-n<=0, Gamma(-n+dh)=Gamma(1+dh)/[dh product_(j=1)^n(dh-j)].
Thus F(p+h)=C h^(-m) exp(sum_(r>=1) a_r h^r), with nonzero rational
C the product of ((k-1)!)^e for positive k and ((-1)^n/(d n!))^e
otherwise. These formulas retain the sign of d and reciprocal zeros.

The universal contribution to a_1 is -e*d*EulerGamma and to a_r,
r>=2, is e*(-1)^r*zeta(r)*d^r/r. A positive k additionally contributes
e*(-1)^(r+1)*d^r*H_(k-1)^(r)/r; a nonpositive k=-n contributes
e*d^r*H_n^(r)/r. Only r<=m-1 is needed. These are convergent local
series for sufficiently small nonzero h, obtained from the Gamma recurrence
and the Taylor expansion of log Gamma(1+h). Primary formulas:
[DLMF 5.5](https://dlmf.nist.gov/5.5.E1),
[DLMF 5.7](https://dlmf.nist.gov/5.7.E4).

Replace a_1 by a_1-ell. Define b_0=1 and

    n b_n = sum_(r=1)^n r a_r b_(n-r).

Differentiating the exponential series proves this finite recurrence.
If m>0 the exact residue is exp(-p ell)*C*b_(m-1); if m<=0 it is zero.
Consequently a pole of order m requires precisely a regular (m-1)-jet.
The coefficient ring is a formal polynomial presentation in ell,
EulerGamma and named zeta values, interpreted at their actual constants;
no algebraic independence is asserted.

Examples at p=0:

- Gamma(s)^2: residue -2 EulerGamma-ell.
- Gamma(s)^3: residue ((3 EulerGamma+ell)^2+3 zeta(2))/2.
- Gamma(s)Gamma(-s): residue ell, not the result obtained by erasing a sign.
- Gamma(s)^2/Gamma(-s): residue -1.
- Gamma(1-s)/Gamma(-s)=-s: no pole and zero residue.

Multiplying Gamma(s)^2 by Gamma(1+s) changes its residue to
-3 EulerGamma-ell although its pole divisor at zero remains of order two.
Pole counts alone therefore do not determine residues. Erasing one of three
coincident occurrences loses the quadratic ell term; retaining only a first
jet for that triple pole loses information too. A branch change ell->ell+2pi*i*n
acts on both the polynomial and exp(-p ell); branch dependence is not a
floating-point fitting residual.

For a finite positively oriented contour bounding a region in which the
integrand is meromorphic, no poles on the contour, the integral divided by
2pi*i is the sum of these residues. More generally an oriented difference
of contours must be the actual boundary of that region. This is a native
finite-contour transfer with an exact additive residual. It says nothing
about an infinite Mellin-Barnes line unless end contributions, convergence
sector and pole separation are supplied independently. For Gamma(s)Gamma(-s)
a small positive circle about zero has normalized integral ell exactly.

The constructor returns all factor occurrences, leading coefficient, signed
order, regular jet and branch-polynomial residue. Unsupported nonintegral
local arguments are rejected, not approximated. The regular-jet method
extends beyond the present bounds mathematically; the executable bounds
are finite engineering guards. No global Fox-H contour or analytic
continuation is synthesized automatically.
