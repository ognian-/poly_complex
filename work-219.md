# Work 219 — Independent factor and EML correction sectors

Status: complete.

Date: 2026-08-28.

Third work of the Coherent Decorated Base-Change campaign.

## 1. Outcome

The two old noncommuting controls were not dead ends. Their actual defects
both admit integral degree-one corrections, but for carrier-specific reasons
and with different cone strengths.

| sector | defect ranks | nonzero (Q_0) | cone consequence |
|---|---:|---|---|
| factor subdivision | `(1,1)` | first row `(-1,-1,-1,0)` | quasi-isomorphism, not degreewise isomorphism |
| EML triangular split | `(1,1,0)` | first row `(0,0,-1,0,0)` | degreewise integral isomorphism |

Both corrections are the unique solutions of their displayed rational linear
systems, and both solutions are integral.

## 2. Factor panel

For the coarse three-arm factor star and its subdivided target, the bad target
map preserves release but moves the pending endpoint. The defect is repaired
by

\[
Q_0=
\begin{bmatrix}
-1&-1&-1&0\\
0&0&0&0
\end{bmatrix}.
\tag{219.1}
\]

Thus each pending leaf contributes minus the first refined target edge. The
eight-variable correction system has rank eight. With the forced cone block
(-Q), every chain residual vanishes; deleting (Q) or changing its sign
leaves residual ranks `(1,1)`.

The two factor cones are acyclic, hence the comparison is a quasi-isomorphism.
It is not degreewise invertible because the vertical subdivision maps change
chain ranks. This distinction is retained.

## 3. EML panel

For the displayed EML complex and its triangular split, the correction is

\[
Q_0=
\begin{bmatrix}
0&0&-1&0&0\\
0&0&0&0&0
\end{bmatrix}.
\tag{219.2}
\]

It is supported on the joined intermediate occurrence and the first shared
target edge. The ten-variable system has rank ten. The corrected residual is
zero in all three degrees, whereas missing and wrong-sign corrections retain
ranks `(1,1,0)`.

Here both vertical maps are unimodular, so the corrected cone map is itself a
degreewise integral isomorphism. The analytic interpretation still requires
the independent guard (u>0); chain correction does not manufacture it.

## 4. What recurs, and what does not

The same equation

\[
GR-SF=dQ+Qd
\]

recurs in two independently reconstructed carriers. That is evidence for a
shared homotopy-square mechanism. It does not identify the carriers:

- factor retains three occurrences, pending/released interfaces, and a
  separately typed COPY conormal module;
- EML retains left/right occurrences, an intermediate shared coordinate, a
  positivity guard, and terminal output.

Likewise, acyclic cones do not imply occurrence faithfulness. The actual
strength is a factor quasi-isomorphism versus an EML degreewise isomorphism.

## 5. Discovery discipline

The predecessor reports were not replayed. Their pinned matrix presentations
were reconstructed directly, and the two new linear systems were solved and
checked. The work does not yet treat (Q) as branch transport, a conormal map,
or an ETP proof cell.

The report identifier is

```text
Coh_poly/work219-decorated-sector-corrections/v1
```

with digest

```text
58aad9dd7e23ba3fa36cb16d78259cfd530280321283c263df9fb1a1906058dc
```

Work 220 must determine how two such correction cells compose and whether a
direct correction carries a measurable secondary discrepancy.
