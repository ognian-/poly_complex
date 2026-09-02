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

All 15 checks pass. Archive SHA-256 (serialization repaired during Work 875
review):
`b4c71f89c70802944a50d250b10f6e7895b6bf7226d2f0375eb61a698fc03019`.
Report digest:
`4f13df9c5cf6b367a22486639a5117926654afeb27328d3a43994b15077f1a4a`.

No historical Work was replayed.

> **Freeze evidence, not ontology.**
