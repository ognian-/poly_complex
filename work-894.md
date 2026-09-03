# Work 894 — Blind search prioritizes linearization and torsor pullback

Status: complete. Date: 2026-09-03.

The search is
[apoly/stratified_blind_transport_search.py](apoly/stratified_blind_transport_search.py),
with evidence in
[evidence/stratified-blind-transport-search-v1.json](evidence/stratified-blind-transport-search-v1.json).

## Search outcome

The search reads only the blinded 81-row corpus.  Its source contains no
literal path to the withheld attack deck.  Nine exact anonymous-family
signals generate twelve review requests and zero promotions.

The highest-ranked request notices that two families independently obey

\[
\text{left}-\text{right}
=\text{domain}-\text{target}.
\]

It asks whether one family can be linearized so that its two fibre defects
become an actual kernel and cokernel.  A third family exhibits the same
two-degree index but is retained as a separate possible adapter.

The next cluster notices uniform fibre multiplication under base change and
asks for a free transitive action.  The search correctly predicts that
constant cardinality alone is not a torsor.  Lower-ranked candidates connect
graded exponents, cyclic discrepancies, arithmetic kernels, and homological
degree drops, each with an explicit failure boundary.

These are visibility gains only.  Work 895 must reconstruct the underlying
objects, release all attacks, and prove or reject every requested adapter.

## Reproduction

```bash
PYTHONPATH="$PWD/apoly" python3 -m stratified_blind_transport_search
```

Frozen archive SHA-256:
`762bfa637c0c0a67ff2dd54a803c44852b91a5e21ceaf1bbe971b6e9af6dcf28`.
Frozen report digest:
`a33766b51d49d45605599cd3f33d70517a2cd2a5929ba4a2edd8a4c5617fce37`.
No historical Work is replayed.

> **Freeze evidence, not ontology.**
