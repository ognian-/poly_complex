# Theory287 paired-Gamma receiver — independent analytic review

Reviewer: native-solid agent, not the analytic author. Advisory acceptance
within the printed guards; main alone admits and `automatic_promotions=0`.
The pre-computation design and proof/code/data pins are in the adjacent
independent-review JSON files. No author artifact was changed.

## Actual convergence and contour orientation

I checked the classical [Gamma reflection identity](https://dlmf.nist.gov/5.5.E3)
directly against the primary source. It applies away from the integers and
identifies the same meromorphic integrand, including each repeated factor.

On either half-integral vertical line, the modulus is exactly

    pi^r cosh(pi*y)^(-r) exp(-c*u+y*theta).

Using cosh(pi*y)>=exp(pi*abs(y))/2 and the normalized line measure
dy/(2*pi) gives the coefficient (2*pi)^r/(pi*delta) for the TWO tails.
There is no missing factor of two or pi. For either horizontal cap,
|sin(pi*(x+i*T))|²=sin²(pi*x)+sinh²(pi*T). The printed sinh lower
bound for T>=1 is correct, each cap has length1, and normalization and
the sum of two caps give exactly the printed cap constant. The maximum
of exp(-u*x) is attained at one of the two endpoints even when u<0.

A positive rectangle travels upward on the right and downward on the left,
so its vertical contribution is H_(3/2)-H_(1/2). Only the pole at1 is
enclosed. Locally sin(pi*(n+h))=(-1)^n sin(pi*h), proving the residue
sign (-1)^(nr). The translation factor q=(-1)^r exp(-ell) gives
(q-1)H_(1/2)=q P_(r-1), which simplifies to the printed denominator
1-(-1)^r exp(ell), with its printed sign.

At |theta|=r*pi, the relevant vertical-tail modulus approaches the
positive constant (2*pi)^r exp(-c*u), so absolute convergence really
fails. This is not an unsupported assertion about conditional convergence.
On compact subsets of the strict strip delta has a positive uniform lower
bound, and u is bounded. The resulting locally uniform integrable majorant
justifies holomorphy of the vertical integral. It therefore justifies the
removable continuations; finite symbolic computations do not do that work.

## An independent beta-integral reconstruction

This review also obtained the value by a different route. On c=1/2,
substitute x=exp(2*pi*y). Direct algebra gives

    H_(1/2)^(r)(ell)
      =2^(r-2) pi^(r-2) exp(-ell/2) B(a,b),
    a=r/2-i*ell/(2*pi), b=r/2+i*ell/(2*pi).

The strict sector is exactly Re(a)>0 and Re(b)>0. The substitution uses
positive real x and its real logarithm; it does not choose a new branch
for the supplied ell. The primary [Euler beta integral and Gamma quotient](https://dlmf.nist.gov/5.12.E1)
and its [positive-half-line form](https://dlmf.nist.gov/5.12.E3) were checked
directly with these guards.

Gamma recurrence then yields, on the common convergence strip,

    H^(r+2)(ell)=(ell²+r²*pi²) H^(r)(ell)/(r*(r+1)).

The reflection identity supplies the two bases
H^(1)=1/(1+exp(ell)) and H^(2)=ell/(exp(ell)-1). Consequently the numerator
polynomials obey

    P_0=1, P_1=-ell,
    P_(r+1)=(ell²+r²*pi²) P_(r-1)/(r*(r+1)).

Equality on an open set identifies the polynomials everywhere; no
convergence of H^(r) beyond its own strip is inferred. This independently
reconstructs the four executable polynomials and, with the author's contour
argument, the all-positive-integer-r identity. It also explains every
interior numerator zero: the roots are ell=i*pi*j with j of parity r and
|j|<r. At each such point the derivative of the denominator is -1, so the
continued value is -P'(ell), exactly as printed.

## Exact execution, branch checks, and inherited bridge

The independent controls generated the expected polynomials from the
beta/Gamma recurrence, not the author's polynomial dictionary or sine
Taylor expansion. In the supplied audit runtime they checked 108 supported
packets: r=1..4, u in {-2,0,3/2}, and all strict-strip half-integer
theta/pi values. All values, 216 vertical constants, and 108 horizontal
constants agreed exactly. All six interior removable branches for r<=4
were checked, including both signs at r=3 and r=4. The r=4 values at
ell=0 and ell=2*pi*i differ despite having the same exponential, so the
supplied logarithm cannot be collapsed to a principal value.

Twenty-six malformed or boundary inputs were rejected, including Boolean
multiplicity, absent/extra fields, non-string rationals, zero denominators,
out-of-bound fractions, both sector endpoints, an outside-sector point,
T<1, wrong coefficients, and wrong branch. The beta recurrence additionally
checked 45 exact polynomial roots through r=10. This last check does not
extend the executable service beyond r=4.

Reproduction recipe for the independent grid: generate the recurrence above
symbolically with P[1]=1 and P[2]=-ell; for each r=1..4 and each listed u,
take v=k/2 for integers -2*r+1<=k<=2*r-1 and T=1. Compare the constructor
to P[r]/(1-(-1)^r exp(u+i*pi*v)), using -P[r]' at the six removable
branches; reconstruct the two tail constants and cap constant directly
from their printed formulas. This explains every count in the JSON.

Two reviewer-environment failures are retained honestly: the audit wrapper
did not retain the stdin PYTHONPATH assumption, then did not retain a relative
digest path. Explicit absolute import and input paths resolved them. The
second run had already completed the mathematics before failing only at
digest collection. Neither was an author-code or mathematical failure.

I also read the separate root-owned `theory287_mellin_bridge.py` and its
four-row JSON. It preserves all 2r ordered Gamma occurrences at point 1,
compares the actual Theory286 collision constructor to (-1)^r P, and
retains exp(-ell) as the separate point-one prefactor. Substituting
zeta(2)=pi²/6 is sufficient for the required jets 0..3: the odd contributions
cancel and no zeta(4) jet is required. This is a legitimate necessary-input
replay and bridge, not independent evidence for tail convergence.

## Disposition and remaining boundary

No defect found in the written analytic result or bounded constructor.
Recommend guarded admission of the actual paired-Gamma infinite-line
receiver, its rightward contour transfer, and branch-aware removable
values. All numerical/symbolic controls are one mathematical family;
there was no quadrature and no promotion from finite checks.

This is a classical special-function identity in a newly supplied receiver,
not a new classical identity, a general Fox-H contour theorem, a generic
spectral Mellin binding, or unrestricted analytic continuation. Reopen for
changed factors, multiplicities, line positions, sector, branch, input
bounds, orientation, or claimed contour class. The source-native solid
category guards are unrelated to this analytic receiver and are not
silently transferred to it.
