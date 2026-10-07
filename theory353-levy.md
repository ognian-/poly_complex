# Theory353 — a normalized positive law for the actual diffuse determinant

Advisory receiver-local analytic construction at baseline
`937142c08b46b31496c58dabea421c98d2379122`, after the fresh blind packet
`theory353-blind-halo.json` was frozen at SHA256
`ca7c40e74dec98094189b3ded2ad6b311866f9d4e697e27a22bf8fd94300eeb9`.
Root adjudication is the only promotion boundary; `automatic_promotions = 0`.
The written arguments below construct a probability measure, rather than
inferring normalization from a candidate Laplace formula. Exact rational
companions are separate computational evidence, not formal analytic proofs.

## 1. Actual receiver and the half-mass Thorin measure

Retain the actual Theory348/352 family on
\(H=L^2((0,\infty),e^{-x}dx;\mathbb C^2)\), in
\(M=M_2(L^\infty(e^{-x}dx))\), with
\[
 A_a(x)=x^2\operatorname{diag}(1,2)+aV,\quad
 V=\frac12\begin{pmatrix}1&1\\1&1\end{pmatrix},\quad a\ge0,
 \qquad \tau(B)=\frac12\int\operatorname{Tr}_2B(x)e^{-x}dx.
\]
Thus \(\tau(I)=1\), and the common maximal selfadjoint multiplication domain
is \(\mathcal D=\{\psi\in H:\int x^4\|\psi(x)\|^2e^{-x}dx<\infty\}\).
There is no positive uniform gap or compact resolvent. In particular
\([A_0,V]=x^2\left(\begin{smallmatrix}0&-1\\1&0\end{smallmatrix}\right)/2\)
is nonzero. These pointwise identities do not turn the unbounded commutator
into an element of bounded \(M\).

Direct noncommuting matrix algebra gives
\(\det A_a=2x^2(x^2+3a/4)\). The already justified logarithmic trace is
\[
 F(a)=\frac12\int e^{-x}\log\{2x^2(x^2+3a/4)\}dx,\qquad
 F_0=\tfrac12\log2-2\gamma.
\]
Consequently the actual normalized response is
\[
 \Psi(a)=F(a)-F_0=\frac12\int_0^\infty e^{-x}
                  \log(1+3a/(4x^2))dx.                 \tag{1}
\]
This comes from the determinant of \(A_a\), not a commuting scalar-shift
replacement, an unconstructed boundary operator, or an RDIC identification.

Push forward \(e^{-x}dx/2\) by \(\lambda=4x^2/3\). Its inverse and Jacobian
are \(x=\sqrt{3\lambda}/2\) and
\(dx/d\lambda=\sqrt3/(4\sqrt\lambda)\). Therefore
\[
 \rho(\lambda)=\frac{\sqrt3}{8\sqrt\lambda}
                   e^{-\sqrt{3\lambda}/2},\quad \lambda>0,
 \qquad \int_0^\infty\rho(\lambda)d\lambda=\frac12,       \tag{2}
\]
and
\[
 \boxed{\Psi(a)=\int_0^\infty\log(1+a/\lambda)\rho(\lambda)d\lambda.} \tag{3}
\]
This is a positive Thorin measure of mass one-half; it is not a probability
density and not the eigenvalue spectral law of \(A_a\). Near zero its density
is bounded by a constant times \(\lambda^{-1/2}\); at infinity it has
exponential decay in \(\sqrt\lambda\). Thus its logarithmic Thorin moment
\(\int_0^1|\log\lambda|\rho(\lambda)d\lambda\) and
\(\int_1^\infty\rho(\lambda)d\lambda/\lambda\) are finite. These bounds
justify (3) for every finite real \(a\ge0\) and dominated convergence at zero.

