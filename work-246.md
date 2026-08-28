# Work 246 — A genuine cellular triple overlap

Status: complete.

Date: 2026-08-28.

## 1. Pairwise data now meet on an actual triple intersection

The panel has three admitted charts `U0,U1,U2`, the three pairwise overlaps
`U01,U12,U02`, and a nonempty `U012`. Each edge correction restricts to its
own generator in the common edge group on `U012`; none is synthesized from
the other two.

With Čech orientation `(+, +, -)`,

```text
delta Q = Q01 + Q12 - Q02 = (1,1,-1) = d(f012).
```

Equivalently, in the Work-241 direct-minus-pasted convention,

```text
Q02 - (Q01+Q12) = d(-f012).
```

Both formulations are checked literally. This is no longer a metaphorical
“triple”: all three pairwise restrictions coexist on one recorded triple
overlap and the supplied oriented face is admitted there.

## 2. Pairwise compatibility is strictly weaker

Removing degree two leaves all three edge homotopies and their endpoint
equations intact. It does not leave a filler. The alternating vector
`(1,1,-1)` then survives as a nonzero unfilled obstruction. Omitting one of
the pairwise overlaps also fails the declared triple-descent shape.

Thus the result does not promote generic Čech descent, a sheaf condition, or
hyperdescent. It isolates the exact additional datum needed beyond pairwise
compatibility.

## 3. A sharper unifying reading

For this panel, the arranged complex does more than store an evolution
sequence: incidence determines how local comparisons compose, orientation
determines their signs, and the presence of a face determines whether the
route discrepancy is fillable. Geometry is operational in the coherence
law, not merely a visualization of it.

> **Freeze evidence, not ontology.**
