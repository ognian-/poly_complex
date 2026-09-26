# Theory280 Mellin — independent guarded-confluence review

ADVISORY. Accept the controlled split-pole construction and same-germ
monodromy limit at the stated parameter guard. `automatic_promotions=0`;
main owns admission. The reviewer previously suggested the split-pole family
as a Wave37 candidate, but did not write the author's analytic proof or code.
This is independent proof reconstruction, not blind discovery or an
independent mathematical lineage. No author file or receipt was changed.

## 1. Uniformity and the contour guard

For 5/4<Re(a)<2 and |epsilon|<1/8, the contour Re(s)=1/2 separates the
three left pole families from a+nonnegative integers. On compact subsets
of these parameters and the strip |Im(L)|<2pi, the product of four Gamma
factors is bounded by a polynomial in |Im(s)| times exp(-2pi|Im(s)|).
The Mellin exponential contributes exp(Im(s)Im(L)). This gives a common
integrable majorant on every compact substrip, including polynomial
factors from L derivatives. Parameter derivatives can alternatively be
controlled by Cauchy estimates on a slightly larger compact parameter
neighborhood, avoiding a separate nonuniform differentiated asymptotic.
Thus joint holomorphy and locally uniform differentiated confluence hold.
The vertical Gamma estimate was checked against
[DLMF5.11.9](https://dlmf.nist.gov/5.11#E9); its sector estimates support
compact-parameter uniformity. No global uniformity at the parameter boundary
or for unbounded Im(a) is claimed.

The two lines c=1/4 and c+1=5/4 are both left of every right pole and right
of every left pole. This is exactly why the narrower a guard works. The
functional equation gives s(s^2-epsilon^2)Theta(s)=(a-s-1)Theta(s+1).
Substitution D exp(-sL)=-s exp(-sL) gives the printed operator with the
**plus** e^L(D+a) term. The sign/order also agree with the specialization
of [DLMF16.21.1](https://dlmf.nist.gov/16.21#E1). The direct contour argument,
not that normalization cross-check, proves the equation for this actual germ.

## 2. Stable basis and exact Wronskian

The ratio of consecutive Frobenius coefficients has order n^-2 locally
uniformly away from denominator poles. It proves convergence, all required
parameter derivatives and entire-L continuation of the series. Direct
coefficient comparison yields the inhomogeneous term r(r^2-epsilon^2)e^(rL);
at r=0,+epsilon,-epsilon it vanishes.

The symmetric divided differences in equation(4) are removable at zero:
Taylor expansion in r cancels the constant and odd/even terms as appropriate.
The dependence of F on epsilon is itself even. The limits are exactly the
first two r derivatives used in Theory273, not derivatives along an
unspecified diagonal parameter curve.

The raw exponent ordering(0,epsilon,-epsilon) gives Vandermonde determinant
2epsilon^3. The basis-change determinant is epsilon^-3. The absence of a
D^2 coefficient makes the Wronskian constant in L, so it is exactly2.
For fixed nonzero complex epsilon, writing each derivative column as
e^(rL)(v_r+O(e^L)) makes the asymptotic calculation valid even when some
exponentials grow as real L tends to minus infinity. The total exponent
sum is zero. Removability extends the same nonzero Wronskian to epsilon=0.

## 3. The residue comparison identifies the same germ

Shifting to Re(s)=-1/2 crosses precisely s=-epsilon,0,+epsilon; the next
left poles have real parts below -7/8. Their residues have exactly the
three coefficients printed in equation(5), with c+ multiplying the
e^(+epsilon L) leading solution. The shifted integral and its first two
L derivatives are O(e^(x/2)) for L=x real tending to minus infinity.

The author's leading-Vandermonde step is valid for complex epsilon, not
just distinct real exponents. More explicitly, the fundamental derivative
matrix has the form (V_epsilon+O(e^x)) diag(e^(r_j x)), where V_epsilon
is the invertible exponent Vandermonde. If a solution and its first two
derivatives are O(e^(x/2)), its constant coefficient vector is therefore
O(e^((1/2-max_j Re(r_j))x)), which tends to zero since max_j Re(r_j)<1/8.
This proves equality of the integral and residue-series solution on the
original strip, rather than merely equality of their differential equations.

The apparently singular stable coefficients are holomorphic because the
initial value vector is holomorphic and the stable fundamental matrix has
determinant2. Inverting it at one fixed initial-strip point proves genuine
removability; the resulting entire-L expansion converges locally uniformly
on parameter/argument compacta. This avoids treating numerical cancellation
of divergent Gamma residues as analytic proof.

I separately expanded Gamma near zero through its linear term and
Gamma(a+epsilon) through its quadratic term. The cancellations give
A0/Gamma(a)=((3gamma+psi(a))^2+psi1(a)+pi^2/2)/2,
A1/Gamma(a)=3gamma+psi(a), and A2/Gamma(a)=1/2, agreeing with equation(7).
The left-contour continuation subtracts the leading exponential residue
packet and is generally inhomogeneous; it is not silently identified with
the homogeneous H+ receiver.

## 4. Actual monodromy and exact companions

For h=2pi i, each entire series has integer powers of e^L and hence the
raw solutions acquire phases1,e^(h epsilon),e^(-h epsilon). These phases
are distinct for nonzero epsilon in this disk. Conjugating that diagonal
action by the divided-difference matrix gives equation(8) and its unipotent
limit. The limiting second difference of the same H is
h^2 Gamma(a)F0, while its third difference vanishes. F0 is nonconstant
(its first e^L coefficient is -a); no pointwise nonvanishing claim follows.
The three finite-epsilon residue coefficients are nonzero, so the orbit
has the asserted three-dimensional span. The unipotent cubic is not valid
before confluence; the distinct-eigenvalue annihilator is retained.

`apoly/theory280_mellin_review.py` imports no author code. It checks the
symbolic all-index recurrence ratio, Wronskian basis factor, Laurent-residue
cancellation and monodromy through the independent matrix

    N_epsilon = [[0,1,0],[0,0,2],[0,epsilon^2/2,0]],
    N_epsilon^3 = epsilon^2 N_epsilon.

This is an auxiliary spectral interpolation generator; it is **not** an
assertion that D acts on the full Frobenius functions by that constant
matrix. Functional calculus at h=2pi i gives the actual monodromy. The
distinction matters away from integer logarithmic-sheet translations.

A separate 40-digit diagnostic compares the full complex vertical integral
with three correctly normalized 1F2 solutions at
a=3/2+i/16, epsilon=(1+i)/32, L=-1+i/7. Its absolute discrepancy is
4.05006618658e-39. This tests signs and normalization in a complex-parameter
fixture but provides no analytic bound or proof of convergence. The author's
real-parameter diagnostics and corrected three exact tests were inspected,
not rerun as a trust ritual. The reported earlier SymPy symbol-assumption
failure is an implementation/test issue, not a change to the analytic proof.

## 5. Authority and remaining boundary

No blocking proof defect was found. This closes the stated local controlled
collision request on its guarded parameter family; it does not establish
arbitrary Fox-H continuation, a group/spectral realization, or behavior at
other pole collisions and contour walls. The stable basis retains the
logarithmic-cover and confluent extension data that raw eigenline values
would lose. Finite symbolic checks and numerical diagnostics retain their
narrower authority than the written analytic proof.

The helper ran successfully with bytecode disabled through glibc-local-run
and the audited apoly-audit4 Python. Its write-once JSON pins all inspected
author evidence. The primary-source HTML formulas were read directly;
optional TeX endpoints were unavailable through the browser, and no mirror
was written or downloaded into the corpus. No historical experiment,
global search or shared manifest was changed.
