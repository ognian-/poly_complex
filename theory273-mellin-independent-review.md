# Theory273 — independent review of logarithmic-cover Mellin continuation

Baseline `9818c18f346d2bcf818899c29c0610f5afb654ae`.
Reviewed author draft: `theory273-mellin.md`, SHA256
`ef2ff0bb993ef01e0fb1cbf5eab2a12f78a97d2803264768a9483d44ef89a140`.
The reviewer authored the disjoint solid lane, not this Mellin construction.
Advisory reconstruction; `automatic_promotions = 0`.

## Verdict and inspected scope

No blocking mathematical error was found. The all-index argument constructs
the entire continuation in the logarithm plane of the **same original
integral germ**, not just a formal solution of an associated equation.
Its length-three unipotent monodromy is distinct from the earlier contour
transfer. All parameter, contour, orientation, and ordinary-integral
boundaries survive independent reconstruction.

Read the complete Theory273 draft, Theory271 Mellin packet, Theory272
Mellin packet and its independent review as necessary prerequisites.
Checked the primary DLMF definition, differential equation, relevant gamma
asymptotic expansion, and local logarithmic gamma expansion. The exact
independent checker imports no author module. Neither this review nor its
checks change old evidence, atlas, grammar, search defaults, or corpus files.

## 1. Actual integral differential equation and the contour margin

Retain \(\Theta(s)=\Gamma(s)^3\Gamma(a-s)\),
\(1<\Re a<2\), normalized upward contours, and the exponent \(e^{-sL}\).
Fix an a first, and take
\(0<c<\min(1/2,\Re a-1)\). On a compact parameter neighborhood a common c
can be chosen using its positive distance from \(\Re a=1\).
Both c and c+1 then lie strictly between 0 and \(\Re a\).

