# Work 760 — Weighted inside/outside two-jet algebra

Status: complete. Date: 2026-09-02.

[apoly/weighted_inside_outside_jets.py](apoly/weighted_inside_outside_jets.py)
lifts the packed polygon grammar to exact weighted second jets.  Frozen output
is in
[evidence/weighted-inside-outside-jets-v1.json](evidence/weighted-inside-outside-jets-v1.json).

## Forward and reverse chart

For every split `i<k<j`, the experiment assigns a quadratic rational weight in
one parameter.  Inside recurrence computes the weighted sum over all binary
parses.  A reverse outside pass computes the formal sensitivity of the root to
each interval and each production.

Across 28 panels through the nonagon, the packed result agrees exactly with
explicit enumeration of as many as 429 derivations.  The outside pass
reconstructs both derivatives of the root and satisfies the multihomogeneous
identity

\[
\sum_e w_e\frac{\partial Z}{\partial w_e}=(n-2)Z.
\]

Removing the derivative of the outside sensitivity loses the second-order
cross terms and is detected.

## New observer law

On six strictly positive panels, exact rational computation gives

\[
(\log Z)'=\mathbb E[s],
\qquad
(\log Z)''=\mathbb E[h]+\operatorname{Var}(s),
\]

where `s` is the derivation score and `h` its local log-Hessian.  This separates
intrinsic local curvature from ambiguity-induced covariance.  Negative-weight
panels remain algebraic sums and are not assigned a probability semantics.

## Reproduction

```bash
PYTHONPATH="$PWD/apoly" python3 -c \
  'import weighted_inside_outside_jets as m; print(m.self_check())'
```

All 14 checks pass.  Archive SHA-256:
`eb655561822d509d7b7cf9a31cdd9390335a56117d885f3f1b9ae17526bc61ef`.
Report digest:
`7e2255f4c2b5a25168bef4f03f4d8ba4006bb2bd6be2622e6a4b97204ea33f10`.

> **Freeze evidence, not ontology.**
