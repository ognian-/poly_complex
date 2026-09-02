# Work 786 — Weighted inside/outside attribution on route charts

Status: complete. Date: 2026-09-02.

[apoly/weighted_route_attribution.py](apoly/weighted_route_attribution.py)
turns a packed route grammar into an exact sensitivity engine. Evidence is
frozen in
[evidence/weighted-route-attribution-v1.json](evidence/weighted-route-attribution-v1.json).

## Exact production attribution

The finite grammar has twelve typed production edges and eight complete
routes. For seven rational weight assignments, inside propagation agrees
with direct path enumeration. Outside propagation computes all 84 first
derivatives, and an inside–bridge–outside formula computes all 1,008 ordered
second derivatives exactly.

With positive weights, logarithmic edge scaling gives

\[
\frac{\partial\log Z}{\partial\lambda_e}
=\mathbb E[1_e],
\qquad
\frac{\partial^2\log Z}{\partial\lambda_e\partial\lambda_f}
=\operatorname{Cov}(1_e,1_f).
\]

The exhaustive distribution over routes agrees entry by entry. Mutually
exclusive productions have negative covariance in every positive fixture;
serially coupled productions have positive covariance. Reflection can now
distinguish an individually influential production from a productive pair or
an exclusive alternative.

## Signed search remains algebraic

Three signed fixtures still normalize algebraically and satisfy every
inside/outside derivative identity, but contain negative normalized path
weights. They are explicitly not probability distributions. This matters for
proof and path-integral sectors, where cancellation may be the signal rather
than an error.

The result is an attribution mechanism, not a theorem prover: it can expose
which productions and interactions make a candidate visible, while semantic
validity remains external.

## Reproduction

```bash
PYTHONPATH="$PWD/apoly" python3 -c \
  'import weighted_route_attribution as m; print(m.self_check())'
```

All 15 checks pass. Archive SHA-256:
`aceeb7459eec70cef48963230ef1ff7fee2833d9d5474b1f6d264234a9adbb98`.
Report digest:
`9f8ff589613ae5ead27036086e1d45fb1cf40c834828f183666c62ec86b7c65c`.

No historical Work was replayed.

> **Freeze evidence, not ontology.**
