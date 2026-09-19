# Theory 202 -- Three native trace completions

Theory 202 comprises Works 18881--19360.  It replaces three interfaces from
Theory 201 by actual small native receivers:

1. Laurent-polynomial chain complexes over the group von Neumann algebra of
   \(\mathbb Z\), together with genuine finite cyclic covers;
2. annular Temperley--Lieb modules and the pointed TLJ tube algebra;
3. unramified Weil actions and their normalized Satake characters.

It also constructs the open Coxeter \(A_2\) Deligne--Lusztig point tower,
computes the first \(K_7/TL_6\) chain obstruction, and proves that positive
operator traces and derived Lefschetz supertraces cannot be collapsed into one
untyped completion.

The organizing object is a fibration over a typed incidence/action carrier:

\[
 \begin{array}{c}
 \text{positive analytic completion}\\
 \text{categorical tube completion}\\
 \text{representation realization}\\
 \text{derived Lefschetz realization}
 \end{array}
 \longrightarrow
 \text{signed graded trace envelope}.
\]

The arrow records a common observer interface, not an equivalence of the four
fibres.

## 1. Laurent \(L^2\) chains, Mahler measure, and torsion

Let \(S\) be the bilateral shift on \(\ell^2(\mathbb Z)\) and let
\(p\in\mathbb Z[t,t^{-1}]\) be nonzero.  Fourier transform identifies

\[
 \mathcal N\mathbb Z\cong L^\infty(S^1),
 \qquad
 p(S)\longleftrightarrow
 \bigl(z\mapsto p(z)\bigr).
\]

The canonical von Neumann trace becomes normalized Haar integration.
Functional calculus therefore gives

\[
 \boxed{
 \log\det_{\mathcal N\mathbb Z}p(S)
 =\frac1{2\pi}\int_0^{2\pi}\log|p(e^{i\theta})|\,d\theta
 =\log M(p). }
\]

The logarithmic singularities at the finitely many roots of a nonzero
polynomial are integrable.  Bounded invertibility is stronger: it holds
precisely when \(p\) has no root on the unit circle.

For the two-term complex

\[
 0\longrightarrow\ell^2(\mathbb Z)
 \xrightarrow{p(S)}
 \ell^2(\mathbb Z)\longrightarrow0,
\]

Theory 202 fixes the convention

\[
 \rho^{(2)}=-\log\det_{\mathcal N\mathbb Z}p(S).
\]

Thus \(p=t-2\) gives determinant \(2\), while

\[
 p=t^2-3t+1
\]

gives

\[
 \det_{\mathcal N\mathbb Z}p(S)=\frac{3+\sqrt5}{2}.
\]

Both complexes are determinant-class and \(L^2\)-acyclic.  In contrast,

\[
 (t-1)(t-2)
\]

also has Mahler measure \(2\), but it is not invertible: determinant value and
acyclicity are independent coordinates.

This is an exact RDIC client.  The chain degrees remain the integers \(1,0\),
the module trace dimensions remain \(1,1\), and the real spectral coordinate
is the distribution of \(|p(e^{i\theta})|^2\).  No fractional point-set cells
are introduced.

## 2. Genuine finite covers and resultants

The quotient map

\[
 \mathbb Z\longrightarrow\mathbb Z/N
\]

gives an actual deck-group cover client.  Multiplication by \(p\) on
\(\mathbb C[\mathbb Z/N]\) diagonalizes on the \(N\)-th roots of unity, so

\[
 \boxed{
 |\det p(S_N)|
 =\prod_{\zeta^N=1}|p(\zeta)|
 =|\operatorname{Res}(p,t^N-1)|. }
\]

Writing \(p(t)=a\prod_j(t-r_j)\), and assuming no \(|r_j|=1\), gives

\[
 \frac1N\log|\det p(S_N)|
 =\log|a|+\frac1N\sum_j\log|r_j^N-1|
 \longrightarrow
 \log|a|+\sum_j\log\max(1,|r_j|).
\]

Hence

\[
 \boxed{
 \lim_{N\to\infty}|\det p(S_N)|^{1/N}=M(p). }
\]

For \(p=t-2\), the finite determinant is \(|2^N-1|\).  Exact integer
determinants and independent Sylvester resultants agree at every tested level.
The reciprocal golden polynomial supplies an independent quadratic control.

