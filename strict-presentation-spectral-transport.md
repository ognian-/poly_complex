# Strict presentation spectral transport

Status: general pullback theorem on the proved presentation groupoid. Date:
2026-09-10.

Theory 110 already proves completion invariance on the generated groupoid of
renaming, relation regeneration, killed-arrow stabilization, Parseval frames,
balanced redundancy, and isolated-path shortcuts. The spectral lift of its
strict star-isomorphism sector is exact.

## Theorem

Let

\[
\beta:\mathcal A\overset\sim\longrightarrow\mathcal B
\]

be a star-isomorphism of the declared dense algebras, and let
`(B,H,pi_B,D)` be a spectral triple. Define

\[
\pi_A(a)=\pi_B(\beta(a)).
\tag{2754.1}
\]

On the same Hilbert space and with the same operator and domain, this is a
spectral triple over `A`. Every operator-theoretic axiom is unchanged because
the represented operator sets are equal. In particular,

\[
L_A(a)=\|[D,\pi_B(\beta(a))]\|=L_B(\beta(a)).
\tag{2754.2}
\]

The dual state bijection is an isometry for Connes distance. Summability and
regularity are unchanged. Gradings and real structures remain the same
operators; orientation cycles and module data transport through `beta` and
its tensor powers.

Thus every supplied spectral datum transports strictly along the proved
Kähler presentation groupoid. Composition and the existing comparison
2-cells remain literal because pullback of representations is functorial.

## Boundary

This is not the missing arbitrary-presentation theorem. It applies when an
actual star-isomorphism of dense presentation algebras has already been
constructed. The coupled nonlinear positive gauges of Theory 111 are
objectwise similarities, not one common `beta`, and therefore do not enter
(2754.1).

The result nevertheless closes a previously deferred layer: within every
proved strict presentation component, universal completion, spectral data,
and state metric all transport together. The live frontier is precisely the
passage between components or through a genuine correspondence.

Evidence is in
[`evidence/Strict-presentation-spectral-transport-v1.json`](evidence/Strict-presentation-spectral-transport-v1.json).

> **Freeze evidence, not ontology.**
