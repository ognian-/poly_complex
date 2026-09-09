# A hostile non-Mittag--Leffler tower

Status: exact counterexample at Work 2371. Date: 2026-09-09.

Consider `Z <-2- Z <-2- ...`.  Its images are the strictly descending groups
`2^r Z`, so it is not Mittag--Leffler.  For the target sequence with `b_n=1`
at even indices and `0` at odd indices, a solution of `(1-shift)x=b` would
force

```text
3 x_1 + 2 = 0,
```

because the finite recurrences make `3 x_1+2` divisible by arbitrarily high
powers of two.  This would give the 2-adic value `x_1=-2/3`, which is not an
integer.  Thus the target is not in the image and the first derived limit is
nonzero.

This hostile control shows that the ML hypothesis in Work 2370 is
load-bearing; finite solvability alone cannot replace it.

Evidence: [certificate](evidence/Non-ML-derived-limit-hostile-v1.json).
