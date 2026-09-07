# Coarse cyclotomic orbit fibres are nonuniform across levels

Status: exact finite orbit theorem. Date: 2026-09-07.

Let scalar multiplication by `t` act on

\[
 A_1(m)=(\mathbb Z/m)[t]/(t^2+t+1),qquad m=3,9,27.
\]

The quotient-set orbit counts are

\[
 5\longleftarrow29\longleftarrow245.                  \tag{1881.1}
\]

Every level has three fixed elements; all other orbits have size three.
Coefficient reduction induces well-defined maps of orbit sets, but their
fibres are not uniform.  From modulus 27 to 9, the 29 target orbits receive

\[
 \begin{array}{c|ccc}
 \text{number of source orbits}&3&5&9\\ \hline
 \text{number of target orbits}&2&1&26.
 \end{array}                                             \tag{1881.2}
\]

The modulus `9 -> 3` profile is `2 x 3`, `1 x 5`, `2 x 9`; the composite
`27 -> 3` profile is `2 x 27`, `1 x 29`, `2 x 81`.

The exceptional fibres occur over fixed target orbits.  Passing to coarse
orbits has mixed together reduction multiplicity and changing isotropy, so
ordinary fibre cardinality is not the correct invariant for the stacky
tower.  The next Work tests whether action-groupoid weighting restores a
uniform degree.

Evidence: [orbit-tower certificate](evidence/cyclotomic-orbit-tower-v1.json).

> **Freeze evidence, not ontology.**
