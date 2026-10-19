# Actual octic orbit lattice and a separate marked projection

This is an advisory receiver-local mathematical packet for Theory436. Baseline
is `b3b7619e2e2ddddc674a58989004b8ba3ba5517c`; automatic promotions are zero.
The companion `orbit-lattice-output-v1.json` retains the full exact integral
matrices and reconstruction witnesses. `marked-permutation-output-v1.json`
retains every entry of the separate marked comparison.

Work on the smooth signed Fermat octic fourfold

\[
 X:\quad F=x_0^8+x_1^8-x_2^8+x_3^8+x_4^8-x_5^8=0.
\]

Write \(h^2\) for the codimension-two linear section class and put
\(A=x_0x_1,B=x_3x_4,U=x_0^4+x_1^4,V=x_3^4+x_4^4\).
Choose \(\zeta=\zeta_8\), \(s=\zeta-\zeta^3=\sqrt2\), and
\(c^2=\zeta+\zeta^3\); thus \(c^4=-2\). The four reduced degree16 complete
intersections are

\[
 Z_d:\quad x_2^2=dA,\qquad x_5^2=dB,\qquad U=(d^2/s)V,
 \qquad d\in\{c,-c,ic,-ic\}.
\]

The established global linkage identity is
\([S]=24h^2-\sum_d[Z_d]\), with \(\deg S=128\). Consequently
\(S_0=[S]-16h^2=-\sum_d([Z_d]-2h^2)\) is an actual integral cycle class.
No algebraicity is deduced from a polynomial's coefficient field.

## Literal source determinant and phase action

Use the standard form
\(\Omega=\sum_j(-1)^j x_j\,dx_0\wedge\cdots\widehat{dx_j}\cdots\wedge dx_5\).
Villaflor Loyola, arXiv:1812.03964v5, Theorem1.1 and Corollary8.1 give, for
interleaved complete-intersection determinant \(P_Z\),

\[
 [Z]_0=\operatorname{Res}\frac{-P_Z\Omega}{4F^3},\qquad
 ([Z]_0,[W]_0)=-\frac{[x_0^6\cdots x_5^6](P_ZP_W)}{8^7}.
\]

Products are reduced modulo \((x_0^7,\ldots,x_5^7)\). The formula extends
linearly to the explicit signed cycle combinations here. Smoothness of X,
the complete-intersection factorization, and reducedness of the four Z's
are the inherited checked geometric hypotheses. S itself is not asserted
to be a smooth complete intersection.

For \(t=d^2/s\), the literal decomposition of F has factors

\[
 f_1=x_2^2-dA,\quad
 g_1=-\sum_{j=0}^3 x_2^{2(3-j)}(dA)^j,
\]
\[
 f_2=x_5^2-dB,\quad
 g_2=-\sum_{j=0}^3 x_5^{2(3-j)}(dB)^j,\qquad
 f_3=U-tV,\quad g_3=U+tV.
\]

Taking the six-by-six Jacobian in the order
\((f_1,g_1,f_2,g_2,f_3,g_3)\), and then reducing, gives the particularly
auditable factorization

\[
 D_d=2048d^2t(x_0^4-x_1^4)(x_3^4-x_4^4)x_2x_5
 (x_2^4+dAx_2^2+d^2A^2)(x_5^4+dBx_5^2+d^2B^2).
\]

`orbit_core_v1.py` computes the full Jacobian and verifies this equality;
it does not guess the coefficient from the character support. Summing over
the four roots kills the terms whose d-power is not divisible by four and
recovers

\[
 Q_S=-2048s(x_0^4-x_1^4)(x_3^4-x_4^4)x_2x_5
 (x_2^4x_5^4-2A^2B^2),\qquad P_S=-4Q_S=-\sum_dD_d.
\]

For \(g_w(x_j)=\zeta^{w_j}x_j\), a residue monomial with character
\(\alpha_j=e_j+1\) transforms by \(\zeta^{\sum_jw_j\alpha_j}\).
The extra ones are precisely the determinant of the action on Ω. All
projective phases have the unique representative \(w_0=0\), giving 32768
group elements. Omitting the determinant produces a different action.

## The full primitive S orbit

The 32768 phases give exactly sixteen distinct primitive classes. They are
the positives and negatives of the eight actual classes

\[
 b_{uvw}=g_{(0,u,0,0,v,w)}^*[S]-16h^2,
 \qquad (u,v,w)\in\{0,1\}^3.
\]

The exact source-normalized Gram matrix is

\[
 (b_{uvw},b_{u'v'w'})=1024\,\delta_{(u,v,w),(u',v',w')}.
\]

Thus their generated integral lattice \(L_S\) has rank8, Gram \(1024I_8\),
Smith factors \(1024\) repeated eight times and discriminant \(2^{80}\).
Every phase class is a signed one of these basis vectors; the receipt
prints every phase representative and signed coordinate vector. The
statement concerns distinct cohomology classes, not the number of distinct
surface schemes. Adding \(h^2\) gives the rank9 lattice
\(\langle8\rangle\perp\langle1024\rangle^8\).

