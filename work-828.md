# Work 828 — Presentation folds descend functorially from coefficients

Status: complete. Date: 2026-09-02.

[apoly/presentation_fold_base_change.py](apoly/presentation_fold_base_change.py)
tests representation intertwiners across words, relator residuals, and Fox
operators. Canonical evidence is in
[evidence/presentation-fold-base-change-v1.json](evidence/presentation-fold-base-change-v1.json).

## A general fold law

If `Q` intertwines every generator,

\[
\rho(x_j)Q=Q\bar\rho(x_j),
\]

then it intertwines every word, every relator residual, and every evaluated
Fox derivative. This holds on 1,365 word and 2,730 Fox panels. Presentation
folding is therefore functorial evaluation of the free-group ring, not an
extra coincidence attached separately to every relator.

The converses split sharply. Two coefficient systems can agree on every
relator residual and on the entire specialized `d2` Fox operator while
differing on a generator and on `d1`. Hence the hierarchy is

\[
\text{coefficient descent}
\Longrightarrow\text{full chain descent}
\Longrightarrow\text{selected operator/residual folds},
\]

with neither displayed converse automatic. This extends Theory 54’s two
fold gates to a degree-sensitive presentation ladder.

## Reproduction

```bash
PYTHONPATH="$PWD/apoly" python3 -m presentation_fold_base_change
```

All 13 checks pass. Archive SHA-256:
`e9d5a8a3fc4ca2cfcb3da8318e2381af738d06a98716bfad96acec9f32406674`.
Report digest:
`6b5bcb245b4dd7959e7d280d813aeb4540a9cb0b1823282f262088960ef3387c`.

No historical Work was replayed.

> **Freeze evidence, not ontology.**
