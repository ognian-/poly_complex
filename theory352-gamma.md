# Theory352 — matched principal Gamma determinant on the actual diffuse family

Advisory analytic construction, independently reconstructed at baseline
`8742b766df6e2e8ce3bb7321fe990cbe5fcba402`, after the fresh blind packet
`theory352-blind-halo.json` was frozen at SHA256
`ecf773063386a84af801d02657cac43edc20820a32efc8629dde6e61d5b78dbe`.
Root adjudication is the promotion boundary; `automatic_promotions = 0`.
The continuum assertions below have receiver-local written proofs. The native
service constructs their expressions and checks exact algebraic companions;
it supplies no numerical incomplete-Gamma evaluation or formal analytic kernel.

## 1. Receiver and exact normalization

Retain Theory348's actual multiplication operator on
\(H=L^2((0,\infty),e^{-x}dx;\mathbb C^2)\):
\[
 A_a(x)=x^2\begin{pmatrix}1&0\\0&2\end{pmatrix}
       +\frac a2\begin{pmatrix}1&1\\1&1\end{pmatrix},\qquad a\ge0.
\]
Its von Neumann algebra is \(M_2(L^\infty(e^{-x}dx))\), with
\(\tau(B)=\frac12\int\operatorname{Tr}_2(B(x))e^{-x}dx\) and \(\tau(I)=1\).
The affiliated positive selfadjoint operators have the common maximal domain
\[
 \mathcal D=\{\psi\in H:\int x^4\|\psi(x)\|^2e^{-x}dx<\infty\}.
\]
For completeness, \(x^2I\le A_a(x)\le(2x^2+a)I\) implies respectively
\(x^2\|\psi(x)\|\le\|A_a(x)\psi(x)\|\) and
\(\|A_a(x)\psi(x)\|\le(2x^2+a)\|\psi(x)\|\); together with \(\psi\in H\),
these identify the domain. Matrix spectral projections are measurable and
belong to the algebra. The bounded selfadjoint rank-one perturbation also
gives the same domain and selfadjointness. No compact resolvent, finite bottom
cluster or positive uniform spectral gap is inferred.

