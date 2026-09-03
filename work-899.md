# Work 899 — Proof forests retain every discovered route

Status: complete. Date: 2026-09-03.

The implementation is
[apoly/persistent_proof_forest.py](apoly/persistent_proof_forest.py), with
canonical evidence in
[evidence/persistent-proof-forest-v1.json](evidence/persistent-proof-forest-v1.json).

## Exact packing, not provenance sampling

The earlier lazy chart demonstrated exponential count compression but kept
only a bounded sample of derivations.  That is inadequate for proof geometry.
This Work represents each complete finite proof family by its minimal acyclic
deterministic forest.  A route has the stable address

\[
  (\operatorname{digest}(F),\operatorname{rank}_F(p),p),
\]

and exact enumeration plus rank/unrank reconstruct every token sequence.
Counts and samples are derived observers, never replacements for the family.

A depth-twelve binary family has 4,096 paths but only thirteen shared states
and twenty-four labelled transitions.  Together with candidate and obstructed
fibres, all 4,120 fixture paths receive distinct stable addresses and round
trip exactly.  Removing one transition is detected as path loss.

## Typed persistence

Forest identity includes source, target, sorts, guards, proof status, and
semantic packet.  Certified, candidate, and obstructed paths therefore cannot
collapse merely because their token languages look alike.  A verified higher
comparison cell may relate two routes, but both path addresses remain.  An
open comparison cell promotes nothing.

This is a finite-carrier result.  It does not decide semantic equality or
solve unbounded proof search.  It supplies the persistent substrate on which
lossless macro compression and multiple extraction policies can operate.

## Reproduction

```bash
PYTHONPATH="$PWD/apoly" python3 -m persistent_proof_forest
```

No historical Work was replayed.

> **Freeze evidence, not ontology.**
