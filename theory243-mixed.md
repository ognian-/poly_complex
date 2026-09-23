# Theory 243 — mixed incidence/normal second response

At the selected smooth signed-Fermat octic and anti-plane class of Theory
242, the second-IVHS obstruction factors through the three-dimensional
quotient of Hodge tangents by the full ordered pair-plane incidence tangent.
For an arbitrary octic tangent (T), let (D(T)) be the difference of the
binary-degree-six, transverse-degree-two restrictions to the two planes.
For (W_h=x^5y h(s,t)) and the five pole-two observers (f_a), exact
Griffiths reduction gives

\[
 H_a(T,W_h)=512C\,[s^a t^{4-a}](hD(T)),\qquad 0\le a\le4,
\]

where (C\ne0) is the common primitive-period normalization. Every
incidence tangent satisfies (D(T)=0): differentiating the condition
that each moving plane remain in its moving octic puts its restriction
in ((y^7,s^7,t^7)H^0(\mathcal O(1))), which has no relevant
sextic/quadratic coefficient. Incidence–incidence Hessians vanish because
the five periods vanish along the smooth incidence family and their first
derivatives vanish at the base. Hence for all first-order Hodge tangents
(V,V'),

\[
 H_a(V,V')=512C\,[s^a t^{4-a}]D(V)D(V').
\]

In particular every (D(V)\ne0) has a nonzero quadratic obstruction,
unchanged by arbitrary incidence mixing or ambient second-order
acceleration. This is stronger than Theory 242's pure-normal slice.

The full derivation and exact hostile checks are in
`theory243-mixed-candidate.md`, `theory243-mixed-candidate.py`, and
`theory243-mixed-candidate-check.json`; the main-agent review ran the
checker independently. The geometric restriction argument covers every
incidence tangent, not just the 14 configuration motions checked
individually. The positive sum-class quadric control remains unobstructed.

**Boundary:** this is a second-order theorem at one selected smooth
fibre/class, not the full analytic Hodge local ring, a reducedness proof,
or a prohibition on higher-order arcs initially tangent to incidence.
