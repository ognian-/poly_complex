# Work 802 — Curvature localizes a repair without masquerading as homology

Status: complete. Date: 2026-09-02.

[apoly/localized_curvature_repair.py](apoly/localized_curvature_repair.py)
turns the deliberate Work 799 incidence deletion into a typed curvature
residual and searches a bounded repair dictionary. Canonical evidence is in
[evidence/localized-curvature-repair-v1.json](evidence/localized-curvature-repair-v1.json).

## The defect is useful, but it is not homology

For the corrupted boundary `B'`,

\[
\Omega=(B')^2\ne0.
\]

Its two nonzero entries have two precise total-gap addresses. A face-column
witness lies in the image of `B'` but not its kernel, so ordinary homology is
explicitly withheld.

## Exact repair remains a separate gate

The search considers 192 one-incidence corrections: every edge–face
position with coefficient in `{-2,-1,1,2}`. Exactly one restores square-zero,
and it is the deleted incidence with coefficient `+1`. The full correction
identity is checked:

\[
\Omega+B'A+AB'+A^2=0.
\]

This is not a universal uniqueness theorem. It is a scoped result for the
declared sparse dictionary, demonstrating the intended workflow:

\[
\text{localize defect}\to\text{propose repair}\to\text{certify exactness}
\to\text{resume topology}.
\]

## Reproduction

```bash
PYTHONPATH="$PWD/apoly" python3 -c \
  'import localized_curvature_repair as m; print(m.self_check())'
```

Archive SHA-256:
`8cc1f38efe352c73b655ed3ed98527d452a8b441093464f7915cf1338e11ca8d`.
Report digest:
`a49a8d5c0d50a2b4c9099890ef086bcf78f6bf2b9fe78338389b3eef0dd3e28b`.

No historical Work was replayed.

> **Freeze evidence, not ontology.**
