# Optional current-field retrieval helper — reviewed proposal

The public search backend is unchanged. This additive command ranks already admitted, fully qualified written records; it invokes no constructor or checker. Every returned row retains its complete current guards, historical evidence and authority. Exact record and parent addresses take precedence over descriptive scores.

The following command was executed against the frozen Theory400 configuration and its output matches the evaluation exactly:

```bash
python3 -B campaign-code/theory401/search-relevance/current_field_ranker_v1.py \
  --config theory400-search-current-v1.json \
  --mode bm25 --question 'Work2 active sector metric chamber phase' --limit 4
```

Use `--mode current-weighted` for a second deterministic view or `--mode full-overlap` to reconstruct the original full-record ordering. A known exact record ID or parent address remains the strongest navigation method. A poor descriptive result is not evidence that the atlas lacks the construction or that an exact mathematical producer is unavailable.

The prospective evaluation has ten questions with one known relevant current record apiece. BM25 places that row in the first four for four questions, versus two for the original overlap. On the five untouched holdout questions it improves zero to two, and top-sixteen zero to three. Its held-out mean reciprocal rank is 0.1449 versus 0.0341. These labels are incomplete: other returned records may also be useful. The method was fixed before examining either split and uses no training.

The result is mixed. The known Hodge row remains rank 222, Gamma rank 50, and the Picard question regresses from rank 5 to 32. Weighted overlap helps Gamma more than BM25, while degrading other questions. This evidence supports an optional second view; it does not support replacing the current backend or a claim of solved semantic retrieval.

Three separate causes remain: complete historical/guard text dominates ordinary overlap; some current records concatenate mathematical words; and a question may use a mathematical description absent from the row's present statement. Current-field scoring reduces the first problem, CamelCase and digit splitting partly address the second, and neither manufactures the third connection. The successor should freeze fresh temporal and lineage questions, improve reviewed semantic labels/aliases only where their mathematical provenance is known, and independently adjudicate additional relevant rows.

Before publishing this recipe as current Theory401 routing, the root must run the helper against the actual frozen Theory401 configuration. The present executed evidence is tied to Theory400. No atlas, grammar, public configuration or manual was mutated by this review.
