# Work 870 — EML Jacobian quivers retain branch data separately

Status: complete. Date: 2026-09-02.

The executable analytic fixture is
[apoly/eml_jacobian_phase_adapter.py](apoly/eml_jacobian_phase_adapter.py),
with canonical evidence in
[evidence/EML-jacobian-phase-adapter-v1.json](evidence/EML-jacobian-phase-adapter-v1.json).

## Uniform first-jet cell

The scalar EML gate has the local lift

\[
E(x,y)=e^x-\operatorname{Log}y,
\qquad
DE=(e^x,-1/y),
\]

and therefore

\[
E^{(1)}((x,\dot x),(y,\dot y))
=\left(E(x,y),e^x\dot x-\frac{\dot y}{y}\right).
\]

In a two-gate network, five nonzero rescalings of the hidden coordinate
preserve the total Jacobian exactly when the incoming derivative is scaled
and the outgoing derivative is scaled contragrediently.  Rescaling only one
side fails.  This supplies a legitimate local quiver/gauge adapter for EML.

## Branch and higher-jet controls

Five logarithm sheets at the inner gate have distinct hidden values but the
same local derivative.  Because that hidden value next enters an exponential,
their final values and total Jacobians also coincide by `2*pi*i`
periodicity.  At the outer logarithm, the five outputs remain distinct while
the Jacobian is still identical.

Thus branch data is neither value nor derivative data.  It must travel in the
typed record

\[
(\text{germ},\text{domain},\text{deck lift},\text{jet},\text{copy incidence}).
\]

The functions `x` and `x+x^2` provide the independent higher-jet control:
their first jets agree at zero while their second jets do not.  The logarithm
branch locus `y=0` is rejected.

This is scalar analytic calculus.  It does not identify EML `exp/log` with
operator functional calculus or endow an EML network with a categorical
Kähler metric.

## Reproduction

```bash
PYTHONPATH="$PWD/apoly" python3 -m eml_jacobian_phase_adapter
```

All 15 checks pass. Archive SHA-256:
`586e806a49c85c886f5475567b90dd6ae3a14abe00b42dfa5fdeac1e42d3e65e`.
Report digest:
`38aebee4f401be04d24dc78b7b6bf8d283c6970cae83ce182b88ea81f96364ff`.

No historical Work was replayed.

> **Freeze evidence, not ontology.**
