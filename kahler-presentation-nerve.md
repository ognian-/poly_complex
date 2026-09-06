# The bounded Kähler presentation nerve

Status: developing. Date: 2026-09-06.

## 1. Presentation fibres and four strict moves

Fix a complex algebra with additive weight \((A,\theta)\). A vertex of the
nerve is an admitted quiver-with-relations presentation

\[
 P=(Q,I,\theta),\qquad A_P=\mathbb C Q/I.
\]

Its source-facing fibre remembers separately the presented algebra and the
doubled moment \(*\)-algebra

\[
 B_P=\frac{\mathbb C\langle Q_1,Q_1^*\rangle}
 {\langle I,I^*,\ \sum_a[a,a^*]-\sum_i\theta_i e_i\rangle_*}.
\tag{KPN.1}
\]

This campaign admits four elementary *strict isometric Tietze moves*.

1. \(R_\sigma\): rename vertices and arrows, carrying \(I\) and \(\theta\).
2. \(G_{J,J'}\): replace a finite relation list by another list generating
   the identical two-sided ideal.
3. \(Z_z\): adjoin an arrow \(z\) together with the relation \(z=0\).
4. \(U_u\): on arrows with common source and target, put \(b=ua\), where
   \(u\) is unitary, and transport the relation ideal along this change.

For the unitary move,

\[
 \sum_r[b_r,b_r^*]
 =\sum_{r,s,t}u_{rs}\bar u_{rt}[a_s,a_t^*]
 =\sum_s[a_s,a_s^*].
\tag{KPN.2}
\]

For zero stabilization, \([z,z^*]=0\) in the quotient. Renaming preserves
the displayed sum, and relation regeneration changes no quotient ideal.
Consequently each move induces a weight-preserving \(*\)-isomorphism

\[
 \beta_m:B_P\overset\sim\longrightarrow B_{P'}.
\tag{KPN.3}
\]

Each move has an explicit inverse of the same type. Finite strings therefore
form a generated groupoid \(\mathsf{Pres}_{\rm iso}(A,\theta)\). Its
0-cells are presentations and its 1-cells are typed move strings; no claim is
made that arbitrary presentations of \((A,\theta)\) lie in one component.

### Theorem 1 (strict elementary transport)

Every elementary move above transports the relation ideal, star, vertex
idempotents, weight, and moment relation and hence induces the
\(*\)-isomorphism (KPN.3). Every generated move string does so by
composition.

*Proof.* Renaming and ideal regeneration are tautological quotient maps.
The zero arrow and its adjoint vanish, so its moment contribution vanishes.
Equation (KPN.2) proves the only nontrivial assertion for a unitary frame.
The inverse maps are respectively inverse renaming, reverse ideal
regeneration, deletion of the killed arrow, and \(u^*\). Quotient universal
properties give the induced inverse \(*\)-homomorphisms. \(\square\)

These are source-facing algebra maps. Positivity, universal seminorms, and
completion are deliberately deferred rather than inferred.

> **Freeze evidence, not ontology.**
