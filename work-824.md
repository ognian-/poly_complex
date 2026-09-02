# Work 824 — ETP multi-filling is a residual section, not a product

Status: complete. Date: 2026-09-02.

[apoly/etp_multi_attachment_filling.py](apoly/etp_multi_attachment_filling.py)
tests simultaneous and sequential higher-cell filling over every `S3`
generator assignment. Canonical evidence is in
[evidence/ETP-multi-attachment-filling-v1.json](evidence/ETP-multi-attachment-filling-v1.json).

## Cellwise exactness and filtration separate

The two attachment orders have profiles

\[
(36,24,12)\quad\text{for }a^2\text{ then }[a,b],
\]

\[
(36,18,12)\quad\text{for }[a,b]\text{ then }a^2.
\]

Their final filling locus is the same intersection, but the intermediate
filtration records different provenance. Thus a simultaneous multi-filling
object and its sequential construction are related without being identified.

The residual must remain indexed by attaching cells. For the pair
`(a,a^{-1})`, the aggregate product is the identity in all 36 assignments,
but the two cells fill separately in only six. Thirty false positives expose
why multiplying relators into one residual destroys attachment semantics.

ETP therefore contributes a section of cellwise residuals and their
intersection, while Work2-style attaching histories retain the filtration.

## Reproduction

```bash
PYTHONPATH="$PWD/apoly" python3 -m etp_multi_attachment_filling
```

All 13 checks pass. Archive SHA-256:
`9570587969a1044502fd2e4bc1fa9a66d6d01322718769eb67a09ca93ba02db8`.
Report digest:
`9faf2b403b70f1a6f7d6f619f7b2e20e37939d715a880ab6132e68c683e78787`.

No historical Work was replayed.

> **Freeze evidence, not ontology.**
