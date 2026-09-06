# Receiver information-curvature response theorem

Status: proved for fixed positive marginals and exact on the Theory 83
receiver control. Date: 2026-09-06.

Let \(W\) be a positive receiver with fixed left and right marginals and let
\(T_W:L^2(a)\to L^2(b)\) be conditional expectation.  Its information-loss
operator is

\[
 R_W=I-T_W^*T_W.
\]

If \(H\) has zero marginals and \(W+H\) remains admissible, put \(U=T_H\).
Linearity of conditional expectation gives the exact response law

\[
 \boxed{
 R_{W+H}-R_W
 =-T_W^*U-U^*T_W-U^*U.}
\tag{IR.1}
\]

The final term is quadratic.  Positivity of both endpoint receivers does not
make the difference in (IR.1) positive or negative in general.

## Selector curvature closes a metric comparison square

For selected composable receivers \(f,g\), write

\[
 W_{fg}^{\rm par}=s(f)\star s(g)
 =s(fg)+\kappa(f,g).
\]

The parented joint-history law from Theory 83 and (IR.1) combine to give

\[
 \boxed{
 R_{s(fg)}-
 T_{s(fg)}^*U_\kappa-U_\kappa^*T_{s(fg)}-U_\kappa^*U_\kappa
 =R_{s(f)}+T_{s(f)}^*R_{s(g)}T_{s(f)}.}
\tag{IR.2}
\]

Thus section curvature is exactly the correction needed to compare the
metric loss of the canonical folded selector with the loss retained by its
parented history.  Neither side determines the other without the chosen
section and coefficient metric.

On the actual \(2\times3\times2\) control,

\[
 s(fg)=\tfrac14\mathbf1,qquad
 \kappa=\tfrac16
 \begin{pmatrix}1&-1\\-1&1\end{pmatrix}.
\]

The cross terms vanish and the quadratic response is

\[
 -\frac29
 \begin{pmatrix}1&-1\\-1&1\end{pmatrix}.
\]

It changes the canonical loss \(\tfrac12D\) to the parented loss
\(\tfrac5{18}D\), exactly matching

\[
 R_{XY}+T_{XY}^*R_{YZ}T_{XY}.
\]

The smaller nonlinear gauge control of Work 1528 similarly changes loss by
\(-D/32\) even though its linear terms vanish.  This is the first direct
equation connecting selector curvature, fold history, and a metric observer.

The theorem assumes fixed positive marginals.  Moving marginals change the
Hilbert structures and introduce additional transition/connection terms;
they are not hidden inside \(H\).

> **Freeze evidence, not ontology.**
