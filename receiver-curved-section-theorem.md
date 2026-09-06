# Receiver curved-section theorem

Status: proved for finite positive prescribed-marginal receivers in the stated
controls. Date: 2026-09-06.

## Four distinct ranks

For a fixed bipartite support and prescribed marginals, let the admissible
fibre be its transportation polytope.  The marginal map is the projection,
the vertex barycenter is a relabelling-natural section, and conditional
composition is

\[
 (W\star V)_{ik}=\sum_j\frac{W_{ij}V_{jk}}{b_j}.
\tag{RC.1}
\]

The receiver construction separates:

1. **existence**, decided by Hall--Farkas inequalities;
2. **selection**, supplied by the vertex barycenter when the fibre is
   nonempty;
3. **parented composition**, made strict by retaining the joint history; and
4. **selector curvature**, the difference between composing selected parents
   and selecting the folded support.

On the actual \(2\times3\times2\) control from Theory 83,

\[
 \kappa(f,g)=\frac16
 \begin{pmatrix}1&-1\\-1&1\end{pmatrix}.
\tag{RC.2}
\]

It has zero row and column marginals, so it lies in the kernel coefficient
fibre.  With the third receiver from the frozen coherence control, the
four-term Bianchi cell is nonzero on both sides and equal to

\[
 \frac19
 \begin{pmatrix}-1&1\\1&-1\end{pmatrix}.
\tag{RC.3}
\]

## Receiver curvature is genuinely nonlinear

Let

\[
 S=\frac14\begin{pmatrix}1&1\\1&1\end{pmatrix},\qquad
 H=\frac18\begin{pmatrix}1&-1\\-1&1\end{pmatrix}
\]

in the uniform \(2\times2\) fibre.  Both parent lifts \(S+H\) are strictly
positive.  Perturb the two parent sections by \(H\) and leave the composite
section at \(S\).  Since \(S\star H=H\star S=0\), every linear gauge term
vanishes, but

\[
 (S+H)\star(S+H)-S
 =H\star H
 =\frac1{16}\begin{pmatrix}1&-1\\-1&1\end{pmatrix}\ne0.
\tag{RC.4}
\]

This curvature is a difference of admissible transports and has zero
marginals, yet it is not itself nonnegative.  Hence receiver coefficients
are a non-square-zero curved system, and the admissibility fibre is a convex
set rather than a subgroup.

## Existence precedes curvature

On the connected three-edge support

\[
 \{(0,0),(1,0),(1,1)\}
\]

with left marginals \((2/3,1/3)\) and right marginals \((1/3,2/3)\), the
first Hall cut has slack \(-1/3\).  There is no admissible lift, so no
selector curvature is defined.  Curvature cannot diagnose a section that
does not exist.

Together these controls prove that Hall obstruction, section choice,
curvature, and joint-history information are adjacent but nonidentical
ranks.  A vertical gauge is allowed only when every perturbed lift remains
inside its transportation polytope.

> **Freeze evidence, not ontology.**
