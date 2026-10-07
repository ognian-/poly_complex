# Theory348 — a noncentral diffuse Gamma pilot

Advisory secondary receiver; baseline
4a6c622c89bf83ec4c8e1172121af56cefdd0141, blind evidence frozen at
557407157. The arguments below are receiver-local written proofs. Exact
rational fibre calculations and parameter receipts are separate computational
companions. No numerical quadrature, formal analytic kernel, general Fox-H
formula, RDIC comparison, or standing-client discharge is supplied.
Automatic promotions remain zero.

## 1. Actual operator, trace and common maximal domain

Let \(d\mu(x)=e^{-x}dx\) on \((0,\infty)\), and
\(M=M_2(L^\infty(\mu))\). Its faithful normal finite trace is
\[
 \tau(B)=\tfrac12\int_0^\infty\operatorname{Tr}_2B(x)e^{-x}dx,
 \qquad \tau(I)=1.
\]
The center-valued trace is the function
\(T_M(B)(x)=\operatorname{Tr}_2B(x)I_2/2\). It is not the scalar
integral \(\tau(B)I\).

On \(H=L^2(\mu;\mathbb C^2)\), define multiplication by
\[
 A_a(x)=x^2D+aV,\quad D=\begin{pmatrix}1&0\\0&2\end{pmatrix},
 \quad V=\tfrac12\begin{pmatrix}1&1\\1&1\end{pmatrix},\quad a\ge0.
\]
Here \(V=V^*=V^2\) has norm one. Multiplication by \(x^2D\) is positive
selfadjoint on its maximal domain; spectral projections are measurable
matrix functions in \(M\), hence it is affiliated with \(M\). The bounded
selfadjoint perturbation \(aV\) preserves selfadjointness and domain. More
explicitly, the common maximal domain for every finite \(a\ge0\) is
\[
 {\cal D}=\{\psi\in H:\int_0^\infty x^4\|\psi(x)\|^2e^{-x}dx<\infty\}.
\]
Indeed \(A_a\ge x^2I\), so \(\|A_a(x)\psi(x)\|\ge x^2\|\psi(x)\|\);
also \(\|A_a(x)\psi(x)\|\le(2x^2+a)\|\psi(x)\|\). These two estimates,
together with \(\psi\in H\), identify the maximal multiplication domain
and equivalent graph norms. Compactly supported bounded sections away from
zero form a dense core by truncation. The same proof holds for the standard
left \(L^2(M,\tau)\) representation, column by column.

The trace expectation, not a topological dimension, is
\[
 \tau(A_a)=\tfrac12(3\Gamma(3)+a)=3+\tfrac a2.
\]
The operator is noncentral. Moreover
\[
 [A_0,V]=\tfrac{x^2}{2}\begin{pmatrix}0&-1\\1&0\end{pmatrix},
 \qquad [A_a,A_b]=(b-a)[A_0,V].
\]
These identities hold as pointwise matrices and on the common product
domain; their unbounded commutator is not an element of bounded \(M\).
No finite-von-Neumann bounded commutator theorem is invoked.

This is a diffuse, noncompact-resolvent receiver. For example
\((A_a+I)^{-1}\) is a nonzero matrix multiplier bounded below on a
positive-measure interval. An orthonormal sequence supported there has
images with uniformly positive norm and no compactly convergent subsequence.
There is no bottom isolated finite-dimensional spectral cluster.

## 2. Eigenvalues, legitimate heat domination, and sharp strip

Put \(z=x^2\). Direct characteristic-polynomial calculation gives
\[
 \lambda_\pm(x,a)=\frac{3z+a\pm\sqrt{z^2+a^2}}2,\qquad
 \det A_a=z(2z+3a/2).
\]
For \(a>0\),
\[
 z\le\lambda_-\le\tfrac32z,\qquad
 \lambda_+\ge a+\tfrac32z,\qquad
 \lambda_+\ge2z.
\]
The inequalities use \(a\le\sqrt{z^2+a^2}\le a+z\) and
\(\sqrt{z^2+a^2}\ge z\). Every \(x>0\) gives a strictly positive
matrix, but the lower band still has essential infimum zero. The kernel
projection has trace zero; this does not establish a positive uniform gap.