This is the finite-cover bridge that Theory 201 deliberately refused to infer
from radial Jacobi truncations.  A Jacobi truncation can reproduce finitely many
moments, but it has no deck group or covering map.  Theory 202 closes the horn
for the abelian Laurent client only; it does not retroactively establish the
Bass--Serre determinant-approximation problem.

Factorization is visible at every level:

\[
 \det((pq)(S_N))=\det(p(S_N))\det(q(S_N)),
 \qquad M(pq)=M(p)M(q).
\]

This strengthens the factorization lineage, but determinant decomposition is
not identified with irreducibility or integer primality.

## 3. Cyclotomic zero modes and Novikov--Shubin exponents

For

\[
 d_r=(S-1)^r,
 \qquad
 \Delta_r=d_r^*d_r,
\]

the Fourier symbol is

\[
 |e^{i\theta}-1|^{2r}.
\]

Near zero, \(|e^{i\theta}-1|\sim|\theta|\).  Therefore

\[
 F_r(\lambda)-F_r(0)
 \sim\frac1\pi\lambda^{1/(2r)}.
\]

Under the campaign's doubled-exponent convention,

\[
 \boxed{\alpha_{NS}(d_r)=\frac1r.}
\]

On every \(N\)-cycle, \(d_r\) has one-dimensional kernel.  Its normalized
kernel mass is \(1/N\), which tends to zero, agreeing with the absence of an
\(L^2\)-kernel atom.  The product of its nonzero singular values is exactly

\[
 \det{}'(d_r)=N^r,
\]

and

\[
 \frac1N\log\det{}'(d_r)=\frac{r\log N}{N}\longrightarrow0
 =\log M((t-1)^r).
\]

Thus kernel mass, near-zero exponent, reduced determinant, and Mahler measure
distinguish clients that a scalar determinant alone cannot distinguish.

Theory 202 consequently separates four root strata: roots outside the unit
circle, roots inside it, cyclotomic unit roots, and noncyclotomic unit roots.
The last stratum requires Diophantine small-divisor control and remains open.

## 4. A native annular Temperley--Lieb module

For an even number of cyclically ordered boundary points, take the Catalan
basis of noncrossing pairings.  The operator \(e_i\) reconnects cyclic
neighbors \(i,i+1\), including the last-first pair.  Exhaustive exact
calculation for four and six points proves

\[
 e_i^2=\delta e_i,
 \qquad
 e_i e_{i\pm1}e_i=e_i,
 \qquad
 e_i e_j=e_j e_i
\]

for cyclically nonadjacent \(i,j\).

Let

