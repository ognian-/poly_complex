# Work 575 — Reflective r3 and proof-carrying observer stability

Status: complete. Date: 2026-08-31.

Reflective format r3 is an additive response to the seam found in Work 563:
r2 structurally accepts an observer marked `reflects=true` without requiring
evidence that it reflects anything.  R3 leaves r1 and r2 byte-for-byte
unchanged and requires every positive reflection to name:

- a nonempty scope;
- a uniquely externally discharged reflection obligation;
- and its trusted certificate root.

The new `stable_under` field follows the same rule.  It defaults to the empty
set, and each listed constructor needs its own external obligation.  A hostile
probe confirms that r2 accepts an unobligated positive reflection while r3
rejects it.

The first valid positive control is the theorem of Work 572.  On the declared
category of finite direct sums of \(R/(p,q^m)\), with fixed prime labels and
block lengths at most five, the profile

\[
j_p(k)=\dim_{\mathbb F_p}M_p/q^kM_p,qquad1\leq k\leq5,
\]

reflects module isomorphism because its first differences reconstruct the
Jordan partition.  The observer has one certified stability claim: Laurent
orientation reversal \(z\mapsto z^{-1}\), which multiplies \(q\) by a unit.
No broader constructor stability is inferred.

The discovery itself is represented by four comparison cells:

1. equality of the two labelled lower-jet routes;
2. equality of the two complete aggregate routes;
3. coherence of the independent \(q^3\)-quotient and local-Fitting
   nonisomorphism witnesses;
4. coherence of the two- and three-primary \(\Gamma\)-instability routes.

Six obligations are tied to four authenticated external evidence roots.
Twelve malformed reflection, stability, digest, schema, and trust mutations
are rejected.  Structural validation still does not make the represented
complex its own mathematical authority.

> **Freeze evidence, not ontology.**
