# Work 251 — Intrinsic higher descent in HDAG joint history

Status: complete.

Date: 2026-08-28.

## 1. The old negative control remains correct

Work 235's trusted HDAG fixture already separated topology from history: the
formal face with boundary `(1,1,-1)` kills the pairwise-history fiber class,
but three unrelated pair witnesses do not establish one joint source history.
The 40-to-6 fold, its rank-34 transition resolution, and the larger Čech
ladder are retained by identity rather than replayed.

## 2. A positive history-native fixture is now explicit

Three occurrence-rich presentations have the same folded endpoint. Their
three pair transitions are literal restrictions of one supplied joint record
`history/J-ab-order-and-recognition`. That record binds:

- commuting the two independent occurrences;
- staged recognition of their joint occurrence;
- direct joint recognition.

Its oriented restriction boundary is

```text
Q01 + Q12 - Q02 = (1,1,-1).
```

Consequently the joint record is admitted as a history 2-cell with `H=1`, or
`H=-1` in direct-minus-pasted convention. Here degree two is native to the
history-enriched carrier because the source history itself supplies it.

## 3. Forgetting preserves structure but not meaning

The adapter

```text
P_i -> v_i,
history/Qij -> eij,
history/J -> f012
```

commutes with the boundary and preserves the `Q/H` equation. It forgets the
occurrence traces and joint-history identifier, so it cannot reflect
historical admission. The pairwise-only control maps to the same formal cycle
and may even be formally filled, while still lacking a joint source witness.

This gives a useful theorem template for the fold project: a supplied joint
history triangle maps to intrinsic cellular `H`; an exact cellular `H` alone
does not reconstruct joint history. It sharpens the connection without
identifying HDAG semantics with the poly complex.

> **Freeze evidence, not ontology.**
