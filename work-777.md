# Work 777 — Reflective geometric meta-grammar charter

Status: complete. Date: 2026-09-02.

The campaign contract is frozen in
[reflective-geometric-meta-grammar.md](reflective-geometric-meta-grammar.md).
Its executable charter is
[apoly/reflective_meta_grammar_charter.py](apoly/reflective_meta_grammar_charter.py),
with canonical evidence in
[evidence/reflective-meta-grammar-charter-v1.json](evidence/reflective-meta-grammar-charter-v1.json).

## The search question is now generative

Reflection will no longer receive only a fixed table of candidates.  The
campaign asks it to construct well-typed parallel routes, find the first
observer that separates them, and propose a typed residual that completes the
near-commuting diagram.  A chart item therefore retains support, an arbitrary
separator, sorts, guards, an observer packet, a path-groupoid representation,
a residual, and provenance.

Residuals are deliberately not forced into one algebra.  The charter
separates additive differences, multiplicative holonomy, permutation
conjugacy, kernel-pair witnesses, descent obstructions, ideals and syzygies,
metric defects, and chain or attaching obstructions.

## Preregistered discipline

Ten discovery targets, sixteen adversarial controls, eight explicit
nonclaims, and the Work 777–796 map are fixed before the search machinery is
built.  The central exact target is finite-dimensional residual completion:
for parallel linear maps, the defect factors through its image/coimage and
the least possible intermediate dimension is its rank.  Cross-category
analogues remain proposals until separately reconstructed.

Search is bounded and lazy.  Homology screens cycles but does not determine
holonomy.  Weighted inside/outside calculations may attribute visibility but
do not certify truth.  Oracle labels cannot enter ranking, and no search
output can promote itself.

## Reproduction

```bash
PYTHONPATH="$PWD/apoly" python3 -c \
  'import reflective_meta_grammar_charter as m; print(m.self_check())'
```

All 14 charter checks pass. Archive SHA-256:
`af5500b45665e5f41c2c1d97bedd1e6d79e7b58466134832a4d6a56eaa3d4cd9`.
Report digest:
`5577fee55b6c479545bfb1fddc3c96fcac11a54ed0f470b9a15b89f16bb1ab8f`.

No historical Work was replayed.

> **Freeze evidence, not ontology.**
