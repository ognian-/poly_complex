# Fraction-free exterior relation-fold theorem

Status: proved over fields for transverse coisotropic reduction; excess
boundary isolated. Date: 2026-09-05.

Let \(R\subset U\oplus U^*\) be a Lagrangian relation with ordered Plücker
vector \(\omega_R\). To forget ports \(D\), impose \(j_D=0\) and existentially
forget \(u_D\). On exterior coordinates this is the polynomial operation

\[
 \omega_R\longmapsto
 \operatorname{pr}_{B\oplus B^*}
 \left(\prod_{d\in D}\iota_{j_d^*}\right)\omega_R,
 \qquad B=U\setminus D.
 \tag{1}
\]

If the current map \(R\to D^*\) is surjective, (1) is nonzero and its
projective class is exactly the Plücker point of the reduced Lagrangian
relation. This is a Cauchy–Binet/exterior composition law: it uses additions
and multiplications of homogeneous coordinates and no inverse pivot.

For a graph \(R=\operatorname{graph}\Lambda\), an affine response formula
would divide by \(\det\Lambda[D,D]\). Surjectivity of
\(R\to D^*\) is strictly weaker than nonvanishing of that principal minor.
The signed path

\[
 \Lambda=
 \begin{pmatrix}
 1&-1&0\\
 -1&0&1\\
 0&1&-1
 \end{pmatrix}
 \tag{2}
\]

has zero scalar pivot at the middle port, yet its middle-current functional
on the full graph relation is nonzero. Exterior contraction yields the
ideal-wire relation on the endpoints exactly, while the response ratio is
undefined.

Contractions for nested forgotten sets associate up to the forced global
wedge sign. Consequently direct and staged transverse folds give the same
projective relation. If the current map is not surjective, the contraction
vanishes even though existential reduction still has a Lagrangian endpoint.
That zero is not failure of the relation semantics: it is the trajectory
excess addressed in the next layer.

> **Freeze evidence, not ontology.**
