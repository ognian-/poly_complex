# EML and BGP share a literal tangent complex

Status: guarded same-carrier theorem at Work 2085.

At a guarded point of the nonlinear EML macro, take its tangent complex

\[
T_{(x,y)}\mathbb C^2\xrightarrow{dN_n}T_{N_n(x,y)}\mathbb C.
\tag{TB.85.1}
\]

In the chosen coordinate bases this is literally

\[
\mathbb C^2\xrightarrow{(\partial_xN_n,\partial_yN_n)}\mathbb C.
\]

Use that same row as the stacked outgoing map of an `A3` BGP source fork with
center `C^2`, left endpoint `C`, and zero right endpoint.  No rank-signature
analogy is needed: both constructions now have the identical based two-term
complex.

The row is nonzero on every guarded panel.  Hence

\[
H^{-1}=\ker dN_n\cong\mathbb C,
\qquad H^0=0.
\tag{TB.85.2}
\]

The BGP double-reflection residual is exactly the tangent line to the EML
level set.  Restricting to that line gives the rank-zero one-dimensional BGP
residual; restricting to the Hermitian transverse line gives a rank-one
heart involution.

This also sees the nested branch grading.  The outer logarithm sheet changes
only the value, so it has the same tangent complex.  The inner sheet changes
the row and moves its projective kernel line.

The bridge is deliberately first-order.  The hostile pair

\[
N_n,qquad N_n+(x-x_0)^2
\]

has the same value and tangent complex at the base point but different
two-jets.  Thus the construction does not identify nonlinear EML germs with
quiver representations, and it does not resolve an old shell merely because
its residual signatures mention “jet” and “reflection.”

Evidence: [same-carrier certificate](evidence/EML-BGP-tangent-complex-bridge-v1.json).
