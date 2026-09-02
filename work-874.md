# Work 874 — Blinded curved-metric grammar search

Status: complete. Date: 2026-09-02.

The search implementation is
[apoly/curved_metric_blind_search.py](apoly/curved_metric_blind_search.py),
with frozen requests in
[evidence/curved-metric-blind-search-v1.json](evidence/curved-metric-blind-search-v1.json).

## Search outcome

The search reads only the 46 anonymous Work 873 rows and the ten previously
frozen grammar productions.  It never names or opens the sealed attack deck.
Eleven review requests cover all seven opaque families.  Every request names
its smallest support, guards, predicted failure domain, proof obligations,
and likely information loss.  None is promoted.

Nine requests rediscover local algebraic, Gram, kernel, collision, gauge, and
correction patterns.  Two are especially useful:

1. two unrelated anonymous families share the normal form

   \[
   \text{quadratic observer}
   =(\text{upper}-\text{lower})(\text{upper}+\text{lower});
   \]

2. a two-degree attachment family satisfies

   \[
   \boxed{h_{\rm low}-h_{\rm high}=a+b-n.}
   \]

The first may connect two campaign observers through factorization.  The
second looks like an Euler/additivity receipt for a derived fold.  These are
search requests only; Work 875 must unblind and reconstruct them from primary
definitions before either can enter the framework.

## Reproduction

```bash
PYTHONPATH="$PWD/apoly" python3 -m curved_metric_blind_search
```

All 15 checks pass. Archive SHA-256:
`a52c87c0a5e9b7bd31b81b6f05e3ac08543f297f7308a3d0e30bef3e97ad6f6b`.
Report digest:
`166ce15dc61021522fd67d340fea8480f3947b7cd445e392d77f65684d64921b`.

No historical Work was replayed.

> **Freeze evidence, not ontology.**
