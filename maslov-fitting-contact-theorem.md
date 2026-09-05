# Intrinsic Maslov–Fitting contact theorem

Status: proved for primitive DVR relation lattices; integral direct-summand
boundary retained. Date: 2026-09-05.

Let \(\Lambda\subset (U\oplus U^*)\otimes k[[t]]\) be the primitive rank-\(n\)
lattice obtained from a nonzero ordered relation packet, and suppose its
generic fibre is a graph. Choose any frame of \(\Lambda\) and let \(P(t)\) be
its potential-projection matrix. Its Smith exponents are
\(\alpha_1,\ldots,\alpha_n\geq0\). Then

\[
 r=\nu_t\det P=\sum_i\alpha_i
 \tag{1}
\]

is the contact order with the vertical Maslov divisor, while

\[
 m=n-\operatorname{rank}P(0)
   =\#\{i:\alpha_i>0\}
 \tag{2}
\]

is the vertical defect of the special relation. Consequently

\[
 r\geq m.
 \tag{3}
\]

Equality means every nonzero Smith exponent is one; strict inequality records
higher tangency invisible to the special relation alone. In ordered Plücker
coordinates, \(m\) is the minimum number of current columns in a nonzero
initial coordinate. For a bordered packet before primitive normalization,

\[
 r=\nu_t(\det A)-\delta,
 \tag{4}
\]

where \(\delta\) is the common packet order. Thus determinant order, packet
content, and Maslov contact are related but not interchangeable.

The one-port families \([t,-1]\) and \([t^2,-1]\) have the same vertical
special relation and defect \(m=1\), but contacts \(1\) and \(2\).
Two-channel split families realize full and partial vertical defects and make
\(r=\sum\alpha_i\) visible directly.

Over a field, maximal isotropic implies Lagrangian. This implication is not
ported verbatim to arbitrary rings. Over \(\mathbb Z\), the block
\(A=0,B=2,D=0\) has boundary relation

\[
 \{(0,2x):x\in\mathbb Z\}.
 \tag{5}
\]

It is rank-one and isotropic, but has saturation index two in the primitive
vertical lattice. It is therefore not a Lagrangian direct summand. Ring-level
statements require projectivity and unimodularity (or an explicit saturated
replacement).

> **Freeze evidence, not ontology.**