## Exact relation to the actual Aoki residual orbit lattice

Let

\[
 L_A=\sum_{w\in(\mathbf Z/8)^5}\mathbf Z
       \bigl(g_w^*[Z_c]-2h^2\bigr).
\]

These are actual translates of the residual surface identified with a
Shioda image of Aoki standard curves in Theory435. Their primitive
polynomials have 36 characters. There are128 distinct primitive phase
classes, and their rational span has dimension36. The generated integral
lattice has Smith factors

\[
 32^{[4]},\quad128^{[16]},\quad512^{[16]},\qquad
 \det L_A=2^{276}.
\]

Here exponent brackets denote multiplicity. The matrix is computed on an
integral basis of the generated lattice, not merely a rationally independent
selection of orbit elements.

More significantly, in this precise, geometrically generated lattice,

\[
 \boxed{L_A\cap(L_S\otimes\mathbf Q)=L_S.}
\]

To make the integral assertion inspectable, expand every determinant
coefficient in the fixed rational basis \(c^j\zeta^k\), \(j=0,1\),
\(k=0,1,2,3\), and divide the polynomial by1024. This gives a128-by288
integer matrix \(M_A\). Hermite reduction supplies a36-row basis \(H_A\)
and integer matrices \(U_A,C_A\) with

\[
 U_AM_A=H_A,\qquad C_AH_A=M_A.
\]

Both identities are printed and checked, so H_A generates exactly the
orbit lattice. The eight S-basis rows have an explicit integer matrix
\(B\) satisfying \(BH_A=M_S\). Erase the eight S characters from H_A,
obtaining the outside-character matrix \(H_{\rm out}\). Its saturated
integer left kernel has rank8. Its printed basis K and B differ by an
integer matrix of determinant ±1. Thus

\[
 \ker_{\mathbf Z}(H_{\rm out})=\mathbf Z^8 B,
\]

which proves the boxed equality. These kernel computations take place in
the lattice of actual cycle combinations; they do not identify the
integral Betti lattice with all integral coefficient polynomials.

The primitive orthogonal complement in L_A has rank28 and Smith factors
\(128^{[12]},256^{[8]},1024^{[8]}\), hence discriminant \(2^{228}\).
The orthogonal sum of this complement and L_S has index \(2^{16}\) in L_A;
the determinant identity is \(2^{80+228}=2^{276}(2^{16})^2\).
As \(\mathbf Z h^2+\sum_w\mathbf Z[g_w^*Z_c]
=\mathbf Z h^2\perp L_A\), L_S is also primitive in this explicit
rank37 lattice. **Primitive saturation in ambient \(H^4(X,\mathbf Z)\)
is not determined.**

## Separate comparison with the old regular24 chart

Let σ interchange x1 and x3. It preserves the signed F and has determinant
−1 on Ω. The full primitive source polynomial of σ* S is therefore
\(-Q_S(x_0,x_3,x_2,x_1,x_4,x_5)\). The old Theory293 regular residue
frame uses \(\Omega_{old}=-\Omega_{source}\), as explicitly recorded in
`apoly/theory291_hodge_cycles.py`; its polynomial is consequently
\(+Q_S(x_0,x_3,x_2,x_1,x_4,x_5)\).

Apply the actual rational family projector e defined by the old ANN
character condition. Exactly four of the eight terms remain in the old
24-character frame. Computing all24 entries and solving against
`special_cycles()['initial_residue_columns']` gives

\[
 \boxed{e(\sigma^*[S])=4A},\qquad
 (e(\sigma^*[S]))^2=16\cdot32=512.
\]

The coordinates in the actual old basis (A,B,C,D) are (4,0,0,0).
The four complementary terms remain nonzero and are retained in the
receipt. Omitting the permutation determinant gives −4A with the same
square512: a square would not certify this marking. The conclusion is
about this rational e-projection of the permuted S. It is not an old24
identification for the entire unpermuted S or for the moving Xi family.

## Execution and remaining boundaries

The supplied-phase checker accepts a strictly bounded list of phases for
S or Z_c, recomputes the source determinant and actual pairing, and
returns an integral basis of the generated lattice. It supports both
primitive and full classes. Positive S inputs, a changed Z_c/full input,
and wrong-Omega, wrong-receiver, Boolean-phase and extra-promotion
hostiles have recorded CLI results. The checker is separately callable;
no native atlas composition or new Lean proof is claimed.

The exact source comparison and geometric origin are in
`source-and-origin-v1.md`; global ideal and membership data are in
`linkage-scroll-certificate-v1.json`. Ambient saturation, all singular
local Segre terms, full unpermuted marking, and a relative geometric
continuation remain separate questions.
