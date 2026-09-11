# Theory 120 multi-strategy reflective search contract

Status: prospectively frozen.
Date: 2026-09-11.

## Immutable substrate

Search reconstructs all 1,979 productions from
`atlas-deltas/theory119/grammar-manifest.json`, target digest
`c40f7f9aa5d59d97ddc61c5c57f9737239e511797adadbfc80b7549f45f06ee3`.
It recursively reconstructs the final Theory 119 atlas with 2,905 nodes,
4,066 edges, 3,505 higher cells, 122,405 proof routes, and 1,707 residual
signatures.

## Search modes

```text
S0-fixed       exact typed fixed-point closure
S0-backward    backward chaining from a target to the first missing input
S1-guard       exactly one computed failed guard
S1-adapter     exactly one adjacent-sort adapter debt
S2-orthogonal  exactly two independently named debts after S1 triage
RN             residual/incidence nearest neighborhoods
SO             version-pinned source overlay, never a proof edge
DW             deterministic wildcard/low-connectivity sample
SD             seeded stochastic diversity search
MG             guarded meta-grammar anti-unification
```

No mode turns observer similarity into equality. S2 is restricted to debt
pairs with different mismatch species; there is no unrestricted S3.

## Answer-blind decks

The deck contains masked signatures for all H1--H40 families, inherited open
frontiers, rare sorts, low-connected atlas nodes, source-native interfaces,
toric/Schubert and metric controls, EML/ETP/fold/factorization contacts, and a
deterministic wildcard sample. It does not contain heldout dispositions or
native results written after the freeze.

## Candidate record

Every candidate records:

- exact source and target sorts;
- complete production path or atlas route;
- strict prefix and first failed boundary;
- computed guard values and debt species;
- agreeing observers and first separator;
- source-overlay pins, if any;
- novelty, lineage diversity, and distance vectors;
- cheapest native repair and falsifier; and
- authority `heuristic-contact`.

All raw candidates remain append-only. A shortlist is a visibility view, not
deletion or promotion.

## Promotion and adjudication

A grammar operation is promoted only after an independent native receipt
checks its full typed boundary. Exact search can rediscover a theorem but is
not its proof; relaxed search can suggest an adapter but cannot create it.
The final source of truth remains rigorous mathematical adjudication.

This contract is not a claim that search is complete or that the
unrestricted Hodge conjecture is proved.

> **Freeze evidence, not ontology.**
