# Work 421 — The Mixed Curvature–Connes Layer

Status: complete. Date: 2026-08-30.

Connes' normalized operator is now literal on the Work-420 bar model.  On 18
source/correction chains it satisfies

```text
B^2=0,
b_2 B+B b_2=0,
b_0 B+B b_0=0.
```

The normalization exposed a useful discrepancy.  The convenient Work-420
top-form projection is the unscaled HKR convention.  Exact mixed-complex
compatibility requires the standard degree factor `1/n!`:

```text
HKR_std B = d HKR_std.
```

All 27 standard equations pass, whereas the unscaled convention fails on ten
nonclosed lower-form examples.  This is an invertible normalization adapter,
not a contradiction in the rank-six top port.

For the six E6 top-form classes, Connes `B` adds 18 residual terms.  Fourteen
new normalized filler terms cancel them.  Together with Work 420, 442
explicit terms now give

```text
b_2 c_f+b_0 c_0=0,
b_2 c_u+B c_0=0
```

for every class.  Thus the complete first mixed HPL layer is literal.

The second layer is informative rather than hidden:

```text
pure curvature tail       3939 terms,
curvature--Connes tail     450 terms,
pure u^2 tail                0 terms.
```

Every remaining tail is an ordinary Hochschild cycle.  The Connes direction
terminates at this layer for the chosen fillers, while curvature and the
mixed interaction continue.  Closedness is not yet a splitting or an
all-order completion.

```text
report  Coh_poly/work421-e6-mixed-bar-hpl/v1
digest  3d862546906bb407dc96fe02038700bd7e22bcb03ebf740ee45163733c5c7cca
```

> **Freeze evidence, not ontology.**
