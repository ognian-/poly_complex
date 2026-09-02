# Work 733 — Candidate-blind higher-corank relational corpus

Status: complete. Date: 2026-09-02.

The search substrate is frozen before any reflective proposal is generated.
The executable projection is
[apoly/higher_corank_relational_corpus.py](apoly/higher_corank_relational_corpus.py),
and the immutable corpus is
[evidence/higher-corank-relational-corpus-v1.json](evidence/higher-corank-relational-corpus-v1.json).

Ten committed evidence archives from Works 723–732 are consumed as bytes and
JSON only; none of their builders is imported or replayed.  They produce 52
uniform rows across 18 observer kinds.  Every row has exactly

```text
(row_id, observer, fixture, values, source_archive).
```

The rows expose literal ranks, dimensions, degrees, counts, exact Boolean
checks, and retained losses for:

- canonical adjoints and residual arrangements;
- Gale complementary minors and determinant-line normalization;
- local flip syzygies and secondary coherence;
- the positive \(\mathcal A_{6,3,2}\) lift fiber;
- adjoint presentation polytopes and secondary projection;
- source-to-wall Plücker adapters;
- residue deletion and oriented nested residues;
- projective, metric, and fold residuals;
- declared ETP constraint-syzygy cells;
- guarded lazy EML compilation; and
- the relative/internal object bigrading.

The Work-723 observer vocabulary, ten query shapes, and fifteen nonclaims are
copied exactly.  Candidate fields, candidate scores, and search results are
all empty.  Consequently Work 734 can make patterns more visible, but it
cannot alter the input corpus or smuggle a preferred conclusion into it.

## Reproduction

    python -c \
      'import sys; sys.path.insert(0,"apoly"); import higher_corank_relational_corpus as m; print(m.self_check())'

Frozen report digest:

    41bc61288b0ff1c6201ab1719b135042f73f28cef928899a7e6ec74f5c1e2353

> **Freeze evidence, not ontology.**
