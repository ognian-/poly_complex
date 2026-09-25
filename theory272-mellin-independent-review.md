# Theory272 — independent review of the angular Abel Mellin boundary

Baseline `a436032b688980c514780ae6f0e5e21968ab7c75`.
Reviewed draft: `theory272-mellin.md`, SHA256
`db82b704a97877254fe8e19cb942e2600075068b4ff47617e9951be30bad261f`.
Advisory review, `automatic_promotions = 0`; main admission remains separate.

## Verdict

The angular Abel limit, local uniformity including all finite a-derivative
orders, and both three-sheet **transfer** identities are supported. No
blocking mathematical error was found. The right boundary value is a new
one-sided regularized receiver, not convergence of the old improper integral.
The compact-neighborhood Cauchy argument below independently verifies the
parameter-derivative claim without differentiating an asymptotic expansion.

## 1. Inputs actually used and their scope

The proof needs the pinned Theory271 open-sector identity for

\[
\Theta(s,a)=\Gamma(s)^3\Gamma(a-s),\quad 1<\Re a<2,
\quad H_+(L)-H_-(L)=P_a(L),\quad |\Im L|<2\pi,
\]

with normalized upward contours at c=+/-1/2. Only the triple pole at s=0
lies between these contours. The Theory270 residue polynomial and sign are
retained, not redefined. The previously proved failure of the ordinary right
boundary integral is used only to distinguish receivers; the new existence
proof does not depend on rerunning that divergence argument.

The primary asymptotic input was independently checked at
[DLMF 5.11.9](https://dlmf.nist.gov/5.11#E9): gamma on vertical lines has
the usual polynomial factor and exponential e^(-pi|y|/2), uniformly for
bounded real parts. The bounded imaginary parts of a simply translate y,
changing the estimate by a bounded factor. Gamma has no zeros and its poles
are excluded by this strip, as recorded at
[DLMF 5.2](https://dlmf.nist.gov/5.2).
Neither source states this campaign's angular Abel theorem or transfer
identities; those are local deductions from the pinned family.

## 2. One integrable bound, including compact parameter neighborhoods

Fix compact K in {1<Re a<2} and a bounded real interval X for x. Choose
rho>0 so the closed rho-neighborhood K_rho still lies inside the strip,
and choose delta>0 with sup_(K_rho) Re a <= 2-delta. The gamma bound gives,
on c=-1/2 and uniformly for a in K_rho and x in X,

\[
|\Theta(-\tfrac12+iy,a)e^{-(-1/2+iy)L}|
\le C(1+|y|)^{-1-\delta}e^{-2\pi|y|+y\Im L}.                 \tag{1}
\]

On a bounded y interval the estimate follows by continuity: no gamma pole
meets this contour. Thus the same form can be taken for all y after enlarging
C. The x contribution is e^(x/2), bounded on X.

For sigma=+/-1 and 0<=epsilon<=pi set
L_epsilon=x+i sigma(2pi-epsilon). On the formerly bad tail sigma*y>=0,
the exponential in (1) is e^(-epsilon|y|)<=1. On the opposite tail it is
e^(-(4pi-epsilon)|y|)<=e^(-3pi|y|). Therefore

\[
                  g(y)=C(1+|y|)^{-1-\delta}                    \tag{2}
\]

dominates all these left integrands and is integrable. Uniform convergence
on bounded y intervals, followed by this common tail bound, proves

\[
H_-(L_\epsilon,a)\longrightarrow H_-(L_0,a)
\]

locally uniformly in x and a. No estimate at Re a=2, no global uniformity
over the whole open a-strip, and no arbitrary derivative in L follows.

**All finite a derivatives.** For each a in K, Cauchy's formula on a circle
of a fixed smaller radius inside K_rho bounds the r-th a derivative of
the integrand by r! rho_0^(-r) times a common envelope of form (2).
Thus differentiation through both the integral and the epsilon-limit is
valid for each fixed finite r. This establishes the draft's derivative
claim independently. The draft's alternative log^r(2+|y|) factors are also
integrable against the negative-power margin; no derivative-order-uniform
constant is claimed by either route.

## 3. Actual path and existence of the regularized right value

For each positive epsilon, L_epsilon lies inside the original strip, so

\[
H_+(L_\epsilon,a)=H_-(L_\epsilon,a)+P_a(L_\epsilon).
\]

The previous section and holomorphy of P_a imply the actual limit

\[
\mathcal A_\sigma H_+(x,a)=H_-(x+2\pi i\sigma,a)
                                      +P_a(x+2\pi i\sigma).    \tag{3}
\]

This is not a formal assignment to the divergent integral: the left side
is a limit of well-defined original integrals. Conversely no boundary
dominated convergence for H_+ is claimed. The exact multiplier relative
to the boundary integrand is

\[
e^{i\sigma\epsilon s}=e^{i\sigma\epsilon c}e^{-\sigma\epsilon y}.
\]

It damps the bad tail but grows on the other tail; the other tail's larger
existing decay pays for that growth. Consequently this angular approach
must not be silently replaced by e^(-epsilon|y|), a two-sided exterior
approach, a principal value, or an arbitrary regulator. Agreement with
those other receivers would need a separate theorem.

## 4. Sheet-aware transfer differences, not monodromy of H

Put G=Gamma(a), C=3 EulerGamma+psi(a), Q=psi1(a)+pi^2/2, so
P_a(L)=G((L+C)^2+Q)/2. For a general formal step h,

\[
P_a(x+h)-P_a(x-h)=2Gh(x+C),
\]
\[
P_a(x+h)-2P_a(x)+P_a(x-h)=Gh^2.
\]

Setting h=2pi i gives exactly

\[
R_+-R_-=4\pi i\Gamma(a)(x+C),\qquad
R_+-2R_0+R_-=-4\pi^2\Gamma(a).                                \tag{4}
\]

These identities retain normalized upward orientation and the definition
R_sigma=AbelH_+(L_sigma)-H_-(L_sigma). Equal exponentials of the three L
values do not identify the values of H_- or erase their branch labels.
The nonzero second difference is a property of this transfer polynomial;
it neither computes the individual H monodromy nor constructs analytic
continuation outside the closed strip.

Independent SymPy expansion with formal G,C,Q,h gives zero residual for
both displayed polynomial identities; h^2=-4pi^2. This is an exact finite
algebra check only, not quadrature or an analytic convergence certificate.

## 5. Hostiles and remaining scope

* Re a tending to 2 removes the uniform integrable power margin; compact
  subsets of the open strip are essential to the stated proof.
* Reversing the right-minus-left orientation reverses the transferred
  residue; the supplied upward convention is retained.
* Finite a derivatives retain the margin. L derivatives introduce powers
  of y, so arbitrary L differentiation at the boundary is not licensed.
* Ordinary H_+ boundary convergence is not restored by an Abel value.
* This receiver uses the specific inward angular path. Other paths and
  regularizations, continuation beyond the sector, and full monodromy
  remain unclaimed.

Independent reconstruction and primary-source checking support admission
of the two new results within precisely these guards. No atlas, grammar,
search default, old evidence, or corpus source was changed by this review.
