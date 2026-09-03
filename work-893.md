# Work 893 — Blinded stratified transport corpus

Status: complete. Date: 2026-09-03.

The corpus builder is
[apoly/stratified_reflection_corpus.py](apoly/stratified_reflection_corpus.py).
It freezes the discovery rows in
[evidence/stratified-reflection-corpus-v1.json](evidence/stratified-reflection-corpus-v1.json)
and a separately sealed attack deck in
[evidence/stratified-reflection-attacks-v1.json](evidence/stratified-reflection-attacks-v1.json).

## Search boundary

Sixteen current archives contribute 263 checks without replay.  Eighty-one
anonymous records occupy nine typed families.  Work numbers, lineage names,
theorem names, and intended cross-lineage matches are removed; sorts,
guards, coefficient types, maps, witness fields, and proof status remain.

Fifteen grammar rules can request affine, kernel/cokernel, torsor,
coboundary, graded-action, base-change, refinement, orbit, tower, and
homological relations.  They do not contain the candidate finite-observer
linearization theorem or a torsor pullback conclusion.

Twenty-six attacks are sealed separately and unavailable to Work 894.  They
target precisely the likely false promotions: missing field hypotheses,
nonfree actions, globalized branch torsors, false rank reflection,
noncartesian squares, torsion blindness, formal fillers, and semantic
collapse.

## Reproduction

```bash
PYTHONPATH="$PWD/apoly" python3 -m stratified_reflection_corpus
```

All 12 checks pass. Corpus SHA-256:
`328a6b51db1a847b712ab9e4b110cdeee5dc0b44d547505f8bccb38927694646`.
Attack-deck SHA-256:
`3dd0cc3756775fd5275b634e13a9ab1a4d765e9257a50c619a53ada9a19fc1aa`.
Report digest:
`4d1c715f4ed43ebf77515bd8adcd6d4e9bd754562ecd3b9ef0d11644bdead74a`.
No historical Work is replayed.

> **Freeze evidence, not ontology.**