\[
 G_{ab}=\delta^{\#\text{loops obtained by closing }a\text{ against }b}.
\]

Then

\[
 GE_i=E_i^T G.
\]

Rotation \(R\) satisfies

\[
 R^n=1,
 \qquad R^TGR=G,
 \qquad RE_iR^{-1}=E_{i+1}.
\]

At \(\delta=2\), the Gram forms for the two- and five-dimensional modules are
positive definite.  Hence

\[
 H=\sum_i\left(1-\frac{e_i}{\delta}\right)
\]

is a positive operator on the native Gram Hilbert space.  For the six-point
module its normalized trace moments begin

\[
 1,\frac{18}{5},\frac{72}{5},\frac{309}{5},\ldots,
\]

and its rotation character is

\[
 (5,0,2,3,2,0).
\]

At \(\delta=1=2\cos(\pi/3)\), the four-point Gram form acquires a
one-dimensional radical.  The trace-zero Jones--Wenzl idempotent

\[
 f_2=1-e_1
\]

is killed, leaving the pointed TLJ level-one fusion rule

\[
 x\otimes x=1.
\]

This is a native annular module and Hilbert quotient, not yet the entire
annular TL category.

## 5. The pointed tube algebra

The pointed TLJ level-one category is the \(\mathbb Z/2\)-graded category
\(\operatorname{Vec}(\mathbb Z/2)\).  Its finite tube algebra is
\(D(\mathbb Z/2)\), with basis \((g,h)\) and multiplication

\[
 (g,h)(k,l)=\delta_{g,k}(g,h+l).
\]

The involution is \((g,h)^*=(g,-h)=(g,h)\), and the canonical trace is

\[
 \tau(g,h)=\frac12\delta_{h,0}.
\]

There are four flux-character central idempotents, each of trace \(1/4\).
For the boundary \(d=1-R\), where \(R^2=1\), the trace spectral measure is

\[
 \boxed{\mu_{d^*d}=\frac12\delta_0+\frac12\delta_4.}
\]

The product of two pointed colors gives a sixteen-dimensional control with

\[
 \mu_{\Delta_{red}+\Delta_{blue}}
 =\frac14\delta_0+\frac12\delta_4+\frac14\delta_8.
\]

This is a genuine two-color tensor control.  It is not the alternating
Bisch--Jones Fuss--Catalan standard invariant.  A native Fuss--Catalan tube
client still requires its actual alternating standard invariant and symmetric
enveloping inclusion.

The construction follows the distinction emphasized by
[Popa--Shlyakhtenko--Vaes](https://arxiv.org/abs/1511.07329): the standard
invariant and tube/symmetric-enveloping machinery are primary, while the Jones
polynomial is a lossy closure observer.

## 6. The \(K_7/TL_6\) mapping-cone obstruction

Theory 201 found a connected spanning overlap between the two Catalan relation
graphs.  Theory 202 passes from connectivity to chain data.  The graph counts
are

\[
 \begin{array}{c|ccc}
 &K_7&TL_6&\text{common}\\ \hline
 V&132&132&132\\
 E&330&476&210\\
 b_1&199&345&79.
 \end{array}
\]

Because the common graph is connected, every rotation-only edge can be
replaced by a path in a chosen common spanning tree.  This gives a graph chain
map

\[
 f:C_\bullet(K_7^{(1)})\longrightarrow C_\bullet(TL_6^{(1)})
\]

that is the identity on the common graph.  Its induced homology image is the
79-dimensional common cycle space.  Therefore

\[
 \dim\ker H_1(f)=199-79=120,
\]

and

\[
 \dim\operatorname{coker}H_1(f)=345-79=266.
\]

With the campaign's homological cone convention,

\[
 \boxed{
 H_2(\operatorname{Cone}f)\cong\mathbb Q^{120},
 \qquad
 H_1(\operatorname{Cone}f)\cong\mathbb Q^{266},
 \qquad H_0=0. }
\]

This is the exact meaning of the previous 120/266 relation residual.  The
common spine transports objects and paths, but not the full relation ontology.
The path replacement depends on a choice.  More importantly, no image has yet
been assigned to the 300 two-faces, 120 three-faces, 20 facets, or top cell of
\(K_7\).  The next adapter must construct native tube two-cells and test every
oriented facet boundary.

## 7. Native unramified Weil--Satake realization

Let \(F\) be a nonarchimedean local field with residue cardinality \(q\).
Theory 202 constructs an actual representation of the unramified quotient

\[
 W_F/I_F\cong\mathbb Z
\]

by

\[
 \phi(\operatorname{Frob}^n)
 =\begin{pmatrix}\alpha^n&0\\0&\beta^n\end{pmatrix},
 \qquad \alpha\beta=1.
\]

The homomorphism law is checked for positive and negative powers.  Under the
normalized rank-one Satake convention,

\[
 \frac{T_1}{\sqrt q}\longmapsto\alpha+\beta,
\]

and the standard local Euler polynomial is

\[
 \boxed{1-(\alpha+\beta)X+\alpha\beta X^2.}
\]

Thus the diagram

\[
 \text{unramified Weil action}
 \longrightarrow\text{dual-group conjugacy class}
 \longrightarrow\text{spherical Hecke character}
 \longrightarrow\text{Euler polynomial}
\]

is now native rather than analogical.  The Hecke character retains the
unordered conjugacy class, not a basis or an inertia action.

Quadratic characters of \(\mathbb F_p^\times\) give a tame residue-field
control.  With the declared additive character,

\[
 G(\chi)^2=\chi(-1)p,
 \qquad |G(\chi)|^2=p.
\]

The normalized phase \(G(\chi)/\sqrt p\) is retained.  It is not called a
full local epsilon factor: conductor, Haar measure, local class field theory,
and ramified Weil data remain absent.

## 8. The open Coxeter \(A_2\) Deligne--Lusztig tower

For \(GL_3\), the Coxeter Deligne--Lusztig variety is the Drinfeld half-space

\[
 \Omega^2=\mathbb P^2\setminus
 \bigcup_{H/\mathbb F_q}H.
\]

A projective point avoids every \(\mathbb F_q\)-hyperplane precisely when its
three coordinates are linearly independent over \(\mathbb F_q\).  Counting
full-rank triples and dividing by \(q^r-1\) proves

\[
 \boxed{
 \#\Omega^2(\mathbb F_{q^r})=(q^r-q)(q^r-q^2). }
\]

Direct rank enumeration independently gives 24 points for \((q,r)=(2,3)\)
and 432 for \((q,r)=(3,3)\).

The zeta function is

\[
 Z(\Omega^2,t)
 =\frac{(1-qt)^{q+q^2}}
 {(1-q^2t)(1-t)^{q^3}}.
\]

The mixed-Tate compact-support trace packet has

\[
 \begin{array}{c|ccc}
 i&2&3&4\\ \hline
 \text{eigenvalue}&1&q&q^2\\
 \text{multiplicity}&q^3&q+q^2&1\\
 \text{sign}&+&-&+.
 \end{array}
\]

Its alternating trace is

\[
 q^{2r}-(q+q^2)q^r+q^3,
\]

which equals the point count at every extension degree.  The packet does not
reconstruct the full \(GL_3(\mathbb F_q)\)-representation on cohomology.

The affine-Hecke side advances through the rank-one Soergel identity

\[
 [B_s\otimes B_s]=(v+v^{-1})[B_s],
\]

which decategorifies the Kazhdan--Lusztig relation.  This is a native algebraic
categorical corner, but not yet an affine-flag derived sheaf convolution
functor.

## 9. Positive trace and supertrace cannot be collapsed

A positive analytic receiver carries a star algebra and a faithful positive
trace:

\[
 \tau(x^*x)\geq0,
 \qquad \tau(1)>0
\]

for a nonzero unital receiver.  A derived Lefschetz receiver carries a graded
complex and

\[
 \operatorname{Str}(F)
 =\sum_i(-1)^i\operatorname{Tr}(F|H^i).
\]

Take one-dimensional \(H^0\) and \(H^1\), with the identity acting on both.
The positive total trace of the identity is \(2\), while its supertrace is
\(0\).  Consequently:

\[
 \boxed{
 \text{no faithful positive trace can realize arbitrary Lefschetz
 supertrace by forgetting the grading}. }
\]

The correct common object is a signed graded trace measure.  Positivity may be
recovered inside the analytic fibres, and alternating Lefschetz evaluation
inside the derived fibres, but neither property is transported without its
branch guard.

This separation prevents false identifications between tube spectra,
von Neumann spectra, and Frobenius point-count cancellation while still
allowing their trace polynomials and moment data to be compared.

## 10. Atlas and reflective-search consequence

Theory 202 adds sixteen typed coordinates and twelve coordinate morphisms.
Seven recursive searches probe:

1. determinants, resultants, and factorization;
2. annular, tube, and \(K_7\) relations;
3. Weil, Satake, and Hecke data;
4. \(A_2\) Frobenius and Soergel data;
5. positive versus derived trace;
6. all three native completions;
7. mapping-cone-driven adapter discovery.

Twenty-four candidates are manually adjudicated.  Search promotes none of
them automatically.

The strongest exact transition faces are:

1. cyclic cover determinant \(\leftrightarrow\) resultant;
2. TLJ negligible quotient \(\to\) pointed tube algebra;
3. unramified Weil action \(\leftrightarrow\) normalized Satake character;
4. Coxeter extension counts \(\leftrightarrow\) Lefschetz trace packet.

The strongest obstruction faces are:

1. the \(K_7/TL_6\) mapping cone \((120,266)\);
2. the positive-trace/supertrace no-go theorem.

The next native fronts are a nonabelian Bass cover tower, a non-pointed TLJ
tube, a facet-level \(K_7\)-to-tube lift, ramified Weil--Deligne data, and an
affine-flag sheaf convolution receiver.

> **Freeze evidence, not ontology.**