Functional calculus constructs the positive heat operator and trace
\[
 H_a(t)=\tfrac12\int e^{-x}
      (e^{-t\lambda_-}+e^{-t\lambda_+})dx,\qquad t>0.
\]
The ordered eigenvalues are at least the corresponding \(a=0\) eigenvalues,
so \(0<H_a(t)\le H_0(t)\le1\). Alternatively the trace Duhamel formula gives
\(\partial_aH_a(t)=-t\tau(Ve^{-tA_a})\le0\); the last sign uses
\(\tau(V^{1/2}e^{-tA_a}V^{1/2})\ge0\).
Neither argument claims operator monotonicity of the exponential.

At \(a=0\), Tonelli followed by the Gamma integral yields
\[
 \int_0^\infty t^{s-1}H_0(t)\,dt
 =\frac{\Gamma(s)\Gamma(1-2s)}2(1+2^{-s}),
 \qquad 0<\Re s<\tfrac12.
\]
For complex \(s\), absolute convergence reduces to the same argument with
\(\Re s\); all powers use the real logarithm of positive numbers.
An alternate direct route is
\[
 H_0(t)=\tfrac12(I_1(t)+I_2(t)),\quad
 I_b(t)=\frac{\sqrt\pi}{2\sqrt{bt}}\,
 e^{1/(4bt)}\operatorname{erfc}(1/(2\sqrt{bt})).
\]
This follows by completing the square, and is a symbolic analytic formula,
not an exact rational output or a numerical evaluation.

For every fixed \(a>0\), \(H_a(t)\to1\) as \(t\downarrow0\). At large time,
the upper band is at most \(e^{-at}\) in heat mass. In the lower band
substitute \(x=y/\sqrt t\). Then
\[
 t\lambda_-(y/\sqrt t,a)\longrightarrow\tfrac32y^2,\qquad
 e^{-y/\sqrt t-t\lambda_-}\le e^{-y^2}.
\]
Dominated convergence therefore proves
\[
 \lim_{t\to\infty}\sqrt t H_a(t)
 =C_+=\frac{\sqrt\pi}{4\sqrt{3/2}}\quad(a>0).
\]
At \(a=0\) the two bands give instead
\[
 C_0=\frac{\sqrt\pi}{4}(1+1/\sqrt2).
\]
Both constants are strictly positive. Thus the heat-Mellin convergence
strip remains exactly \(0<\Re s<1/2\), including after positive perturbation.
The inverse-power trace \(\tau(A_a^{-s})\) itself has the larger absolute
domain \(\Re s<1/2\); the left heat-Mellin endpoint comes from \(H_a(0)=1\).

For each fixed time, \(H_a(t)\to H_0(t)\) as \(a\downarrow0\). Nevertheless
\[
 \lim_{a\downarrow0}\lim_{t\to\infty}\sqrt tH_a(t)=C_+
 \ne C_0=\lim_{t\to\infty}\lim_{a\downarrow0}\sqrt tH_a(t).
\]
This nonuniform tail response changes neither the kernel trace nor the
small-spectrum exponent. It is not a claimed loss of dimension.

The same substitution retains the transition scale rather than collapsing
it to two limits. For fixed \(b\ge0\), along \(a=b/t\),
\[
 \sqrt tH_{b/t}(t)\longrightarrow C(b)
 =\tfrac12\int_0^\infty
 \sum_\pm\exp\{-(3y^2+b\pm\sqrt{y^4+b^2})/2\}\,dy.
\]
The bound by \(e^{-y^2}+e^{-2y^2}\) proves continuity and monotonicity
in \(b\), \(C(0)=C_0\), and \(C(b)\to C_+\) as \(b\to\infty\).
This is an actual two-scale heat-tail family; no quadrature or closed
Gamma/Fox-H expression for \(C(b)\) is asserted.

## 3. Determinant, positive response and right endpoint

