# Signed tropical shadows do not classify collisions

Compare

\[
 p_0(T)=T^2-2T+1,
 \qquad
 p_1(T)=T^2-6T+1.
\]

They have identical coefficient signs `(+,-,+)`, identical 2-adic
valuations `(0,1,0)`, and identical leading residues modulo `2`.  Their sign
hyperfield multiplicity is two, and their tropical Newton shadow is one root
of multiplicity two at valuation zero.

Nevertheless

\[
 \Delta(p_0)=0,
 \qquad
 \Delta(p_1)=32.
\]

The first is a genuine repeated-root collision; the second has two distinct
roots.  Thus combining sign and tropical hyperfields is stronger than either
alone but still does not classify collision geometry.  A discriminant-order
or deeper residue packet must be retained.

This is the precise bridge into the block-collision gate: coarse coefficient
shadows can locate a collision stratum but cannot recover its local frame or
splitting behavior.

Evidence: [exact certificate](evidence/signed-tropical-collision-shadow-v1.json).

> **Freeze evidence, not ontology.**
