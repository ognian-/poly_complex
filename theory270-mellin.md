# A supplied common-family and contour for the recovered Mellin question

Theory269 retrieved T219-A11's missing shared-family/pole-chamber coinput.
Here is an actual native analytic example, not evidence that every such
route is solved. The formula is standard residue calculus; its value here
is turning a formerly missing receiver input into a guarded construction.

Let 1<a<2, z>0, with L=log z the real branch, and define upward contours
C_sigma={sigma+i y:y in R}. Take the same parameter family on both sides:

    Theta(s,a)=Gamma(s)^3 Gamma(a-s),
    H_sigma(z,a)=(2 pi i)^-1 integral_(C_sigma) Theta(s,a) exp(-s L) ds.

The right contour has sigma=1/2 and the left one sigma=-1/2. The first
is separating: poles of Gamma(s) are nonpositive integers, and poles of
Gamma(a-s) are a+n. The strip between these two contours contains exactly
one pole, s=0, of order THREE. The left integral is a shifted contour
receiver, not a second separating Fox-H definition with unchanged data.
The right receiver is G_(1,3)^(3,1)(z | 1-a ; 0,0,0), using the s->-s
translation from [DLMF16.17](https://dlmf.nist.gov/16.17). All slopes are1,
so it also belongs to the existing Fox-H macrocell sector.

Stirling on vertical strips gives a polynomial times exp(-2 pi |y|)
for the four gamma factors, locally uniformly for a in (1,2). The real
branch contributes constant modulus z^-sigma. Hence the vertical integrals
converge absolutely and the horizontal sides of the closing rectangles
vanish. The same estimates are locally uniform on a small complex
neighborhood of any compact parameter interval and compact positive z
interval. Differentiation in a is permitted there; it adds logarithmic
growth, not loss of exponential decay. The needed gamma asymptotics are
[DLMF5.11](https://dlmf.nist.gov/5.11), in particular5.11.9.

The positively oriented rectangle has upward RIGHT edge, so the sign is

    H_(1/2)-H_(-1/2) = Res_(s=0) Theta(s,a) z^-s
      = Gamma(a)/2 * [(L+3 gamma+psi(a))^2 + psi1(a)+pi^2/2].       (1)

Here gamma is Euler's constant, psi the logarithmic derivative of Gamma,
and psi1 its derivative. Expand s Gamma(s)=Gamma(1+s); the logarithm of
[s Gamma(s)]^3 Gamma(a-s)/Gamma(a) has first coefficients
-(3 gamma+psi(a))s and (pi^2/2+psi1(a))s^2/2. Multiplication by exp(-sL)
gives (1). The local gamma expansion is [DLMF5.7](https://dlmf.nist.gov/5.7).
The coefficient uses a genuine second jet because three factors collide.

For a>1, psi1(a)>0, Gamma(a)>0. In particular the residue is strictly
positive for real L, so the two contour values are NOT equal. This gives
a supplied contour-transfer residual, not merely a formal rule with a
missing decay estimate. Erasing multiplicity, reversing the orientation,
or replacing the two contours by an unlabelled contour loses the result.

Guards and hostile cases: a=0 destroys this separating chamber and merges
pole families; a contour through0 is forbidden; a nonreal logarithm sheet
requires its own convergence-sector bound. No family equality can be
inferred from jets at one parameter value. Numerical quadrature, if used,
is only diagnostic and not the convergence or residue proof. The native
finite checker records these exact guards and symbolic coefficients; it
does not evaluate arbitrary Fox-H functions or certify arbitrary contours.

This is a completed specific coinput, not a theorem that the atlas supplies
all missing families. It preserves the original source question and its
general debt as separate records. Automatic promotions remain zero.
