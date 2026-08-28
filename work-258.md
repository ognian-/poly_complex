# Work 258 — Oriented Tetrahedral Coherence

Status: complete.

Date: 2026-08-28.

## 1. The carrier now creates `K`

The standard oriented integral tetrahedron was constructed independently with
ranks

```text
C0,C1,C2,C3 = 4,6,4,1.
```

Its four face boundaries are the native Work-255 triangles.  In
direct-minus-pasted convention, every face has `Hijk=-fijk`.  The oriented
volume satisfies

```text
d(t0123) = f123 - f023 + f013 - f012.
```

Consequently the alternating shell of the four `H` cells is

```text
H123 - H023 + H013 - H012 = d(-t0123),
```

so the carrier-native tertiary coherence is

```text
K = -t0123.
```

This is not a formal declaration: `d1*d2=0`, `d2*d3=0`, all six edge
endpoints, all four face boundaries, and the tertiary equation are checked as
integer matrices.

## 2. Controls

The boundary-only tetrahedral shell has `H2` rank one.  Thus four compatible
face coherences do not automatically supply a volume.  Holding orientation
fixed while using `K=+t0123` leaves residual

```text
(2,-2,2,-2).
```

A face cochain `(2,-1,4,3)` evaluates to `-4` on the volume boundary and its
cellular coboundary evaluates to the same value, giving literal 3-dimensional
discrete Stokes.

## 3. Consequence

The object-per-dimension pattern now has a second consecutive exact step:

```text
0  presentation
1  correction
2  comparison of correction routes
3  coherence among face comparisons.
```

This is strong local evidence.  It is not yet a fixed global ontology, and a
formal volume does not infer proof, branch, factor, or history meaning.

```text
report identifier  Coh_poly/work258-oriented-tetrahedral-coherence/v1
report digest      f7b7eb9755100163add0173bab627dcaed72b30d188e5f97fdcf3812ee220bf3
source sha256      7ced113c0997f8053dd0938658e6807c3e0adc7397858fd7793738ceef096b8d
```

> **Freeze evidence, not ontology.**
