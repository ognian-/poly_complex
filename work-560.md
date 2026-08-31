# Work 560 — Reflective discovery feedback and format r2

Status: complete. Date: 2026-08-31.

The discovered pair and its prime-family lift have been fed back into the
framework as a proof complex.  Two comparison cells record why the left and
right presentations collide under ordinary homology and all residue-field
dimensions.  A third records the coherence of the two reciprocal
dual-number separation proofs.  Six observers state exactly which shadows
they retain and which integral or infinitesimal information they forget.

This feedback produced a second, genuinely self-directed result.  R1 required
an external certificate and recorded both an expected digest and a result
digest, but its structural validator did not bind those two digests.  A
hostile proof archive with a well-formed but wrong result digest therefore
passes r1 structural validation.  This does not falsify r1's deliberately
weak claim that validation is not truth, but it is too permissive for the
trusted boundary we now need.

The additive r2 envelope closes that seam without altering r1.  It requires:

1. every certificate result digest to equal its obligation's expected digest;
2. every certificate artifact to occur in a pinned trusted-root table;
3. the trusted root to name the external issuer and a SHA-256 digest;
4. the archive never to trust itself as a root.

The same mutation accepted by r1 is rejected by r2.  The discovery archive
uses two frozen mathematical roots, contains no self-certification, and
represents the generalization from the found \((2,3)\) pair to all distinct
prime pairs as a separate certified derivation.

This is the campaign's strongest evidence of weak reflectivity so far.  The
typed complex did not merely store an external discovery: its own distinction
between obligation and certificate exposed a weakness in its meta-format and
guided a conservative refinement.

> **Freeze evidence, not ontology.**
