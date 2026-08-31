# Work 521 — nested relative and Peiffer coherence theorems

Status: complete. Date: 2026-08-31.

## NRC-1: two-stage relative coherence transport

Let a finite v2 typed complex carry two ordered acyclic relative forest
stages, based face words, and 3-cells which are either literal whiskered
shells or canonical Peiffer certificates.  If quotient functors push paths,
face bases and whiskers functorially while preserving face and 3-cell
identifiers, then after canonical root identification

\[
\boxed{q_2q_1=q_{12}}
\]

on paths, face relators, expanded literal shells, and canonical Peiffer
tokens, before free reduction.

The proof is structural.  Forest quotient preserves path product and inverse;
literal expansion uses only product, inverse and whiskering.  For Peiffer
tokens it also uses

\[
q(\partial P)=\partial q(P),\qquad
q({}^{h}Q)={}^{q(h)}q(Q).
\]

## NRC-2: adjacent-shell interchange

In the adjacent `R,S,D` pattern of Work 515, with \(D\) the reduced product
of whiskered \(S\) followed by \(R\), the composite relation survives at
source, middle and root.  The derived direct shell satisfies

\[
A+D-X=C_{ab}+C_{bx}+C_{\mathrm{composite}}
\]

in ordinary chains.  The elementary special contractions compose with

\[
h_{fg}=h_f+i_fh_gq_f.
\]

This is a theorem for the recorded adjacent-shell pattern, not an assertion
that arbitrary syzygy triples interchange.

## NRC-3: Peiffer transport theorem

Any based presentation morphism preserving relator generators, boundary and
left action sends

\[
\langle P,Q\rangle
=PQP^{-1}({}^{\partial P}Q)^{-1}
\]

to \(\langle qP,qQ\rangle\).  It consequently descends from the corresponding
free pre-crossed modules to their Peiffer quotients, and the construction is
equivariant under base-group action.

This is the genuinely general part of the campaign.  It follows directly by
applying the morphism to product, inverse, boundary and action.  It does not
claim a complete crossed resolution or nonzero \(\pi_2\).

## NRC-4: nested right-Fox shell composition

For the adjacent-shell pattern with a flat invertible local system in the
frozen column/left-action/right-Fox convention,

\[
\boxed{
C_{\mathrm{direct}}
=C_{ab}+C_{bx}\circ F+C_{\mathrm{composite}},}
\]

and the direct negative block is \(-GF\).  Stagewise and direct twisted chain
maps compose.  The explicit \(F\) is a domain/fiber map, not an optional
scalar: a different cycle can pass \(d_2d_3=0\) while still failing to be this
typed composite.

## Promotion boundary

The theorem set excludes fold cycles, nonunits, nonflat coefficients,
unsupplied cells, complete crossed resolutions, reflection from zero chain
columns, convention switching, homotopy-group claims from the ordinary
shadow, and identification of adapter ontologies.  Fourteen independent
proof obligations are satisfied; nine constructive boundaries remain open.

~~~text
archive  evidence/nested-peiffer-coherence-theorem-v1.json
sha256   1a8c0ee67c1446ab52593e9d30f8aa18f1b15491393cd99f5b67fb6256ad8c96
report   Coh_poly/work521-nested-peiffer-coherence-theorem/v1
digest   248684a85ed8d0aa8220ba5263f26904f0c31214ba40c6ad5aa5a28caebb370b
~~~

> **Freeze evidence, not ontology.**
