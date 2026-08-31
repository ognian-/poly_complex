# Work 549 — Boundary attacks and a constructive format reopening

Status: complete. Date: 2026-08-31.

Thirty-six probes attack null-state drift, Laurent serialization, sign and
basis order, dependent and independent fillers, (p=0), nonunit
cancellation, the mixed syzygy, matrix shape, non-Bézout reasoning, joint
root/prime support, nonflat augmentation, residue torsion, Jordan actions,
the (H_3/\pi_3) boundary, forest cycles, directed nonunits,
disconnectedness, and observer nonreflection.

The promoted theorem family survives with its stated hypotheses.  Salient
controls include:

- two independent unit fillers have no coefficient syzygy, while the three
  principal columns have exactly one;
- (p=0) raises the kernel rank from one to three and is correctly outside
  the nonzero-(p) theorem;
- changing the sign or column order without transporting the syzygy makes
  the matrix product nonzero;
- gcd (1) does not kill the mixed cokernel, as its residue dimension is
  two at ((2,z-1));
- root (z=1) is exact in characteristics (3) and (5) but degenerates
  in characteristic (2);
- (p=2) again disproves “cellular (H_3=0) implies (pi_3=0).”

One useful boundary was discovered: v4 accepts an added isolated vertex.
This is not a contradiction—the promoted theorem explicitly uses the frozen
connected carrier—but it shows that format validation does not itself
certify theorem applicability.  The evidence is frozen without modifying
v4, and a constructive v5 reopening is recorded: component-indexed bases,
componentwise contraction, and explicit connectedness declarations.

Every attack retains a next experiment; no path is declared permanently
dead.

> **Freeze evidence, not ontology.**
