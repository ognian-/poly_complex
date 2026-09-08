# Nonlinear EML response descends as a transition jet

Status: exact action-cocycle theorem through order two, audited at Work 2060.

The nonlinear macro's value, gradient, Hessian, and gradient-mass do not glue
as ordinary scalar data.  They do glue once the transition germ is retained.
For a source sheet `n` and deck step `t`, set

\[
g^{(r)}_{n,t}=J^rN_{n+t}-J^rN_n.
\]

Then, for every order `r <= 2`,

\[
g^{(r)}_{n,t}+g^{(r)}_{n+t,u}=g^{(r)}_{n,t+u}.
\]

Jet truncation commutes with this action, and the induced change of
`||grad N||^2` telescopes by the same law.  Along the fundamental cover cycle,
the total response is exactly the direct one-sheet monodromy; it is nonzero
at value, gradient, Hessian, and mass levels.

Thus the repair is conceptual: response is a section of an action groupoid
of jets, not a falsely single-valued tensor.  This supplies descent data but
does not prove that a global scalar macro exists.

Evidence: [response-descent certificate](evidence/nonlinear-EML-response-descent-v1.json).
