# Higher-rank sink stars also have a Lyapunov theorem

Let scalar source vertices map into one `d`-dimensional sink.  Write

\[
 P_e=a_ea_e^*,\qquad p_e=\operatorname{tr}P_e,
 \qquad S=\sum_eP_e.
\]

For common `z=x+iy`, `y>0`, define

\[
 \Theta=\arg(zI+S),\quad\Gamma=\cos\Theta,
 \qquad
 \theta_e=\arg(z-p_e),\quad\gamma_e=\cos\theta_e.
\]

The source-native metric flow induces

\[
 \dot P_e=\tfrac12\{\Theta,P_e\}-\theta_eP_e,
 \qquad
 \dot p_e=\operatorname{tr}P_e(\Theta-\theta_eI).
\]

Since argument decreases along a horizontal line in the upper half-plane,

\[
 \Theta\le\arg(z)I<\theta_eI,
 \qquad
 \Gamma\ge\cos(\arg z)I>\gamma_eI.
\]

Thus every live arrow norm decreases strictly.  Cyclic trace gives the exact
mass identity

\[
 m'=\sum_e\operatorname{tr}
 P_e(\Gamma-\gamma_eI)(\Theta-\theta_eI)<0.
\]

The two differences commute because both are functions of `S`; no `P_e`
must commute with `S` or another channel.  Monotonicity bounds the state,
upper-half-plane functional calculus is smooth, and compact-tail strictness
forces all arrows to zero.  Hence the flow is forward complete and converges
to the zero representation.

This is the sink-dual companion to Theory 90's higher-rank source-star
theorem.  It covers arbitrary central rank with scalar sources, but not
mixed internal vertices or higher rank at both ends.

Evidence: [hostile numerical panels](evidence/noncommuting-sink-star-Lyapunov-v1.json).

> **Freeze evidence, not ontology.**
