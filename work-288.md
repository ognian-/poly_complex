# Work 288 — The Branch-Filled Root Carrier

Status: complete.

Date: 2026-08-28.

The punctured root cover is now embedded in an explicit stratified cellular
map.  Its source is the cone on the two-edge circle:

```text
C0=(c,p0,p1),  C1=(r0,r1,e0,e1),  C2=(f0,f1).
```

The branch vertex is `c`; `p0,p1,e0,e1` form the nearby boundary cover.  The
target is the cone on a one-edge circle.  The three cellular matrices form an
exact chain map.  On the boundary, `e0+e1` maps to `2e`, so the cellular degree
is two.

The connected boundary has homology `(H0,H1)=(Z,Z)`.  The filling chain
`f0+f1` has boundary `e0+e1`; after the branch point and its radial/filling
cells are included, the source has homology `(Z,0,0)`.  Thus the attachment
that kills the boundary cycle is explicit rather than inferred.

```text
report identifier  Coh_poly/work288-stratified-root-disk-carrier/v1
report digest      af65720c5b89004aa6aaf4750ff90d586a4b4192694fd812bd8b6db926501242
source             f68cfda1b849c2197df8d78916feaf205cc7f5b7213536f910e813995e0959a6
```

This is one bounded cellular model of the square map, not a classification of
all branched covers.
