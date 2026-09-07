# Tropical characteristic roots measure collision order, not frame

Compare the two one-parameter Hermitian families

\[
 D_k(t)=\operatorname{diag}(t^k,-t^k),\qquad
 O_k(t)=\begin{pmatrix}0&t^k\\t^k&0\end{pmatrix}.
\]

They have the same characteristic polynomial

\[
 \lambda^2-t^{2k}
\]

and discriminant `4t^{2k}`.  Its tropical coefficient packet has one root
of valuation `k` and multiplicity two.  It correctly records the collision
order and therefore the inverse-gap response cost `t^{-k}`.

But `D_k` and `O_k` have distinct, constant limiting positive-eigenline
projectors.  Even exact equality of characteristic polynomials—not merely
their tropicalization—does not recover the frame.

The collision information tower is therefore strict:

\[
 \text{support}<\text{gap order}<\text{leading spectral residue}
 <\text{projector frame}<\text{response jet}.
\]

At the collision the intrinsic datum remains the whole block; a framed
projector is valid only as approach-direction residual data.

Evidence: [exact packet](evidence/tropical-block-collision-packet-v1.json).

> **Freeze evidence, not ontology.**
