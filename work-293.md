# Work 293 — Factor Trace, ETP Admission Boundary

Status: complete.

Date: 2026-08-28.

The nonregular syzygy has an exact native factor trace:

```text
(-y)(x*x) + x(x*y) = -x^2 y + x^2 y = 0,
d_K,2 = (-xy,x^2) = x(-y,x).
```

Occurrence addresses, coefficients, signs, and the separate nondivisibility
witness are retained.  This proves the cycle and its failure to be a Koszul
boundary; a wrong-sign attack leaves `-2x^2y`.

Three frozen ETP constructors were then screened.  The Work-224 correction
cell expects parallel dg-chain routes and a homotopy `Q`; the Work-236 factor
cell expects its specific factor-incidence correction and conormal inclusion;
the Work-262 Taylor cell expects a four-generator Taylor subset boundary.
None has a signature adapter or declaration for this two-generator polynomial
syzygy.  No ETP proof cell is therefore admitted.

The precise reopening object is
`missing/polynomial-syzygy-proof-cell/v1`, with a coefficient ring, ordered
boundary generators, coefficient vector, occurrence addresses, declaration,
child factor traces, a zero-residual law, and a separate divisibility witness
for nonboundary claims.

```text
report identifier  Coh_poly/work293-nonregular-factor-etp-admission/v1
report digest      a5d9aa16261de98516c0ccbdaf1efbb0a9e03f40d680a901f5361f28090870e1
source             d359a99002e756e91c6f95efd35e0d97480a731fdda505ad13cbeda32c9a3e88
```

The evidence is frozen; ETP proof meaning is not manufactured.
