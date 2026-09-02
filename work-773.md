# Work 773 — Clean-room audit of the smooth weighted campaign

Status: complete. Date: 2026-09-02.

[apoly/smooth_weighted_cleanroom.py](apoly/smooth_weighted_cleanroom.py) is a
standard-library-only reconstruction that imports none of the campaign
builders. Evidence is frozen in
[evidence/smooth-weighted-cleanroom-v1.json](evidence/smooth-weighted-cleanroom-v1.json).

## Independent surface

The checker pins all 45 artifacts produced from Work 758 through Work 772:
fifteen Work notes, fifteen evidence archives, and fifteen implementation
modules. The archives contain 254 frozen checks, all passing. An AST audit
confirms that the checker itself uses only Python's standard library and no
dynamic import or execution.

It then reconstructs the mathematical core with separate implementations:

- 55 Taylor-jet panels recover the Catalan shift through order four at five
  rational parameter values and eleven coefficients;
- the convolution/pointwise decoy is separated in all fifty nonunit cases;
- twenty induced-metric quotient-gradient panels pass;
- seven root covers independently separate derivative/discriminant order,
  additive residue modulo integers, and sheet permutation;
- five graph shadows recover the expected `H₁`; and
- thirteen adversarial controls are all detected.

The controls include every charter failure mode, with an additional sheaf
gluing mismatch. In particular, the checker reconstructs the tangent-kernel
counterexample, nonlinear Hessian correction, nondivisorial Morse critical
ideal, curved equal-endpoint connection, and scorer/label separation.

## Verdict

The four Work 772 results survive as scoped statements:

1. Catalan convolution is a flat discrete jet connection on finite
   truncations, with the all-derivative statement inherited formally from the
   polynomial identity.
2. Outside transport is dual and metric-sensitive, not inverse transport.
3. Pure-root branch, divisor, and logarithmic residuals require distinct
   typed coefficient objects.
4. ETP filling is relative to the selected path-groupoid representation in
   the tested linear, permutation, and additive models.

The audit retains the boundary: this common interface is not an equivalence
of coefficient categories, a global manifold structure, or a complete
presentation of the relation complex.

## Reproduction

```bash
python3 apoly/smooth_weighted_cleanroom.py
```

All 19 checks pass. Archive SHA-256:
`6b8f838a89ef05463cd875b6d3d94472e70301b856603f3f4a87b73d1b66d844`.
Report digest:
`71f881da130d25b71d7dd0b4f168ab38b2f3d392c8dfa75d02354d119a8ac9ac`.

> **Freeze evidence, not ontology.**
