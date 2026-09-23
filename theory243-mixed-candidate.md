# Advisory candidate: mixed anti-plane Hessian on the signed-Fermat octic

**Authority:** bounded independent derivation and exact checker, not an atlas
promotion. Baseline repository commit `6632a508ba811069a8664abfb6f91b3c71addf58`;
the selected fibre, class, five observers, and pure-W matrix are those of
`theory242-hessian-candidate.md` / `theory242-second-response.md`.

## Receiver and exact mixed block

Work over characteristic zero with

\[
F=x^8-y^8+s^8-u^8+t^8-w^8,\quad
P_\pm=(x=\pm y,s=u,t=w),\quad \alpha=[P_+]-[P_-].
\]

Put \(Q=x^2-y^2\), \(W_h=x^5y h(s,t)\) for
\(h\in\operatorname{Sym}^2\langle s,t\rangle\), and
\(P_a=Q s^{6-a}t^{a+2}\), \(0\leq a\leq4\). Let \(f_a\) be the
period of \(\operatorname{Res}(P_a\Omega/F'^2)\) against the flat
continuation of \(\alpha\). As \(P_\alpha P_a=0\) in the fixed Jacobian
ring, \(df_a|_F=0\) on **all** octic deformations. Thus its Hessian on
first-order Hodge tangents is unchanged by arbitrary second-order
acceleration, a changing pole-two frame, and projective-coordinate gauge.

For an arbitrary homogeneous octic \(T\), write \(T_{6,2}\) for its
component of degree six in \((x,y)\) and degree two in \((s,u,t,w)\).
Define the quadratic transverse restriction difference

\[
D(T)(s,t)=\frac{T_{6,2}(1,1;s,s,t,t)-
                    T_{6,2}(-1,1;s,s,t,t)}{2}.
\]

With the same common nonzero primitive-period factor \(C\) as in Theory
242, the **exact mixed formula** is

\[
\boxed{\quad H_a(T,W_h)=
  512C\,[s^a t^{4-a}]\bigl(h(s,t)D(T)(s,t)\bigr),\quad 0\leq a\leq4.\quad}
\]

Here \(H_a=\partial_T\partial_{W_h}f_a|_F\), not the fixed-Jacobian
product. The formula actually holds for every octic \(T\), whether or
not it is Hodge-tangent.

## Derivation independent of the checker

The pole-four numerator is \(P_a T W_h\). A primitive \((2,2)\)
pairing can only see the pole-three part after one Griffiths reduction;
the unreduced degree-26 Jacobian class has the wrong Hodge type on this
diagonal Fermat fibre. Equivalently, its monomial character cannot pair
with any degree-18 monomial character of the plane class: if all six
exponents of a degree-26 monomial are at most six, a nonzero character
pairing would force each exponent plus the complementary plane-class
exponent to equal six, making the total degrees sum to 36 rather than
44. The
first binary degree before reduction is \(8+d_{x,y}(T)\). Reducing in
\((s,u,t,w)\) leaves it at least eight, so it cannot pair with the
degree-six first binary factor of \(P_\alpha\). Reducing in \((x,y)\)
leaves degree \(d_{x,y}(T)\), forcing \(d_{x,y}(T)=6\) and transverse
degree two. Hence only \(T_{6,2}\) matters.

Write its binary factor as \(B=\sum_{i=0}^6b_i x^i y^{6-i}\). The
anti-class binary factor is \(16g_6\), with
\(g_6=x^6+x^4y^2+x^2y^4+y^6\). Griffiths' identity
\(\operatorname{Res}((\partial_iF)A\Omega/F^4)=
\operatorname{Res}((\partial_i A)\Omega/(3F^3))\)
gives the first-binary socle contributions

\[
\begin{array}{c|ccc}
i &1&3&5\\\hline
16g_6\text{-socle of the reduced }Qx^5y\,x^iy^{6-i}
&4/3&4/3&4/3
\end{array}
\]

and zero for even \(i\). For instance \(i=5\) reduces to
\((5x^4y^2-3x^2y^4)/24\), pairing to \(16(5-3)/24=4/3\).
The odd-coefficient sum is
\((B(1,1)-B(-1,1))/2\). Each remaining binary plane factor has
constant socle coefficient eight, and the second derivative of the
pole-two period contributes six. Therefore \(6(4/3)8^2=512\), while
the transverse socle pairing selects exactly the coefficient of
\(s^a t^{4-a}\) in \(hD(T)\).

## Incidence, the fourteen motions, and the quotient

An ordered pair of distinct planes meeting in a line has configuration
dimension \(\dim\operatorname{Gr}(2,6)+2\dim\mathbf P^3=8+6=14\).
The projective-linear group is transitive on this configuration. At
the displayed pair, choose vector-space basis
\(L_s=e_s+e_u,L_t=e_t+e_w,A=e_x+e_y,B=e_x-e_y,
C=e_s-e_u,E=e_t-e_w\). Four targets \(A,B,C,E\) for each of
\(L_s,L_t\) yield eight infinitesimal motions; targets \(B,C,E\)
for \(A\) and \(A,C,E\) for \(B\) yield six more. Each can be
represented by a coordinate-gauge octic \(dF(Mz)\), hence vanishes in
the Jacobian deformation quotient. In fact \(D(x_i^7x_j)=0\) for all
36 matrix-unit gauge monomials by bidegree, so all fourteen have
zero mixed block.

This does **not** exhaust the incidence tangent in octic space. For a
general ordered pair-plane incidence tangent \(T\), differentiating
the two equations \(F'|_{P_\pm'}=0\) gives

\[
T|_{P_\pm}=-dF|_{P_\pm}(\dot P_\pm)
\in (y^7,s^7,t^7)\,H^0(\mathcal O_{\mathbf P^2}(1)).
\]

No such restriction contains \(y^6\operatorname{Sym}^2\langle s,t\rangle\),
so both restrictions of \(T_{6,2}\) are zero and \(D(T)=0\).
Equivalently, for fixed planes their ideal intersection is
\((s-u,t-w,Q)\); its relevant \((6,2)\) generators are
\(Q\cdot\operatorname{Sym}^4\langle x,y\rangle\cdot
\operatorname{Sym}^2\langle s,u,t,w\rangle\) and
\((s-u),(t-w)\) times binary sextics and a transverse linear form.
Every generator has \(D=0\). Thus the mixed block vanishes for the
**entire** incidence tangent, not just its fourteen plane motions.

Since \(D(W_h)=h\), and Theory 241 gives exactly a three-dimensional
Hodge-tangent/incidence quotient, \(D\) identifies that quotient with
\(\operatorname{Sym}^2\langle s,t\rangle\) at this fibre. The five
periods vanish identically along the pair-incidence family. Their
first derivatives vanish at the base. The ordered-pair configuration
space is smooth, and the incidence equations form a constant-rank
linear system of octics over it (the union has 81 independent octic
conditions). Thus every incidence tangent lifts to an arc in that
parameter space; differentiating its identically zero period and
polarizing gives zero Hessian on two incidence tangents. Consequently,
for **all first-order Hodge tangents**
\(V,V'\),

\[
H_a(V,V')=512C\,[s^a t^{4-a}]\bigl(D(V)D(V')\bigr).
\]

For \(V=T+W_h\), with arbitrary incidence tangent \(T\), the diagonal
obstruction is therefore the pure-W vector of coefficients of \(h^2\).
It is nonzero for every \(h\ne0\) over characteristic zero, independent
of arbitrary incidence mixing and ambient second-order acceleration.
The same five-quadratic ideal
\((A^2,AB,B^2+2AC,BC,C^2)\) and its length-five pure normal quadratic
model survive this mixing; this does **not** identify the full analytic
Hodge-scheme local ring or rule out higher-order arcs initially tangent
to the incidence stratum.

## Hostile controls and bounds

The companion exact checker compares the formula against all 19,305
degree-eight monomial mixed entries (including 1,050 in the only
relevant bidegree), checks 210 entries for the explicit fourteen
plane-motion gauge directions, all 540 matrix-unit gauge entries,
and 1,590 fixed-plane ideal-generator entries. It also checks the
correct **sum-class** geometric directions \(g_6h\): pure-W and the
same 1,590 fixed-plane mixed entries are zero. The anti-class
non-incidence control \(T=x^5ys^2\) returns the Theory 242 nonzero
entry \(H_4(T,W_{s^2})=512C\). Replacing it by
\(T=(x^2-y^2)x^3ys^2\) makes the entry zero, as the plane
restriction difference demands.

No claim is made about arbitrary octic fourfolds or Hodge classes,
global collision-family transport, replacement cycles, scheme
reducedness, or higher-order normal-form persistence away from the
selected point. The absolute scalar remains subject to the common
primitive-period normalization. `automatic_promotions=0`.
