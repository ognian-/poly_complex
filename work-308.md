# Work 308 — Symbolic Transformations and Typed Extraction

Status: complete. Date: 2026-08-28.

Restriction, 256-tiling, cyclic reindexing, seam transport, orientation
reversal, composition-aware typing, and lazy extraction were checked without
materializing the ambient family.  Tiling preserves exactly `N` edges, and a
rotation moves the seam from `(N-1,0)` to `(s-1,s)` while carrying `P_n`.
A finite path always has homology `(k^n,0)`, so it cannot see the global
holonomy.

The seam tests found a useful distinction.  Two `P_n` seams compose to
`P_n^2`, with `gcd(n,2)` cycles.  For odd `n`, this is conjugate to `P_n` and
therefore equivalent as an unpointed local system; it still fails the stricter
ordered-deck contract unless the generator itself is unchanged.  Thus sheet
relabeling and ordered factor continuation require separate types.

Extraction for `q_6` admitted both a direct cycle and the Work 305 certified
`q_2`/`q_3` mixed-radix tower.  Four cheaper candidates were rejected before
cost because coefficient, degree, fiber, or holonomy typing failed.  The
selected result remains a lazy `(N,tile,seam,holonomy)` descriptor.

```text
report  Coh_poly/work308-higher-power-symbolic-transformations/v1
digest  ef15c4000b367456309247452e1624c57b4a5a16927251220b75ecede19399f8
source  d6c818f33c0e0096ea76fcc093a9af827e2dd4b219dbdc002facc9bb4726b26f
```
