# Work 410 — The Curved HKR Completion Gate

Status: complete. Date: 2026-08-30.

Curvature insertion was materialized on the six ordinary HKR
antisymmetrizers.  Each produces six nonzero normalized bar words, for 36
exact residual terms in total.  Double insertion cancels exactly, but none of
the six leading words is a curved bar cycle.

Their differential-form images nevertheless vanish:

```text
HKR(b_0 c)=df wedge HKR(c)=df wedge h dx wedge dy=0
```

because a three-form vanishes in two variables.  Thus the obstruction lives
inside the HKR kernel and cannot be detected from the small forms model
alone.

The small Koszul mixed model

```text
(Q[x,y] tensor Lambda(dx,dy), df wedge, d)
```

is literal and satisfies all three mixed-complex identities.  What remains
open is now sharply specified: construct a normalized bar contraction
`h_bar`, form the completed HPL section

```text
i_f=(1+h_bar b_0)^(-1)i_HKR,
```

and prove compatibility of Connes `B` with `d`, together with the MF Morita
source.  No finite uncorrected word is promoted.

```text
report  Coh_poly/work410-e6-curved-hkr-completion/v1
digest  2847e016449b2da53736bd1138e8629fbb95d4a93068b76ae07ac0e23c977390
```

> **Freeze evidence, not ontology.**
