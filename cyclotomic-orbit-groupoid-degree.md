# Stacky weighting restores uniform degree to the orbit tower

Status: exact finite action-groupoid theorem. Date: 2026-09-07.

Replace every coarse orbit set by its translation action groupoid.  An orbit
`O` contributes the groupoid weight

\[
 \frac1{|\operatorname{Stab}(O)|}=\frac{|O|}{3}.        \tag{1882.1}
\]

For every target orbit, sum this weight over all source orbits reducing to
it and divide by the target weight.  The apparent fibre counts `3`, `5`, and
`9` of Work 1881 all become

\[
 \deg(27\to9)=9.                                        \tag{1882.2}
\]

The same holds for `9 -> 3`, and the composite has uniform degree

\[
 \deg(27\to3)=81=9\cdot9.                               \tag{1882.3}
\]

Equivalently, every target object has nine coefficient lifts at one step,
but quotienting objects into orbits distributes those lifts differently when
stabilizers jump.  The groupoid retains exactly the missing automorphism
weight.

This is a concrete success for stacky residual coefficients: isotropy turns
a nonuniform quotient-set map into a compositional uniform-degree map.  The
coarse fibres remain present in the atlas; they have not been declared
incorrect.  This finite weighting is not automatically a measure on an
algebraic stack or a spectral homotopy-cardinality result.

Evidence: [groupoid-degree certificate](evidence/cyclotomic-orbit-groupoid-degree-v1.json).

> **Freeze evidence, not ontology.**
