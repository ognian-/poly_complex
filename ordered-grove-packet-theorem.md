# Ordered grove packet theorem

Status: proved for finite weighted graphs over a commutative coefficient ring.
Date: 2026-09-05.

Let \(G=(V,E)\) have ordered boundary \(B\), interior \(I=V\setminus B\),
oriented incidence matrix \(N\), and weighted Laplacian
\(L=NCN^T\). For equally sized ordered boundary tuples \(P,Q\), define

\[
 \Omega_G(P,Q)=
 \det L[I\cup P,I\cup Q].
 \tag{1}
\]

Cauchy–Binet gives the division-free expansion

\[
 \Omega_G(P,Q)=
 \sum_{F\subseteq E}
 \det N[I\cup P,F]\,
 \det N[I\cup Q,F]\,
 \prod_{e\in F}c_e.
 \tag{2}
\]

The graphic incidence matrix is totally unimodular. Every nonzero term in
(2) is therefore a spanning forest with coefficient \(+1\) or \(-1\); its
components carry the ordered pairing of the deleted row and column roots.
Assembling the shuffle-corrected \(\Omega_G(P,Q)\) for all \(P,Q\) gives
exactly the bordered-minor Plücker packet of the boundary behaviour.

For two ports, the potential coordinate is the boundary-rooted forest
polynomial, the mixed coordinates are signed marked-grove polynomials, and
the all-current coordinate vanishes by constant electrical gauge. Thus the
usual response ratio is merely one affine chart of a homogeneous grove
point. For any number of ports the full ordered packet supplies the same
homogeneous construction; no rooted-forest denominator is required.

Reversing exactly one of \(P,Q\) reverses the sign, while reversing both
preserves it. Hence an unordered boundary partition packet is not a receiver
for the oriented relation. On a signed zero-pivot path, the ordered packet
remains nonzero and represents the ideal-wire relation. A floating component
instead makes every coordinate zero: this is the silent-gauge base locus
identified earlier and requires the determinant-line quotient, not deletion
by fiat.

> **Freeze evidence, not ontology.**
