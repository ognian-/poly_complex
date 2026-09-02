# Work 767 — Second jets, Hessians, and connection correction

Status: complete. Date: 2026-09-02.

[apoly/second_jet_connection.py](apoly/second_jet_connection.py) separates the
natural second-jet chain rule from connection-dependent Hessian transport.
Evidence is frozen in
[evidence/second-jet-connection-v1.json](evidence/second-jet-connection-v1.json).

## Nonlinear second-chain rule

All 96 exact multivariate panels satisfy

\[
H_{g\circ f}
=J_f^{\mathsf T}H_gJ_f
+\sum_a (\partial_a g)H_{f_a}.
\]

The nonlinear correction is nonzero in every panel.  Omitting it therefore
fails all 96 tests.  This term is the second-order residual of composing
through a nonlinear chart or fold.

## Why raw Hessians are not intrinsic

For a one-dimensional nonlinear coordinate `y=φ(x)`, the raw second derivative
contains `f′φ″`.  It fails tensorial transport in all 36 noncritical panels.
The induced connection coefficient

\[
\Gamma_x=\frac{\phi''}{\phi'}
\]

repairs it exactly:

\[
(f\circ\phi)''-\Gamma_x(f\circ\phi)'
=f''(\phi)(\phi')^2.
\]

At twelve critical points the correction vanishes, so the raw Hessian becomes
tensorial there.  Ten further controls show that the same second jet gives
different covariant Hessians under different connections.

The stable unadorned object is therefore the second jet.  “Hessian” is admitted
only with a connection or at a stated critical point.

## Reproduction

```bash
PYTHONPATH="$PWD/apoly" python3 -c \
  'import second_jet_connection as m; print(m.self_check())'
```

All 15 checks pass.  Archive SHA-256:
`604e5b9dc865c604d94a37241c66ea93a538e73bf0de68789c0deb6813fe0b96`.
Report digest:
`60990397d2478404650404c62a54a088bba731104516076ec5cc8c590605c6d0`.

> **Freeze evidence, not ontology.**
