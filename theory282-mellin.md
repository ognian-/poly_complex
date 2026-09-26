# Theory282 — opposed-pole pinching in the actual Mellin family

This continues the triple-collision germ of Theory281, not a newly fitted
special function. For real0<a<1/4 initially, |Im L|<2pi, define

    H_a(L)=1/(2pi i) integral_(c upward) Gamma(s)^3 Gamma(a-s) exp(-sL) ds,
    0<c<a.

The contour separates left poles s=0,-1,... from right poles s=a,a+1,... .
At a=0 the order-three left pole and the right pole meet: no contour can
separate them. This is genuine pinching, unlike the left-left collision
discriminant of Theory281. All normalizations and contour orientations are
retained. `automatic_promotions=0`.

## 1. A fixed-contour continuation and its exact residual

For |a|<1/4 let J_a be the same integral on Re s=-1/2, upward. It is jointly
holomorphic in a,L on this disk and |Im L|<2pi. The line contains no poles;
the vertical gamma estimate gives an integrable, compact-uniform bound for
all finitely many derivatives. The analytic input is
[DLMF5.11](https://dlmf.nist.gov/5.11), applied to the four gamma factors.

Shifting the original line LEFT crosses exactly the triple pole at s=0.
The right line upward has positive orientation, so

    H_a(L)=J_a(L)+R_a(L),
    R_a=Gamma(a)/2 * [(L+psi(a)+3gamma)^2+psi1(a)+pi^2/2].       (1)

This follows directly from the coefficient of s^-1 in
Gamma(s)^3 Gamma(a-s)exp(-sL), and gives a meromorphic continuation to
the punctured a disk. It supplies no ordinary separating contour at a=0.

Write zeta2=pi^2/6. The COMPLETE polar part at a=0 is

    H_a(L)= a^-3 -(L+3gamma)a^-2
             +[(L+3gamma)^2+3zeta2]/(2a) + holomorphic.        (2)

In particular a^3 H_a tends to1. Its next two Taylor coefficients are
-(L+3gamma) and ((L+3gamma)^2+3zeta2)/2. They are native parameter-response
data determined by the three coincident gamma occurrences, not arbitrary
fit parameters. Erasing two repeated factors leaves a first-order pinch,
not this third-order one.

For comparison, [DLMF5.13.1](https://dlmf.nist.gov/5.13) evaluates the
one-left-gamma packet as Gamma(a)(1+exp L)^(-a) on |Im L|<pi, with the
appropriate branch. It has only a simple pole at a=0. The normalization
a^3 H_a has a removable singularity, but this is a changed/renormalized
receiver; it does not fill the missing native contour of H_0.

## 2. Two-parameter origin of the higher pole

For distinct alpha=(0,epsilon,delta) with |alpha_i|<1/8, the same left shift
gives, initially Re a>max Re alpha_i and then meromorphically,

    H_(a,epsilon,delta)=J_(a,epsilon,delta)
       + sum_i Gamma(a-alpha_i) exp(-alpha_i L)
                    product_(j!=i) Gamma(alpha_i-alpha_j).    (3)

Here J uses Re s=-1/2, uniformly holomorphic for |a|<1/4 and the stated
small left parameters. At a=alpha_i there is a simple parameter pole with
residue exp(-alpha_i L) product_(j!=i)Gamma(alpha_i-alpha_j).
When the three alpha_i coincide the SUM must be taken confluently;
individual terms diverge, while (1) is its actual limit. Thus the three
simple pinch divisors merge into the third-order singularity (2).
The left-left discriminant alone still produces no singularity at a safely
separated right pole. Keeping pole orientation as well as multiplicity is
essential for recognizing the difference.

## 3. The differential equation also remembers the contour correction

At epsilon=delta=0 the inherited operator is O_a=D^3+exp(L)(D+a).
The continued actual germ obeys O_a H_a=0 by analytic continuation from
positive a. Let C=psi(a)+3gamma, K=psi1(a)+pi^2/2. Then

    O_a R_a=exp(L) Gamma(a)/2
                 *[2(L+C)+a((L+C)^2+K)],
    O_a J_a=-O_a R_a.                                     (4)

The fixed left-contour integral is therefore not interchangeable with the
original homogeneous solution. Its inhomogeneity is precisely the retained
residue residual. The coefficients in (2) satisfy the successive polar
equations of O_a, providing an independent algebraic check.

All a singularities here are meromorphic poles, not a claim of parameter
branch monodromy. L retains its original logarithmic sheet and convergence
strip. No general Fox-H pinching classification, global continuation across
all integer collision divisors, or arbitrary path-integral receiver is
claimed. Exact finite algebra checks the residue/principal part/ODE; direct
quadrature is a diagnostic only, never the proof of contour deformation.