All logarithmic moments below are absolutely integrable: near zero they
are bounded by constants plus \(|\log x|\), and the exponential weight
handles infinity. Thus this positive injective affiliated operator has a
finite logarithmic Fuglede–Kadison determinant
\[
 F(a):=\log\det_\tau(A_a)=\tau(\log A_a)
       =\tfrac12\int e^{-x}\log\{x^2(2x^2+3a/2)\}\,dx.
\]
The determinant of \(A_a\), rather than of \(|L|\) for an unconstructed
boundary \(L\), is what is being computed. At the endpoint
\[
 F(0)=\tfrac12\log2-2\gamma.
\]
Set \(c=\sqrt{3a/4}\). The exact positive increment is
\[
 F(a)-F(0)=\tfrac12\int e^{-x}\log(1+c^2/x^2)\,dx.
\]
On every compact positive \(a\)-interval differentiation has an integrable
majorant, giving
\[
 F'(a)=\tfrac38\int_0^\infty\frac{e^{-x}}{x^2+c^2}\,dx>0,\qquad
 F''(a)=-\tfrac9{32}\int_0^\infty
               \frac{e^{-x}}{(x^2+c^2)^2}\,dx<0.
\]
An alternate finite-fibre route is Jacobi's formula
\(\partial_a\log\det A_a=\operatorname{Tr}(A_a^{-1}V)\);
the matrix determinant lemma gives the same rank-one denominator. We
do not replace this noncommuting calculation by a scalar shift.

Substitution \(x=cy\) and dominated convergence give
\[
 F(a)-F(0)\sim\tfrac\pi2c=\tfrac{\pi\sqrt3}4\sqrt a,\qquad
 F'(a)\sim\tfrac{\pi\sqrt3}{8\sqrt a}.
\]
Here \(\int_0^\infty\log(1+y^{-2})dy=\pi\), obtained by integrating by
parts; and \(c\int e^{-x}/(x^2+c^2)dx\to\pi/2\).
Consequently the endpoint determinant is continuous, but its right
derivative is infinite and no local Lipschitz estimate holds at zero.

The next logarithmic term can be retained without a contour shift. Write
\(D(c)=F(4c^2/3)-F(0)\) and
\[
 D'(c)=K(c)=\int_0^\infty\frac{e^{-cy}}{1+y^2}dy,\quad K(0)=\pi/2,
 \quad K'(c)=-J(c),\quad
 J(c)=\int_0^\infty\frac{x e^{-x}}{x^2+c^2}dx.
\]
Compare \(J(c)\) with \(E_1(c)=\int_c^\infty e^{-x}dx/x\). Their difference,
after \(x=cy\), is
\[
 \int_0^\infty e^{-cy}
 \left\{\frac y{1+y^2}-\frac{\mathbf1_{y\ge1}}y\right\}dy\longrightarrow0.
\]
The bracket is integrable and has integral zero: its integrals on
\((0,1)\) and \((1,\infty)\) are respectively \(\log2/2\) and
\(-\log2/2\). Since \(E_1(c)=-\gamma-\log c+o(1)\), integrating twice
proves the sharper endpoint expansion
\[
 D(c)=\tfrac\pi2c+\tfrac12c^2\log c+
            (\tfrac\gamma2-\tfrac34)c^2+o(c^2).
\]
Equivalently the coefficient of \(a\log a\) is \(3/16\). This is an
asymptotic written proof; no finite floating sample is used to promote it.

## 4. Uniform logarithmic-tail certificate

Let \(\nu_a=\tau(E_{A_a}(\cdot))\), the normalized positive spectral measure.
Because both eigenvalues are at least \(x^2\), for \(0<\epsilon\le1\)
\[
 \int_{(0,\epsilon]}\log(\epsilon/\lambda)d\nu_a(\lambda)
 \le\int_0^{\sqrt\epsilon}\log(\epsilon/x^2)dx
 =2\sqrt\epsilon
\]
uniformly over all \(a\ge0\). In particular
\[
 \int_{(0,\epsilon]}|\log\lambda|d\nu_a(\lambda)
 \le\sqrt\epsilon(2-\log\epsilon).
\]
These are actual analytic tail bounds, not an inference from weak spectral
convergence. For \(0\le a\le A\), \(R\ge1\), the positive log tail over
\(x\ge R\) is bounded by
\[
 e^{-R}\{\log(2+A)+2(R+1)\},
\]
using \(\lambda_+\le2x^2+A\), \(\log x\le x\), and explicit exponential
integrals. Together with pointwise eigenvalue convergence these bounds
supply an independent clipped-log proof of \(F(a)\to F(0)\). They do
not provide uniform integrability of the determinant derivative.

