# Work 261 — Native Taylor Factor Tetrahedron

Status: complete.

Date: 2026-08-28.

## 1. Factorization supplied its own higher cells

For the coordinate primes `x0,x1,x2,x3` in `Z[x0,x1,x2,x3]`, the
Taylor/Koszul simplex has one basis cell for every nonempty subset.  Its
boundary removes a prime with the signed monomial quotient:

```text
d[e_i0...i_p]
  = sum_k (-1)^k x_ik [e_i0...omit(i_k)...i_p].
```

The augmented ranks are

```text
1,4,6,4,1.
```

All 32 weighted incidences and all three consecutive boundary products are
exact.  In particular, the native factor volume has boundary

```text
d(t0123)
 = -x3 f012 + x2 f013 - x1 f023 + x0 f123.
```

This is a genuine polynomial syzygy among native factor faces, not the
contractible coherence thickening used in Work 233.  Factorization has
therefore gained the intrinsic `H/K` geometry that the previous campaign left
open, at least for this regular-sequence sector.

## 2. The cellular carrier is a specialization, not an identification

Evaluation

```text
x0=x1=x2=x3=1
```

sends the weighted edge, face, and volume boundaries exactly to the oriented
cellular tetrahedron of Work 258.  This gives an explicit factor-to-cellular
adapter.

The adapter is not reflective.  The nonzero polynomial `x0-x1` maps to zero.
More sharply, the unweighted shell `(-1,1,-1,1)` is not a factor cycle: its
weighted boundary has six nonzero polynomial entries.  Yet specialization
makes that wrong factor shell a valid cellular cycle.  Prime weights therefore
carry information invisible to bare incidence.

## 3. Boundary

The result applies to the coordinate-prime regular sequence and its
Taylor/Koszul complex.  It does not declare arbitrary monomial sequences
regular, identify factor and cellular semantics, or prove a universal factor
resolution theorem.

```text
report identifier  Coh_poly/work261-taylor-factor-tetrahedron/v1
report digest      64476ab9af69ee57f98195fe93cd8ede82756fe77f86778feef9ea24aa5e476e
source sha256      e472b84aef7f8a39f28fe8b06893e9070715366905a72f711e6ba9f5d144bd71
```

> **Freeze evidence, not ontology.**
