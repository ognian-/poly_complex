# Portable reproduction

Copy this directory to any location. The new comparison checker and the
polarization adapter need only Python's standard library. The universal
symbolic script needs a Python interpreter with SageMath installed (tested
with SageMath 10.9). No script imports a file outside this directory. There
are no downloads at execution time.

## Exact prior-art comparison

```sh
python3 prior_art_check_v1.py --input requests/positive.json
python3 prior_art_check_v1.py --input requests/changed.json
python3 validate_prior_art_v1.py
```

The first case is `a=2,S=1,V=1`, with `P=(0,4/3)` and `Q_minus=(0,1)`.
The changed case is `a=3/2,S=7/3,V=-2/5,b=-29/3`, with `P=(0,16/5)`.
The first two print matching exact coefficients and j-invariants. The suite
exercises 19 cases: two valid receivers and 17 hostile input or authority
guards. The request and receipt schemas are `input-schema-v1.json` and
`output-schema-v1.json`; numeric values in output are exact rational strings.

The service requires `a(a²-1) != 0`, the actual relation `b=S-12`, the
ordered marks if supplied, the branch `rho=-D/(2H)` with `H=a²+1`, and the
two pinned source identifiers. It computes `c=2S-16+8/D` itself. The source
scaling chart additionally requires `b*c*V != 0` and nonzero depressed-cubic
discriminants. Rejection at that chart boundary does not assert that the
surface is singular: the expanded polynomial identity extends beyond the
chart, as proved in the paper. The rational checker is not a complex-parameter
classifier and does not compute isogeny or Picard rank.

Optional `sextic_coefficients` supplies seven exact coefficients in ascending
powers of W; an altered coefficient is rejected. Optional `marks` is checked
against the parameter-bound points. Omitting it asks the service to construct
and verify exactly those specified points, not to infer arbitrary markings.

JSON duplicates, unknown fields, booleans/floats as rationals, nonfinite
values, wrong sources, excessive nesting and oversized requests are rejected.
The bounds are 32768 input bytes, 64 nesting levels and 256 characters per
exact rational or integer literal. Invalid guard inputs return exit code 2.
`--input -` reads a bounded request from standard input.

The default validator writes no files. Its optional `--write-receipts` is
for creating a new evidence version; do not overwrite frozen historical
receipts. Source PDF digests and the checker/request digests are recorded
with the results. They identify the transcribed formulas; an accepted result
is not an online source-integrity audit.

## Universal identities and the arithmetic obstruction

Use an interpreter for which `import sage.all` succeeds. If its executable
is named `python`, the portable command is:

```sh
python reproduce_v1.py
```

The script checks the universal six-pairing identity in independent root
variables, the actual twist-map polynomial identity, the depressed division
cubic and the norm-three dihedral matrix identity. Wrong signs in the
resolvent and twist have nonzero residuals. It also returns 56 points on the
specified Kummer and 96 on each elliptic K3 model at `a=2,p=5`. The fibre
classification and good-reduction proofs in Appendix B are inputs to that
resolved count; code does not prove them. The copied script deliberately
retains its original receipt schema, and the new packaging-run receipt is
`reproduction-output-v1.json`.

For the finite polarization and theta-representation calculation:

```sh
python3 polarization_theta_adapter_v1.py
```

This checks the period-lattice convention, polarization and finite matrices.
It does not evaluate theta series, prove analytic convergence, or eliminate
theta constants to rational quartic coefficients. The frozen result is
`polarization-output-v1.json`.

## Proof boundary

The monodromy selection, extension across rank jumps, integral Hodge
comparison, Torelli step, product-cover generation, smooth resolutions and
lisse specialization argument remain in the main paper. No script proves
novelty, arithmetic descent, a coordinate isomorphism, or a general Tate-form
quotient theorem. All generated hostile and companion cases are one
mathematical comparison family, not separate discoveries or training lineages.
