# Work 260 — Graded `Q/H/K` and Coefficient Calculus

Status: complete.

Date: 2026-08-28.

## 1. The alternating signs are structural

The full tetrahedral chain complex, with nonzero source and target
differentials, was used to exercise the Hom-complex differential

```text
delta(phi) = d phi - (-1)^degree(phi) phi d.
```

It forces

```text
delta(Q) = dQ + Qd
delta(H) = dH - Hd
delta(K) = dK + Kd.
```

Both tested instances of `delta^2=0` vanish exactly.  Reversing the second
term only in degree two leaves residual ranks `(0,1,1,0)`; reversing it only
in degree three leaves `(0,1,0)`.  The parity pattern is therefore not an
artifact of the earlier degree-zero presentation fixture.

## 2. Rectangular coefficients preserve the full tower

For a coefficient map `u:A→B`, every homogeneous component obeys

```text
(I_target tensor u)(phi tensor I_A)
 = (phi tensor I_B)(I_source tensor u).
```

The experiment checks 24 component squares, 12 differential/lift squares,
and eight sequential-composition squares for a split injection, a projection,
and scaling by two.  All commute.

Preservation still does not imply reflection.  The projection `(a,b)↦a`
kills coefficient `(0,1)` and the nonzero tetrahedral shell obstruction it
carries.

## 3. Torsion is already visible

For the doubled volume attachment, integral `H2` is `Z/2`.  After reduction:

```text
over F2: rank(d3)=0, (dim H2, dim H3)=(1,1)
over F3: rank(d3)=1, (dim H2, dim H3)=(0,0).
```

The new `H3` over `F2` is the bounded signal expected from the `Tor` term.
This is evidence for derived coefficient work, not a generic derived
base-change theorem.

```text
report identifier  Coh_poly/work260-graded-qhk-coefficient-calculus/v1
report digest      5144b9f80b3f60eed7f6a011115802b1d760c3a6cae91ee38d909d07e8ae1045
source sha256      b7116ed589251a7e24057d320f2c4c473186da5ad104be7021380b214bf0a21b
```

> **Freeze evidence, not ontology.**
