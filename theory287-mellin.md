# Paired-Gamma contour transfer with explicit analytic guards

Let \(r\geq1\) be an integer, \(\ell=u+i\theta\) a supplied logarithm, and
\[
F_r(s,\ell)=[\Gamma(s)\Gamma(1-s)]^r e^{-s\ell}
 =\left(\frac\pi{\sin\pi s}\right)^r e^{-s\ell}.
\]
The last equality is the classical [Gamma reflection formula](https://dlmf.nist.gov/5.5.E3).
This result adds an actual analytic receiver to Theory286's local residue
packet, extending rather than replacing Theory215's Gamma-half tail pilot.

## Contour and bounds

Assume \(\delta=r\pi-|\theta|>0\). For c=1/2 or3/2 define the upward
vertical integral \(H_c=(2\pi i)^{-1}\int_{c-i\infty}^{c+i\infty}F_r\,ds\).
Since \(|\sin\pi(c+iy)|=\cosh\pi y\), its omitted two tails above height T
have absolute bound
\[
\frac{(2\pi)^r}{\pi\delta}e^{-cu}e^{-\delta T}. \tag{1}
\]
For T>=1 and x∈[1/2,3/2],
\(|\sin\pi(x+iT)|\geq\sinh\pi T\geq(1-e^{-2\pi})e^{\pi T}/2\).
The combined normalized horizontal caps are bounded by
\[
\frac{(2\pi)^r}{\pi(1-e^{-2\pi})^r}
\max(e^{-u/2},e^{-3u/2})e^{-\delta T}. \tag{2}
\]
Thus all four limits required for contour transfer are justified. The positive
rectangle has right edge upward and left downward, giving
\[
H_{3/2}-H_{1/2}=\operatorname{Res}_{s=1}F_r. \tag{3}
\]
At |theta|=r*pi one tail's modulus tends to a nonzero constant; absolute
convergence fails. No assertion about regularization or conditional oscillatory
integrals is made outside this receiver.

## Collision polynomial and branch-aware values

Define
\[
P_{r-1}(\ell)=[h^{r-1}](\pi h/\sin\pi h)^r e^{-\ell h}.
\]
At the integer n the residue is \((-1)^{nr}e^{-n\ell}P_{r-1}(\ell)\).
Moreover F(s+1)=(-1)^r e^{-ell}F(s). Combining this with (3) yields
\[
H_{1/2}(\ell)=\frac{P_{r-1}(\ell)}{1-(-1)^r e^\ell}. \tag{4}
\]
This is first derived away from zero denominators. The uniform tail bounds on
compact subsets of the strip imply holomorphy of the integral, hence removable
continuation at interior zeros. For r=1..4 the numerators are respectively
\[
1,\quad-\ell,\quad(\ell^2+\pi^2)/2,\quad
-\ell^3/6-2\pi^2\ell/3.
\]
Interior zeros occur at ell=i*pi*j with integer j of the same parity as r,
|j|<r. Their continued values are -P'(ell). In particular r=2,ell=0 gives1;
r=3,ell=±i*pi gives∓i*pi; r=4,ell=0 gives2*pi²/3 and ell=±2i*pi gives−4*pi²/3.
No principal-branch replacement of the supplied ell is permitted.

The repeated factors matter: replacing r factors by one changes the derivative
order r−1, the polynomial, the convergence sector and the tails. Reversing the
contour shift changes the residue sign. These are native analytic guards, not
metadata decoration. The packet spans EML's local exponential, factor
multiplicity, Work2's actual deformation and the fold residual.

## Authority and limits

The argument proves the all-positive-integer r identity. The service implements
only bounded supplied r=1..4 and rational u,theta/pi,T, using exact symbolic
expressions. Exact Taylor identities and branch hostiles are companions, not
numerical evidence for convergence. A general Fox-H separation theorem,
arbitrary contour deformation, arbitrary spectral Mellin receiver and global
analytic continuation remain open. No new classical special-function identity
is claimed.