On each compact positive \(a\)-interval differentiation has an integrable
majorant. For \(n\ge0\),
\[
 (-1)^n\Psi^{(n+1)}(a)=n!\int_0^\infty
                \frac{\rho(\lambda)}{(a+\lambda)^{n+1}}d\lambda>0. \tag{4}
\]
In particular \(\Psi'\) is a Stieltjes function and completely monotone,
and \(\Psi\) is a Bernstein function with \(\Psi(0)=0\). Changing variables
back gives \(\Psi'(a)=(3/8)\int e^{-x}/(x^2+3a/4)dx\), with the same
normalized matrix half-trace as Theory352. The right derivative at zero is
infinite, since \(\int\rho(\lambda)d\lambda/\lambda=\infty\).

For \(a>0\), put \(c=\sqrt{3a/4}\). The inherited matched principal formula
is exactly
\[
 \Psi(a)=\log c+\gamma+\operatorname{Re}(e^{ic}\Gamma(0,ic)). \tag{5}
\]
Here Log and upper Gamma share the principal cut and paired conjugacy at
\(\pm ic\). An unmatched upper-Gamma shift by \(-2\pi i\) changes (5)
by \(2\pi\sin c\); the positive measure representation does not permit that
branch cast. At \(a=0\), use (3), giving zero, rather than evaluating the
separately singular terms of (5).

## 2. Actual Lévy density, Gamma-half formula, and both ends

For \(a\ge0,\lambda>0\),
\[
 \log(1+a/\lambda)=\int_0^\infty
       (1-e^{-at})e^{-\lambda t}\frac{dt}{t}.             \tag{6}
\]
For example, write \((1-e^{-at})/t=\int_0^a e^{-bt}db\) and apply Tonelli:
the result is \(\int_0^a db/(\lambda+b)\). This proves the identity and its
zero normalization without an implicit divergent subtraction. Tonelli in
(3) now gives
\[
 \boxed{\Psi(a)=\int_0^\infty(1-e^{-at})k(t)dt,\qquad
 k(t)=\frac1t\int_0^\infty e^{-\lambda t}\rho(\lambda)d\lambda
     =\frac1{2t}\int_0^\infty e^{-x-(4t/3)x^2}dx.}       \tag{7}
\]
Both expressions are strictly positive for \(t>0\).

Complete the square with \(b=4t/3\):
\(bx^2+x=b(x+1/(2b))^2-1/(4b)\). Substitution into the Gaussian integral
proves
\[
 \boxed{k(t)=\frac{\sqrt3}{8t^{3/2}}e^{3/(16t)}
       \Gamma\!\left(\frac12,\frac3{16t}\right)
   =\frac{\sqrt{3\pi}}{8t^{3/2}}e^{3/(16t)}
       \operatorname{erfc}\!\left(\frac{\sqrt3}{4\sqrt t}\right).} \tag{8}
\]
The identity \(\Gamma(1/2,q)=\sqrt\pi\operatorname{erfc}(\sqrt q)\), for
positive real \(q\), follows directly by substituting \(v=y^2\) in its upper
Gamma integral. It is a positive-real branch identity, not a numerical
incomplete-Gamma evaluator.

Dominated convergence in the last expression of (7) gives
\[
 t k(t)\longrightarrow\frac12\quad(t\downarrow0).
\]
Putting \(x=y/\sqrt t\) there, with majorant \(e^{-4y^2/3}\), gives
\[
 t^{3/2}k(t)\longrightarrow\frac12\int_0^\infty e^{-4y^2/3}dy
                =\frac{\sqrt{3\pi}}8\quad(t\to\infty).  \tag{9}
\]
These are independent integral proofs of both asymptotics of (8), requiring
no small-argument or large-argument special-function expansion.

For every \(t>0\), \(k(t)\le1/(2t)\) and
\(k(t)\le\sqrt{3\pi}/(8t^{3/2})\). A purely rational weaker tail bound is
\(k(t)\le t^{-3/2}\): indeed
\(\frac12\int e^{-4y^2/3}dy\le(1+e^{-1})/2\le1\), splitting at 1 and
using \(4y^2/3\ge y\) on \([1,\infty)\). Hence
\[
 \int_0^1t k(t)dt\le\frac12,\quad
 \int_1^\infty k(t)dt\le2,\quad
 \int_0^\infty\min(1,t)k(t)dt\le\frac52.                \tag{10}
\]
In contrast (9) proves
\(\int_0^1 k(t)dt=\infty\) (infinite activity) and
\(\int_1^\infty t k(t)dt=\infty\) (infinite mean). The latter does not
prevent a finite random sum almost surely: large jumps have finite count
but infinite expected size. There is zero drift and zero killing in (7).

## 3. Positive normalized law by independent jump annuli

Fix a finite real \(u>0\). Define
\(E_0=(1,\infty)\), \(E_n=(2^{-n},2^{-(n-1)}]\) for \(n\ge1\),
\(K_n=\int_{E_n}k(t)dt\), \(q_n=uK_n\), and the probability measure
\(Q_n(dt)=\mathbf1_{E_n}(t)k(t)dt/K_n\).
Every \(K_n\) is strictly positive and finite by (10) and the local bound.
The positive compound-Poisson probability measure
\[
 P_{u,n}=e^{-q_n}\sum_{m=0}^\infty\frac{q_n^m}{m!}Q_n^{*m},
 \qquad Q_n^{*0}=\delta_0,                              \tag{11}
\]
has mass \(e^{-q_n}e^{q_n}=1\). Countable independent products of these
probability measures exist by the countable product-measure theorem: on
\(\prod_{n\ge0}[0,\infty)\) with its product Borel sigma algebra take the
product measure \(\bigotimes_{n\ge0}P_{u,n}\), and let \(X_n\) be the
coordinate projections. Only this elementary probability-space existence
theorem is used; it neither supplies nor promotes the analytic identities.

Each \(X_n\) is finite almost surely, including \(X_0\), whose Poisson count
is finite almost surely and whose jumps belong to \((1,\infty)\). Tonelli
and (10) prove
\[
 \mathbb E\sum_{n\ge1}X_n
 =u\int_0^1t k(t)dt\le u/2<\infty.
\]
A nonnegative extended random variable with finite expectation is finite
almost surely. Thus \(S_u=X_0+\sum_{n\ge1}X_n\) is finite almost surely;
its pushforward law \(\mu_u\) is a positive probability measure on
\([0,\infty)\). This explicitly rules out mass escape in the infinite limit.
Set \(\mu_0=\delta_0\).

For finite truncations \(S_{u,N}=\sum_{n=0}^NX_n\), evaluating (11) gives
\[
 \mathbb E e^{-aS_{u,N}}
 =\exp\!\left[-u\int_{2^{-N}}^\infty(1-e^{-at})k(t)dt\right],\quad a\ge0.
\]
Bounded convergence on the product space and monotone convergence in the
nonnegative integral prove
\[
 \boxed{\int_{[0,\infty)}e^{-ar}\mu_u(dr)=e^{-u\Psi(a)},
       \qquad \mu_u([0,\infty))=1.}                    \tag{12}
\]
At \(a=0\) its value is exactly one, for every \(u\ge0\).

For completeness, Laplace transforms determine probability measures on
\([0,\infty)\): push forward by \(r\mapsto e^{-r}\) into \([0,1]\).
Equality at nonnegative integer arguments gives equality of every polynomial
moment; uniform polynomial approximation of continuous functions on \([0,1]\)
then identifies the measures. The inverse map on \((0,1]\) recovers the
original measures. Applying this to products of (12) yields
\(\mu_u*\mu_v=\mu_{u+v}\). This is an actual normalized positive convolution
semigroup, not merely a positive formal expression.

It is continuous in the semigroup parameter. From the same construction,
\(\Pr(S_h>\epsilon)\le2h+h/(2\epsilon)\): the first term bounds the
probability of any jump larger than 1, and the second follows from Markov's
inequality for the sum of smaller jumps. This tends to zero as \(h\downarrow0\).
The convolution identity couples neighboring laws by adding an independent
increment with law \(\mu_h\), giving weak continuity on both sides at any
finite parameter. No path regularity, numerical sampler or CDF is asserted.

For \(u>0\), Tonelli gives \(\mathbb E S_u=u\int_0^\infty t k(t)dt=\infty\).
Moreover \(\Pr(S_u=0)=0\): this event requires zero jumps on every annulus,
and its probability is at most
\(\exp[-u\int_{2^{-N}}^1 k(t)dt]\to0\). At \(u=0\) the law is
\(\delta_0\) and has mean zero. Infinite activity and infinite mean are
distinct conclusions with different endpoint causes. The hostile sign
\(e^{+u\Psi(a)}\) is greater than one for \(u,a>0\), so cannot be the
Laplace transform of a positive probability law on \([0,\infty)\).

## 4. Complete Bernstein form on the named bounded resolvent receiver

The cumulative Thorin measure is
\(T(s)=\int_0^s\rho(\lambda)d\lambda=(1-e^{-\sqrt{3s}/2})/2\).
Since \(\log(1+a/\lambda)=\int_\lambda^\infty a/[s(a+s)]ds\), Tonelli gives
\[
 \boxed{\Psi(a)=\int_0^\infty\frac a{a+s}\sigma(s)ds,\qquad
 \sigma(s)=\frac{T(s)}s=\frac{1-e^{-\sqrt{3s}/2}}{2s}.}   \tag{13}
\]
Also \(k(t)=\int_0^\infty e^{-st}T(s)ds\). Because \(0\le T(s)\le1/2\),
every positive-time derivative can pass through this last integral; hence
\((-1)^nk^{(n)}(t)=\int s^ne^{-st}T(s)ds>0\).
Thus the Lévy density is completely monotone: (13) proves the complete
Bernstein organization locally, without treating a source tag as a proof.
Our density is `sigma`, with no `1/pi` prefactor in (13). The fresh source
reader's arXiv 2609.24892v1 convention instead writes its representing
measure as `mu=pi*sigma` with integral prefactor `1/pi`. These conventions
match only when both factors are carried. This proof uses the local
derivation; that source convention is a guarded comparison, not a producer.

Here an actual bounded operator receiver is available:
\(B_a=(I+A_a)^{-1}\in M\), acting on the same \(H\), with \(0<B_a\le I\).
For any bounded positive \(B\in M\) on this fixed representation define
\[
 \Psi(B)=\int_0^\infty B(B+sI)^{-1}\sigma(s)ds.           \tag{14}
\]
This Bochner integral converges in operator norm: near zero
\(\sigma(s)\le\sqrt3/(4\sqrt s)\) and the resolvent factor has norm at most
one; at infinity it has norm at most \(\|B\|/s\) and
\(\sigma(s)\le1/(2s)\). Each integrand belongs to the named bounded algebra.
Scalar functional calculus and uniform integrability on the spectrum identify
(14) with the continuous functional calculus of the same \(\Psi\).

The necessary operator order and concavity can be proved directly. For
strictly positive bounded \(C\) with bounded inverse,
\[
 \langle v,C^{-1}v\rangle
 =\sup_y\{2\operatorname{Re}\langle v,y\rangle-\langle y,Cy\rangle\};
\]
completing the square proves the equality. This makes inversion order
reversing and operator convex, since the expression inside the supremum
is affine in \(C\). Apply it to \(C=B+sI\), which has bounded inverse for
every \(s>0\). Therefore \(B(B+sI)^{-1}=I-s(B+sI)^{-1}\) is operator
monotone and concave on positive bounded operators in this fixed algebra.
The positive norm-convergent integral preserves both properties, so
\(B\le C\Rightarrow\Psi(B)\le\Psi(C)\) and
\(\Psi(\theta B+(1-\theta)C)\ge\theta\Psi(B)+(1-\theta)\Psi(C)\)
for \(0\le\theta\le1\). In particular the actual fibres give
\(B_{a+u}\le B_a\), hence \(\Psi(B_{a+u})\le\Psi(B_a)\), for \(u\ge0\).
The code checks the exact rank-one resolvent difference, and a midpoint
concavity witness, on the actual rational noncommuting fibres.

These are bounded functional-calculus assertions on the named carrier.
They do not define a norm integral for the unbounded \(\Psi(A_a)\), equate
\(\tau(\Psi(B_a))\) with the scalar determinant increment, or supply a
generic unbounded domain theorem, a Hodge realization or a Markov carrier.
Restriction or killing of a proposed Markov process cannot be cast into
subordination without its own producer: killed-subordinate and
subordinate-killed constructions can differ.

## 5. Native ingress, evidence and residuals

`apoly/theory353_levy.py` exposes four expression-construction modes:
`stieltjes`, `levy`, `normalized-law`, and `bounded-resolvent`. It retains the
actual operator, trace, maximal domain, complex Hilbert coefficients,
spectral grading, matched Gamma/Log branch, Thorin mass `1/2`, law mass `1`,
negative Laplace sign, zero drift, zero killing and positive-annulus law
realization. The exact packet rejects changed guards and extra fields.
`a,u` are canonical rational strings in `[0,64]`; `lambda,t,x` are in
`(0,64]`. Strings have length at most 64 and numerator/denominator at most
`10^6`. These are native finite input budgets; the written results hold for
all finite real `a,u>=0`, positive `lambda,t,x`. Derived arithmetic, including
`a+u`, `4*x^2/3` and inverses, is uncapped. Square roots, Gamma, erfc,
exponentials and integrals remain symbolic.

The evidence freezes old proof/code dependencies, this proof, baseline and
blind packet; the writer refuses to overwrite evidence. Exact tests check
the actual noncommuting matrix normalization, pushforward Jacobian, derivative
constants, square completion, exponential-series normalization/convolution,
positive resolvent order/concavity and hostile ingress. The finite companions
belong to one mathematical family. Continuum authority remains the written
proof plus independent reconstruction, subject to root review; no formal
analytic kernel, numerical evaluator, quadrature, sampler or CDF is supplied.

Reproducible recipes from the repository root:

```sh
PYTHONPATH=apoly:tests python -m unittest test_theory353_levy -v
PYTHONPATH=apoly python apoly/theory353_levy.py --mode normalized-law
PYTHONPATH=apoly python apoly/theory353_levy.py --certificate
```

The strongest successor asks for a named finite Hodge, Markov or von Neumann
carrier with an actual functional-calculus producer and exact coefficient,
domain and trace hypotheses. The present probability law does not identify
that carrier or bridge to an RDIC boundary complex. Certified numerical Gamma
evaluation, general positive-parameter heat Fox–H, normalized RDIC, original
heat-Mellin endpoint differentiation, geometric realization and all standing
client gates remain separate debts. The endpoint is still continuous with
\(\Psi(a)\sim\pi\sqrt3\sqrt a/4\), infinite right derivative and no local
Lipschitz bound. No historical result or source mirror is rewritten.
