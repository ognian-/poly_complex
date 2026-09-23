# Theory 247 orthogonal advisory — an explicit quotient-mediated residual correspondence

Status: independent subagent construction and receiver-local argument **for the
fixed Fermat fibre**. This is an advisory packet for main-agent independent
adjudication, not an atlas promotion. It uses no Wave 33 claim as proof.

## Quotient, hidden automorphism, and character exchange

Let \(C\) be the smooth projective Fermat octic curve, with affine chart
\(x^8+y^8=1\). For a projective coordinate triple
\(u^8+v^8+w^8=0\), this chart uses an eighth root \(\xi^8=-1\)
and \(x=u/(\xi w),y=v/(\xi w)\); the choice changes phases, not
character support. Choose \(c\in\mathbf C\) with \(c^4=2\), and set

\[
 \phi:C\longrightarrow D,\qquad
 (x,y)\longmapsto(X,Y)=(cxy,\,2x^8-1),\qquad
 D:\ X^8+Y^2=1.                                      \tag{1}
\]

This is an algebraic map: \(X^8=4x^8y^8\) and
\(Y^2=1-4x^8y^8\). Generically \(x^8=(Y+1)/2\) has eight
choices and \(y=X/(cx)\), so \(\deg\phi=8\).
The fibres are the orbits of the anti-diagonal group
\(H=\{(x,y)\mapsto(\zeta x,\zeta^{-1}y):\zeta^8=1\}\).
The smooth model \(D\) has genus three, since \(Y^2=1-X^8\) is
a square-free degree-eight hyperelliptic equation. As an independent
fold check, \(g(C)=21\); the eight points at infinity have stabilizer
\(C_2\subset H\), and no other points ramify. Thus Riemann–Hurwitz reads
\(2g(C)-2=8(2g(D)-2)+8=40\). The eight-point ramification residual
would be lost by an unweighted quotient.

On the smooth projective model of \(D\), the rational formulas

\[
 j(X,Y)=\left(X^{-1},\frac{iY}{X^4}\right)             \tag{2}
\]

extend to an automorphism. They preserve the equation because
\(X^{-8}+(iY/X^4)^2=(1-Y^2)/X^8=1\); a birational self-map
of a smooth complete curve extends regularly. Moreover
\(j^2(X,Y)=(X,-Y)\), so \(j^4=1\).
For holomorphic forms
\(\omega_1=dX/Y\) and \(\omega_3=X^2dX/Y\), direct substitution gives

\[
 j^*\omega_1=i\omega_3,\qquad j^*\omega_3=i\omega_1. \tag{3}
\]

Differentiating \(x^8+y^8=1\) gives
\(d(xy)=-(2x^8-1)dx/y^7\), and hence

\[
 \phi^*\omega_1=-c\,\frac{dx}{y^7},\qquad
 \phi^*\omega_3=-c^3\,\frac{x^2dx}{y^5}.              \tag{4}
\]

Under the diagonal Fermat-curve action, these are precisely the
holomorphic triple characters
\(A=(1,1,6)\) and \(3A=(3,3,2)\).
The second triple needed in the
[Theory 246 residual join](theory246-fermat-join-closure.md) is
\(B=(5,5,6)=-3A\pmod8\).
Thus the character exchange impossible for graphs of the obvious
coordinate-permutation/diagonal automorphisms of \(C\) becomes a genuine
automorphism *after* the eightfold quotient.

## An explicit algebraic divisor, with graph orientation checked

