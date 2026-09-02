# Work 853 — Blind second-order search raises twenty review requests

Status: complete. Date: 2026-09-02.

[apoly/second_order_blind_search.py](apoly/second_order_blind_search.py)
runs a bounded anonymous grammar over seven held-out table families.
Canonical evidence is in
[evidence/second-order-blind-search-v1.json](evidence/second-order-blind-search-v1.json).

## Search enlarges visibility, not truth

The grammar tests 416 low-complexity candidates. An early algebraic sieve
leaves twenty, and exactly those twenty survive full training and held-out
evaluation. Their family multiplicities are

```text
A:4  B:2  C:4  D:2  E:2  F:4  G:2
```

The ranker contains no names for Bianchi, Fox, homotopy, Hessian, EML, ETP,
Squier, factor, metric, or branch targets. Every survivor has an opaque ID,
is marked `review_required`, and remains unpromoted.

The paired and scaled candidates are intentional. Work 854 must decide from
fresh mathematics whether they are equivalent syntaxes, independent
relations, or accidents; search scores cannot make that decision.

## The new fibre is nonredundant on the adversarial panel

Twelve pairs collide after projection to the inherited chart and differ in
exactly one second-order coordinate. The full optional fibre separates all
twelve, and all twelve coordinates are needed to cover this orthogonal
panel. This is targeted nonredundancy, not a prevalence estimate.

## Reproduction

```bash
PYTHONPATH="$PWD/apoly" python3 -m second_order_blind_search
```

All 14 checks pass. Archive SHA-256:
`4331c5785a2023ad291195252ee2eeeb077e1eac4f1de6f70f8cdf2c65299ebc`.
Report digest:
`5e5e445dae6917171a5d24ce6f099fed0cbe87bc215c5bc944e235f503121a7c`.

No historical Work was replayed.

> **Freeze evidence, not ontology.**