## 5. Noncommuting second response and Mellin obstruction

At fixed \(t>0\), bounded-perturbation Duhamel differentiation is legitimate.
At \(a=0\),
\[
 \partial_aH_0(t)=-\tfrac t4\int e^{-x}
                   (e^{-tx^2}+e^{-2tx^2})dx=-\tfrac t2H_0(t).
\]
For \(q=tx^2>0\), the normalized fibre's second response is
\[
 \partial_a^2\{\tfrac12\operatorname{Tr}e^{-tA_a(x)}\}_{a=0}
 =\tfrac{t^2}8\left\{e^{-q}+e^{-2q}
                    +\frac{2(e^{-q}-e^{-2q})}{q}\right\}.
\]
One proof differentiates the explicit eigenvalues. An independent proof
integrates the genuine noncommuting Duhamel word
\[
 t^2\int_0^1\tfrac12\operatorname{Tr}
   (V e^{-t(1-u)A_0}V e^{-tuA_0})\,du.
\]
The result is positive and strictly smaller than the commuting shortcut
\(t^2\tau_x(V^2e^{-tA_0})=t^2(e^{-q}+e^{-2q})/4\):
strict convexity of \(v\mapsto e^{-qv}\) on \([1,2]\) gives
\(2(e^{-q}-e^{-2q})/q<e^{-q}+e^{-2q}\).
Finite fibre response receipts do not by themselves prove the integrated
or unbounded analytic statements.

The first response grows at infinity like \(-C_0\sqrt t/2\). Its own Mellin
integral converges on the different strip
\[
 -1<\Re s<-\tfrac12,\qquad
 \int t^{s-1}\partial_aH_0(t)dt
 =-\tfrac14\Gamma(s+1)\Gamma(-1-2s)(1+2^{-s-1}).
\]
This strip is disjoint from the original heat-Mellin strip. Thus a
derivative cannot be passed through the baseline Mellin integral on an
interior original contour at \(a=0\). More strongly, for every real
\(0<s<1/2\), positivity of the ordered eigenvalue differences and Fatou's
lemma imply
\[
 \lim_{a\downarrow0}
 \frac{\tau(A_a^{-s})-\tau(A_0^{-s})}{a}=-\infty.
\]
The pointwise derivative whose integral forces this is
\(-s\{x^{-2s-2}+(2x^2)^{-s-1}\}/4\). This is an endpoint response
obstruction, not an assertion that no other contour representation exists.

## 6. Sources, alternate routes and residuals

The new pilot is a direct construction proposed in the frozen scope, not a
first-origin retrieval discovery. Theory293 already constructs central
Gamma-law multiplication and its Mellin strip. Theory275 supplies a
different group-ring arcsine-product route; Theory294 supplies independently
typed Gamma product/period adapters; Theory316 supplies central measured
law spectra and explicit logarithmic moments. None identifies its receiver
with this noncentral rank-one perturbation.

Selected primary spans of arXiv 2609.16932v1, 2609.22952v1 and 2609.15567v1
were read and byte-pinned in
[the analytic source packet](theory348-analytic-source-packet.json).
They reinforce center-valued trace, genuine probability/exponent, and
logarithmic-tail guards. Their global commutator, stable-law and finite
Heisenberg quotient theorems are source-scoped here. They do not change
the chosen pilot or supply missing RDIC/Fox-H adapters.

Remaining debt: a general positive-\(a\) Gamma/Fox-H representation,
contour deformation with uniform endpoint guards, a native RDIC chain/law
comparison, and any geometric/group/client realization. Reopen those
questions with actual typed producers and local certificates. The present
bounded parameter receiver must retain the written-proof versus exact-fibre
receipt boundary, and report no numerical quadrature unless it genuinely
performs one with validated errors.
