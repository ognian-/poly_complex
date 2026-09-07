# The rank-two factorization map is a stratified response fibration

Status: exact fibre classification for two rank-one positive factors. Date:
2026-09-07.

Let

\[
 \mathcal F=\{(P,Q):P,Q\ge0,\ \operatorname{rank}P,
 \operatorname{rank}Q\le1\}                                \tag{GRF.1}
\]

and consider the sum map (pi(P,Q)=S=P+Q).  For (S>0), whitening sends
(P) to (A=S^{-1/2}PS^{-1/2}).  Both (A) and (I-A) have rank one, so
(A) is a rank-one orthogonal projector.  Therefore

\[
 \boxed{\pi^{-1}(S)\cong\mathbb{CP}^1\cong S^2.}           \tag{GRF.2}
\]

The source response also sees (p=\operatorname{tr}P).  If (S) has simple
eigenvalues (lambda_1>\lambda_2>0), then

\[
 p=\operatorname{tr}(S\Pi)
 =\lambda_2+(\lambda_1-\lambda_2)r,qquad 0\le r\le1.      \tag{GRF.3}
\]

At an interior value of (p), (r) is fixed and the projector phase forms
a circle.  At either endpoint the fibre is one eigenline.  If
(S=\lambda I), the trace is forced and the entire (S^2) returns.  At a
rank-one base matrix (S), every factorization is

\[
 P=\alpha S,\qquad Q=(1-\alpha)S,qquad\alpha\in[0,1],      \tag{GRF.4}
\]

so the compactified fibre is an interval; over (S=0) it is a point.

This is the sought first geometric response fibration:

\[
 S^2\rightsquigarrow S^1\rightsquigarrow\{\mathrm{pt}\},
 \qquad [0,1]\rightsquigarrow\{\mathrm{pt}\},             \tag{GRF.5}
\]

with changes controlled by spectral collision, response value, and matrix
rank.  The phase circle is invisible to ((S,p)) but visible to the framed
projector residue and Work 1752's off-diagonal response.

Four exact Gaussian-rational points over
(S=\operatorname{diag}(4,1)), (p=5/2) verify a fixed circle level: all
(P,Q) have rank one and the same sum and trace, while phases
(1,-1,i,-i) remain distinct.  The topology in (GRF.2--5) follows from the
projector/Rayleigh classification, not from those four samples.

> **Freeze evidence, not ontology.**
