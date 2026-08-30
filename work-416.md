# Work 416 — The Proof-Occurrence Fold Reaches Brieskorn

Status: complete. Date: 2026-08-30.

The deferred occurrence geometry now has two literal chain-level instances.

First, the polynomial

```text
x^3+y^4+t*x^2*y^2
```

has twelve addressed variable occurrences across three monomial faces.  They
fold to the shared variables `t,x,y` while every ordered face slot and its
multiplicity remains present.  The occurrence resolution has ranks

```text
C1 -> C0 -> shared
 9     12       3,
```

with an explicit quotient, representative section, and contracting homotopy.
It preserves evaluation and the parameter tangent `x^2*y^2`.  This is the
literal face/incidence map that Work 415 deliberately did not infer from DAG
substitution alone.

Second, each of the six E6 basis classes is represented in six typed charts:

```text
presentation, Jacobian, Brieskorn, Fourier join,
ordinary HKR, local period.
```

Five previously earned adapters form a rooted witness tree over the
Brieskorn occurrence.  Across all basis classes this gives

```text
30 adapter witnesses -> 36 chart occurrences -> 6 Brieskorn classes.
```

The integral boundary, quotient, section, and homotopy matrices satisfy

```text
q s = I,
q d = 0,
d h + s q = I on C0,
h d = I on C1.
```

Hence the kernel is contractible, with ranks `(30,30)` and zero homology.
This literally instantiates the sufficient fold bridge isolated in Work 401.
The proof-occurrence resolution `P` and the analytic twisted resolution `C`
now share the six-dimensional minimal Brieskorn target:

```text
P -> H <- C.
```

They are still not the same source complex: the combinatorial path
contraction and analytic HPL contraction retain different forgotten data, and
no direct `P <-> C` chain map is claimed.

The negative control identifies the next higher-cell obligation sharply.
Adding one redundant unfilled adapter edge in each basis component creates
six independent `H1` classes.  Six oriented 2-cell fillers—not another claim
of equal rank—are needed to recover coherence.  Ordinary HKR remains
non-curved and local periods remain non-global throughout the fold.

```text
report  Coh_poly/work416-e6-occurrence-chain-fold/v1
digest  42e0afb15c4e708587b8d71c7453bf5fafd6dd4a1962c0ee130f9340d09515fd
```

> **Freeze evidence, not ontology.**
