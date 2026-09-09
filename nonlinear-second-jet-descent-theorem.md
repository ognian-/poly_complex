# Second-Jet Metric Descent Theorem

Let \(f\) and \(g\) be smooth maps between finite-dimensional Euclidean
metric spaces.  At a point write

\[
A=Df,\quad B=Dg,\quad F_u=D(Df)[u],\quad G_{Au}=D(Dg)[Au],
\]

and \(R_f=A^TA-I\).  The directional response
\(S_f[u]=D R_f[u]\) is

\[
S_f[u]=F_u^TA+A^TF_u.
\]

Then the exact composition law is

\[
S_{g\circ f}[u]=S_f[u]+A^TS_g[Au]A
 +F_u^TR_gA+A^TR_gF_u.                 \tag{1}
\]

The final pair is an interaction residual.  It vanishes when the outer map is
a local isometry or the inner map is affine to second order; outer affinity
alone does not suffice.  Covariantly, \(F\) is replaced by the second
fundamental form \(\nabla df\).  Curvature follows through the Gauss equation
only under its isometric-immersion hypotheses.

The EML macro \(e^t-t\) supplies a native separator: its value and derivative
at zero agree with a constant, but its Hessian does not.  Thus function jets,
metric response order, and conditioning strata are related but remain
distinct typed observers.

Evidence: [theorem certificate](evidence/Nonlinear-second-jet-descent-theorem-v1.json).