Take another Fermat copy \(C'\) on the other three coordinates, with
the analogous quotient \(\phi'\), and define the algebraic divisor

\[
 Z=(\phi\times\phi')^*[\Gamma_j]\in CH^1(C\times C').  \tag{5}
\]

Equivalently, take the closure of the affine fibre product specified
by \(X'=X^{-1}\) and \(Y'=iY/X^4\). Parametrize \(\Gamma_j\) by
\(p\mapsto(p,j(p))\). Its nonzero Künneth component is fixed by

\[
 \int_{\Gamma_j}
   \operatorname{pr}_1^*\overline{\omega_1}\wedge
   \operatorname{pr}_2^*\omega_3
 =\int_D\overline{\omega_1}\wedge j^*\omega_3
 =i\int_D\overline{\omega_1}\wedge\omega_1\ne0.     \tag{6}
\]

The last integral is nonzero by polarization of a nonzero holomorphic
form, independently of the conventional sign. The test form on the
first factor is dual to \(\omega_1\), and that on the second is dual to
\(\overline{\omega_3}\); hence the graph class has a nonzero
\(\omega_1\otimes\overline{\omega_3}\) component, of character
\(A\mid-3A=(1,1,6\mid5,5,6)\).
The finite pullback in (5) keeps it nonzero: pairing against the
pulled-back test forms multiplies (6) by
\(\deg(\phi\times\phi')=64\). Thus \(Z\) is an explicit algebraic
correspondence with the *required* residual component, not merely a
Hodge-theoretic existence argument.

Other components of \(Z\) need not be residual. Let
\(G=\mu_8^2\times\mu_8^2\) act diagonally on \(C\times C'\) and put
\(a=(1,1,6,5,5,6)\). The standard four-character rational projector is

\[
 e_{O(a)}=\frac1{|G|}\sum_{g\in G}
   \left(\sum_{u\in\{1,3,5,7\}}\chi_{ua}(g)^{-1}\right)g^*.
                                                               \tag{7}
\]

Its coefficients are rational: the inner sum is the cyclotomic trace
of an eighth root of unity. Applying (7) to \(Z\) is a finite
\(\mathbf Q\)-linear combination of algebraic translates.
Equation (6) makes its \(a\)-component nonzero; rationality of the
cycle class forces all four Galois-conjugate components to be nonzero.
It has no other character components. The cycle is over \(\mathbf C\)
with \(\mathbf Q\)-coefficients; no rational *field of definition* or
integral-cycle assertion follows.

Let \(X=\{z_0^8+\cdots+z_5^8=0\}\subset\mathbf P^5\), with the
two Fermat curves on disjoint coordinate triples. The resolved 3+3
join takes \(CH^1(C\times C')_{\mathbf Q}\) to
\(CH^2(X)_{\mathbf Q}\): a divisor on the curve product becomes a
surface in \(X\). In the [primary paper of
Ran](https://www.numdam.org/item/CM_1980__42_1_121_0.pdf),
Proposition 4.6 gives primitive injectivity and Corollary 4.7 gives
character concatenation for this join. Therefore the join of
\(e_{O(a)}Z\) is a nonzero **algebraic** class in the target residual
rational orbit of this same \(X\).
The projected class is a rational linear combination of surfaces;
no effective single irreducible surface is asserted.

## One orbit versus all 45

The graph calculation proves one orbit. A separate exact permutation
argument extends it. The unit orbit of
\(a=(1,1,6,5,5,6)\) consists of four distinct tuples. Its \(u=1,5\)
members have multiset \((1,1,5,5,6,6)\); its \(u=3,7\) members
have multiset \((2,2,3,3,7,7)\).
The \(S_6\)-orbit of \(a\) contains
\(6!/(2!\,2!\,2!)=90\) tuples of the first multiset.
Each rational unit orbit contains exactly two of those tuples, so
the coordinate permutations supply \(90/2=45\) distinct rational
orbits, or all \(180\) residual complex lines. A direct finite
enumeration of the four units and six-coordinate permutations
independently returned \(4,90,45,180\).
For each permutation, transport the quotient-graph divisor to the
corresponding ordered 3+3 split, apply its rational orbit projector,
and then take the join. This is an explicit finite *recipe* for
all 45 previously existential residual divisor orbits. Together
with the Theory 246 pair/surface classes and \(h_X^2\), it would
refine—not enlarge—the known fixed-fibre rank-5882 span.

## Cross-lineage meaning and strict guards

This is a fold–correspondence–join adapter: an eightfold quotient of
the Fermat curve retains a hidden automorphism, its graph is a native
divisor, a rational character projector isolates the correct Hodge
orbit, and Ran's join promotes it to a native surface on the
fourfold. The quotient degree and eight ramification points are
meaningful fold residual data. The route also makes object-per-dimension
literal: curve map, product divisor, fourfold surface.

A guarded Mellin–beta period interface is available on one chosen
branch and path:

\[
 \int_0^1\frac{X^{k-1}\,dX}{\sqrt{1-X^8}}
   =\frac18 B(k/8,1/2),\qquad k=1,3.                \tag{8}
\]

This is a gamma-factor/Fox-\(H\)-adjacent local period packet, not a
computed fourfold join period or branch-free contour transfer.
As a source-scope control, the primary mirrored
arXiv:1705.00084v3 TeX at
\(\texttt{../poly-assist/sources/arxiv/1705.00084v3/source/main.tex}\)
(archive SHA-256
\(0d66e156a5e71cdf3c5ced7333abdf4fb1a751325b2be9b0c9eed1bafbf7cb4b\))
states a period theorem for **linear** Fermat cycles and warns that
its variational dense open may exclude the Fermat point; that
variational theorem's fourfold cases do not include degree eight.
It does not
show that this quotient-graph class persists. The mirror was read-only.

The cheapest independent falsifiers are (i) check the two differential
pullbacks and graph orientation in (3)–(6); (ii) check the rational
projector's four components before invoking Ran; (iii) test the
[Theory 247 nonsplit IVHS witness](theory247-residual-response.md),
which already shows that a labelled residual orbit class can cease to
be Hodge. No relative Chow class or general-octic Hodge proof is
claimed. Keep the field of definition, rational coefficients,
projector denominators, period branch, and join codimension visible.
This route cannot settle integral torsion or 2-primary regulator
questions.

**Authority request.** Have a second reader reconstruct (1)–(7) and
the Ran source-to-target type check before promotion. This is an
explicit proposed geometric refinement of Theory 246's existential
Lefschetz divisor, not a discharge of the standing classical-Hodge
benchmark. \(\texttt{automatic_promotions}=0\).
