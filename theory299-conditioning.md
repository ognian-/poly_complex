# A fixed-target free-parameter conditioning probe

Bounded Theory299 continuation; `automatic_promotions=0`. This pays the
promised free-realization-parameter probe, not a universal parameter-selection
or optimization theorem. It reuses the supplied Joseph Shipman,
September2026,17-page PDF, SHA256
`0123d0bd13a9901edb68bde738e314bb5432e50d82225eef87b449f4362e378a`.
Page9, Theorem6 was reread directly and its formulas independently
transcribed. No source was downloaded or modified.

## 1. Fixed target, exact anchor, and fixed branch

The polynomial is fixed throughout:

    f(x)=x^5-x³/2+x/16+sqrt(5)/8
        =x(x²-1/4)²+sqrt(5)/8,
    J=1/4, K=-5/2.

It has exactly one real root. Its derivative is
`5(x²-1/4)(x²-1/20)`. At the four critical points its values are
`sqrt(5)/8` twice, `121sqrt(5)/1000`, and `129sqrt(5)/1000`, all positive.
Its unique real root lies in `(-1,-1/2)` and is approximately
`-0.89871177436205038435272306826569`. This identifies the same root
in every row; the sample is not switching target polynomials or roots.

For each `mu in {1,2,4,8,16}`, use the source's quadratic in tau with

    A=3mu+2+J/mu, B=2mu+1,
    c=K+4mu³AB, d=-2K+4mu³(A²+B²),
    c tau²+d tau+c=0.

Select its unique root in `(-1,0)`, then the source's `D,R²,W²,U,V,X`;
take **positive** R and W. For numerical evaluation the stable quadratic
formula is `tau=-2c/(d+sqrt(d²-4c²))`.

At mu1 this gives exactly

    tau=-1/2, D=2/3, R²=5/124, W²=64/279.

Independent elimination of the literal circle equations, not substitution
in the claimed invariants alone, gives the normalized coefficients

    P_family=-1/2, Q_family=1/16, S_family=+sqrt(5)/8.

Thus the anchor has signed scale Lambda=1 and exactly the target above.
The positive square roots and constant-term sign are part of this result.

## 2. Exact realness guards at all five sample points

For each integer mu the quadratic has rational coefficients. Exact rational
root isolation, at interval width at most `10^-65`, identifies the chosen
simple tau root. Rational interval Horner evaluation of the actual source
formulas then proves

    0<D<2, R²>0, W²>0,

without floating-point sign decisions. All interval denominators are checked
to exclude zero. The JSON stores the exact quadratic and outward-rounded
rational enclosures with24 decimal places; the underlying interval
calculation is exact Fraction arithmetic. These are finite realization
certificates, not an assertion about every positive mu.

In this chamber the circle radii squared `U²+4R²,V²+4R²` are strictly
positive. The finite-real half-angle chart also has positive h-elimination
coefficient `2[D+(2-D)z²]/(1+z²)`. This avoids singular h-recovery in the
sample. It does not include the infinite half-angle direction or every
physical orientation of the marked ruler.

## 3. Polynomial and placement reconstructed from the circles

Write the centres as `(c1,-R),(c2,-R)`, where
`c1=X+U`, `c2=X+1+V`, and let `q=1+z²`, `L=D+(2-D)z²`.
Subtracting the two original squared-circle residuals gives `h=N/L`, with

    A0=1+c2²-V²-c1²+U²,
    N=-[q A0-2c2(1-z²)+4R(2-D)z]/2.

Direct substitution yields the polynomial

    G=q L² F1
     =qN²-2NL[c1(1-z²)-2Rz]
       +L²[q(c1²-U²)-4R²z²+4Rc1z].

Here F1 is the actual first squared-circle residual. Symbolic coefficient
comparison proves that G has degree at most6, zero constant coefficient,
and zero coefficients of z³ and z⁵. Removing its designed z factor and
normalizing its leading coefficient therefore supplies the principal
quintic directly. No numerical Taylor fit or inferred root count is used.
Degenerate leading coefficient is rejected.

For each non-anchor row its coefficients and match to the target are checked
numerically at80 decimal digits and again at120. The scale's sign is selected
and then **all three** equations are verified:

    Lambda² P_family=P_target,
    Lambda^4 Q_family=Q_target,
    Lambda^5 S_family=S_target.

Only the anchor's target equality is promoted as an exact coefficient
identity in this packet; the other matches are bounded high-precision
computational evidence. Squared invariant equality is not used as a
substitute for the signed constant equation.

The selected target root determines `z=x/Lambda`, then h. With

    v=((1-z²),2z)/q, n=(-2z,(1-z²))/q,
    p1=Rn+hv, p2=Rn+(h+1)v,

the recorded points are actual numerical placements in the named Euclidean
coordinate model: both circle residuals, unit direction and mark spacing
are independently evaluated. All parameter values, centres, radii, marks,
angles, h coordinates, residuals and Jacobians are retained in the JSON.

## 4. The conditioning convention and the observed comparison

Use variables `(theta,h)`, theta in radians and h measured in units of
the mark spacing1. For the **unrescaled** squared-circle equations Fi,

    d_theta p_i=-Rv+(h+i-1)n, d_h p_i=v,
    J_i=(2(p_i-C_i).d_theta p_i, 2(p_i-C_i).v).

The reported local condition number is the ratio of singular values of
this2-by-2 real Jacobian in the Euclidean norm. Changing coordinate or
equation weights changes this number. It is not an intrinsic condition
number of an unmarked abstract complex or a complete physical-error model.

| mu | R | W=U+V | signed Lambda | kappa2(J) |
|---:|---:|---:|---:|---:|
| 1 | 0.200805 | 0.478947 | 1.000000 | 13.839418 |
| 2 | 0.189479 | 0.137217 | 1.279878 | 42.541617 |
| 4 | 0.179944 | 0.029727 | 1.768078 | 145.255314 |
| 8 | 0.174627 | 0.005830 | 2.474890 | 598.695056 |
| 16 | 0.171863 | 0.001088 | 3.482098 | 2828.265306 |

Thus mu1 is the best-conditioned of these five choices under the declared
convention. Increasing mu in this sample drives W toward the source's
degenerate divisor and worsens the local conditioning, even though exact
realness continues to hold. This finite observation is useful for selecting
among admissible presentations; it is not global optimality or a proof of
monotonicity outside the list.

The maximum reported scale/geometric residual at80 digits is below
`1.51e-74`. Repeating at120 digits changes the condition numbers, scales,
z and h by less than `1.30e-72`, using relative error for magnitudes above1
and absolute error otherwise. Thirty-two significant digits are retained.
These precision-repeat checks are not certified intervals for singular
values and are not advertised as such. No candidate count or confidence
score is treated as mathematical success.

## 5. Validation and remaining boundaries

`apoly/theory299_conditioning.py` produces the deterministic JSON receipt;
`tests/test_theory299_conditioning.py` has six passing tests for the exact
anchor, all five rational interval guards, symbolic non-fitted polynomial,
actual placements and signed scales, precision repetition, and input guards.
The verified runtime is the existing `apoly-audit4` interpreter through
`glibc-local-run`, with absolute paths and bytecode disabled.

No universal Theorem6 inversion, global conditioning optimum, physical
motion-selection algorithm, whole-polynomial solver, coordinate-independent
metric, or formal proof of the numerical spectrum is claimed. This packet
adds a bounded useful choice mechanism: test the realness guards first, then
compare a declared local metric response while keeping the target fixed.
Main-agent review owns authoritative integration and publication.
