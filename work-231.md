# Work 231 — Homotopy fiber repairs the lost kernel cycle

Status: complete.

Date: 2026-08-28.

Second work of the Coherent Fibered Descent campaign.

## 1. The degree `-1` term matters

For a homological chain map `F:C→A`, the literal shifted construction is

```text
Fib(F)_n = C_n ⊕ A_(n+1)
d_F = [[d_C,0],[-F,-d_A]].
```

Because our input complexes are nonnegative, `Fib(F)` begins in degree `-1`
with `A_0`. Keeping that term is essential: it is where the degree-zero
kernel condition is checked. A truncated nonnegative model would hide the
very failure we are trying to repair.

For `GR-SF=d_B Q+Qd_C`, direct multiplication forces

```text
N_Q = [[R,0],[-Q,S]].
```

The corrected residual is zero. Omitting `Q` or using `+Q` leaves a rank-one
residual on the smallest non-strict fixture.

## 2. Exact repair, exact distinction

On the Work-218 witness, `c=1` lies in `ker F`, but `GRc=1`, so `Rc` does not
lie in `ker G`. The source fiber cycle `(c,0)=(1,0)` is instead sent to

```text
(Rc,-Qc) = (1,-1),
```

whose target fiber boundary is exactly zero. Without the lower `-Qc`
coordinate, the boundary is `-1`.

Thus the old failure was not a bug and has not been erased. The homotopy
fiber is the correct derived replacement: its extra coordinate records an
explicit nullhomotopy of the failed kernel condition.

## 3. Scope

The constructor is generic for bounded finite free integral complexes once
`Q` is supplied. It does not infer `Q`, literal kernel naturality, a
quasi-isomorphism, or branch/factor/proof meaning. Promotion remains deferred
until coefficient, restriction, and independent-carrier evidence exists.
