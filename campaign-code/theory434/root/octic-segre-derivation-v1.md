# Generic excess multiplicity of the actual octic diagonal base

This is a receiver-local calculation on the signed Fermat octic
\(X:x_0^8+x_1^8-x_2^8+x_3^8+x_4^8-x_5^8=0\), using the saturated degree128 surface and the universal diagonal-base generators frozen in Theory433. It does not replace the surface by its unsaturated three-equation presentation.

On the chart \(x_5=1\), write \((u,a,b,v,w)=(x_0,x_1,x_2,x_3,x_4)\). At the generic point of
\(C_0:u=v=w=0,\ a^8=b^8+1\), both \(a,b\) are units. The actual base ideal, localized at \(ab\), is
\[
 M=(u,vw,v^4,w^4)\subset \mathcal O_X.
\]
Indeed its frozen generators include \(ua,b^2vw,b^2v^4,b^2w^4\), which give these four generators after localization. Every remaining generator reduces to zero modulo this ideal and the equation of X. The exact script checks equality of the localized ideals, not just containment or radical equality. The same argument applies to \(C_1\) by exchanging \(x_0,x_1\).

For the actual surface S and its translate by \(x_0\mapsto\zeta_8^r x_0\), \(r=1,2,4,7\), the localized sum of their saturated ideals is instead
\[
 Q=(u,vw,v^4+w^4).
\]
The two first equations differ by a nonzero unit multiple of \(ua\), giving u and vw; the second saturated equation then gives \(v^4+w^4\). Conversely all sixteen generators of each surface vanish modulo these equations and F. This is independently verified for all four changed phases. Phase0 retains the surface and fails this proper-slice condition.

The derivative \(\partial F/\partial a=8a^7\) is a unit along the curve. Consequently u,v,w are formal transverse regular parameters after fixing the curve parameter b and its residue-field extension. In this normal three-dimensional regular ring, the quotient by M has basis
\(1,v,v^2,v^3,w,w^2,w^3\), of length7. The quotient by Q has the additional class \(v^4=-w^4\), of length8. These are nonreduced scheme lengths; reduced support alone loses both numbers.

The new paper2610.07528 supplies a precise applicable mechanism: the finite-flat primary-multiplicity lemma, source `FinalVersionHyper.tex` lines440–470, and compatible Segre pullback proposition523–553. Here the actual finite map is
\[
 \Phi:(u,v,w)\longmapsto(U,S,T)=(u,vw,v^4+w^4).
\]
It is finite: v and w satisfy the monic degree8 equations
\(v^8-Tv^4+S^4=0\), \(w^8-Tw^4+S^4=0\). Its smooth source and target have the same dimension, so finite Cohen–Macaulay freeness applies. The origin fiber has length8; hence the map is finite flat of degree8. Its Jacobian is \(4(w^4-v^4)\); ramification is retained and does not invalidate flatness. Crucially, \(Q=\mathfrak m_{target}\mathcal O_{source}\) is an exact ideal equality, while \(M\ne Q\).

To pass from Q to M one needs an additional argument. The two extra generators are integral over Q:
\[
 (v^4)^2-Tv^4+S^4=0,\qquad (w^4)^2-Tw^4+S^4=0.
\]
The linear coefficients belong to Q and the constants belong to \(Q^2\). Thus Q is a reduction of M. Their Hilbert–Samuel multiplicities agree, and the finite-flat calculation gives
\[
 e(M)=e(Q)=8,\qquad \ell(\mathcal O/M)=7.
\]
The script separately counts the monomial powers \(M^n\), \(1\le n\le12\), obtaining constant third differences8 in their lengths. This is a computational cross-check; the reduction and freeness arguments establish the unrestricted multiplicity claim.

Subject to the already frozen exact support decomposition of the universal base (these two degree8 curves and isolated points), the one-dimensional leading Segre cycle therefore has coefficients8 on each curve:
\[
 [s(Z,X)]_1=8[C_0]+8[C_1],\qquad \deg [s(Z,X)]_1=128.
\]
By contrast, the scheme's leading Hilbert coefficient is \(7\deg C_0+7\deg C_1=112\). Special points cannot change these generic one-cycle coefficients, but they do affect the still uncomputed zero-dimensional Segre contribution. The base-scheme degree112 must not be substituted for the Segre degree128 in a later excess calculation.

Changed inputs \((u,vw,v^m+\lambda w^m)\), with \((m,\lambda)=(3,1),(4,-2),(5,2/3)\), have complete-intersection length2m and corresponding monomial-base colength2m−1. The hostile input \(\lambda=0\) has a positive-dimensional fiber and fails finiteness. These tests check the mechanism's guards; the octic application is specifically m4, lambda1 and the actual localized generators.

Remaining obligations are the exceptional-point Segre terms, the correct refined intersection construction for the singular surface, its global self-intersection/primitive component, and the original marked24 comparison. This calculation proves none of those. It supplies local normal ideals and the leading Segre multiplicity needed to attempt them. No new external novelty claim or automatic promotion is made; independent mathematical review is still required before atlas admission.
