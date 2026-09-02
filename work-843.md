# Work 843 — The second-order observer ladder is strictly lossy

Status: complete. Date: 2026-09-02.

[apoly/second_order_collision_census.py](apoly/second_order_collision_census.py)
performs an adversarial census over higher attaching maps. Canonical evidence
is in
[evidence/second-order-collision-census-v1.json](evidence/second-order-collision-census-v1.json).

## One fixed first-order carrier supports distinct higher geometries

Fix

\[
d_1=(1\;0),
\qquad
d_2=\begin{pmatrix}0&0&0\\1&1&1\end{pmatrix},
\]

and enumerate all 729 integral `3 x 2` maps `d3` with entries in
`{-1,0,1}`. Every panel has the same `d1`, `d2`, rank, Gram energy, and
first residual

\[
\Omega_1=d_1d_2=0,
\]

but its second residual

\[
\Omega_2=d_2d_3
\]

varies. Exactly 49 maps close integrally. Fourteen coarse collision classes
show that rank, residual rank, squared norm, and content do not recover the
full residual. Conversely, 45 residual fibres contain distinct `d3` maps,
so even full `Omega2` does not recover the higher attachment.

This gives a strict information ladder on one controlled carrier:

\[
\boxed{
\text{first-order data}
< \text{scalar higher observers}
< \Omega_2
< d_3.}
\]

The final inequality is informational only: maps in one residual fibre are
not asserted inequivalent under every allowed higher basis change or
homotopy.

## Specialization can create false closure

Reduction modulo two declares 120 nonzero integral residuals exact, and
reduction modulo three declares 32 exact. Determinants are identically blind
because every residual has rank at most one. Modular or scalar probes are
therefore useful sieves, not lifting certificates.

## Reproduction

```bash
PYTHONPATH="$PWD/apoly" python3 -m second_order_collision_census
```

All 15 checks pass. Archive SHA-256:
`0785d6a57a21ea1c655516f5778a1a8e760d4ea2a74dc628c43dc333c256224b`.
Report digest:
`7921d772e98ce1e1a42e9b361e93fc2dc90c7b07c45c3f1b583df9095dccafca`.

No historical Work was replayed.

> **Freeze evidence, not ontology.**
