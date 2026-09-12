# Theory 130 two-jet cyclic linearization

Status: complete cyclic-shadow theorem and separator. Date: 2026-09-12. Claim 130.68.

A based analytic map (f:(V,0)\to(W,0)) induces a linear pullback on scalar
two-jets

\[
f^*:J^2_0(W)\longrightarrow J^2_0(V),
\qquad
J^2_0(V)=\mathcal O_{V,0}/\mathfrak m_0^3.                \tag{130.69}
\]

The exact matrices satisfy contravariant functoriality in all 216 sampled
rectangular cases, and ordinary linear trace therefore gives

\[
\operatorname{Tr}(f^*g^*)=\operatorname{Tr}(g^*f^*)
\]

for the 36 tested pairs of dimensions one and two.  This is a genuine finite,
dualizable cyclic completion of the response jet.

It also isolates the limitation.  With the filtration by polynomial degree,

\[
\operatorname{Tr}(f^*)
=1+\operatorname{Tr}(J_f)+\operatorname{Tr}(\operatorname{Sym}^2J_f). \tag{130.70}
\]

The Hessian occupies the strictly filtration-raising block from linear target
functions to quadratic source functions and is invisible to this trace.  For
(f(x)=x^2) and (g(x)=2x), the two compositions have Hessians 4 and 8 and
distinct pullback matrices, yet both jet traces equal one.

Thus ordinary cyclic trace is recovered only by forgetting the nonlinear
response that matters to the Hodge/Kuranishi lane.  A useful successor must
retain a marked off-diagonal block or transgression class; calling the
ordinary trace “Hessian-sensitive” is rejected.  This is a based finite-jet
result, not analytic feedback or an unrestricted Hodge assertion.

Evidence: [receipt](evidence/Theory130-two-jet-cyclic-linearization-v1.json).

> **Freeze evidence, not ontology.**
