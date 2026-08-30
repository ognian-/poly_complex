# Work 452 — A2 closes; non-isolation separates; suspension corrects Coxeter

Status: complete. Date: 2026-08-30.

The positive and negative controls reveal a sharper boundary than expected.

## The A2 closure is real

For

```text
W_A2=x^3+y^2,
Jac(W_A2)=Q[x,y]/(x^2,y)=<1,x>,
```

all eight comparison equations through depth two and all 64 factorial-gauge
tests close.  The same bar-degree argument and special-SDR adapter therefore
give the all-order completed bar–twisted-de-Rham equivalence.  A materialized
depth-two prefix has projection rank two and a strict two-class section.

The residue and categorical forms are

```text
G_Res = [[0,  1/6], [ 1/6, 0]],
G_cat = [[0, -1/6], [-1/6, 0]].
```

Both have rank two and determinant `-1/36`.  Isolation makes the compact-
generator Morita and Brown–Walker pairing theorems applicable, so this is a
full rank-two positive control, not merely a finite recursion sample.

## The control caught a suspension sign

Weighted coordinate scaling is raw Thom–Sebastiani product monodromy.  The
ADE Coxeter action includes the sign from the one-fold suspension.  For A2,

```text
raw exponents       (5,1) mod 6, order 6,
suspension-shifted  (2,4) mod 6, order 3.
```

The latter is the A2 Coxeter spectrum.  Applying the same audit to E6 gives

```text
raw Work-451 exponents  (7,10,1,11,2,5),
shifted exponents       (1,4,7,5,8,11),
sorted                  (1,4,5,7,8,11).
```

The raw characteristic polynomial is

```text
t^6-t^5+t^3-t+1,
```

whereas the shifted action has

```text
t^6+t^5-t^3+t+1,
```

the exact Work 413 E6 Coxeter polynomial.  Thus Work 451's whole-carrier
weighted action was constructed correctly, but its identification as the
integral E6 Coxeter action omitted the already-known suspension sign.  The
correct formulas are

```text
C_bar   = -T_weight,
C_split = j(-T_weight)q+(1-jq).
```

All of Work 451's completion, pairing, polarization, and kernel-homotopy
arguments survive this correction.  Its derived categorical formula must use
`C`, not raw `T_weight`.

A2 adds a useful subtlety.  The geometric `C_bar` has literal order six on
contractible directions although its induced homology action has order three.
Splitting only the bar-to-forms SDR does not remove all of that inflation:
exact directions inside the twisted de Rham complex still have order six.
Using the Work 385 Koszul/HPL contraction `(r,s,h_H)` to the Jacobian sector
gives the nested split

```text
P_H     = s r,
C_Omega = s C_H r+(1-P_H),
C_bar^H = j C_Omega q+(1-jq).
```

This whole-carrier action has literal order three.  The geometric, first
split, and homology-split realizations are homotopic after their respective
contractible summands are exposed.  Derived order and a chosen chain
realization therefore need not coincide, and one split need not expose every
contractible layer.

## Non-isolation breaks the promotion, not HKR

For the control

```text
W=x^3 in Q[x,y],
```

the critical locus is the line `x=0`, and

```text
Jac(W)=Q[x,y]/(3x^2,0)=Q[y] direct-sum x Q[y].
```

Its total-degree truncations grow as

```text
1,3,5,7,9,11,13,...
```

Nevertheless all eight curved comparison equations and all 64 factorial
gauges still close.  The product-completed HKR special deformation retract
survives: it is an algebraic statement and does not require an isolated
critical point.

What fails is precisely the finite/proper categorical layer.  The rank-one
factorization `(x,x^2)` has

```text
H^even End(x,x^2)=Q[y],
H^odd  End(x,x^2)=Q[y].
```

Thus the MF category is not proper, the residue-field compact-generator
theorem used in Work 448 is outside its hypotheses, the isolated
Grothendieck residue form is unavailable, and Brown–Walker's proper pairing
comparison does not apply.  Non-isolation therefore separates two claims:

```text
completed algebraic HKR equivalence         survives,
finite categorical/polarized closure        does not promote.
```

This is a boundary witness, not a rejection of non-isolated matrix-
factorization theory; it identifies which replacement structures would be
needed.

```text
report  Coh_poly/work452-a2-nonisolated-closure-controls/v1
digest  59d420478ac29d3dd57c33ebfad22259caa4a0f67bf6cb2f0b93731f73e8a13e
```

> **Freeze evidence, not ontology.**
