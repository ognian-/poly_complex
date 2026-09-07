# Equal HN slopes retain a block, not a line

Take the two families `t^3D` and `t^3O`, where

\[
 D=\begin{pmatrix}1&0\\0&-1\end{pmatrix},\qquad
 O=\begin{pmatrix}0&1\\1&0\end{pmatrix}.
\]

Both have HN/valuation slopes `(3,3)`, determinant order six, and the same
residue characteristic polynomial.  The equal slopes canonically specify a
two-dimensional semistable block; there is no HN-preferred line inside it.

After dividing by `t^3`, the Rees leading residues are `D` and `O`.  They are
conjugate, but in a fixed lattice frame their positive projectors differ.
Thus three levels must remain distinct:

\[
 \text{HN slope block}
 < \text{leading residue endomorphism}
 < \text{framed residue projector}.
\]

This gives the block-collision theorem a valuation-theoretic form.  At the
collision, object-per-dimension assigns the whole equal-slope block to the
intrinsic valuation rank; a line appears only at the relative residue/frame
rank.  Equal polygons or conjugate residue operators cannot identify framed
projectors.

Evidence: [exact packet](evidence/Rees-HN-collision-block-v1.json).

> **Freeze evidence, not ontology.**
