# Work 318 — The Hurwitz–Fox Presentation Complex

Status: complete. Date: 2026-08-29.

For the ordered finite meridians and infinity meridian, form the presentation
complex with one vertex, edges `g_1,...,g_m`, and one 2-cell attached by

```text
r = g_1 ... g_m = 1.
```

The convention is now frozen: positive meridians are read counterclockwise,
sheet vectors are columns with a left permutation action, and the boundary
uses the **right** Fox derivative.  Thus

```text
d^R r/dg_j = g_(j+1)...g_m,
r-1 = sum_j (g_j-1) d^Rr/dg_j,
d1 d2 = sum_j (M_j-I) M_(j+1)...M_m = M_1...M_m-I = 0.
```

All seven cut-base diagrams satisfy the chain law.  `d2` is injective because
its last Fox block is the identity; `rank d1=n-o`, where `o` is the number of
joint sheet orbits.  Consequently

```text
(dim H0, dim H1, dim H2) = (o, n(m-2)+o, 0).
```

The cubic `S3` fixture has `(1,4,0)`.  Substituting prefix blocks from the
opposite convention breaks four noncommuting fixtures, making the orientation
choice executable rather than editorial.  The Fox 2-cell is a group-relation
carrier; no ETP proof meaning has been assigned to it.

```text
report  Coh_poly/work318-hurwitz-fox-complex/v1
digest  ee23b578abee1938c2ca8c020d768453a982a9dfbb1935496a212e8a20d28334
source  55843ddf4180d517cef001307c81ae7e67a969aab02e6f71c63f55d13f0d0cb7
```

**Freeze evidence, not ontology.**
