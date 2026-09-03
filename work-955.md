# Work 955 — Theory 62 publishes a guarded braided-associahedral descent theorem

Status: complete. Date: 2026-09-03.

This work publishes the finite and explicitly scoped outcome of Works 934–954
as [Theory 62](theory-62.md).  Its public interface is indexed by the
[braided associahedral descent atlas](braided-associahedral-descent-atlas.md),
and its claims are recorded individually in
[theorem-ledger-62.json](theorem-ledger-62.json).

## Result

The campaign found one common finite carrier rather than one undifferentiated
semantics.  Binary-tree rotations are polygon-diagonal flips on the tested
associahedra, so the same incidence chart can host:

- harmonic-Catalan convolution and its compatible integral tower;
- parenthesized colored braids, pentagon/hexagon/Yang--Baxter coherence, and
  cyclotomic phase data;
- the GKZ log-partition potential, covariance metric, and its residual under
  scalar folding; and
- a completed Catalan module descending along a declared nonsplit perfectoid
  `C2` torsor, with a scoped Cech--inverse-limit interchange.

These are typed realizations of the carrier, not automatically equal objects.
In particular, metric equality does not imply Harder--Narasimhan braid
legality, Yang--Baxter does not imply the hexagons, scalar equality does not
construct a braid arrow, and multiplicative Teichmueller representatives do
not transport additive Catalan convolution.

The campaign therefore earns six of its seven planned layers.  It does not
claim the categorical Kahler conjectures: the source harmonic path,
nested-ball replacement, and associated source-category identities remain
open obligations.

## Formal and independent certificates

[BraidedAssociahedralDescent.lean](env-lean/EnvLean/BraidedAssociahedralDescent.lean)
contains 35 warning-free Lean 4.33.0 theorems covering the campaign's formal
spine and its authority separations.  The standard-library-only
[publication checker](apoly/braided_associahedral_descent_theorem.py) pins all
22 frozen campaign evidence archives, recompiles the formal shadow, validates
the 70-entry ledger, and seals
[publication evidence](evidence/braided-associahedral-descent-theorem-v1.json).

The independent reconstruction from Work 954 remains the promotion gate: it
reconstructed thirteen finite or scoped candidates, retained five requests,
rejected two mapless coincidences, and caught all 32 withheld mutations.  The
blind search preserved all 60 derivations and promoted none by score alone.

## Authority boundary

The publication distinguishes finite proof, scoped chain proof, sourced
theorem, formal shadow, retained request, and open conjecture.  Its strongest
new bridge—the tree/triangulation incidence isomorphism—is finite for four,
five, and six leaves.  Completed-solid effectivity uses its cited source
hypotheses.  Neither fact licenses a global equivalence of every lineage.

> **Freeze evidence, not ontology.**
