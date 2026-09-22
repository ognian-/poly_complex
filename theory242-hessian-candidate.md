# Staged candidate: rank-five polarized second response of the anti-plane octic

**Status:** independent-agent candidate, not an authoritative Theory 242
promotion. The accompanying `theory242-hessian-candidate.py` is an exact
rational checker. No statement about arbitrary degree-eight fourfolds, the
full Hodge locus, or algebraic replacement cycles follows from this packet.

## Exact receiver and first-order guards

Work over characteristic zero on the smooth signed-Fermat fourfold

\[
F=(x^8-y^8)+(s^8-u^8)+(t^8-w^8)=0\subset\mathbf P^5.
\]

This is a smooth \(t=1\) fibre of the named Theory 240 collision family
with \(g_6=(x^8-y^8)/(x^2-y^2)\), after constant complex rescalings of
one coordinate in each untouched binary factor to replace the displayed
plus signs there by minus signs. The calculation varies in *new octic
moduli directions* at that smooth fibre; it is not the second derivative
in the collision parameter \(t\).

Its Jacobian ring is
\(R=\mathbf Q[x,y,s,u,t,w]/(x^7,y^7,s^7,u^7,t^7,w^7)\), with
socle monomial \(x^6y^6s^6u^6t^6w^6\). Let

\[
P_\pm=(x=\pm y,\ s=u,\ t=w),\qquad
\alpha=[P_+]-[P_-].
\]

For a root \(\zeta=\pm1\), put \(q_\zeta=x-\zeta y\) and
\(g_\zeta=(x^8-y^8)/q_\zeta\). The complete-intersection
Jacobian determinant in this binary factor is

\[
h_\zeta=\det\frac{\partial(q_\zeta,g_\zeta)}{\partial(x,y)}
=8\sum_{j=0}^6\zeta^{j+1}x^{6-j}y^j.
\]

The same construction in the other pairs gives the primitive plane class
up to a **common nonzero normalization**. Consequently

\[
P_\alpha\sim (h_+-h_-)h_1(s,u)h_1(t,w)
=16g_6(x,y)h_1(s,u)h_1(t,w),\quad
g_6=x^6+x^4y^2+x^2y^4+y^6.
\]

This matches the pinned linear-plane associated-polynomial formula in
`../poly-assist/sources/arxiv/2001.01019v3/source/s6.tex:32-49`; its
Macaulay pairing and tangent criterion are in `source/s2.tex:7-70` of the
same pinned archive, whose digest is recorded in `theory241-corpus.json`.

Take \(L=\langle s,t\rangle\) and the three directions

\[
v_h=x^5y\,h(s,t),\qquad h\in W=\operatorname{Sym}^2 L.
\]

They are Hodge-tangent: \(P_\alpha v_h=0\) in \(R_{26}\), since every
monomial of \(g_6x^5y\) has an exponent at least seven. They are not
projective coordinate gauge: each \(v_h\) has no monomial divisible by
one of \(x^7,y^7,s^7,u^7,t^7,w^7\). Nor is any nonzero \(v_h\)
tangent to the ordered pair-plane incidence. On either plane,
\(v_h|_{P_\pm}=\pm y^6h(s,t)\). Infinitesimal motion of that plane
only changes the restriction of \(F\) through
\(y^7 H^0(\mathcal O_{\mathbf P^2}(1))+
s^7 H^0(\mathcal O_{\mathbf P^2}(1))+
t^7 H^0(\mathcal O_{\mathbf P^2}(1))\);
no nonzero \(y^6h(s,t)\) lies there. Thus these directions inject
into the three-dimensional quotient of the anti-class Hodge tangent by
ordered pair-plane incidence computed in `theory241-ivhs.json`, so they
give an explicit basis of that quotient on this signed-Fermat slice.

## Five annihilator observers and the moving-Jacobian calculation

For \(a=0,1,2,3,4\), define a pole-two period test by

