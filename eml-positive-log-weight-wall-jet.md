# EML sees positive log weights uniformly, but clipping creates a wall jet

Status: exact analytic/finite adapter at Work 2248.

For the EML primitive

\[
E(x,y)=e^x-\log y,
\]

positive valuation weights have branch-free real log coordinates.  Two
immediate identities are

\[
e^\beta=E(\beta,1),\qquad
\log\alpha=1-E(0,\alpha).
\]

The first jet of the cell is uniform:

\[
dE=e^x\,dx-\frac1y\,dy.
\]

The valuation-to-coset clipping is the piecewise map
\(c(r)=\min(1,r)\), with excess \(e(r)=\max(0,r-1)\).  Away from the wall,

\[
(c',e')=(1,0)\quad(r<1),\qquad(0,1)\quad(r>1),
\]

and in both cases \(c'+e'=1\).  At \(r=1\), the left and right derivatives
differ.  The wall jet--or a generalized derivative interval--must therefore
be carried as residual data.

This strengthens EML as a branch-free chart for positive weights and uniform
automatic differentiation.  It does not solve complex logarithm monodromy,
and EML alone does not make the clipping fold smooth.

