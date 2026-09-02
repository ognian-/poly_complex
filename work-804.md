# Work 804 — Tangents split into linear and nonlinear integrations

Status: complete. Date: 2026-09-02.

[apoly/deformation_integration_solidification.py](apoly/deformation_integration_solidification.py)
tests the nonlinear gate omitted by tangent theory and the integer-rank
solidification control. Canonical evidence is in
[evidence/deformation-integration-solidification-v1.json](evidence/deformation-integration-solidification-v1.json).

## A useful split inside the deformation chart

All twenty face-cycle tangent generators satisfy `A^2=0`. Consequently

\[
(B+tA)^2=0
\]

for every tested rational `t`; this whole restricted structural sector is
linearly unobstructed.

A diagonal gauge tangent tells a different story. It satisfies

\[
BA+AB=0,
\]

but has `A^2 != 0`, so the straight line obeys

\[
(B+tA)^2=t^2A^2\ne0.
\]

Three rational points on the actual nonlinear conjugation orbit remain
exact. Thus even a tangent known to arise from gauge needs its higher-order
corrections. The reflective engine must distinguish tangent novelty,
straight-line integration, and nonlinear integration.

## Solidification is a control, not new topology

Ranks of the form

\[
r_c(\varepsilon)=\dim(c)+\varepsilon\xi_c
\]

remain unique and rank-lowering at three scales. Their maximum incidence-gap
deviation decays tenfold with each tenfold decrease in `epsilon`, while the
boundary and homology never change. This recovers ordinary integer degree
without claiming fractional cell dimension.

## Reproduction

```bash
PYTHONPATH="$PWD/apoly" python3 -c \
  'import deformation_integration_solidification as m; print(m.self_check())'
```

Archive SHA-256:
`4b9fdcab7702f289bbba1b339cbf5b54db94f8cb14d47c7a8fd662700144cd5b`.
Report digest:
`e8726d4973d4e6f3d0d344977e3071cb2ba1f4b001591bbd4d556be8388af00f`.

No historical Work was replayed.

> **Freeze evidence, not ontology.**
