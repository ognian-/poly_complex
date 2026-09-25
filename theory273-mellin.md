# Theory273 — logarithmic-cover continuation and actual unipotent monodromy

Main argument for independent review. Retain the Theory272 family
Theta(s)=Gamma(s)^3 Gamma(a-s), 1<Re(a)<2, H_+ on c=1/2,
H_- on c=-1/2, normalized upward with exp(-sL), and transfer P_a(L).
This argument constructs a new receiver; it never assigns an ordinary
vertical integral outside its convergence strip.

## 1. A native differential equation

Put D=d/dL and z=exp L. On |Im L|<2pi, H_+ satisfies

    [D^3 + exp(L)(D+a)] H_+ = 0.                         (1)

Here is a direct contour proof, including a necessary guard. Choose
0<c<min(1/2,Re(a)-1), so BOTH c and c+1 lie strictly between 0 and Re(a).
Moving H_+ to c and between c,c+1 crosses no poles. All derivatives on
compact substrips are dominated by the exponential vertical decay.
The functional equation

    s^3 Theta(s)=(a-s-1)Theta(s+1)

then gives (1), after u=s+1 and D exp(-sL)=-s exp(-sL). Using c=1/2
without this guard could cross the a-pole when Re(a)<=3/2.

For comparison this is G_(1,3)^(3,1)(z | 1-a;0,0,0) in the
[DLMF definition](https://dlmf.nist.gov/16.17), after changing its integration
variable's sign. The sign/order agree with the
[Meijer differential equation](https://dlmf.nist.gov/16.21).
We do not apply the simple-pole hypergeometric formula to coincident lower
parameters; the following confluence is proved directly.

## 2. Three entire solutions on the logarithmic cover

For r near zero define

    F_r(L) = exp(rL) sum_(n>=0)
              (-1)^n (a+r)_n/(1+r)_n^3 * exp(nL).         (2)

The coefficients have successive ratio -(a+r+n)/(1+r+n)^3. Uniformly on
compact a,r,L sets avoiding denominator poles this is O(n^-2); hence (2)
and all parameter derivatives converge locally uniformly. It is entire in
L. With O=D^3+exp(L)(D+a), coefficient comparison gives

    O F_r = r^3 exp(rL).

Thus F_j=partial_r^j F_r|_(r=0), j=0,1,2, are homogeneous solutions.
As real L=x tends to -infinity, F_j(x)=x^j+O(exp(x)(1+|x|^j)), with the
same differentiated estimates. Their Wronskian tends to 2 and is constant
because (1) has zero D^2 coefficient. They form a basis at every finite L.

Let C=3 EulerGamma+psi(a), K=psi1(a)+pi^2/2. Then the actual continuation is

    Hhat_+(L)=Gamma(a)/2 [F_2+2C F_1+(C^2+K)F_0].        (3)

To establish the SAME initial germ, not merely an ODE solution, use the
inherited contour transfer on the positive real z ray. The absolutely
convergent c=-1/2 integral gives H_-(x)=O(exp(x/2)) as x->-infinity, so
H_+(x)=P_a(x)+O(exp(x/2)). Formula (3) has the same polynomial leading
part P_a(x) and an exponentially small remainder. Their difference solves
(1), hence is a constant combination of F_0,F_1,F_2 on the initial strip.
Its leading polynomial must vanish. All three constants are zero.

This proves that (3) is the unique entire continuation in the L-plane of
the original H_+ germ. It is holomorphic in a on the stated strip, by locally
uniform convergence. It agrees with the earlier angular Abel limits on its
edges. Define Hhat_-=Hhat_+-P_a. This continues the actual H_- germ too,
but it satisfies the INHOMOGENEOUS equation

    O Hhat_- = -exp(L)(D+a)P_a,

not the homogeneous equation of Hhat_+. The contour offset is retained.

## 3. Explicit convergent residue series

Write H_n=sum_(k=1)^n 1/k and H_n^(2)=sum_(k=1)^n 1/k^2, both zero for n=0.
Differentiating the coefficient of (2) gives the globally convergent formula

    Hhat_+(L)= sum_(n>=0) (-1)^n Gamma(a+n)/(2(n!)^3) exp(nL)
                 * [(L+C_n)^2+K_n],                       (4)
    C_n=psi(a+n)+3 EulerGamma-3H_n,
    K_n=psi1(a+n)+pi^2/2+3H_n^(2).

Each summand is also the residue at s=-n of Theta(s)exp(-sL), from the
local Laurent expansion of Gamma. Equation (3) proves the global sum
without an unjustified closure of an infinite contour. Multiplicity three
is essential to the logarithmic quadratic and the two r derivatives.

## 4. Actual monodromy, now distinct from contour transfer

Let h=2pi*i and M act by L->L+h. From F_r(L+h)=exp(rh)F_r(L),

    M F_0=F_0,
    M F_1=F_1+h F_0,
    M F_2=F_2+2h F_1+h^2 F_0.

Consequently

    (M-1)^2 Hhat_+ = -4pi^2 Gamma(a) F_0,
    (M-1)^3 Hhat_+ = 0,
    F_0 = _1F_2(a;1,1;-exp L).                            (5)

The first expression is not identically zero, since F_0 tends to 1 as
real L->-infinity and Gamma(a)!=0. It MAY vanish at particular z; no
pointwise nonvanishing theorem is asserted. The orbit of this solution
spans the full three-dimensional homogeneous solution space: the coefficient
of F_2 is nonzero, and the two successive differences recover F_1 and F_0.
This is a length-three unipotent monodromy block, not finite-order sheet
identification. Shifts by any integer multiple of h obey the same formulas.

For the contour-transfer polynomial P_a, the central second sheet difference
is the constant -4pi^2 Gamma(a), as previously proved. For Hhat_+ it is
instead -4pi^2 Gamma(a)F_0. For Hhat_- it is
-4pi^2 Gamma(a)(F_0-1). These distinct responses pinpoint the data that a
transfer-only observer loses. The third difference vanishes for all three,
but agreement of that observer does not identify the functions.

## 5. Bounds and authority

The proof extends one fixed, integer-slope gamma packet through a regular
linear ODE and a uniformly convergent Frobenius family. It is not a theorem
that arbitrary Fox H packets have such a finite-order ODE. No ordinary
vertical integral, arbitrary damping prescription, or finite EML expression
is asserted outside the original strip. A, branch, contour, solution germ
and path data remain in the receiver.

Exact finite checks validate recurrence and response algebra only. Numerical
integral/series comparisons, if used, are diagnostics, not analytic proof.
Discovery origin: manual functional equation and Frobenius construction;
the primary DLMF formulas check normalization and signs independently.
