# Work 290 — Algebraic de Rham Degree

Status: complete.

Date: 2026-08-28.

On the bounded Laurent window `-4 <= n <= 4`, the algebraic de Rham
differential has diagonal coefficients `n` from `t^n` to `t^(n-1)dt`.
Over `Q` it therefore has `(H0,H1)=(Q,Q)`: the normal forms are the constant
term and the residue multiple of `dt/t`.  Every other displayed form monomial
has the exact primitive `t^(m+1)/(m+1)`.

For the square map `q:t -> t^2`, all nine bounded monomial chain-rule checks
pass and

```text
q*(dx/x) = 2 dt/t.
```

The induced algebraic de Rham `H1` map and the cellular circle `H1` map both
have degree two.  With `<dlog,positive loop>=1`, pullback of the form and
pushforward of the cycle both pair to two, giving an explicit normalized
commuting square.

In characteristic two, the bounded differential rank falls from eight to
four: `t^2` is a nonconstant `H0` witness and `t dt` is an extra `H1` witness.
Both degree maps reduce to zero.  The square still commutes, but coefficients
no longer reflect the integer degree.

```text
report identifier  Coh_poly/work290-algebraic-de-rham-degree/v1
report digest      2bd894ace81b09244d9889b089b8445c19769a4184be84a342114da5fa6ea3cb
source             371db400a1c80812f9323f0522af8c0ddae4b7be8c7d262bae66f78d9803497d
```