The inherited vertical gamma estimate provides exponential decay
\(e^{-\delta|\Im s|}\) on each compact L-substrip of
\(|\Im L|<2\pi\), times a fixed polynomial in \(|\Im s|\).
Every fixed finite number of L derivatives only changes that polynomial.
The finite horizontal strip between c and c+1 has the same exponential
margin, so its closing segments vanish and no pole is crossed. The
underlying sector expansion is the primary
[DLMF 5.11.3](https://dlmf.nist.gov/5.11#E3); these contour and derivative
conclusions are receiver-local deductions.

The scalar functional equation is

\[
s^3\Theta(s)=(a-s-1)\Theta(s+1).
\]

Consequently, with \(D=d/dL\) and \(u=s+1\),

\[
D^3 H_+
=-e^L\frac{1}{2\pi i}\int_{\Re u=c+1}(a-u)\Theta(u)e^{-uL}\,du
=-e^L(a+D)H_+.
\]

The minus sign is the third derivative of \(e^{-sL}\).
The guard c+1<Re(a) is essential: retaining c=1/2 would meet or cross
the a-pole when Re(a)<=3/2. The draft catches this issue.

Changing the sign of the Mellin variable identifies the packet with
\(G_{1,3}^{3,1}(z\mid 1-a;0,0,0)\). Its separating upward contour and
convergence sector match the primary
[DLMF definition 16.17.1](https://dlmf.nist.gov/16.17#E1).
Substitution \(p=1,q=3,m=3,n=1\) into
[DLMF 16.21.1](https://dlmf.nist.gov/16.21#E1) gives the same sign and
operator. The distinct-lower-parameter hypothesis for DLMF 16.17.2 fails
here; neither reviewer nor author uses that simple-pole expansion.

## 2. Frobenius family, convergence, and the global basis

Write
\(c_n(r)=(-1)^n(a+r)_n/(1+r)_n^3\). Direct multiplication, rather than
a hypergeometric connection formula, gives

\[
(n+r)^3c_n(r)+(a+r+n-1)c_{n-1}(r)=0,\qquad n\ge1.
\]

Choose a closed r-disc of radius less than 1 and compact a,L sets, enlarging
slightly inside the same denominator-pole-free domain when derivatives
are required. The term ratio is bounded by a constant times \(n^{-2}\),
uniformly on those sets. The series for
\(F_r=e^{rL}\sum_n c_n(r)e^{nL}\) therefore converges normally.
Cauchy estimates on the larger parameter neighborhoods justify every
fixed a- or r-derivative; fixed L derivatives add polynomial n-factors
which do not disturb this convergence. This proves entire L-dependence
and holomorphic parameter dependence, not just pointwise convergence.

Coefficient comparison leaves precisely the n=0 term:

\[
(D^3+e^L(D+a))F_r=r^3e^{rL}.
\]

The first three r-Taylor derivative orders 0,1,2 are therefore homogeneous.
Order 3 is not: its right side at r=0 is 6. This is a useful guard against
silently enlarging the purported solution space.

For real x tending to negative infinity, the n=0 terms give
\(F_j(x)=x^j+O(e^x(1+|x|^j))\), j=0,1,2. Termwise differentiation in L
gives the analogous estimates needed for the Wronskian. Its limit is the
determinant of the polynomial basis \(1,x,x^2\), namely 2. Abel's determinant
identity makes it constant because the D^2 coefficient is zero. Hence it
equals 2 everywhere on the L-plane, and these functions form an actual
global basis of the third-order homogeneous equation.

## 3. Why this is the same initial germ

Let \(G=\Gamma(a)\), \(C=3\gamma+\psi(a)\), and
\(K=\psi_1(a)+\pi^2/2\). The proposed continuation is

\[
Y=\frac G2\left(F_2+2CF_1+(C^2+K)F_0\right).
\]

Its polynomial asymptotic at x tending to negative infinity is exactly

\[
P_a(x)=\frac G2((x+C)^2+K),
\]

with error \(O(e^x(1+x^2))\). Independently the absolutely convergent
left-contour integral on the real x-ray satisfies

\[
|H_-(x)|\le \frac{e^{x/2}}{2\pi}
                  \int_{\mathbb R}|\Theta(-1/2+iy)|\,dy
=O(e^{x/2}).
\]

The inherited actual transfer \(H_+-H_-=P_a\) thus gives
\(H_+(x)-Y(x)=o(1)\). Both solve the same homogeneous equation on the
initial strip. Their difference is a constant linear combination
\(b_0F_0+b_1F_1+b_2F_2\). Its polynomial asymptotic is
\(b_0+b_1x+b_2x^2\); a polynomial with limit zero as x tends to negative
infinity has all coefficients zero. Thus Y and H_+ coincide on the entire
initial strip.

This is the decisive native identification. A solution of the correct
ODE alone would not suffice, and matching finitely many approximate
values would not replace this argument. Entirety of Y now supplies the
unique analytic continuation on the logarithm cover. Continuity at the
strip edges identifies its values with the already constructed inward
angular Abel limits, without differentiating an ordinary boundary integral.

Subtracting P_a preserves the actual initial left germ. Its equation is
inhomogeneous because \(D^3P_a=0\):

\[
(D^3+e^L(D+a))(Y-P_a)=-e^L(D+a)P_a.
\]

In particular the two contours are not being turned into the same
homogeneous solution.

## 4. Independent coefficient and residue reconstruction

Differentiating the logarithm of the coefficient product gives

\[
\partial_r\log c_n(0)
 =\psi(a+n)-\psi(a)-3H_n,
\]
\[
\partial_r^2\log c_n(0)
 =\psi_1(a+n)-\psi_1(a)+3H_n^{(2)}.
\]

Inserting these into Y yields the draft's coefficients

\[
\frac{(-1)^n\Gamma(a+n)}{2(n!)^3}e^{nL}
\left[(L+\psi(a+n)+3\gamma-3H_n)^2
+\psi_1(a+n)+\pi^2/2+3H_n^{(2)}\right].
\]

As an independent local check, let \(s=-n+u\). The recurrence for Gamma and
the expansion of \(\log\Gamma(1+u)\) give

\[
\Gamma(-n+u)=\frac{(-1)^n}{n!\,u}
 \exp\left((H_n-\gamma)u+
              \frac{\zeta(2)+H_n^{(2)}}2u^2+O(u^3)\right).
\]

The local expansion used here is supported by
[DLMF 5.7.3](https://dlmf.nist.gov/5.7#E3).
Multiplying its cube by the Taylor expansions of
\(\Gamma(a+n-u)\) and \(e^{-uL}\) gives exactly the displayed residue.
In particular the harmonic-square sum enters with a **positive** sign.
No infinite contour closure is needed: normal convergence and the already
identified Frobenius family prove the global series.

## 5. Actual monodromy and the transfer-only hostile

Put \(h=2\pi i\). Periodicity of \(e^{nL}\) and the explicit \(e^{rL}\)
factor give \(F_r(L+h)=e^{rh}F_r(L)\). Relative to the ordered basis
\(F_0,F_1,F_2\), the action on coefficient columns is

\[
M=\begin{pmatrix}1&h&h^2\\0&1&2h\\0&0&1\end{pmatrix},
\quad
v=\frac G2\begin{pmatrix}C^2+K\\2C\\1\end{pmatrix}.
\]

Therefore

\[
(M-I)^2v=(Gh^2,0,0)^T,\qquad (M-I)^3=0.
\]

The determinant of the three columns \(v,(M-I)v,(M-I)^2v\) is
\(-G^3h^3/2\ne0\), proving cyclicity of this particular solution, not just
the existence of a size-three block somewhere in the equation.
Since \(F_0={}_1F_2(a;1,1;-e^L)\) tends to 1 at the negative end of the
real L-axis, its response is not the zero function. Zeros at individual z
remain possible, as the draft correctly states.

The central second difference equals the forward second difference on
this quadratic logarithmic representation. For Y it is
\(-4\pi^2\Gamma(a)F_0\), for P_a it is \(-4\pi^2\Gamma(a)\), and for
Y-P_a it is \(-4\pi^2\Gamma(a)(F_0-1)\). Thus the old transfer response is
not the monodromy response of either individual contour germ. Entire
continuation on the L-plane is still multi-valued continuation in z:
equal exponentials of L-values do not identify their functions.

## 6. Exact checks, failure ledger, and remaining boundaries

The independent retained script
`apoly/theory273_mellin_review.py` uses exact symbolic rational
functions and polynomial matrices. It checks coefficient recurrences,
the r-derivative-order boundary, first and second coefficient logarithmic
derivatives, the monodromy matrix, the central/forward second-response
agreement, and the cyclic determinant. It imports no author code and
evaluates no improper integral. The finite algebra supports the written
reconstruction; it does not prove convergence by sampling.

The first invocation failed at the n=0 coefficient because Python division
had made the empty product into a float. Replacing the leading integer by
an exact SymPy Integer fixed the implementation; the complete second
invocation passed. The failure is retained in the review JSON as code
validation history, not a mathematical counterexample.

No ordinary vertical integral is assigned outside its previously proved
convergence receiver. Arbitrary damping, general Fox-H slopes, an EML
expression, and global pointwise nonvanishing are not supplied. At finite L
the ODE has entire coefficients; this should not be confused with regular
behavior at z=infinity, where the Meijer equation has an irregular
singularity. Within its fixed packet and explicit logarithm-cover receiver,
the new continuation, globally convergent series, and actual unipotent
monodromy are supported for main-campaign admission.