\[
P_a=(x^2-y^2)s^{6-a}t^{a+2}\in R_{10},\qquad
f_a(F')=\int_{\alpha_{F'}}\operatorname{Res}
\frac{P_a\Omega}{(F')^2}.
\]

The period vanishes at the base point because \(\alpha\) is of type
\((2,2)\). More strongly \(P_\alpha P_a=0\) in \(R_{28}\):
\(g_6(x^2-y^2)=x^8-y^8\in J(F)\). Hence \(df_a\) kills *every*
degree-eight deformation, not just \(W\). The five observers therefore
project to the cokernel of the first IVHS map. A quadratic coefficient
detected by them cannot be removed by a second-order correction to
\(F'\), a moving basis of \(F^3\), or projective coordinate gauge.

The period derivative is computed in the Gauss--Manin trivialization:

\[
\partial_{v_h}\partial_{v_k}f_a|_F
=6\int_\alpha\operatorname{Res}
\frac{P_av_hv_k\Omega}{F^4}.
\]

One **must** lower the pole order before pairing with the \((2,2)\)
class; simply taking the degree-26 Jacobian class of \(P_av_hv_k\)
would discard precisely the response sought here. Griffiths' reduction
identity, for \(M=(\partial_xF)A\), is

\[
\operatorname{Res}\frac{M\Omega}{F^4}
=\operatorname{Res}\frac{(\partial_xA)\Omega}{3F^3}.
\]

Here \(v_hv_k=x^{10}y^2hk\), so the first-binary numerator is
\((x^2-y^2)x^{10}y^2=x^{12}y^2-x^{10}y^4\). It equals
\((\partial_xF)(x^5y^2-x^3y^4)/8\), and its reduced pole-three
numerator is

\[
\frac{5x^4y^2-3x^2y^4}{24}.
\]

This identity uses the **moving** Jacobian reduction: the derivative
of its coefficient \(A\), not multiplication by a zero class in the
fixed Jacobian quotient. The pairing of a pole-three residue with
\(\alpha\) is a common nonzero scalar \(C\) times the coefficient of
the socle monomial in \(P_\alpha\) times the reduced numerator.
The first binary factor contributes
\(16(5-3)/24=4/3\); multiplying by the period factor six gives
\(8\). The two untouched factors each contribute \(8\). Thus

\[
\partial_{v_h}\partial_{v_k}f_a|_F
=512C\,[s^at^{4-a}](hk),\qquad C\ne0.
\]

This is an **independent hand reconstruction** of every matrix entry:
only the monomial \(s^at^{4-a}\) in \(hk\) survives, because
\(P_a=s^{6-a}t^{a+2}(x^2-y^2)\) and all exponents above six vanish
in \(R\). In ordered columns
\((s^2,s^2),(s^2,st),(s^2,t^2),(st,st),(st,t^2),(t^2,t^2)\),
the matrix divided by \(512C\) is

\[
\begin{pmatrix}
0&0&0&0&0&1\\
0&0&0&0&1&0\\
0&0&1&1&0&0\\
0&1&0&0&0&0\\
1&0&0&0&0&0
\end{pmatrix}.
\]

It has rank five and kernel generated by
\((s^2)\odot(t^2)-(st)\odot(st)\). Its diagonal response is nonzero
for every nonzero \(h\in W\), because \(h^2\ne0\) in
\(\mathbf Q[s,t]\). In particular no nonzero **pure vector in this
explicit complement** extends to a second-order Hodge arc, even after
arbitrary acceleration in the ambient octic moduli. Mixed Hessian terms
between this complement and the fourteen pair-incidence directions have
not been calculated here; they must be addressed before identifying the
complete local Hodge scheme or declaring every quotient direction
obstructed independent of the chosen complement.

Writing \(h=A s^2+B st+C t^2\), the diagonal quadratic obstruction
ideal detected by these five independent cokernel observers is

\[
I_2=(A^2,\ AB,\ B^2+2AC,\ BC,\ C^2)
\subset\mathbf Q[A,B,C].
\]

Its radical is \((A,B,C)\). Indeed \(A^2=C^2=0\) and
\(B^2=-2AC\) in the quotient, so \(A,C\) are square-zero and
\(B^4=4A^2C^2=0\). The quotient has the explicit monomial basis
\(1,A,B,C,AC\), hence length five and Hilbert function \((1,3,1)\).
The class \(AC\) survives because the five independent quadratic
generators have codimension one in \(\operatorname{Sym}^2\langle A,B,C\rangle\);
all cubics vanish by the displayed relations.
This is the **quadratic obstruction model on the pure complement**,
not an assertion that the full analytic Hodge-scheme local ring has
length five.

## Independent and hostile controls

The script performs dictionary-polynomial multiplication and exact
fractional Griffiths reduction without a computer algebra dependency;
it checks the five annihilators, three tangent directions, all 30
matrix entries, and rank five. The hand derivation above reduces to
one binary derivative and one monomial-selection rule, independently
of that code's polynomial machinery.

For the **sum** class \([P_+]+[P_-]\), the geometric directions are
\(v^+_h=g_6h\). They are Hodge-tangent and carry the actual quadric
\(x^2-y^2+\epsilon h=0\) inside
\(x^8-y^8+\epsilon g_6h=0\) on the \(\mathbf P^3\) defined by
\(s=u,t=w\). The same five observers give identically zero second
response; the script checks this exact parity cancellation. This
positive control depends on using the *sum* and its correct geometric
direction; swapping the anti/sum labels or erasing the orientation
breaks the first-order or second-order test.

**Scope stop.** This is a selected signed-Fermat, selected anti-plane
result. It gives a rank-five obstruction on one explicit complement to
the three-dimensional tangent excess;
it does not classify all branches of the local Hodge scheme, prove its
reducedness, supply a replacement cycle, extend to the split-octic
root-collision family without separate transport, or advance the full
classical Hodge conjecture by itself. The absolute numerical scalar
depends on the common primitive-period normalization; only its
nonvanishing and the rank-five pattern are claimed.
