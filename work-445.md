# Work 445 — The ordered retract perturbs all the way

Status: complete. Date: 2026-08-30.

The special contraction of Work444 admits the basic perturbation formulas

```text
I = sum_n (-h delta)^n i,
P = p sum_n (-delta h)^n,
H = sum_n (-h delta)^n h,
d_tr = p delta sum_n (-h delta)^n i,

delta=beta_f+uB.
```

Every factor `h delta` or `delta h` raises normalized bar length by two.
The series are therefore literal coordinatewise maps into the bar-length
product.  Since the ordered projection vanishes above length two,

```text
P=p,
d_tr=df wedge+u d,
```

and every transferred word of weight at least two vanishes by degree.

The reconstruction checks the strict projection equation on 363 chains,
the first and second transfers on 64 forms, and 78 weight-one/two homotopy
equations.  It also compares all 192 inclusion samples through weight two
with the independently constructed Work435 comparison.  Every equation
closes.

Thus the ordered completed carrier is now an SDR, not merely a split map.
Only seven perturbation histories are materialized through depth two; the
eight depth-three histories and the entire later tower remain virtual under
the two-length-gain theorem.

This result still uses the ordered divided-difference projection.  Work446
must transfer the contraction to the standard factorial-HKR projection rather
than confusing the two chain maps.

```text
report  Coh_poly/work445-completed-ordered-hpl/v1
digest  72384ea1b3a2bbafdd90d6e2c1dea08317ca3d7e53cc0a70d26ee01a83eafa6b
```

> **Freeze evidence, not ontology.**
