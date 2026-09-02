# Work 846 — The second residual has factor support

Status: complete. Date: 2026-09-02.

[apoly/higher_fitting_factor_support.py](apoly/higher_fitting_factor_support.py)
constructs a parametric syzygy family over a polynomial ring. Canonical
evidence is in
[evidence/higher-Fitting-factor-support-v1.json](evidence/higher-Fitting-factor-support-v1.json).

## A higher Fitting obstruction

Over `Z[t,x,y]`, start with the lower boundary `d2=(x y)` and perturb two
Koszul columns. Direct symbolic multiplication gives

\[
\boxed{\Omega_2=d_2d_3=(tx\;ty).}
\]

The entries generate

\[
\operatorname{Fitt}_0(\operatorname{coker}\Omega_2)
=(tx,ty)=t(x,y).
\]

Over a field, its support separates into

\[
V(t)\cup V(x,y).
\]

The first component is structural: at `t=0` the columns are honest Koszul
syzygies. The second is degeneracy: the lower boundary itself vanishes. Thus
factorization does more than announce closure; it diagnoses *why* the higher
residual disappeared.

On 125 bounded integral specializations, exactly 29 close, precisely on that
union. Localizing at `t` leaves `(x,y)`; localizing at either `x` or `y`
leaves `(t)`.

## Ring semantics remain load-bearing

Modulo four, three extra panels close through zero divisors while lying on
neither factor component. The factor-support reading is therefore scoped to
domains or fields unless zero-divisor strata are included explicitly.

This promotes the factorization line from a first-order invariant to a
diagnostic language for higher attachment failure.

## Reproduction

```bash
PYTHONPATH="$PWD/apoly" python3 -m higher_fitting_factor_support
```

All 14 checks pass. Archive SHA-256:
`9e9abc1a37db4b88fda4368917df2a134d00477bd8060feb21eaacb496f79408`.
Report digest:
`eea91302d3073de1fe982e875bc06ee6baa93b3bc24dbf45e6966fe9745c31f0`.

No historical Work was replayed.

> **Freeze evidence, not ontology.**
