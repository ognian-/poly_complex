# Work 907 — Blind search exposes three strong cross-family candidates

Status: complete. Date: 2026-09-03.

The search is
[apoly/proof_kahler_blind_search.py](apoly/proof_kahler_blind_search.py),
with frozen review requests in
[evidence/proof-kahler-blind-search-v1.json](evidence/proof-kahler-blind-search-v1.json).

## Search outcome

The program opens only the anonymous Work 906 corpus.  Twenty review
requests cover all nine families; all twenty-seven heuristic derivation paths
receive stable addresses and remain explicit.  No theorem is promoted.

Besides rediscovering the within-family laws, the search isolates three
especially strong cross-family patterns:

1. composition cancellation, factorization ambiguity, and proof-compression
   completeness all appear to be shadows of one two-degree boundary-map
   grammar;
2. missing compressed paths and unfilled mathematical obligations both look
   like degree-zero cokernels of witness-to-target maps; and
3. nonlinear calculations become simpler when factored into one analytic
   coordinate adapter followed by an exact linear, logarithmic, or
   polynomial carrier.

It also asks whether Gram metric receipts feed Hessian-minor argument data,
and whether additive and metric correction terms share a typed
source-plus-receipt span.  These are review requests, not conclusions.

Five possible grammar extensions are retained but not installed.  Work 908
must unblind the families, reconstruct each candidate from source
definitions, and release the sealed failure cases before anything enters the
theory.

## Reproduction

```bash
PYTHONPATH="$PWD/apoly" python3 -m proof_kahler_blind_search
```

No historical Work was replayed.

> **Freeze evidence, not ontology.**