The off-diagonal entries remain present:
\[
 [A_0,V]=\frac{x^2}2\begin{pmatrix}0&-1\\1&0\end{pmatrix},\quad
 V=\frac12\begin{pmatrix}1&1\\1&1\end{pmatrix},\quad
 [A_0,A_a]=a[A_0,V].
\]
These are fibre identities and common-product-domain identities, not bounded
commutators in \(M\). Direct matrix algebra gives
\[
 \det A_a(x)=2x^2(x^2+3a/4).
\]
For finite \(a\), both logarithmic spectral moments are absolutely integrable:
near zero the lower band lies between \(x^2\) and \(3x^2/2\) for \(a>0\),
and the upper band stays positive; at infinity the exponential weight
dominates logarithmic growth. At \(a=0\), both bands are positive multiples
of \(x^2\). Consequently the finite logarithmic Fuglede–Kadison determinant is
\[
 F(a)=\tau(\log A_a)=\frac12\int_0^\infty e^{-x}
               \log\{2x^2(x^2+3a/4)\}\,dx.
\]
This is the determinant of the actual affiliated operator \(A_a\). No
unconstructed boundary operator or normalized RDIC identity is used.
Since \(\int e^{-x}\log x\,dx=\Gamma'(1)=-\gamma\),
\(F(0)=\frac12\log2-2\gamma\). Setting \(c=\sqrt{3a/4}>0\),
\[
 D(c):=F(4c^2/3)-F(0)
       =\frac12\int_0^\infty e^{-x}\log(1+c^2/x^2)\,dx. \tag{1}
\]
The half in the normalized trace is responsible for this half, and for all
response constants below.

## 2. Shifted Stieltjes integral and continuation

Write \(U=\mathbb C\setminus(-\infty,0]\). Use the principal logarithm on
\(U\), with argument in \((-\pi,\pi)\). For \(z\in U\), define
\[
 I(z)=\int_0^\infty\frac{e^{-x}}{x+z}\,dx,
 \qquad L(z)=\int_0^\infty e^{-x}\operatorname{Log}(x+z)\,dx. \tag{2}
\]
These integrals are holomorphic on \(U\). Indeed, for a compact
\(K\subset U\), the distance of \(K\) to \((-\infty,0]\) is positive;
on a bounded \(x\)-interval the denominators are uniformly separated from
zero, while for \(x>2\sup_K|z|\) they are at least \(x/2\). Derivatives of
the integrands therefore have integrable local majorants. The logarithmic
integrand itself is bounded on the bounded interval and grows only like
\(\log x\) at infinity. This justifies holomorphy and the derivatives used
here, without crossing the principal cut.

For \(z>0\), substitution \(t=x+z\) gives
\[
 I(z)=e^z\int_z^\infty e^{-t}\frac{dt}{t}=e^z\Gamma(0,z).
\]
Both sides continue holomorphically to \(U\); the principal upper incomplete
Gamma is the continuation of this positive-real integral on that simply
connected cut plane. The identity theorem first gives the identity throughout
\(\operatorname{Re}z>0\), and then throughout \(U\):
\[
 I(z)=e^z\Gamma(0,z). \tag{3}
\]
An alternate reconstruction fixes the same branch without relying on a
Gamma-function library. Differentiation of (2), followed by integration of
\(\partial_x[e^{-x}/(x+z)]\), gives
\[
 I'(z)=I(z)-1/z,\qquad
 (e^{-z}I(z))'=-e^{-z}/z. \tag{4}
\]
The positive-real integral fixes the integration constant. These are exactly
the derivative and normalization of the principal \(\Gamma(0,z)\) on \(U\).
In particular continuation never means independently selecting sheets at
two floating midpoints.

Integration by parts in \(L\) is legitimate for every fixed \(z\in U\):
the upper boundary \(e^{-x}\operatorname{Log}(x+z)\) vanishes, and the lower
boundary is \(\operatorname{Log}z\). Hence
\[
 L(z)=\operatorname{Log}z+I(z). \tag{5}
\]

## 3. Matched branches give the determinant formula

For \(c>0\), all \(x\pm ic\) with \(x\ge0\) stay on the matched principal
branches. Their logarithms are conjugate, and
\[
 \operatorname{Log}(x+ic)+\operatorname{Log}(x-ic)
        =\log(x^2+c^2).
\]
The integrals in (2) satisfy \(I(-ic)=\overline{I(ic)}\) and
\(L(-ic)=\overline{L(ic)}\). These are consequences of their integrands;
they are not an arbitrary branch convention. With
\(L(0):=\int e^{-x}\log x\,dx=-\gamma\), equations (1) and (5) yield
\[
 \boxed{D(c)=\log c+\gamma+
       \operatorname{Re}\{e^{ic}\Gamma(0,ic)\},\quad c>0.} \tag{6}
\]
Equivalently, for every finite real \(a>0\),
\[
 \boxed{F(a)=\tfrac12\log2-\gamma+\log\sqrt{3a/4}
       +\operatorname{Re}\{e^{i\sqrt{3a/4}}\Gamma(0,i\sqrt{3a/4})\}.} \tag{7}
\]
The operator is still noncommuting; only its actual matrix determinant has
reduced to the scalar factor needed for this logarithmic trace. Formula (7)
does not give a positive-\(a\) heat Fox–H law.

## 4. Independent derivative, second response and branch hostile

Differentiating (1) on a compact positive \(c\)-interval is justified by an
integrable majorant and gives
\[
 D'(c)=c\int_0^\infty\frac{e^{-x}}{x^2+c^2}\,dx. \tag{8}
\]
Independently, the paired partial fraction identity is
\[
 \frac1{x^2+c^2}=\frac1{2ic}
       \left(\frac1{x-ic}-\frac1{x+ic}\right).
\]
It yields \(D'(c)=-\operatorname{Im}I(ic)>0\), directly from (2), with no
differentiation of Gamma required. Also
\[
 B(c):=\operatorname{Re}I(ic)
     =\int_0^\infty\frac{x e^{-x}}{x^2+c^2}\,dx>0,
 \quad C(c):=\operatorname{Im}I(ic)
     =-c\int_0^\infty\frac{e^{-x}}{x^2+c^2}\,dx<0.
\]
On the other route, (4) gives
\(\frac d{dc}I(ic)=iI(ic)-1/c\), so
\(B'=-C-1/c\), \(C'=B\). Differentiating (6) now cancels the logarithmic
derivative exactly and again gives \(D'=-C\); also \(D''=-B<0\).

The conversion from \(c\) to \(a\) must retain
\[
 \frac d{da}=\frac3{8c}\frac d{dc}.
\]
Thus both integral and Gamma routes give
\[
 F'(a)=-\frac3{8c}C(c)
       =\frac38\int_0^\infty\frac{e^{-x}}{x^2+c^2}\,dx>0, \tag{9}
\]
\[
 F''(a)=\frac9{64}\left(\frac{C(c)}{c^3}-\frac{B(c)}{c^2}\right)
       =-\frac9{32}\int_0^\infty
                   \frac{e^{-x}}{(x^2+c^2)^2}\,dx<0. \tag{10}
\]
For the second equality, differentiate
\(\int e^{-x}/(x^2+c^2)=-C/c\), obtaining
\(\int e^{-x}/(x^2+c^2)^2=(B/c^2-C/c^3)/2\).
Every differentiation is on a compact positive parameter interval.
The independent actual-fibre check is
\(\frac12\operatorname{Tr}_2(A_a^{-1}V)
=(3/8)/(x^2+3a/4)\); this uses the actual inverse and retains the
off-diagonal terms.

The principal branch is an essential guard. Changing only the upper-Gamma
value at \(+ic\) to \(\Gamma(0,ic)-2\pi i\) changes (6) by
\[
 \operatorname{Re}(-2\pi i e^{ic})=2\pi\sin c. \tag{11}
\]
Its \(a\)-derivative changes by \(3\pi\cos c/(4c)\). At \(c=\pi/2\),
the increment change is exactly \(2\pi\), so it is not identically zero.
A float cast, independent branch metadata or agreement on a few exceptional
parameters cannot discharge this guard. The native packet admits only matched
principal Log and upper-Gamma values; its branch-control mode constructs this
hostile alternative as a rejected mathematical control.

## 5. Endpoint and inherited Mellin obstruction

Formula (6) is a positive-parameter formula whose individually divergent terms
cancel as \(c\downarrow0\). It must not produce a finite derivative at zero.
From (1), substitute \(x=cy\): dominated convergence gives
\[
 D(c)/c\longrightarrow\frac12\int_0^\infty\log(1+y^{-2})dy=\pi/2.
\]
The logarithm is integrable at zero and infinity; integration by parts gives
its integral as \(2\int_0^\infty(1+y^2)^{-1}dy=\pi\). Similarly (8) gives
\(D'(c)\to\pi/2\). Therefore
\(F(a)-F(0)\sim\pi\sqrt3\sqrt a/4\) and
\(F'(a)\sim\pi\sqrt3/(8\sqrt a)\): continuity, infinite right derivative,
and failure of a Lipschitz estimate at zero are preserved.

The next term can also be reconstructed through the same Stieltjes receiver.
Here \(D''(c)=-B(c)\). Subtract
\(E_1(c)=\int_c^\infty e^{-x}dx/x\) from \(B(c)\) and put \(x=cy\):
\[
 B(c)-E_1(c)=\int_0^\infty e^{-cy}
   \left(\frac y{1+y^2}-\frac{\mathbf1_{y\ge1}}y\right)dy\longrightarrow0.
\]
The bracket is absolutely integrable and its total integral is zero; the
integrals on \((0,1)\), \((1,\infty)\) are respectively
\(\log2/2,-\log2/2\). The positive-real principal integral has
\(E_1(c)=-\gamma-\log c+o(1)\); one obtains this by splitting its integral
at 1 and using the constant
\(\int_0^1(e^{-x}-1)dx/x+\int_1^\infty e^{-x}dx/x=-\gamma\).
Integrating \(D''(c)=\gamma+\log c+o(1)\) twice with \(D(0)=0\) and
\(D'(0+)=\pi/2\) gives
\[
 D(c)=\frac\pi2c+\frac12c^2\log c+
                  (\gamma/2-3/4)c^2+o(c^2).
\]
The coefficient of \(a\log a\) remains \(3/16\). No finite numerical sample
is an asymptotic proof.

Theory348's heat-Mellin strip \(0<\operatorname{Re}s<1/2\) and endpoint
first-response strip \(-1<\operatorname{Re}s<-1/2\) remain disjoint.
This determinant construction supplies no original-strip endpoint
differentiation. The source-printed eta specialization rejected in Theory351
remains rejected; it is not used to construct (6).

## 6. Native construction, validation and scope boundary

`apoly/theory352_gamma.py` uses only standard-library exact arithmetic. Its
three modes construct respectively (7), (9)–(10), and the matched-branch
control (11). All keep the actual operator, normalized trace, common domain,
complex coefficient and spectral grading guards. Both `a` and `c` ingress
are canonical positive rational strings in `(0,8]`, of length at most 64,
with numerator and denominator at most `10^6`; the fibre probe `x` has the
same rational bounds. These are native execution budgets, not bounds on the
written theorem. Input booleans, floating numbers, noncanonical strings,
endpoint zero, extra source tags, other operators, trace normalizations,
domains, branches and promotions are rejected.

When `c` is supplied, `a=4*c^2/3` is derived without an arithmetic cap. When
`a` is supplied, the receiver retains `c=sqrt(3*a/4)` symbolically and performs
actual rational fibre checks using `a`. It never approximates the square root
or incomplete Gamma. An exact Laurent algebra checks the determinant
factorization, normalized adjugate response, conjugate factorization, paired
partial fraction numerator, cancellation in `D'`, second derivatives, chain
constants and complex branch jump. Its generator derivative rules are
analytically proved above; the computational companions do not elevate them
to formal verification. All mode outputs have `automatic_promotions=0` and
retain endpoint, strip and hard-gate controls.

Full reproducible recipes from the repository root:

```sh
PYTHONPATH=apoly:tests python -m unittest test_theory352_gamma -v
PYTHONPATH=apoly python apoly/theory352_gamma.py --mode principal-determinant
PYTHONPATH=apoly python apoly/theory352_gamma.py --mode positive-response
PYTHONPATH=apoly python apoly/theory352_gamma.py --mode branch-control
PYTHONPATH=apoly python apoly/theory352_gamma.py --certificate
```

The frozen evidence writer is `--certificate --output theory352-gamma-evidence.json`;
it refuses to overwrite existing evidence. All companion probes belong to one
mathematical family. Evidence pins the old actual-operator proof and code,
this proof, baseline and blind packet. No Theory348 result is overwritten.
No quadrature, certified numeric Gamma backend, general heat Fox–H formula,
normalized RDIC identity, geometric realization or standing-client discharge
is claimed.

The strongest analytic successor is the actual resolvent-response route and
its possible complete-Bernstein organization. A precise candidate producer
would push forward the half-probability measure by `lambda=4*x^2/3`, producing
the proposed Thorin density

\[
 \rho(\lambda)=\frac{\sqrt3}{8\sqrt\lambda}
                   e^{-\sqrt{3\lambda}/2},\qquad \lambda>0.
\]

Its target receipts would be
`F'(a)=integral rho(lambda)/(a+lambda) dlambda`, proposed total mass `1/2`,
and `F(a)-F0=integral rho(lambda)*log(1+a/lambda) dlambda`.
The corresponding proposed Lévy density is
`k(t)=(1/t)*integral exp(-lambda*t)*rho(lambda) dlambda`.
This is an explicit next-receiver recipe: its native adapter must check the
pushforward Jacobian, integrability at both ends, complete monotonicity,
coefficient and domain guards, and the actual operator comparison. This
campaign does not promote a Thorin/process law or claim a native
complete-Bernstein/Lévy adapter. It provides candidate formulas for that
successor, then compares with guarded symbolic baselines.
Certified principal-branch evaluation is a separate useful successor requiring
actual error bounds and backend receipts. General heat Fox–H and RDIC adapters
still require their own producers; this determinant identity does not supply
them.
